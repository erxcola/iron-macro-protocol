"""Audita as rotinas do Hevy de um perfil: volume semanal por músculo e seleção de exercícios.

Regras em references/treinos/selecao-exercicios.md. Cada achado é (nível, mensagem):
"AVISO" = volume abaixo de 10 séries/sem (ACSM 2026) ou acima de 25; "INFO" = troca sugerida
ou volume baixo justificado por lesão registrada em perfil.saude.lesoes, e aquecimento
específico ausente (1º exercício da sessão e composto de perna depois de membro superior).
Séries contam 1 no músculo-alvo e 0,5 no auxiliar (contagem fracionária, Pelland 2026).

Uso: auditoria_treino.py --perfil <nome> [--dir pasta-com-rotinas]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# (palavras no nome, {músculo: peso}); a primeira regra que casar vence.
REGRAS = [
    (("leg curl",), {"Posterior": 1.0}),
    (("romanian deadlift", "stiff"), {"Posterior": 1.0, "Gluteo": 0.5}),
    (("curl",), {"Biceps": 1.0}),
    (("reverse fly", "face pull", "rear delt"), {"Ombro posterior": 1.0}),
    (("tricep", "skullcrusher", "pushdown"), {"Triceps": 1.0}),
    (("overhead press", "shoulder press"), {"Ombro": 1.0, "Triceps": 0.5}),
    (("lateral raise",), {"Ombro": 1.0}),
    (("bench press", "chest press", "push up"), {"Peito": 1.0, "Triceps": 0.5, "Ombro": 0.5}),
    (("fly", "butterfly", "pec deck"), {"Peito": 1.0}),
    (("pull up", "chin up", "pulldown"), {"Costas": 1.0, "Biceps": 0.5}),
    (("row",), {"Costas": 1.0, "Biceps": 0.5, "Ombro posterior": 0.5}),
    (("deadlift",), {"Posterior": 1.0, "Gluteo": 0.5, "Costas": 0.5}),
    (("hip thrust", "glute bridge"), {"Gluteo": 1.0}),
    (("abduction",), {"Gluteo": 1.0}),
    (("hip extension", "kickback"), {"Gluteo": 1.0}),
    (("split squat", "lunge", "squat", "leg press"), {"Quadriceps": 1.0, "Gluteo": 0.5}),
    (("leg extension",), {"Quadriceps": 1.0}),
    (("calf",), {"Panturrilha": 1.0}),
    (("crunch", "plank", "leg raise"), {"Abdomen": 1.0}),
]

# músculo -> (o que conta como opção na posição alongada / complementar, troca sugerida, lesões que liberam)
SELECAO = {
    "Triceps": (("overhead", "skullcrusher", "lying triceps", "french"),
                "falta extensão acima da cabeça (overhead no cabo/halter): Maeo 2023, overhead > pushdown", ()),
    "Biceps": (("incline curl", "preacher", "bayesian", "spider"),
               "falta rosca em posição alongada: prefira Scott (barra W/máquina, descendo até o braço quase esticado); inclinada também serve. Sato 2021, Zabaleta-Korta 2023", ()),
    "Posterior": (("seated leg curl",),
                  "falta flexora sentada (quadril flexionado alonga o posterior): Maeo 2021, sentada > deitada", ()),
    "Panturrilha": (("standing calf",),
                    "falta panturrilha em pé (gastrocnêmio); a em pé cresce o sóleo igual à sentada: Kinoshita 2023",
                    ("tornozelo", "aquiles", "aquileu")),
    "Gluteo": (("abduction",),
               "falta abdução de quadril (cresce a parte de cima do glúteo máximo e o médio; a extensão cresce mais a de baixo): Attarieh 2026", ()),
    "Quadriceps": (("leg extension",),
                   "falta cadeira extensora (o reto femoral cresce pouco no leg press/agachamento): Burke 2024", ()),
}


def musculos(nome: str) -> dict[str, float]:
    low = nome.lower()
    for chaves, pesos in REGRAS:
        if any(k in low for k in chaves):
            return pesos
    return {}


COMPOSTO_PERNA = ("squat", "leg press", "deadlift", "hip thrust", "lunge")
SUPERIOR = {"Peito", "Costas", "Ombro", "Biceps", "Triceps", "Ombro posterior"}


def aquecimentos(ex: dict) -> int:
    return sum(1 for s in ex.get("sets") or [] if s.get("type") in ("warmup", "warm_up"))


def auditar_aquecimento(rotinas: list[dict]) -> list[tuple[str, str]]:
    """Ribeiro 2020/2021: 2 séries específicas (~40 % e ~80 % da carga de trabalho) antes do 1º exercício.
    Neves 2025: re-aquecer composto de perna quando vem depois de exercício de membro superior."""
    achados = []
    for r in rotinas:
        titulo = (r.get("title") or "?").split("(")[0].strip()
        exs = [e for e in r.get("exercises") or [] if musculos(e.get("name") or "") and series_validas(e)]
        if exs and aquecimentos(exs[0]) < 2:
            achados.append(("INFO", f"Aquecimento: {titulo}: {exs[0]['name']} com {aquecimentos(exs[0])} série(s) "
                                    "de aquecimento; usar 2 (~40 % e ~80 % da carga de trabalho, Ribeiro 2020)"))
        for i, e in enumerate(exs[1:], 1):
            nome = (e.get("name") or "").lower()
            antes_superior = any(SUPERIOR & set(musculos(x.get("name") or "")) for x in exs[:i])
            if any(k in nome for k in COMPOSTO_PERNA) and antes_superior and not aquecimentos(e):
                achados.append(("INFO", f"Aquecimento: {titulo}: {e['name']} depois de membro superior sem "
                                        "re-aquecimento; 2 séries leves antes (Neves 2025)"))
    return achados


def series_validas(ex: dict) -> int:
    return sum(1 for s in ex.get("sets") or []
               if s.get("type") not in ("warmup", "warm_up") and not s.get("duration_seconds")
               and not s.get("distance_meters"))


def carregar_rotinas(pasta: Path) -> list[dict]:
    rotinas = []
    for f in sorted(pasta.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        rotinas.append(d.get("routine", d))
    return rotinas


def auditar_treino(rotinas: list[dict], perfil_cfg: dict | None = None) -> tuple[dict[str, float], list[tuple[str, str]]]:
    perfil_cfg = perfil_cfg or {}
    lesoes = " ".join(perfil_cfg.get("saude", {}).get("lesoes", [])).lower()
    volume: dict[str, float] = {}
    nomes: dict[str, list[str]] = {}
    for r in rotinas:
        for ex in r.get("exercises") or []:
            nome = ex.get("name") or ex.get("title") or ""
            n = series_validas(ex)
            if not n:
                continue
            for m, peso in musculos(nome).items():
                volume[m] = volume.get(m, 0.0) + n * peso
                if peso == 1.0:
                    nomes.setdefault(m, []).append(nome.lower())

    achados = []
    for m, v in sorted(volume.items()):
        if m in ("Abdomen", "Ombro posterior"):  # sem piso próprio: recebem muito volume indireto
            continue
        liberam = SELECAO.get(m, ((), "", ()))[2]
        if v < 10 and any(l in lesoes for l in liberam):
            achados.append(("INFO", f"{m}: {v:g} séries/sem, abaixo de 10, mantido por lesão registrada ({lesoes})"))
        elif v < 10:
            achados.append(("AVISO", f"{m}: {v:g} séries/sem, abaixo de 10 (ACSM 2026: ≥10 séries/músculo/sem para hipertrofia)"))
        elif v > 25:
            achados.append(("AVISO", f"{m}: {v:g} séries/sem, acima do teto prático de 25"))
    for m, (boas, msg, liberam) in SELECAO.items():
        lista = nomes.get(m)
        if not lista or any(b in n for n in lista for b in boas):
            continue
        if any(l in lesoes for l in liberam):
            msg += f" (mantido por lesão registrada: {lesoes})"
        achados.append(("INFO", f"{m}: {msg}"))
    if nomes.get("Gluteo") and all("abduction" in n for n in nomes["Gluteo"]):
        achados.append(("INFO", "Gluteo: só abdução; acrescente hip thrust, agachamento profundo ou extensão de quadril (crescem mais o glúteo máximo): Attarieh 2026, Plotkin 2023"))
    return volume, achados + auditar_aquecimento(rotinas)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--perfil", required=True)
    p.add_argument("--dir", type=Path, help="pasta das rotinas (padrão: <perfil>/hevy-routines)")
    a = p.parse_args()
    base = Path.home() / ".nutri-personal" / "profiles" / a.perfil
    pasta = a.dir or base / "hevy-routines"
    perfil_json = base / "perfil.json"
    perfil_cfg = json.loads(perfil_json.read_text(encoding="utf-8")) if perfil_json.exists() else {}
    volume, achados = auditar_treino(carregar_rotinas(pasta), perfil_cfg)
    print("Séries por semana (auxiliar conta 0,5):")
    for m, v in sorted(volume.items(), key=lambda kv: -kv[1]):
        print(f"  {m:<16} {v:g}")
    for nivel, msg in achados:
        print(f"[{nivel}] {msg}")
    return 1 if any(n == "AVISO" for n, _ in achados) else 0


if __name__ == "__main__":
    sys.exit(main())
