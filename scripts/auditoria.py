"""Audita os totais de um cardápio contra a Diretriz ABNE 2025.

Ver references/nutricao/diretriz-abne-2025.md. Cada achado é (nível, mensagem):
"AVISO" fura uma faixa da diretriz; "INFO" é para o profissional ler, não bloqueia.
O spec pode rebaixar uma checagem para INFO com justificativa:
  "excecoes_abne": {"carbo": "cliente reclamou de volume; subir aos poucos"}
Checagens: proteina, carbo, gordura, ea (disponibilidade energética), deficit, hipertrofia, folga_maior.
auditar_micros (fibra, sódio, cálcio, ferro) e auditar_exames (saude.exames) só emitem INFO.
"""

from __future__ import annotations

import re
import sqlite3
from datetime import date
from pathlib import Path

import alimentos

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


def _feminino(perfil_cfg: dict) -> bool:
    return str(perfil_cfg.get("basico", {}).get("sexo", "")).upper().startswith("F")


def auditar_micros(itens_por_dia: dict[str, dict[str, float]], perfil_cfg: dict) -> list[tuple[str, str]]:
    """Triagem de fibra, sódio, cálcio e ferro (valores aproximados TACO; sódio sem o sal de preparo)."""
    fem = _feminino(perfil_cfg)
    idade = perfil_cfg.get("basico", {}).get("idade") or 30
    ferro_min = 18 if fem and idade < 51 else 8
    achados = []
    for dia, itens in itens_por_dia.items():
        fib, na, ca, fe = alimentos.somar_micro(itens)
        if fib < 25:
            achados.append(("INFO", f"{dia}: fibra ≈{fib:.0f} g < 25 g (DRI 25 F / 38 M) — feijão, aveia, fruta com casca, legumes"))
        if na > 2000:
            achados.append(("INFO", f"{dia}: sódio ≈{na:.0f} mg só dos alimentos (> 2000 mg OMS, antes do sal) — "
                                    "trocar embutidos/pão/queijo salgado"))
        if ca < 1000:
            achados.append(("INFO", f"{dia}: cálcio ≈{ca:.0f} mg < 1000 mg — laticínio, sardinha, brócolis ou leite vegetal fortificado"))
        if fe < ferro_min:
            achados.append(("INFO", f"{dia}: ferro ≈{fe:.0f} mg < {ferro_min} mg — carne vermelha, feijão/lentilha com vitamina C"))
    return achados


# limites de triagem (não diagnóstico): ver references/nutricao/exames.md
EXAMES = {
    "vitamina_d": ("<", 20, "vitamina D {v} ng/mL < 20 (deficiência; 20–30 só é meta em grupo de risco)"),
    "ferritina": ("<", 30, "ferritina {v} ng/mL < 30 (estoque de ferro baixo; em atleta mulher, olhar com 35)"),
    "b12": ("<", 200, "B12 {v} pg/mL < 200 (deficiência provável)"),
    "glicemia": (">=", 100, "glicemia de jejum {v} mg/dL ≥ 100 (faixa de pré-diabetes — médico)"),
    "hba1c": (">=", 5.7, "HbA1c {v}% ≥ 5,7 (faixa de pré-diabetes — médico)"),
    "ldl": (">=", 160, "LDL {v} mg/dL ≥ 160 (gordura saturada < 10% das kcal; médico)"),
    "triglicerides": (">=", 150, "triglicerídeos {v} mg/dL ≥ 150 (rever açúcar/álcool)"),
}


def auditar_exames(perfil_cfg: dict, hoje: date | None = None) -> list[tuple[str, str]]:
    """Lê saude.exames = [{"data": "AAAA-MM-DD", "vitamina_d": 25, ...}] e emite INFO."""
    hoje = hoje or date.today()
    saude = perfil_cfg.get("saude") or {}
    exames = sorted((e for e in saude.get("exames") or [] if e.get("data")), key=lambda e: e["data"])
    meds = " ".join(m if isinstance(m, str) else m.get("nome", "") for m in saude.get("medicacoes") or []).lower()
    if not exames:
        return [("INFO", "sem exames de sangue registrados (saude.exames) — pedir glicemia, perfil lipídico, "
                         "ferritina, vitamina D, B12 e TSH antes de suplementar")]
    ult = exames[-1]
    achados = []
    idade_dias = (hoje - date.fromisoformat(ult["data"][:10])).days
    if idade_dias > 365:
        achados.append(("INFO", f"último exame de {ult['data']} tem mais de 12 meses — pedir novos"))
    for chave, (op, lim, msg) in EXAMES.items():
        v = ult.get(chave)
        if v is not None and (v < lim if op == "<" else v >= lim):
            achados.append(("INFO", f"exame {ult['data']}: " + msg.format(v=v)))
    tsh = ult.get("tsh")
    if tsh is not None and not 0.4 <= tsh <= 4.5:
        achados.append(("INFO", f"exame {ult['data']}: TSH {tsh} fora de 0,4–4,5 — tireoide mexe no gasto; médico antes de ajustar kcal"))
    if "metformina" in meds and ult.get("b12") is None:
        achados.append(("INFO", "usa metformina e o exame não tem B12 — pedir (a metformina reduz a absorção)"))
    return achados
