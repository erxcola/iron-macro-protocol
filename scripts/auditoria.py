"""Audita os totais de um cardápio contra a Diretriz ABNE 2025.

Ver references/nutricao/diretriz-abne-2025.md. Cada achado é (nível, mensagem):
"AVISO" fura uma faixa da diretriz; "INFO" é para o profissional ler, não bloqueia.
O spec pode rebaixar uma checagem para INFO com justificativa:
  "excecoes_abne": {"carbo": "cliente reclamou de volume; subir aos poucos"}
Checagens: proteina, carbo, gordura, ea (disponibilidade energética), deficit, hipertrofia, folga_maior.
"""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path

MET_LIQUIDO_TREINO = 4.0  # musculação + aquecimento, MET 5 menos o repouso (Ainsworth 2011)


def peso_atual(perfil_cfg: dict, db_path: Path | None = None) -> float:
    """Último peso medido no SQLite do perfil; senão o peso inicial do perfil."""
    if db_path and db_path.exists():
        conn = sqlite3.connect(db_path)
        try:
            row = conn.execute("SELECT peso_kg FROM medicoes WHERE peso_kg IS NOT NULL "
                               "ORDER BY data DESC, id DESC LIMIT 1").fetchone()
        except sqlite3.Error:
            row = None
        finally:
            conn.close()
        if row:
            return float(row[0])
    return float(perfil_cfg["basico"]["peso_inicial_kg"])


def gordura_pct(perfil_cfg: dict, peso: float) -> float:
    """%G: média do 'bf_estimado' (ex. "24-28%") se houver; senão Deurenberg 1991 pelo IMC."""
    for bloco in perfil_cfg.values():
        if isinstance(bloco, dict) and bloco.get("bf_estimado"):
            nums = [float(n) for n in re.findall(r"\d+(?:[.,]\d+)?", str(bloco["bf_estimado"]).replace(",", "."))]
            if nums:
                return sum(nums) / len(nums)
    b = perfil_cfg["basico"]
    imc = peso / (b["altura_cm"] / 100) ** 2
    masc = 1 if str(b.get("sexo", "")).upper().startswith("M") else 0
    return 1.2 * imc + 0.23 * b["idade"] - 10.8 * masc - 5.4


def minutos_treino(perfil_cfg: dict) -> float:
    d = perfil_cfg.get("disponibilidade", {})
    return float(d.get("minutos_por_sessao") or perfil_cfg.get("treino", {}).get("minutos_por_sessao") or 60)


def _objetivo(perfil_cfg: dict) -> str:
    return str(perfil_cfg.get("objetivo", {}).get("principal", "")).lower()


def auditar(totais: dict[str, tuple[float, float, float, float]], perfil_cfg: dict,
            peso: float, excecoes: dict[str, str] | None = None) -> list[tuple[str, str]]:
    excecoes = excecoes or {}
    achados: list[tuple[str, str]] = []

    def add(chave: str, msg: str) -> None:
        if chave in excecoes:
            achados.append(("INFO", f"{msg} [exceção aceita: {excecoes[chave]}]"))
        else:
            achados.append(("AVISO", msg))

    obj = _objetivo(perfil_cfg)
    alvo = perfil_cfg.get("basico", {}).get("peso_alvo_kg")
    # em cut com excesso de gordura, g/kg de carbo pelo peso atual superestima a necessidade
    peso_ref = float(alvo) if (alvo and "emagrec" in obj and float(alvo) < peso) else peso
    mlg = peso * (1 - gordura_pct(perfil_cfg, peso) / 100)
    gasto = MET_LIQUIDO_TREINO * peso * minutos_treino(perfil_cfg) / 60
    tdee = perfil_cfg.get("calculo_inicial", {}).get("tdee_kcal")

    for dia, (p, c, g, kcal) in totais.items():
        treino = dia == "treino"
        pk = p / peso
        if pk < 1.6:
            add("proteina", f"{dia}: proteína {pk:.1f} g/kg < 1,6 (ABNE: 1,6–2,2 g/kg)")
        elif pk > 2.2:
            achados.append(("INFO", f"{dia}: proteína {pk:.1f} g/kg acima de 2,2 — sem dano, mas sem ganho extra comprovado"))
        if treino:
            ck = c / peso_ref
            if ck < 3:
                ref = "peso-meta" if peso_ref != peso else "peso atual"
                add("carbo", f"{dia}: carbo {ck:.1f} g/kg ({ref}) < 3 (ABNE: 3–5 g/kg treino leve, 5–7 moderado)")
            ea = (kcal - gasto) / mlg
            fem = str(perfil_cfg.get("basico", {}).get("sexo", "")).upper().startswith("F")
            if fem and 30 <= ea < 45:
                achados.append(("INFO", f"{dia}: disponibilidade energética ≈{ea:.0f} kcal/kg MLG (< 45 em mulher) — "
                                        "aplicar a triagem de references/nutricao/red-s-triagem.md"))
            if ea < 30:
                add("ea", f"{dia}: disponibilidade energética ≈{ea:.0f} kcal/kg MLG < 30 (risco REDs; "
                          f"gasto do treino estimado {gasto:.0f} kcal, MLG {mlg:.0f} kg)")
        gp = 9 * g / kcal * 100 if kcal else 0
        if gp < 20:
            add("gordura", f"{dia}: gordura {gp:.0f}% das kcal < 20% (ABNE: 25–30%, nunca < 20%)")
        elif gp > 35:
            achados.append(("INFO", f"{dia}: gordura {gp:.0f}% das kcal — acima de 35% tira espaço do carbo"))
        if tdee and treino and "hipertrof" in obj and kcal < 0.95 * tdee:
            add("hipertrofia", f"{dia}: {kcal:.0f} kcal abaixo da manutenção (TDEE {tdee}) com objetivo hipertrofia "
                               "— ganho de massa pede energia ≥ gasto (recomposição só com %G alto)")
        if tdee and kcal < 0.75 * tdee:
            add("deficit", f"{dia}: {kcal:.0f} kcal é déficit de {100 - kcal / tdee * 100:.0f}% do TDEE {tdee} (> 25%: "
                           "queda do gasto de repouso e da massa magra)")

    if "treino" in totais and "descanso" in totais and totais["descanso"][3] > totais["treino"][3] + 1:
        add("folga_maior", f"folga ({totais['descanso'][3]:.0f} kcal) tem mais energia que treino "
                           f"({totais['treino'][3]:.0f} kcal) — inverter: o carbo vai para o dia de treino")

    meds = perfil_cfg.get("saude", {}).get("medicacoes") or []
    if meds:
        nomes = ", ".join(m if isinstance(m, str) else m.get("nome", "?") for m in meds)
        achados.append(("INFO", f"medicações ({nomes}): conferir references/suplementos/interacoes.md "
                                "antes de cafeína, pré-treino ou corte maior"))
    return achados
