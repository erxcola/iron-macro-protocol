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

CLI:
  gerar_dieta.py --perfil <nome> [--spec caminho] [--saida diet.json] [--estrito]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from alimentos import rotulo, somar  # noqa: E402

LIMITES_PADRAO = {"max_itens": 6, "max_gramas": 650}
# líquidos sem caloria relevante não contam como "comida no prato"
NAO_CONTA_VOLUME = {"leite_d"}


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
    out = {}
    for dia, refeicoes in spec["dias"].items():
        tot = {}
        for r in refeicoes:
            for it in r["itens"]:
                if "alimento" in it:
                    tot[it["alimento"]] = tot.get(it["alimento"], 0) + it["g"]
        out[dia] = somar(tot)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--perfil", required=True)
    ap.add_argument("--spec", type=Path)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--estrito", action="store_true", help="falha se a checagem de volume avisar")
    a = ap.parse_args()
    spec_path = a.spec or Path.home() / ".nutri-personal" / "profiles" / a.perfil / "dieta_spec.json"
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    dieta = gerar(spec)
    for dia, (p, c, g, kcal) in totais(spec).items():
        print(f"{dia}: P {p:.0f}g C {c:.0f}g G {g:.0f}g {kcal:.0f} kcal", file=sys.stderr)
    avisos = checar_volume(spec)
    for av in avisos:
        print("AVISO volume:", av, file=sys.stderr)
    texto = json.dumps(dieta, ensure_ascii=False, indent=2)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    else:
        print(texto)
    return 1 if (a.estrito and avisos) else 0


if __name__ == "__main__":
    raise SystemExit(main())
