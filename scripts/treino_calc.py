#!/usr/bin/env python3
"""Gasto calórico do treino resistido e tempo de recuperação por músculo.

Fontes e limites: references/treinos/evidencia.md §10 (recuperação) e §11 (gasto).

Gasto: MET do Compendium 2024 (Herrmann et al.) × TMB da pessoa por hora × duração.
Usar a TMB individual (Mifflin) no lugar de 1 kcal/kg/h corrige o MET para
mulheres e pessoas pequenas. O MET do Compendium vale para a sessão inteira,
descansos incluídos. O líquido ((MET - 1) × ...) é o que somar a um TDEE sem treino.

Recuperação: regra prática derivada (não é fórmula validada). Confirme com o
desempenho: repetições com a mesma carga voltaram ao normal?

CLI:
  treino_calc.py gasto --tmb 1550 --minutos 60 --tipo musculacao_geral --sessoes 4 [--fator-base 1.3]
  treino_calc.py recuperacao --rir 1 --series 8 [--excentrico] [--novo]
"""

from __future__ import annotations

import argparse
import json
import sys

# Compendium 2024, códigos 0205x (conferidos em pacompendium.com)
METS = {
    "musculacao_vigorosa": 6.0,    # 02050 peso livre/máquina, vigoroso
    "agachamento_terra": 5.0,      # 02052
    "musculacao_geral": 3.5,       # 02054 vários exercícios, 8-15 reps
    "circuito": 5.8,               # 02055 circuito/supersets
    "peso_corporal": 3.0,          # 02056
    "peso_corporal_intenso": 6.5,  # 02057
}


def gasto_treino(tmb_kcal: float, minutos: float, tipo: str = "musculacao_geral",
                 sessoes_semana: int = 1, fator_base: float | None = None) -> dict:
    if tipo not in METS:
        raise ValueError(f"tipo inválido: {tipo}")
    met = METS[tipo]
    kcal_hora_repouso = tmb_kcal / 24
    horas = minutos / 60
    bruto = met * kcal_hora_repouso * horas
    liquido = (met - 1) * kcal_hora_repouso * horas
    media_dia = liquido * sessoes_semana / 7
    res = {
        "met": met,
        "kcal_sessao_bruto": round(bruto),
        "kcal_sessao_liquido": round(liquido),
        "kcal_semana_liquido": round(liquido * sessoes_semana),
        "kcal_media_dia_liquido": round(media_dia),
    }
    if fator_base is not None:
        res["tdee_kcal"] = round(tmb_kcal * fator_base + media_dia)
    return res


def recuperacao_horas(rir: int, series_sessao: int, excentrico: bool = False,
                      novo: bool = False) -> dict:
    """Horas até treinar o mesmo músculo de novo com desempenho cheio."""
    if rir <= 0:
        horas = 48  # falha: +24-48 h vs não-falha (Morán-Navarro 2017)
    elif rir == 1:
        horas = 36
    else:
        horas = 24
    if series_sessao > 10:
        horas += 24  # acima de ~11 séries/sessão: mais fadiga, ganho indetectável (Remmert 2025)
    if excentrico or novo:
        horas += 24  # dano maior; efeito de carga repetida ainda não instalado (Damas 2016)
    horas = min(horas, 96)
    return {"horas": horas, "max_sessoes_semana_musculo": 168 // horas}


def main() -> int:
    p = argparse.ArgumentParser(description="Gasto do treino e recuperação")
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gasto")
    g.add_argument("--tmb", type=float, required=True, help="kcal/dia (Mifflin)")
    g.add_argument("--minutos", type=float, required=True, help="sessão inteira, descansos incluídos")
    g.add_argument("--tipo", default="musculacao_geral", choices=list(METS))
    g.add_argument("--sessoes", type=int, default=1, help="sessões por semana")
    g.add_argument("--fator-base", type=float,
                   help="fator de atividade SEM o treino (ex.: 1.2 sentado, 1.3-1.4 ativo)")
    r = sub.add_parser("recuperacao")
    r.add_argument("--rir", type=int, required=True)
    r.add_argument("--series", type=int, required=True, help="séries do músculo na sessão")
    r.add_argument("--excentrico", action="store_true", help="ênfase excêntrica/alongada forte")
    r.add_argument("--novo", action="store_true", help="exercício novo ou volta após pausa")
    a = p.parse_args()
    if a.cmd == "gasto":
        res = gasto_treino(a.tmb, a.minutos, a.tipo, a.sessoes, a.fator_base)
    else:
        res = recuperacao_horas(a.rir, a.series, a.excentrico, a.novo)
    json.dump(res, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
