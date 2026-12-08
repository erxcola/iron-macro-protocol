#!/usr/bin/env python3
"""Push de rotinas de treino para o Hevy Pro via API v1.

API: https://api.hevyapp.com/v1
Auth: header `api-key: <chave>` (HEVY_API_KEY ou ~/.nutri-personal/hevy.key).

Endpoints usados:
  GET  /v1/exercise_templates?page=N&pageSize=100   cache local de templates
  POST /v1/routines                                 cria rotina no app Hevy

Formato de entrada (--file rotina.json):
{
  "title": "Push A — Hipertrofia",
  "notes": "Foco em amplitude alongada e 1-2 RIR",
  "folder_id": null,
  "exercises": [
    {
      "name": "Incline Dumbbell Bench Press",
      "rest_seconds": 120,
      "notes": "Pausa leve no alongamento",
      "sets": [
        {"type": "warmup", "weight_kg": 16, "reps": 10},
        {"type": "normal", "weight_kg": 28, "rep_range": {"start": 8, "end": 12}}
      ]
    }
  ]
}
"""

from __future__ import annotations

import argparse
import contextlib
import difflib
import http.client
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import db
import profile

HEVY_BASE = "https://api.hevyapp.com/v1"


def _load_key(perfil: str | None = None) -> str:
    return profile.load_api_key("hevy", perfil=perfil, env_var="HEVY_API_KEY", required=True)


def _request(method: str, path: str, api_key: str, body: dict | None = None) -> dict:
    url = f"{HEVY_BASE}{path}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {
        "api-key": api_key,
        "accept": "application/json",
        "user-agent": "nutri-personal-push/1.0",
    }
    if data is not None:
        headers["content-type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", errors="replace")[:500]
        raise SystemExit(f"erro HTTP {e.code} em {method} {path}: {msg}")
    except (urllib.error.URLError, TimeoutError, http.client.HTTPException, json.JSONDecodeError, UnicodeDecodeError) as e:
        raise SystemExit(f"erro de rede/resposta em {method} {path}: {e}")


def fetch_templates(api_key: str, refresh: bool = False, perfil: str | None = None) -> list[dict]:
    data_dir = profile.resolve_root(perfil)
    cache_file = data_dir / "hevy_templates.json"
    if cache_file.exists() and not refresh:
        return json.loads(cache_file.read_text(encoding="utf-8"))

    templates: list[dict] = []
    page = 1
    while True:
        resp = _request("GET", f"/exercise_templates?page={page}&pageSize=100", api_key)
        batch = resp.get("exercise_templates") or []
        if not batch:
            break
        templates.extend(batch)
        page_count = resp.get("page_count") or 1
        if page >= page_count:
            break
        page += 1

    data_dir.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(json.dumps(templates, ensure_ascii=False, indent=2), encoding="utf-8")
    return templates


def resolve_template_id(name: str, templates: list[dict]) -> tuple[str, str]:
    by_lower = {t["title"].lower(): t for t in templates if "title" in t and "id" in t}
    if name.lower() in by_lower:
        t = by_lower[name.lower()]
        return t["id"], t["title"]

    matches = difflib.get_close_matches(name.lower(), list(by_lower.keys()), n=1, cutoff=0.55)
    if matches:
        t = by_lower[matches[0]]
        return t["id"], t["title"]

    raise SystemExit(f"Template não encontrado no Hevy para '{name}'. Use --search para listar.")


CARDIO_ALIASES = {
    "run": "Running",
    "running": "Running",
    "virtualrun": "Running",
    "trailrun": "Running",
    "corrida": "Running",
    "esteira": "Treadmill",
    "treadmill": "Treadmill",
    "caminhada": "Walking",
    "walk": "Walking",
    "walking": "Walking",
    "ride": "Cycling",
    "virtualride": "Cycling",
    "cycling": "Cycling",
    "bike": "Cycling",
    "bicicleta": "Cycling",
    "ciclismo": "Cycling",
    "spinning": "Spinning",
    "air bike": "Air Bike",
    "elliptical": "Elliptical Trainer",
    "eliptico": "Elliptical Trainer",
    "elíptico": "Elliptical Trainer",
    "row": "Rowing Machine",
    "rowing": "Rowing Machine",
    "remo": "Rowing Machine",
    "swim": "Swimming",
    "swimming": "Swimming",
    "natacao": "Swimming",
    "natação": "Swimming",
    "hike": "Hiking",
    "hiking": "Hiking",
    "trilha": "Hiking",
    "hiit": "HIIT",
    "jump rope": "Jump Rope",
    "corda": "Jump Rope",
    "stair": "Stair Machine (Floors)",
    "escada": "Stair Machine (Floors)",
    "cardio": "Aerobics",
}


def resolve_cardio_template(modalidade: str, templates: list[dict]) -> tuple[str, str]:
    key = modalidade.strip().lower()
    if key in CARDIO_ALIASES:
        return resolve_template_id(CARDIO_ALIASES[key], templates)
    for alias in sorted(CARDIO_ALIASES, key=len, reverse=True):
        if alias in key:
            return resolve_template_id(CARDIO_ALIASES[alias], templates)
    try:
        return resolve_template_id(modalidade, templates)
    except SystemExit:
        return resolve_template_id("Aerobics", templates)


def build_payload(spec: dict, templates: list[dict]) -> dict:
    exercises_out = []
    for ex in spec.get("exercises", []):
        if ex.get("exercise_template_id"):
            tid = ex["exercise_template_id"]
            matched_name = ex.get("name", tid)
        else:
            tid, matched_name = resolve_template_id(ex["name"], templates)
            if matched_name.lower() != ex["name"].lower():
                print(f"[match] '{ex['name']}' -> '{matched_name}' ({tid})")

        sets_out = []
        for s in ex.get("sets", []):
            set_obj: dict = {"type": s.get("type", "normal")}
            if s.get("weight_kg") is not None:
                set_obj["weight_kg"] = s["weight_kg"]
            if s.get("reps") is not None:
                set_obj["reps"] = s["reps"]
            if s.get("rep_range") is not None:
                set_obj["rep_range"] = s["rep_range"]
            if s.get("distance_meters") is not None:
                set_obj["distance_meters"] = int(s["distance_meters"])
            if s.get("duration_seconds") is not None:
                set_obj["duration_seconds"] = int(s["duration_seconds"])
            sets_out.append(set_obj)

        exercises_out.append({
            "exercise_template_id": tid,
            "superset_id": ex.get("superset_id"),
            "rest_seconds": ex.get("rest_seconds", 90),
            "notes": ex.get("notes", ""),
            "sets": sets_out,
        })

    return {
        "routine": {
            "title": spec["title"],
            "folder_id": spec.get("folder_id"),
            "notes": spec.get("notes", ""),
            "exercises": exercises_out,
        }
    }


def build_cardio_workout_payload(row: dict, templates: list[dict]) -> dict:
    """Constrói payload POST /v1/workouts para uma sessão de cardio_executado."""
    modalidade = row.get("modalidade") or "Cardio"
    tid, matched_name = resolve_cardio_template(modalidade, templates)

    dur_min = float(row.get("duracao_min") or 30.0)
    dur_sec = max(60, int(round(dur_min * 60)))
    dist_km = row.get("distancia_km")
    dist_m = int(round(float(dist_km) * 1000)) if dist_km is not None else None

    start_dt = datetime.strptime(f"{row['data']}T08:00:00", "%Y-%m-%dT%H:%M:%S")
    end_dt = start_dt + timedelta(seconds=dur_sec)

    details = []
    if row.get("zona"):
        details.append(f"Zona: {row['zona']}")
    if row.get("fc_media_bpm"):
        details.append(f"FC média: {row['fc_media_bpm']} bpm")
    if row.get("fc_max_bpm"):
        details.append(f"FC máx: {row['fc_max_bpm']} bpm")
    if row.get("potencia_w"):
        details.append(f"Potência: {row['potencia_w']} W")
    if row.get("rpe") is not None:
        details.append(f"RPE: {row['rpe']}")
    if row.get("fonte"):
        details.append(f"Fonte: {row['fonte']}")
    if row.get("notas"):
        details.append(str(row["notas"]))

    set_obj: dict = {
        "type": "normal",
        "duration_seconds": dur_sec,
    }
    if dist_m is not None and dist_m > 0:
        set_obj["distance_meters"] = dist_m
    # Hevy API v1 aceita rpe em [6, 7, 7.5, 8, 8.5, 9, 9.5, 10]
    rpe_val = row.get("rpe")
    if rpe_val is not None and float(rpe_val) >= 6.0:
        valid = [6.0, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0]
        set_obj["rpe"] = min(valid, key=lambda v: abs(v - float(rpe_val)))

    title_parts = [f"Cardio — {matched_name}"]
    if row.get("zona"):
        title_parts.append(f"({row['zona']})")

    return {
        "workout": {
            "title": " ".join(title_parts),
            "description": " | ".join(details) if details else "",
            "start_time": start_dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "end_time": end_dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "is_private": False,
            "exercises": [
                {
                    "exercise_template_id": tid,
                    "superset_id": None,
                    "notes": " | ".join(details) if details else "",
                    "sets": [set_obj],
                }
            ],
        }
    }


def push_cardio_from_db(
    perfil: str | None = None,
    desde: str | None = None,
    dry_run: bool = False,
    refresh_templates: bool = False,
) -> tuple[int, int]:
    """Envia sessões de cardio_executado (não vindas do Hevy e ainda não enviadas) para POST /v1/workouts."""
    api_key = _load_key(perfil)
    templates = fetch_templates(api_key, refresh=refresh_templates, perfil=perfil)
    with contextlib.closing(db.connect(profile.db_path_for(perfil))) as conn:
        db.ensure_schema(conn)

        query = """
            SELECT * FROM cardio_executado
            WHERE (fonte IS NULL OR fonte != 'hevy')
              AND (hevy_workout_id IS NULL OR hevy_workout_id = '')
        """
        params: list = []
        if desde:
            query += " AND data >= ?"
            params.append(desde)
        query += " ORDER BY data ASC, id ASC"

        rows = [dict(r) for r in conn.execute(query, params).fetchall()]
        enviados, erros = 0, 0

        for row in rows:
            payload = build_cardio_workout_payload(row, templates)
            if dry_run:
                print(f"[dry-hevy-cardio] id={row['id']} {row['data']} -> {payload['workout']['title']}")
                enviados += 1
                continue
            try:
                resp = _request("POST", "/workouts", api_key, payload)
            except SystemExit as e:
                print(f"aviso: falha ao enviar cardio id={row['id']}: {e}", file=sys.stderr)
                erros += 1
                continue
            wk_obj = resp.get("workout", resp) if isinstance(resp, dict) else {}
            if isinstance(wk_obj, list):
                wk_obj = wk_obj[0] if wk_obj and isinstance(wk_obj[0], dict) else {}
            wk_id = (wk_obj.get("id") if isinstance(wk_obj, dict) else None) or "pushed"
            conn.execute(
                "UPDATE cardio_executado SET hevy_workout_id = ? WHERE id = ?",
                (str(wk_id), row["id"]),
            )
            conn.commit()
            enviados += 1

    return enviados, erros


def main() -> int:
    p = argparse.ArgumentParser(description="Push de rotinas para o Hevy Pro")
    p.add_argument("--perfil", type=str, default=None, help="Nome do perfil (padrão: default)")
    p.add_argument("--file", type=Path, help="Arquivo JSON com a rotina")
    p.add_argument("--routine-id", type=str, help="Atualiza rotina existente via PUT /v1/routines/{id} em vez de criar nova")
    p.add_argument("--search", type=str, help="Busca exercise_template_id no Hevy por nome")
    p.add_argument("--push-cardio", action="store_true", help="Envia sessões de cardio_executado pendentes para o Hevy (POST /v1/workouts)")
    p.add_argument("--desde", type=str, help="Filtra cardio a partir de YYYY-MM-DD (com --push-cardio)")
    p.add_argument("--refresh-templates", action="store_true", help="Atualiza cache de templates do Hevy")
    p.add_argument("--dry-run", action="store_true", help="Mostra payload sem enviar para a API")
    args = p.parse_args()

    if args.push_cardio:
        enviados, _ = push_cardio_from_db(
            perfil=args.perfil,
            desde=args.desde,
            dry_run=args.dry_run,
            refresh_templates=args.refresh_templates,
        )
        acao = "simularia enviar" if args.dry_run else "enviados para o Hevy"
        print(f"Cardio {acao}: {enviados} treinos")
        return 0

    api_key = _load_key(args.perfil)
    templates = fetch_templates(api_key, refresh=args.refresh_templates, perfil=args.perfil)

    if args.search:
        q = args.search.lower()
        hits = [t for t in templates if q in t.get("title", "").lower()][:20]
        for t in hits:
            print(f"{t['id']} | {t['title']} ({t.get('primary_muscle_group', '?')})")
        return 0

    if not args.file:
        p.print_help()
        return 1

    spec = json.loads(args.file.read_text(encoding="utf-8"))
    payload = build_payload(spec, templates)

    if args.dry_run:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if args.routine_id:
        put_payload = {"routine": {k: v for k, v in payload["routine"].items() if k != "folder_id" or v is not None}}
        safe_id = urllib.parse.quote(args.routine_id, safe="")
        resp = _request("PUT", f"/routines/{safe_id}", api_key, put_payload)
    else:
        resp = _request("POST", "/routines", api_key, payload)
    print(json.dumps(resp, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
