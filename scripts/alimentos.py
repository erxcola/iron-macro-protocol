"""Tabela de macros por 100 g (pronto/cozido).

Fontes: TACO — Tabela Brasileira de Composição de Alimentos, 4ª ed. (NEPA/UNICAMP, 2011)
e TBCA (USP/FoRC, tbca.net.br) para alimentos in natura e preparações; rótulos para
industrializados (whey, pão de forma, iogurte proteico), que variam por marca.
Valores arredondados — conferir o rótulo do produto realmente comprado.

kcal = 4P + 4C + 9G. Chaves curtas usadas pelos specs de dieta (gerar_dieta.py).
"""

from __future__ import annotations

TABELA: dict[str, tuple[float, float, float]] = {
    # proteínas
    "ovo": (13, 1.1, 9.5), "clara": (11, 0.7, 0.1), "frango": (32, 0, 2.5), "patinho": (35.9, 0, 7.3),
    "sobrecoxa": (26, 0, 9), "tilapia": (26, 0, 2.7), "atum": (26, 0, 1), "peru": (17, 2, 2),
    "whey_iso": (85, 3, 1), "whey": (78, 8, 6), "sardinha": (32.2, 0, 12.7), "acem_moido": (26.7, 0, 10.9),
    # laticínios
    "leite_d": (3.4, 5, 0.1), "iog_nat": (4, 6, 0.2), "iog_sl": (4, 6, 1.5), "req_l": (10, 3, 15),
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
