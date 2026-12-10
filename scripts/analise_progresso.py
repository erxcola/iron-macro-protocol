#!/usr/bin/env python3
"""Análise automática de progresso por perfil (peso, cargas, cardio, sono e FC repouso).

Cruza dados do SQLite local com as regras científicas de `references/`:
  - Tendência de peso (média móvel / variação semanal -> alerta de platô ou perda rápida)
  - Double progression de cargas em `treinos_executados`
  - Alertas de sono (<6,5h) e FC de repouso (+5 bpm acima da linha de base)
  - Verificação de janela de deload / diet break (4-6 semanas)

Uso:
  analise_progresso.py [--perfil <nome>] [--json]
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import db
import profile


def _parse_date(s: str) -> date | None:
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def _analyze_weight(conn, perfil_cfg: dict | None = None) -> dict:
    rows = conn.execute(
        "SELECT data, peso_kg FROM medicoes WHERE peso_kg IS NOT NULL ORDER BY data ASC, id ASC"
    ).fetchall()
    if not rows:
        return {"status": "sem_dados", "registros": 0}

    weights = []
    for r in rows:
        d = _parse_date(r["data"])
        if d is not None:
            weights.append((d, r["data"], float(r["peso_kg"])))
    if not weights:
        return {"status": "sem_dados", "registros": 0}

    latest_d, latest_date, latest_w = weights[-1]
    recent_win = [w for d, _, w in weights if (latest_d - d).days <= 6]
    avg7 = round(sum(recent_win) / len(recent_win), 2)

    alerts = []
    rate_pct_week = None
    first_d = weights[0][0]
    days = max((latest_d - first_d).days, 1)
    if len(weights) >= 2 and days >= 7:
        prev_win = [w for d, _, w in weights if 7 <= (latest_d - d).days <= 13]
        if prev_win:
            prev_avg = sum(prev_win) / len(prev_win)
            weeks = 1.0
        else:
            mid = max(1, len(weights) // 2)
            prev_avg = sum(w for _, _, w in weights[:mid]) / mid
            weeks = days / 7.0
        if prev_avg > 0:
            delta = avg7 - prev_avg
            rate_pct_week = round((delta / prev_avg) * 100 / weeks, 2)
            if rate_pct_week < -1.0:
                alerts.append(f"Perda rápida ({rate_pct_week}%/sem > 1%/sem) — risco de perda de massa magra; avaliar refeed/subir kcal.")
            else:
                older_win = [w for d, _, w in weights if 14 <= (latest_d - d).days <= 21]
                plateau_ref = (sum(older_win) / len(older_win)) if older_win else prev_avg
                if days >= 14 and abs(avg7 - plateau_ref) < 0.25:
                    alerts.append("Platô de >=14 dias — verificar aderência e sono antes de adicionar +15 min Z2/sem ou ajustar kcal.")

    return {
        "registros": len(weights),
        "ultimo_peso_kg": latest_w,
        "ultima_data": latest_date,
        "media_movel_7": avg7,
        "taxa_semanal_pct": rate_pct_week,
        "aderencia_14d_pct": (ader := aderencia_pct(conn, latest_d)),
        "ajuste_kcal_sugerido": ajuste_kcal_semanal(rate_pct_week, days, perfil_cfg, ader),
        "alertas": alerts,
    }


def aderencia_pct(conn, ate: date, dias: int = 14) -> float | None:
    """% de refeições marcadas no app nos últimos `dias` (só dias registrados; sem registro = desconhecido)."""
    desde = (ate - timedelta(days=dias - 1)).isoformat()
    row = conn.execute("SELECT SUM(feitas), SUM(previstas) FROM aderencia WHERE data BETWEEN ? AND ?",
                       (desde, ate.isoformat())).fetchone()
    return round(100 * row[0] / row[1]) if row and row[1] else None


def ajuste_kcal_semanal(taxa_pct: float | None, dias: int, perfil_cfg: dict | None = None,
                        aderencia: float | None = None) -> dict | None:
    """Sugere ajuste de kcal pela taxa real de peso (%/sem) e objetivo do perfil.

    Faixas: emagrecimento 0,5–1 %/sem; hipertrofia 0–0,5 %/sem; manutenção ±0,5 %/sem.
    Platô só conta com >=14 dias de registro. Corte com aderência < 80% vira "resolver aderência".
    """
    if taxa_pct is None:
        return None
    cfg = perfil_cfg or {}
    o = cfg.get("objetivo", "")
    obj = str(o.get("principal", "") if isinstance(o, dict) else o).lower()
    meds = (cfg.get("saude") or {}).get("medicacoes") or []
    sug = None
    if any(k in obj for k in ("emagrec", "cutting", "perda")):
        if taxa_pct < -1.0:
            sug = (150, f"perda {taxa_pct}%/sem > 1% — subir ~150 kcal (carbo) para proteger massa magra")
        elif taxa_pct > -0.25 and dias >= 14:
            sug = (-125, f"perda {taxa_pct}%/sem < 0,25% há >=14 dias — conferir aderência/sono e reduzir 100–150 kcal")
    elif any(k in obj for k in ("hipertrof", "ganho", "bulk")):
        if taxa_pct < 0:
            sug = (150, f"peso caindo ({taxa_pct}%/sem) com objetivo de ganho — subir ~150 kcal")
        elif taxa_pct > 0.5:
            sug = (-100, f"ganho {taxa_pct}%/sem > 0,5% — excesso vira gordura; reduzir ~100 kcal")
    elif abs(taxa_pct) > 0.5 and dias >= 14:
        sug = (-100 if taxa_pct > 0 else 100, f"manutenção saindo da faixa ({taxa_pct}%/sem) — ajustar ~100 kcal")
    if not sug:
        return {"kcal": 0, "motivo": f"taxa {taxa_pct}%/sem dentro da faixa do objetivo — manter"}
    motivo = sug[1]
    if sug[0] < 0 and aderencia is not None and aderencia < 80:
        return {"kcal": 0, "motivo": f"aderência {aderencia:.0f}% nos últimos 14 dias — resolver antes de cortar ({motivo})"}
    if sug[0] < 0 and aderencia is None:
        motivo += " (sem registro de aderência no app: confirmar que o cardápio está sendo seguido)"
    if sug[0] < 0 and meds:
        motivo += " (há medicação contínua: alinhar corte com o médico/psiquiatra)"
    return {"kcal": sug[0], "motivo": motivo}


def _analyze_sleep_recovery(conn) -> dict:
    rows = conn.execute(
        """
        SELECT data,
               MAX(sono_horas) as sono_horas,
               MAX(sono_score) as sono_score,
               MAX(fc_repouso_bpm) as fc_repouso_bpm,
               MAX(passos) as passos
        FROM sono_bemestar
        GROUP BY data
        ORDER BY data DESC
        LIMIT 14
        """
    ).fetchall()
    if not rows:
        return {"status": "sem_dados", "registros": 0}

    sleep_vals = [float(r["sono_horas"]) for r in rows if r["sono_horas"] is not None]
    rhr_vals = [int(r["fc_repouso_bpm"]) for r in rows if r["fc_repouso_bpm"] is not None]
    steps_vals = [int(r["passos"]) for r in rows if r["passos"] is not None]

    alerts = []
    avg_sleep = round(sum(sleep_vals) / len(sleep_vals), 2) if sleep_vals else None
    recent_low = [h for h in sleep_vals[:3] if h < 6.5]
    if len(recent_low) >= 2 or (avg_sleep is not None and avg_sleep < 6.5):
        alerts.append(
            f"Sono baixo (média {avg_sleep}h; {len(recent_low)} noites <6,5h nos últimos 3 registros) — "
            "Nedeltcheva 2010: NÃO cortar calorias; priorizar recuperação."
        )

    baseline_rhr = round(sum(rhr_vals[2:]) / len(rhr_vals[2:]), 1) if len(rhr_vals) >= 4 else None
    latest_rhr = round(sum(rhr_vals[:2]) / len(rhr_vals[:2]), 1) if len(rhr_vals) >= 2 else (rhr_vals[0] if rhr_vals else None)
    if baseline_rhr is not None and latest_rhr is not None and (latest_rhr - baseline_rhr) >= 5:
        delta_rhr = round(latest_rhr - baseline_rhr, 1)
        alerts.append(
            f"FC de repouso elevada ({latest_rhr} bpm vs base {baseline_rhr} bpm, +{delta_rhr} bpm) — "
            "sinal de fadiga sistêmica; reduzir cardio/volume em 30-50%."
        )

    return {
        "registros": len(rows),
        "media_sono_h": avg_sleep,
        "ultimo_sono_h": sleep_vals[0] if sleep_vals else None,
        "ultima_fc_repouso_bpm": rhr_vals[0] if rhr_vals else None,
        "base_fc_repouso_bpm": baseline_rhr,
        "media_passos": round(sum(steps_vals) / len(steps_vals)) if steps_vals else None,
        "alertas": alerts,
    }


MUSCLE_CONTRIBUTIONS: list[tuple[tuple[str, ...], dict[str, float]]] = [
    (("leg curl", "hamstring", "mesa flexora", "cadeira flexora"), {"Posterior": 1.0}),
    (("romanian deadlift", "stiff"), {"Posterior": 1.0, "Gluteo": 0.5}),
    (("curl", "rosca"), {"Biceps": 1.0}),
    (("reverse fly", "face pull", "rear delt"), {"Ombro": 1.0}),
    (("tricep", "skullcrusher", "pushdown", "tríceps", "frances"), {"Triceps": 1.0}),
    (("overhead press", "shoulder press", "militar", "desenvolvimento"), {"Ombro": 1.0, "Triceps": 0.5}),
    (("lateral raise", "elevação", "elevacao"), {"Ombro": 1.0}),
    (("incline",), {"Peito": 1.0, "Ombro": 0.5, "Triceps": 0.5}),
    (("chest press", "bench press", "push up", "supino"), {"Peito": 1.0, "Triceps": 0.5}),
    (("pec deck", "butterfly", "fly", "crucifixo"), {"Peito": 1.0}),
    (("pull up", "chin up", "lat pulldown", "pulldown", "barra fixa", "puxada"), {"Costas": 1.0, "Biceps": 0.5}),
    (("row", "remada"), {"Costas": 1.0, "Biceps": 0.5}),
    (("deadlift", "levantamento terra"), {"Posterior": 1.0, "Costas": 0.5, "Gluteo": 0.5}),
    (("hip thrust",), {"Gluteo": 1.0, "Posterior": 0.5}),
    (("abduction", "glute", "elevação pélvica", "abdutora"), {"Gluteo": 1.0}),
    (("squat", "leg press", "lunge", "split squat", "agachamento"), {"Quadriceps": 1.0, "Gluteo": 0.5}),
    (("leg extension", "cadeira extensora", "extensora"), {"Quadriceps": 1.0}),
    (("calf", "panturrilha"), {"Panturrilha": 1.0}),
    (("crunch", "ab", "plank", "prancha", "abdominal"), {"Abdomen": 1.0}),
]


def _classify_exercise_muscles(exercise_name: str) -> dict[str, float]:
    """Mapeia exercício para grupos musculares com contagem fracionária (Pelland 2026)."""
    low = exercise_name.lower()
    if "close grip" in low and "bench" in low:
        return {"Triceps": 1.0, "Peito": 0.5, "Ombro": 0.5}
    for keywords, weights in MUSCLE_CONTRIBUTIONS:
        if any(kw in low for kw in keywords):
            return weights
    return {}


def compute_fractional_volume(sets_by_exercise: list[tuple[str, int]]) -> dict:
    """Soma séries fracionárias semanais (1.0 direta, 0.5 indireta) por grupamento."""
    totals: dict[str, float] = {}
    for ex_name, n_sets in sets_by_exercise:
        if n_sets <= 0:
            continue
        for muscle, weight in _classify_exercise_muscles(ex_name).items():
            totals[muscle] = round(totals.get(muscle, 0.0) + n_sets * weight, 1)
    ordered = dict(sorted(totals.items(), key=lambda kv: (-kv[1], kv[0])))
    alerts = []
    for m, vol in ordered.items():
        if m in ("Abdomen", "Panturrilha"):
            continue
        if vol < 8:
            alerts.append(f"Volume baixo em {m} ({vol} séries fracionárias — piso recomendado 10).")
        elif vol > 22:
            alerts.append(f"Volume alto em {m} ({vol} séries fracionárias — teto prático 20–25).")
    return {"series_por_musculo": ordered, "alertas": alerts}


def _analyze_training(conn, perfil_cfg: dict | None = None) -> dict:
    rows = conn.execute(
        """
        WITH ult AS (
            SELECT exercicio, MAX(data) AS ultima_data
            FROM treinos_executados
            GROUP BY exercicio
            ORDER BY ultima_data DESC
            LIMIT 20
        )
        SELECT t.exercicio, t.data, t.series, t.reps, t.carga_kg
        FROM treinos_executados t
        JOIN ult u ON t.exercicio = u.exercicio AND t.data = u.ultima_data
        WHERE t.carga_kg IS NOT NULL AND t.carga_kg > 0
        ORDER BY t.data DESC, t.exercicio, t.id ASC
        """
    ).fetchall()

    grouped: dict[tuple[str, str], list] = {}
    for r in rows:
        grouped.setdefault((r["exercicio"], r["data"]), []).append(r)

    suggestions = []
    for (ex, dt), sets in grouped.items():
        has_multi = len(sets) >= 2 or (len(sets) == 1 and (sets[0]["series"] or 0) >= 2)
        if not has_multi:
            continue
        if any(s["reps"] is None for s in sets):
            continue
        reps_list = [int(s["reps"]) for s in sets]
        loads = [float(s["carga_kg"]) for s in sets]
        if min(reps_list) >= 12 and len(set(loads)) == 1:
            cur_load = loads[0]
            suggestions.append({
                "exercicio": ex,
                "ultima_data": dt,
                "carga_atual_kg": cur_load,
                "reps": reps_list,
                "sugestao": f"Bateu >={min(reps_list)} reps com {cur_load}kg — pronto para subir +2.5-5%.",
            })

    plano = conn.execute(
        "SELECT data_inicio, objetivo FROM planos WHERE data_fim IS NULL OR data_fim >= date('now') ORDER BY data_inicio DESC, id DESC LIMIT 1"
    ).fetchone()
    deload_alert = None
    if plano and plano["data_inicio"]:
        start_d = _parse_date(plano["data_inicio"])
        if start_d is not None:
            weeks = (date.today() - start_d).days // 7
            if weeks >= 4:
                deload_alert = f"Bloco atual com {weeks} semanas ({plano['objetivo']}) — avaliar semana de deload (50-60% volume) / diet break."

    cardio_cnt = conn.execute(
        "SELECT COUNT(*) as n, ROUND(SUM(IFNULL(duracao_min, 0)), 1) as mins FROM cardio_executado WHERE data >= date('now', '-7 days')"
    ).fetchone()

    vol_rows = conn.execute(
        """
        SELECT exercicio, COUNT(*) as n_sets
        FROM treinos_executados
        WHERE data >= date('now', '-7 days')
        GROUP BY exercicio
        """
    ).fetchall()
    vol_summary = compute_fractional_volume([(r["exercicio"], int(r["n_sets"])) for r in vol_rows])

    mesociclo_info = None
    mc = (perfil_cfg or {}).get("mesociclo") if isinstance(perfil_cfg, dict) else None
    if isinstance(mc, dict) and mc.get("data_inicio"):
        mc_start = _parse_date(mc["data_inicio"])
        if mc_start is not None:
            dur = max(4, int(mc.get("duracao_semanas") or 5))
            deload_wk = int(mc.get("deload_na_semana") or dur)
            wk_num = ((date.today() - mc_start).days // 7) + 1
            mesociclo_info = {
                "semana_atual": wk_num,
                "duracao_semanas": dur,
                "deload_recomendado": wk_num >= deload_wk,
            }
            if wk_num >= deload_wk and not deload_alert:
                deload_alert = f"Mesociclo na Semana {wk_num}/{dur} — hora de Deload (50-60% séries, -10 a -15% carga) ou reiniciar bloco."

    return {
        "exercicios_distintos_recentes": len(grouped),
        "sugestoes_double_progression": suggestions[:8],
        "volume_semanal_fracionario": vol_summary,
        "mesociclo": mesociclo_info,
        "cardio_ultimos_7d": {"sessoes": cardio_cnt["n"], "minutos": cardio_cnt["mins"] or 0},
        "deload_alerta": deload_alert,
    }


def analyze(perfil: str | None = None) -> dict:
    conn = db.connect(profile.db_path_for(perfil))
    p_file = profile.resolve_root(perfil) / "perfil.json"
    perfil_cfg = json.loads(p_file.read_text(encoding="utf-8")) if p_file.exists() else {}
    try:
        db.ensure_schema(conn)
        return {
            "perfil": perfil or "default",
            "data_analise": date.today().isoformat(),
            "peso": _analyze_weight(conn, perfil_cfg),
            "sono_recuperacao": _analyze_sleep_recovery(conn),
            "treino_cardio": _analyze_training(conn, perfil_cfg=perfil_cfg),
        }
    finally:
        conn.close()


def main() -> int:
    p = argparse.ArgumentParser(description="Analisa progresso (peso, sono, cargas e cardio)")
    p.add_argument("--perfil", type=str, default=None, help="Nome do perfil (padrão: default)")
    p.add_argument("--json", action="store_true", help="Emite JSON estruturado")
    args = p.parse_args()

    report = analyze(args.perfil)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    print(f"=== Análise de Progresso ({report['perfil']}) — {report['data_analise']} ===")
    peso = report["peso"]
    print(f"[Peso] registros={peso.get('registros', 0)} | último={peso.get('ultimo_peso_kg', '-')}kg | média7={peso.get('media_movel_7', '-')}kg")
    for a in peso.get("alertas", []):
        print(f"  ! {a}")
    if peso.get("aderencia_14d_pct") is not None:
        print(f"  aderência 14 dias: {peso['aderencia_14d_pct']}% das refeições marcadas")
    aj = peso.get("ajuste_kcal_sugerido")
    if aj:
        print(f"  → ajuste semanal: {aj['kcal']:+d} kcal — {aj['motivo']}")

    sono = report["sono_recuperacao"]
    print(f"[Sono/Recuperação] registros={sono.get('registros', 0)} | média={sono.get('media_sono_h', '-')}h | última FC rep={sono.get('ultima_fc_repouso_bpm', '-')} bpm | passos médios={sono.get('media_passos', '-')}")
    for a in sono.get("alertas", []):
        print(f"  ! {a}")

    tr = report["treino_cardio"]
    if tr.get("mesociclo"):
        mc = tr["mesociclo"]
        print(f"[Mesociclo] Semana {mc['semana_atual']}/{mc['duracao_semanas']}")
    vol_m = (tr.get("volume_semanal_fracionario") or {}).get("series_por_musculo") or {}
    if vol_m:
        top_v = ", ".join(f"{k}:{v}" for k, v in list(vol_m.items())[:8])
        print(f"[Volume 7d fracionário] {top_v}")
    print(f"[Cardio 7d] {tr['cardio_ultimos_7d']['sessoes']} sessões ({tr['cardio_ultimos_7d']['minutos']} min)")
    if tr.get("deload_alerta"):
        print(f"  ! {tr['deload_alerta']}")
    if tr["sugestoes_double_progression"]:
        print("[Double Progression — prontos para subir carga]:")
        for s in tr["sugestoes_double_progression"]:
            print(f"  - {s['exercicio']} ({s['ultima_data']}): {s['sugestao']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
