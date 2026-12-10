#!/usr/bin/env python3
"""Gera o diet.json do IronMacro a partir de um spec e checa se dá para comer.

O spec fica fora do repositório (dados pessoais), por padrão em
~/.nutri-personal/profiles/<perfil>/dieta_spec.json. Formato:

{
  "limites": {"max_itens": 6, "max_gramas": 650},          # opcional
  "dias": {
    "treino": [
      {"id": "r1", "time": "08:00", "name": "Café da Manhã", "prep": "...",
       "itens": [{"txt": "Arroz branco cozido — 130g pronto", "alimento": "arroz", "g": 130},
                 {"txt": "Café preto"},                       # sem alimento = só texto
                 {"alimento": "azeite", "g": 10}]}            # sem txt = só entra nos macros
    ],
    "descanso": [...]
  },
  "substituicoes": [
    {"prefixo": "☀️ R1 CAFÉ", "nome": "Opção 1 (Doce)", "desc": "...", "itens": {"ovo": 100, "aveia": 20}}
  ]
}

Os macros de cada refeição e substituição são calculados pela tabela em
alimentos.py, nunca digitados à mão. A checagem de volume (ver
references/nutricao/evidencia.md §11) avisa quando uma refeição passa do número
de itens ou do peso total de comida.

Com o perfil.json ao lado do spec, os totais também passam pela auditoria ABNE
(auditoria.py): proteína/carbo/gordura, disponibilidade energética, déficit e
folga com mais kcal que treino. --markdown escreve o plano legível e --mercado a
lista semanal (cru, por setor) — os dois saem do mesmo spec que vira o app.

CLI:
  gerar_dieta.py --perfil <nome> [--spec caminho] [--saida diet.json] [--estrito]
                 [--markdown plano.md] [--mercado lista.md]
"""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import auditoria  # noqa: E402
import lista_mercado  # noqa: E402
from alimentos import TABELA, rotulo, somar  # noqa: E402

LIMITES_PADRAO = {"max_itens": 6, "max_gramas": 650}
# líquidos sem caloria relevante não contam como "comida no prato"
NAO_CONTA_VOLUME = {"leite_d", "leite_sl"}


def gerar(spec: dict) -> dict:
    dieta: dict = {}
    for dia, refeicoes in spec["dias"].items():
        saida = []
        for r in refeicoes:
            itens = {}
            for it in r["itens"]:
                if "alimento" in it:
                    itens[it["alimento"]] = itens.get(it["alimento"], 0) + it["g"]
            saida.append({
                "id": r["id"], "time": r["time"], "name": r["name"],
                "macros": rotulo(itens),
                "items": [it["txt"] for it in r["itens"] if "txt" in it],
                "prep": r.get("prep", ""),
            })
        dieta[dia] = saida
    dieta["substituicoes"] = [
        f"{s['prefixo']} — {s['nome']}: {s['desc']} ({rotulo(s['itens'])})"
        for s in spec.get("substituicoes", [])
    ]
    return dieta


def checar_volume(spec: dict) -> list[str]:
    lim = {**LIMITES_PADRAO, **spec.get("limites", {})}
    avisos = []
    for dia, refeicoes in spec["dias"].items():
        for r in refeicoes:
            n = sum(1 for it in r["itens"] if "txt" in it)
            gramas = sum(it.get("g", 0) for it in r["itens"]
                         if it.get("alimento") not in NAO_CONTA_VOLUME)
            if n > lim["max_itens"]:
                avisos.append(f"{dia}/{r['id']} {r['name']}: {n} itens (máx {lim['max_itens']})")
            if gramas > lim["max_gramas"]:
                avisos.append(f"{dia}/{r['id']} {r['name']}: {gramas:.0f} g de comida (máx {lim['max_gramas']})")
    return avisos


def totais(spec: dict) -> dict[str, tuple[float, float, float, float]]:
    return {dia: somar(_itens_dia(refeicoes)) for dia, refeicoes in spec["dias"].items()}


# chave -> (nome no mercado, fator pronto->cru). Fatores aproximados de rendimento
# de cocção: arroz/massas/grãos absorvem água (cru < pronto), carnes perdem (cru > pronto).
MERCADO = {
    "arroz": ("arroz (cru)", 0.4), "feijao": ("feijão (cru)", 0.45), "macarrao": ("macarrão (cru)", 0.45),
    "lentilha": ("lentilha (crua)", 0.45), "grao_bico": ("grão de bico (cru)", 0.45),
    "cuscuz": ("flocão de milho (cru)", 0.45), "frango": ("peito de frango (cru)", 1.33),
    "patinho": ("patinho (cru)", 1.4), "sobrecoxa": ("sobrecoxa de frango (crua)", 1.35),
    "tilapia": ("tilápia (crua)", 1.3), "bdoce": ("batata-doce", 1.0), "batata": ("batata inglesa", 1.0),
    "mandioca": ("mandioca", 1.0), "brocolis": ("brócolis", 1.0), "legumes": ("abobrinha/cenoura (legumes)", 1.0),
    "tomate_alf": ("tomate e alface", 1.0), "pao_fr": ("pão francês", 1.0), "pao_int": ("pão integral", 1.0),
    "rap10": ("pão folha (rap10)", 1.0), "leite_d": ("leite desnatado", 1.0), "leite_sl": ("leite desnatado zero lactose", 1.0), "req_l": ("requeijao light", 1.0),
    "minas": ("queijo minas", 1.0), "whey": ("whey", 1.0), "whey_iso": ("whey isolado", 1.0),
    "pasta": ("pasta de amendoim", 1.0), "azeite": ("azeite", 1.0), "mel": ("mel", 1.0),
    "aveia": ("aveia", 1.0), "tapioca": ("tapioca (goma)", 0.6), "banana": ("banana", 1.0),
    "maca": ("maçã", 1.0), "morango": ("morango", 1.0), "atum": ("atum em lata", 1.0),
    "peru": ("peito de peru", 1.0), "iog_nat": ("iogurte natural", 1.0), "iog_sl": ("iogurte sem lactose", 1.0),
}
PESO_OVO, PESO_CLARA = 50, 33


def dias_treino_semana(perfil_cfg: dict, db_path: Path | None = None) -> int:
    """Dias de treino/semana: média real das últimas 4 semanas (Hevy → treinos_executados); senão o perfil."""
    if db_path and db_path.exists():
        conn = sqlite3.connect(db_path)
        try:
            n = conn.execute("SELECT COUNT(DISTINCT data) FROM treinos_executados "
                             "WHERE data >= date('now', '-28 days')").fetchone()[0]
        except sqlite3.Error:
            n = 0
        finally:
            conn.close()
        if n:
            return max(1, min(7, round(n / 4)))
    d = perfil_cfg.get("disponibilidade", {}).get("dias_semana")
    t = perfil_cfg.get("treino", {})
    return len(d) if d else int(t.get("dias_por_semana") or len(t.get("dias_disponiveis", [])) or 4)


def _carbo_ajustavel(chave: str) -> bool:
    p, c, g = TABELA[chave]
    return c >= 15 and 4 * c > max(4 * p, 9 * g)


def ajustar_carbo(spec: dict, kcal: float) -> list[str]:
    """Muda `kcal` por dia escalando só os itens de carbo (arroz, batata, aveia...). Altera o spec."""
    mudancas = []
    for dia, refeicoes in spec["dias"].items():
        alvo = [it for r in refeicoes for it in r["itens"] if "alimento" in it and _carbo_ajustavel(it["alimento"])]
        base = sum(somar({it["alimento"]: it["g"]})[3] for it in alvo)
        if not base:
            mudancas.append(f"{dia}: sem item de carbo para ajustar")
            continue
        fator = max(0.0, 1 + kcal / base)
        for it in alvo:
            novo = round(it["g"] * fator / 5) * 5
            if novo != it["g"]:
                if "txt" in it:
                    it["txt"] = re.sub(rf"\b{int(it['g'])}(\s?)g\b", f"{novo}\\1g", it["txt"], count=1)
                mudancas.append(f"{dia}: {it['alimento']} {it['g']:g} → {novo} g")
                it["g"] = novo
    return mudancas


def _itens_dia(refeicoes: list) -> dict[str, float]:
    tot: dict[str, float] = {}
    for r in refeicoes:
        for it in r["itens"]:
            if "alimento" in it:
                tot[it["alimento"]] = tot.get(it["alimento"], 0) + it["g"]
    return tot


def mercado(spec: dict, n_treino: int, precos: dict | None = None, orcamento: float | None = None) -> str:
    """Lista semanal em peso de compra (cru), agrupada por setor via lista_mercado."""
    semana: dict[str, float] = {}
    for dia, refeicoes in spec["dias"].items():
        vezes = n_treino if dia == "treino" else 7 - n_treino if dia == "descanso" else 1
        if len(spec["dias"]) == 1:
            vezes = 7
        for k, g in _itens_dia(refeicoes).items():
            semana[k] = semana.get(k, 0) + g * vezes
    ovos = semana.pop("ovo", 0) / PESO_OVO + semana.pop("clara", 0) / PESO_CLARA
    ingredientes = [{"nome": MERCADO.get(k, (k, 1.0))[0], "gramas": round(g * MERCADO.get(k, (k, 1.0))[1])}
                    for k, g in semana.items()]
    precos = {lista_mercado._norm(k): float(v) for k, v in (precos or {}).items()}
    texto = lista_mercado.renderizar(lista_mercado.consolidar({"refeicoes": [{"ingredientes": ingredientes}]}))
    if ovos:
        texto += f"\n- Ovos — {ovos:.0f} un (inclui os usados só pela clara)\n"
    if precos:
        custo = sum(i["gramas"] / 1000 * precos[lista_mercado._norm(i["nome"])] for i in ingredientes
                    if lista_mercado._norm(i["nome"]) in precos) + ovos * precos.get("ovo", 0)
        sem = [i["nome"] for i in ingredientes if lista_mercado._norm(i["nome"]) not in precos]
        if ovos and "ovo" not in precos:
            sem.append("ovo (preço por unidade)")
        texto += f"\n**Custo da semana: R$ {custo:.2f}**"
        if sem:
            texto += f" — sem preço em precos.json: {', '.join(sem)}"
        texto += "\n"
        if orcamento and custo > orcamento:
            texto += (f"\n> ⚠ Passa do orçamento semanal (R$ {orcamento:.0f}) em R$ {custo - orcamento:.2f} — "
                      "trocar a proteína mais cara por ovo/frango/sardinha ou comprar no atacado.\n")
    return texto + "\n_Pesos crus estimados por fator de cocção; arredonde para a embalagem._\n"


def markdown(spec: dict, achados: list[tuple[str, str]]) -> str:
    """Plano legível com os mesmos números do app."""
    nomes = {"treino": "Dias de treino", "descanso": "Dias de folga"}
    out = ["## Nutrição (gramagem PRONTA/COZIDA)", ""]
    for dia, refeicoes in spec["dias"].items():
        out += [f"### {nomes.get(dia, dia.title())}", ""]
        for r in refeicoes:
            itens = _itens_dia([r])
            out.append(f"**{r['id'].upper()} — {r['time']} — {r['name']}** ({rotulo(itens)})")
            out += [f"- {it['txt']}" for it in r["itens"] if "txt" in it]
            if r.get("prep"):
                out.append(f"- _Preparo:_ {r['prep']}")
            out.append("")
        out += [f"**Total:** {rotulo(_itens_dia(refeicoes))}", ""]
    if spec.get("substituicoes"):
        out += ["### Substituições (equivalentes calculados)", ""]
        out += [f"- **{s['prefixo']} · {s['nome']}:** {s['desc']} — {rotulo(s['itens'])}"
                for s in spec["substituicoes"]]
        out.append("")
    if achados:
        out += ["### Auditoria ABNE 2025", ""] + [f"- {n}: {m}" for n, m in achados] + [""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--perfil", required=True)
    ap.add_argument("--spec", type=Path)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--estrito", action="store_true", help="falha se volume ou auditoria ABNE avisarem")
    ap.add_argument("--perfil-json", type=Path, help="padrão: perfil.json ao lado do spec")
    ap.add_argument("--markdown", type=Path, help="escreve o plano legível aqui")
    ap.add_argument("--mercado", type=Path, help="escreve a lista de mercado semanal aqui")
    ap.add_argument("--precos", type=Path, default=Path.home() / ".nutri-personal" / "precos.json",
                    help="{ingrediente: R$/kg, 'ovo': R$/un} para custo vs alimentacao.orcamento_semanal_brl")
    ap.add_argument("--ajuste-kcal", type=float, help="soma/subtrai kcal por dia nos itens de carbo")
    ap.add_argument("--salvar-spec", action="store_true", help="grava o ajuste no spec (backup .bak)")
    a = ap.parse_args()
    spec_path = a.spec or Path.home() / ".nutri-personal" / "profiles" / a.perfil / "dieta_spec.json"
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    if a.ajuste_kcal:
        for m in ajustar_carbo(spec, a.ajuste_kcal):
            print("ajuste:", m, file=sys.stderr)
    dieta = gerar(spec)
    for dia, (p, c, g, kcal) in totais(spec).items():
        print(f"{dia}: P {p:.0f}g C {c:.0f}g G {g:.0f}g {kcal:.0f} kcal", file=sys.stderr)
    avisos = checar_volume(spec)
    for av in avisos:
        print("AVISO volume:", av, file=sys.stderr)
    perfil_path = a.perfil_json or spec_path.parent / "perfil.json"
    perfil_cfg = json.loads(perfil_path.read_text(encoding="utf-8")) if perfil_path.exists() else {}
    achados: list[tuple[str, str]] = []
    if perfil_cfg.get("basico"):
        peso = auditoria.peso_atual(perfil_cfg, spec_path.parent / "progress.sqlite")
        achados = auditoria.auditar(totais(spec), perfil_cfg, peso, spec.get("excecoes_abne"))
        achados += auditoria.auditar_micros({d: _itens_dia(r) for d, r in spec["dias"].items()}, perfil_cfg)
        achados += auditoria.auditar_exames(perfil_cfg)
        for nivel, msg in achados:
            print(f"{nivel} ABNE:", msg, file=sys.stderr)
            if nivel == "AVISO":
                avisos.append(msg)
    if a.markdown:
        a.markdown.write_text(markdown(spec, achados), encoding="utf-8")
    if a.mercado:
        precos = json.loads(a.precos.read_text(encoding="utf-8")) if a.precos.exists() else None
        orc = perfil_cfg.get("alimentacao", {}).get("orcamento_semanal_brl")
        n = dias_treino_semana(perfil_cfg, spec_path.parent / "progress.sqlite")
        a.mercado.write_text(mercado(spec, n, precos, orc), encoding="utf-8")
    if a.salvar_spec and a.ajuste_kcal:
        if a.estrito and avisos:
            print("spec NÃO salvo: auditoria com AVISO", file=sys.stderr)
        else:
            spec_path.with_suffix(".json.bak").write_text(spec_path.read_text(encoding="utf-8"), encoding="utf-8")
            spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"spec salvo em {spec_path} (backup .json.bak)", file=sys.stderr)
    texto = json.dumps(dieta, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    else:
        print(texto)
    return 1 if (a.estrito and avisos) else 0


if __name__ == "__main__":
    raise SystemExit(main())
