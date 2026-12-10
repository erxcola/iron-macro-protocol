"""Tabela de macros por 100 g (pronto/cozido).

Fontes: TACO — Tabela Brasileira de Composição de Alimentos, 4ª ed. (NEPA/UNICAMP, 2011)
e TBCA (USP/FoRC, tbca.net.br) para alimentos in natura e preparações; rótulos para
industrializados (whey, pão de forma, iogurte proteico), que variam por marca.
Valores arredondados — conferir o rótulo do produto realmente comprado.

kcal = 4P + 4C + 9G. Chaves curtas usadas pelos specs de dieta (gerar_dieta.py).
"""

from __future__ import annotations

import argparse
import sys

TABELA: dict[str, tuple[float, float, float]] = {
    # proteínas
    "ovo": (13, 1.1, 9.5), "clara": (11, 0.7, 0.1), "frango": (32, 0, 2.5), "patinho": (35.9, 0, 7.3),
    "sobrecoxa": (26, 0, 9), "tilapia": (26, 0, 2.7), "atum": (26, 0, 1), "peru": (17, 2, 2),
    "whey_iso": (85, 3, 1), "whey": (78, 8, 6), "sardinha": (32.2, 0, 12.7), "acem_moido": (26.7, 0, 10.9),
    # laticínios
    "leite_d": (3.4, 5, 0.1), "leite_sl": (3.4, 5, 0.1), "iog_nat": (4, 6, 0.2), "iog_sl": (4, 6, 1.5), "req_l": (10, 3, 15),
    "minas": (17, 3, 20), "mussarela": (23, 3, 24), "cottage": (11, 3.4, 4.3),
    # carboidratos
    "arroz": (2.5, 28, 0.2), "feijao": (4.8, 13.6, 0.5), "bdoce": (0.6, 18.4, 0.1), "batata": (1.2, 12, 0.1),
    "mandioca": (0.6, 30, 0.3), "macarrao": (5.8, 30, 0.9), "cuscuz": (2.2, 25, 0.7), "aveia": (14, 58, 7.3),
    "tapioca": (0, 54, 0), "pao_fr": (8, 58, 3), "pao_int": (12, 45, 3.5), "rap10": (9, 55, 9),
    "granola": (10, 65, 10), "bolo": (5, 52, 12), "mel": (0.3, 82, 0), "lentilha": (6.3, 16.3, 0.5),
    "grao_bico": (8.4, 27, 2.6), "abobora": (1.4, 10.8, 0.7),
    # frutas e vegetais
    "banana": (1.3, 23, 0.1), "maca": (0.3, 15, 0.2), "morango": (0.7, 7.7, 0.3), "fruta": (0.5, 17, 0.2),
    "mamao": (0.5, 10.4, 0.1), "laranja": (1, 8.9, 0.1),
    "brocolis": (2.1, 4.4, 0.5), "legumes": (1, 5, 0.2), "tomate_alf": (1, 3, 0.2), "molho": (1.4, 7, 0.2),
    # gorduras
    "azeite": (0, 0, 100), "pasta": (26, 20, 50), "castanha": (14, 15, 63), "abacate": (1.2, 6, 8.4), "amendoim": (22.5, 18.7, 54),
    "choc70": (7.8, 46, 43),
}

# Micronutrientes por 100 g: (fibra g, sódio mg, cálcio mg, ferro mg). Aproximados da TACO/TBCA;
# o sódio NÃO inclui o sal de preparo. Servem para triagem do cardápio, não para prescrição.
MICRO: dict[str, tuple[float, float, float, float]] = {
    "ovo": (0, 146, 49, 1.5), "clara": (0, 166, 6, 0.1), "frango": (0, 50, 5, 0.3), "patinho": (0, 49, 5, 3.0),
    "sobrecoxa": (0, 80, 10, 1.0), "tilapia": (0, 50, 10, 0.4), "atum": (0, 300, 10, 1.0), "peru": (0, 900, 10, 0.5),
    "whey_iso": (0, 200, 100, 0.5), "whey": (0, 200, 300, 1.0), "sardinha": (0, 660, 550, 3.5),
    "acem_moido": (0, 60, 5, 2.7),
    "leite_d": (0, 51, 134, 0.1), "leite_sl": (0, 51, 134, 0.1), "iog_nat": (0, 52, 143, 0.1), "iog_sl": (0, 50, 120, 0.1),
    "req_l": (0, 500, 260, 0.1), "minas": (0, 31, 579, 0.2), "mussarela": (0, 580, 875, 0.3),
    "cottage": (0, 400, 80, 0.1),
    "arroz": (1.6, 1, 4, 0.1), "feijao": (8.5, 2, 27, 1.3), "bdoce": (2.2, 3, 17, 0.2), "batata": (1.3, 2, 4, 0.2),
    "mandioca": (1.6, 1, 19, 0.1), "macarrao": (1.5, 2, 7, 0.5), "cuscuz": (2.1, 247, 2, 0.2),
    "aveia": (9.1, 5, 48, 4.4), "tapioca": (0, 1, 10, 0.5), "pao_fr": (2.3, 648, 16, 1.0),
    "pao_int": (6.9, 506, 132, 3.0), "rap10": (3, 600, 50, 2.0), "granola": (7, 100, 50, 3.0),
    "bolo": (1, 300, 60, 1.0), "mel": (0, 6, 10, 0.3), "lentilha": (7.9, 2, 16, 1.5),
    "grao_bico": (7.6, 5, 49, 2.9), "abobora": (2.5, 1, 9, 0.2),
    "banana": (2, 0, 8, 0.4), "maca": (1.3, 0, 2, 0.1), "morango": (1.7, 0, 11, 0.3), "fruta": (1.8, 1, 15, 0.2),
    "mamao": (1.0, 2, 22, 0.2), "laranja": (0.8, 1, 31, 0.1),
    "brocolis": (3.4, 2, 51, 0.5), "legumes": (2, 5, 20, 0.3), "tomate_alf": (1.5, 5, 20, 0.3),
    "molho": (1, 400, 15, 1.0),
    "azeite": (0, 0, 0, 0.1), "pasta": (6, 150, 50, 2.0), "castanha": (7, 5, 150, 2.3), "abacate": (6.3, 0, 8, 0.2),
    "amendoim": (8, 5, 40, 2.5), "choc70": (11, 20, 70, 11),
}


def somar_micro(itens: dict[str, float]) -> tuple[float, float, float, float]:
    """Soma fibra (g), sódio (mg), cálcio (mg) e ferro (mg) de {alimento: gramas}."""
    tot = [0.0, 0.0, 0.0, 0.0]
    for nome, gramas in itens.items():
        for i, v in enumerate(MICRO[nome]):
            tot[i] += v * gramas / 100
    return tot[0], tot[1], tot[2], tot[3]


MACROS = {"p": 0, "c": 1, "g": 2}


def equivalente(de: str, para: str, gramas: float, macro: str | None = None) -> float:
    """Gramas de `para` com o mesmo macro principal de `gramas` de `de` (arredonda a 5 g).

    macro: "p", "c", "g" ou "kcal"; padrão = o macro que mais dá kcal em `de`.
    """
    if macro is None:
        p, c, g = TABELA[de]
        macro = max((4 * p, "p"), (4 * c, "c"), (9 * g, "g"))[1]
    idx = MACROS.get(macro)
    alvo = somar({de: gramas})[3] if idx is None else somar({de: gramas})[idx]
    por_g = somar({para: 1})[3] if idx is None else somar({para: 1})[idx]
    if por_g <= 0:
        raise ValueError(f"{para} não tem {macro} para substituir {de}")
    return round(alvo / por_g / 5) * 5


def somar(itens: dict[str, float]) -> tuple[float, float, float, float]:
    """Soma P, C, G e kcal de {alimento: gramas}."""
    p = c = g = 0.0
    for nome, gramas in itens.items():
        if nome not in TABELA:
            raise KeyError(f"alimento desconhecido na tabela: {nome}")
        tp, tc, tg = TABELA[nome]
        p += tp * gramas / 100
        c += tc * gramas / 100
        g += tg * gramas / 100
    return p, c, g, 4 * p + 4 * c + 9 * g


def rotulo(itens: dict[str, float]) -> str:
    p, c, g, kcal = somar(itens)
    return f"P {round(p)}g • C {round(c)}g • G {round(g)}g • {round(kcal)} kcal"


def main() -> int:
    ap = argparse.ArgumentParser(description="Substituição equivalente: arroz:150:mandioca")
    ap.add_argument("troca", help="de:gramas:para (chaves da TABELA)")
    ap.add_argument("--macro", choices=["p", "c", "g", "kcal"], help="padrão: macro principal do alimento de origem")
    a = ap.parse_args()
    try:
        de, gramas, para = a.troca.split(":")
        g = equivalente(de, para, float(gramas), a.macro)
    except (ValueError, KeyError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    print(f"{float(gramas):.0f} g {de} ({rotulo({de: float(gramas)})})")
    print(f"≈ {g:.0f} g {para} ({rotulo({para: g})})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
