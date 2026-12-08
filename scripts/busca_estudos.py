#!/usr/bin/env python3
"""Buscador de estudos científicos comprovados (PubMed E-utilities + base local).

Filtra por padrão apenas estudos de alto nível de evidência:
  - Meta-Analysis[pt]
  - Systematic Review[pt]
  - Randomized Controlled Trial[pt] (ECR)

Uso:
  busca_estudos.py "warm up resistance training"
  busca_estudos.py "rest-pause hypertrophy" --tipo meta --limit 5 --json
  busca_estudos.py "glicemia" --local
"""

from __future__ import annotations

import argparse
import http.client
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

PUBMED_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
PUBMED_ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
SKILL_DIR = Path(__file__).resolve().parent.parent
REFS_DIR = SKILL_DIR / "references"

PROVEN_TYPE_FILTERS = {
    "todos": '(Meta-Analysis[pt] OR Systematic Review[pt] OR Randomized Controlled Trial[pt])',
    "meta": '(Meta-Analysis[pt] OR Systematic Review[pt])',
    "ecr": 'Randomized Controlled Trial[pt]',
}


class StudySearchError(Exception):
    """Erro ao consultar base externa de estudos científicos."""


def _fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"accept": "application/json", "user-agent": "nutri-personal-studies/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read().decode("utf-8")
            parsed = json.loads(raw) if raw else {}
            return parsed if isinstance(parsed, dict) else {}
    except urllib.error.HTTPError as e:
        raise StudySearchError(f"PubMed HTTP {e.code}") from e
    except (OSError, http.client.HTTPException, json.JSONDecodeError, UnicodeDecodeError) as e:
        raise StudySearchError(f"Erro de rede ao consultar PubMed: {e}") from e


def _classify_pub_type(pub_types: list[str] | None) -> str | None:
    joined = " ".join(str(p) for p in (pub_types or []) if p).lower() if isinstance(pub_types, list) else ""
    if "meta-analysis" in joined:
        return "Meta-Análise"
    if "systematic review" in joined:
        return "Revisão Sistemática"
    if "randomized controlled trial" in joined:
        return "ECR"
    return None


def build_pubmed_term(query: str, tipo: str = "todos") -> str:
    clean = re.sub(r"\s+", " ", re.sub(r"[()[\]\r\n]+", " ", query)).strip()
    if not clean:
        raise ValueError("Consulta vazia")
    flt = PROVEN_TYPE_FILTERS.get(tipo, PROVEN_TYPE_FILTERS["todos"])
    return f"({clean}) AND {flt}"


def search_proven_studies(query: str, tipo: str = "todos", limit: int = 6) -> list[dict]:
    """Busca estudos peer-reviewed (Meta-análises, Revisões Sistemáticas e ECRs) no PubMed."""
    limit = max(1, min(15, int(limit)))
    term = build_pubmed_term(query, tipo=tipo)
    esearch_params = urllib.parse.urlencode({
        "db": "pubmed",
        "term": term,
        "retmode": "json",
        "retmax": limit,
        "sort": "relevance",
    })
    s_data = _fetch_json(f"{PUBMED_ESEARCH}?{esearch_params}")
    ids = ((s_data.get("esearchresult") or {}).get("idlist")) or []
    if not ids:
        return []

    sum_params = urllib.parse.urlencode({
        "db": "pubmed",
        "id": ",".join(str(i) for i in ids),
        "retmode": "json",
    })
    summary = (_fetch_json(f"{PUBMED_ESUMMARY}?{sum_params}").get("result")) or {}

    out: list[dict] = []
    for pid in ids:
        item = summary.get(str(pid))
        if not isinstance(item, dict):
            continue
        title = re.sub(r"\s+", " ", (item.get("title") or "").strip()).rstrip(".")
        if not title:
            continue
        stype = _classify_pub_type(item.get("pubtype"))
        if not stype:
            continue
        doi = None
        for aid in item.get("articleids") or []:
            if isinstance(aid, dict) and aid.get("idtype") == "doi" and aid.get("value"):
                cand = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", str(aid["value"]).strip(), flags=re.I)
                if re.match(r"^10\.\d{4,9}/[^\s]+$", cand):
                    doi = cand
                break
        raw_auth = item.get("authors") if isinstance(item.get("authors"), list) else []
        authors_raw = [a.get("name", "") for a in raw_auth[:3] if isinstance(a, dict)]
        authors = ", ".join(a for a in authors_raw if a)
        if len(raw_auth) > 3 and authors:
            authors += " et al."
        pub_year = str(item.get("pubdate") or "")[:4]
        pmid_clean = re.sub(r"\D+", "", str(pid))
        out.append({
            "title": title,
            "authors": authors,
            "year": pub_year,
            "journal": (item.get("fulljournalname") or item.get("source") or "").strip(),
            "study_type": stype,
            "pmid": pmid_clean,
            "doi": doi,
            "doi_url": f"https://doi.org/{urllib.parse.quote(doi, safe='/')}" if doi else None,
            "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid_clean}/" if pmid_clean else None,
        })
    return out


def search_local_references(query: str, limit: int = 6) -> list[dict]:
    """Busca trechos já curados e citados nos arquivos de references/ da skill."""
    limit = max(1, min(20, int(limit)))
    terms = [t.lower() for t in re.findall(r"[a-zA-ZÀ-ÿ0-9_-]{3,}", query)]
    if not terms or not REFS_DIR.exists():
        return []
    hits: list[tuple[int, dict]] = []
    for md_file in sorted(REFS_DIR.rglob("*.md")):
        rel = md_file.relative_to(SKILL_DIR).as_posix()
        heading = rel
        for line in md_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if s.startswith("#"):
                heading = s.lstrip("# ").strip()
                continue
            low = s.lower()
            score = sum(1 for t in terms if t in low or t in heading.lower())
            if score > 0 and ("doi" in low or "achado" in low or "ref" in low or "uso na skill" in low):
                doi_m = re.search(r"10\.\d{4,9}/[^\s\])]+", s)
                doi = doi_m.group(0).rstrip(".,;") if doi_m else None
                hits.append((
                    score,
                    {
                        "source": rel,
                        "section": heading,
                        "snippet": s[:240],
                        "doi": doi,
                        "doi_url": f"https://doi.org/{doi}" if doi else None,
                    },
                ))
    hits.sort(key=lambda x: -x[0])
    return [h for _, h in hits[:limit]]


def main() -> int:
    p = argparse.ArgumentParser(description="Buscador de estudos comprovados (PubMed + base local)")
    p.add_argument("query", help="Tema da busca (ex: 'myo reps hypertrophy', 'warm up 1RM')")
    p.add_argument("--tipo", choices=tuple(PROVEN_TYPE_FILTERS), default="todos", help="Filtro de evidência")
    p.add_argument("--limit", type=int, default=6, help="Quantidade máxima de resultados")
    p.add_argument("--local", action="store_true", help="Busca também ou somente na base curada local")
    p.add_argument("--json", action="store_true", help="Saída JSON estruturada")
    args = p.parse_args()

    try:
        local_hits = search_local_references(args.query, limit=args.limit) if args.local else []
        remote_hits: list[dict] = []
        if not args.local:
            remote_hits = search_proven_studies(args.query, tipo=args.tipo, limit=args.limit)
    except (StudySearchError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"query": args.query, "estudos": remote_hits, "local": local_hits}, indent=2, ensure_ascii=False))
        return 0

    for idx, h in enumerate(remote_hits, start=1):
        link = h["doi_url"] or h["pubmed_url"] or "-"
        print(f"{idx}. [{h['study_type']} • {h['year']}] {h['title']}")
        print(f"   {h['journal']} — {h['authors']}")
        print(f"   {link}")
    for idx, h in enumerate(local_hits, start=1):
        print(f"[Local {idx}] {h['source']} ({h['section']}): {h['snippet']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
