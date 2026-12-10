from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import analise_progresso  # noqa: E402
import busca_estudos  # noqa: E402
import db  # noqa: E402
import hevy_push  # noqa: E402
import hevy_sync  # noqa: E402
import lista_mercado  # noqa: E402
import profile  # noqa: E402
import sync  # noqa: E402


def test_macros_cli_returns_valid_split():
    res = subprocess.run(
        [
            sys.executable,
            str(SCRIPTS_DIR / "macros.py"),
            "--sexo", "f",
            "--idade", "28",
            "--altura", "162",
            "--peso", "60",
            "--atividade", "moderado",
            "--objetivo", "cutting",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(res.stdout)
    assert data["calorias_alvo_kcal"] < data["tdee_kcal"]
    assert data["macros"]["proteina_g"] >= 100
    assert data["hidratacao_ml_dia_base"] > 1500


def test_db_add_sono_upserts_by_date_and_source(tmp_path: Path):
    conn = db.connect(tmp_path / "progress.sqlite")
    try:
        db.ensure_schema(conn)
        db.add_sono(conn, data="2026-12-01", sono_horas=6.0, fc_repouso_bpm=58, passos=5000, fonte="intervals_icu")
        db.add_sono(conn, data="2026-12-01", sono_horas=7.4, passos=8200, fonte="intervals_icu")
        db.add_sono(conn, data="2026-12-01", sono_horas=7.5, fonte="manual")

        rows = conn.execute("SELECT data, sono_horas, fc_repouso_bpm, passos, fonte FROM sono_bemestar ORDER BY fonte").fetchall()
        assert len(rows) == 2
        icu = next(dict(r) for r in rows if r["fonte"] == "intervals_icu")
        assert icu["sono_horas"] == 7.4
        assert icu["fc_repouso_bpm"] == 58
        assert icu["passos"] == 8200
    finally:
        conn.close()


def test_hevy_push_air_bike_alias_precedence_and_cardio_payload():
    templates = [
        {"id": "tpl-cycling", "title": "Cycling", "muscle_group": "cardio"},
        {"id": "tpl-airbike", "title": "Air Bike", "muscle_group": "cardio"},
    ]
    tid, matched = hevy_push.resolve_cardio_template("Air Bike Sprint", templates)
    assert tid == "tpl-airbike"
    assert matched == "Air Bike"

    payload = hevy_push.build_cardio_workout_payload(
        {
            "data": "2026-12-01",
            "modalidade": "Air Bike",
            "zona": "Z4",
            "duracao_min": 24,
            "distancia_km": 6.5,
            "fc_media_bpm": 156,
            "rpe": 8.2,
            "fonte": "intervals_icu",
        },
        templates,
    )
    wk = payload["workout"]
    assert "Air Bike" in wk["title"]
    assert wk["exercises"][0]["exercise_template_id"] == "tpl-airbike"
    st = wk["exercises"][0]["sets"][0]
    assert st["duration_seconds"] == 1440
    assert st["distance_meters"] == 6500
    assert st["rpe"] == 8.0


def test_analise_progresso_detects_rapid_loss_sleep_and_rhr_alerts():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    db.ensure_schema(conn)
    db.add_medicao(conn, data="2026-11-20", peso_kg=82.0)
    db.add_medicao(conn, data="2026-11-29", peso_kg=79.5)

    w_res = analise_progresso._analyze_weight(conn)
    assert w_res["rate_pct_week" if "rate_pct_week" in w_res else "taxa_semanal_pct"] < -1.0
    assert any("Perda rápida" in a for a in w_res["alertas"])

    for dt, h, hr in [
        ("2026-11-25", 7.8, 52),
        ("2026-11-26", 7.5, 53),
        ("2026-11-27", 6.1, 60),
        ("2026-11-28", 5.8, 62),
    ]:
        db.add_sono(conn, data=dt, sono_horas=h, fc_repouso_bpm=hr, fonte="manual")

    s_res = analise_progresso._analyze_sleep_recovery(conn)
    assert any("Sono baixo" in a for a in s_res["alertas"])
    assert any("FC de repouso elevada" in a for a in s_res["alertas"])
    conn.close()


def test_sync_custom_rejects_non_http_url(monkeypatch):
    monkeypatch.setattr(profile, "load_integrations", lambda p: {"custom": {"url": "file:///etc/passwd"}})
    monkeypatch.setattr(profile, "load_api_key", lambda *a, **kw: None)
    with pytest.raises(sync.SyncError):
        sync._sync_custom("teste", None, dry_run=True)


def test_sync_from_app_imports_and_deduplicates(tmp_path: Path, monkeypatch):
    db_path = tmp_path / "progress.sqlite"
    monkeypatch.setattr(profile, "db_path_for", lambda p: db_path)

    payload = {
        "profile_id": "teste",
        "weights": [
            {"data": "2026-12-01", "peso_kg": 76.2, "notas": "manhã"},
            {"data": "2026-12-02", "peso_kg": 76.0, "notas": ""},
        ],
        "sleep_log": [
            {"data": "2026-12-02", "sono_horas": 7.5, "sono_score": 82, "fc_repouso_bpm": 54, "passos": 8900, "fonte": "intervals_icu"},
        ],
    }
    monkeypatch.setattr(sync, "_http_json", lambda url, headers: payload)

    ins1, pul1 = sync._sync_from_app("http://127.0.0.1:8090", "teste", None, dry_run=False)
    assert (ins1, pul1) == (3, 0)

    ins2, pul2 = sync._sync_from_app("http://127.0.0.1:8090", "teste", None, dry_run=False)
    # Pesos são pulados (2); sono faz upsert sem duplicar linhas na tabela
    assert pul2 == 2
    conn = db.connect(db_path)
    try:
        assert conn.execute("SELECT COUNT(*) FROM medicoes").fetchone()[0] == 2
        assert conn.execute("SELECT COUNT(*) FROM sono_bemestar").fetchone()[0] == 1
    finally:
        conn.close()


def test_lista_mercado_consolidates_sectors_and_prices():
    plano = {
        "refeicoes": [
            {"ingredientes": [{"nome": "Peito de frango", "gramas": 600}, {"nome": "Banana", "gramas": 300}]},
            {"ingredientes": [{"nome": "Peito de frango", "gramas": 500}]},
        ]
    }
    agregado = lista_mercado.consolidar(plano)
    md = lista_mercado.renderizar(agregado, precos={"peito de frango": 20.0})
    assert "Peito de frango — 1.10 kg" in md
    assert "R$ 22.00" in md
    assert "## Hortifruti" in md
    assert "## Açougue / Peixaria" in md


def test_hevy_sync_maps_strength_and_cardio_and_skips_warmup(tmp_path: Path, monkeypatch):
    workout = {
        "id": "wk-1",
        "title": "Push + Z2",
        "start_time": "2026-12-07T14:00:00Z",
        "exercises": [
            {
                "title": "Incline Dumbbell Bench Press",
                "sets": [
                    {"type": "warmup", "weight_kg": 14, "reps": 10},
                    {"type": "normal", "weight_kg": 26, "reps": 9, "rpe": 8},
                ],
            },
            {
                "title": "Cycling",
                "sets": [{"type": "normal", "duration_seconds": 1800, "distance_meters": 10500}],
            },
        ],
    }
    forca, cardio = hevy_sync._mapear_workout(workout)
    assert len(forca) == 1
    assert forca[0]["exercicio"] == "Incline Dumbbell Bench Press"
    assert forca[0]["carga_kg"] == 26.0
    assert len(cardio) == 1
    assert cardio[0]["duracao_min"] == 30.0
    assert cardio[0]["distancia_km"] == 10.5

    db_path = tmp_path / "progress.sqlite"
    monkeypatch.setattr(profile, "db_path_for", lambda p: db_path)
    monkeypatch.setattr(hevy_sync, "_load_key", lambda p: "fake-key")
    monkeypatch.setattr(hevy_sync, "_request", lambda path, key, params=None: {"workouts": [workout]})

    ins1, pul1 = hevy_sync.sincronizar(paginas=1, desde=None, dry_run=False, perfil="teste")
    assert (ins1, pul1) == (2, 0)
    ins2, pul2 = hevy_sync.sincronizar(paginas=1, desde=None, dry_run=False, perfil="teste")
    assert (ins2, pul2) == (0, 2)


def test_fractional_volume_and_mesocycle_periodization():
    vol = analise_progresso.compute_fractional_volume([
        ("Bench Press (Barbell)", 4),
        ("Incline Bench Press (Dumbbell)", 4),
        ("Seated Incline Curl (Dumbbell)", 3),
        ("Lying Leg Curl (Machine)", 3),
        ("Rear Delt Reverse Fly (Machine)", 3),
        ("Lat Pulldown - Close Grip (Cable)", 3),
        ("Lateral Raise (Dumbbell)", 4),
        ("Squat (Barbell)", 4),
    ])
    m = vol["series_por_musculo"]
    assert m["Peito"] == 8.0
    # 4 (Lateral Raise) + 3 (Rear Delt Reverse Fly) + 4*0.5 (Incline Bench) = 9.0
    assert m["Ombro"] == 9.0
    assert m["Costas"] == 3.0
    assert m["Biceps"] == 4.5
    assert m["Posterior"] == 3.0
    assert m["Quadriceps"] == 4.0
    assert any("baixo" in a for a in vol["alertas"])

    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    db.ensure_schema(conn)
    tr = analise_progresso._analyze_training(
        conn,
        perfil_cfg={"mesociclo": {"data_inicio": "2026-11-01", "duracao_semanas": 5, "deload_na_semana": 5}},
    )
    assert tr["mesociclo"]["deload_recomendado"] is True
    assert "Deload" in (tr["deload_alerta"] or "")
    conn.close()


def test_busca_estudos_pubmed_and_local_refs(monkeypatch):
    def fake_fetch(url: str) -> dict:
        if "esearch" in url:
            return {"esearchresult": {"idlist": ["12345"]}}
        return {
            "result": {
                "12345": {
                    "title": "Rest-pause training vs traditional sets.",
                    "pubdate": "2019 Aug",
                    "fulljournalname": "J Strength Cond Res",
                    "pubtype": ["Journal Article", "Randomized Controlled Trial"],
                    "authors": [{"name": "Prestes J"}],
                    "articleids": [{"idtype": "doi", "value": "10.1519/JSC.0000000000001923"}],
                }
            }
        }

    monkeypatch.setattr(busca_estudos, "_fetch_json", fake_fetch)
    res = busca_estudos.search_proven_studies("rest-pause", tipo="ecr", limit=3)
    assert len(res) == 1
    assert res[0]["study_type"] == "ECR"
    assert res[0]["doi_url"] == "https://doi.org/10.1519/JSC.0000000000001923"

    local = busca_estudos.search_local_references("aquecimento", limit=3)
    assert any("evidencia.md" in h["source"] for h in local)

    # Sanitização de parênteses e erro de rede
    assert busca_estudos.build_pubmed_term("creatine) OR (all[sb]", "meta") == "(creatine OR all sb) AND (Meta-Analysis[pt] OR Systematic Review[pt])"
    with pytest.raises(ValueError):
        busca_estudos.build_pubmed_term("()   ")

    def boom(_url: str) -> dict:
        raise busca_estudos.StudySearchError("timeout")

    monkeypatch.setattr(busca_estudos, "_fetch_json", boom)
    with pytest.raises(busca_estudos.StudySearchError):
        busca_estudos.search_proven_studies("hypertrophy")





def test_gerar_dieta_calcula_macros_e_checa_volume(tmp_path: Path):
    import gerar_dieta

    spec = {
        "limites": {"max_itens": 3, "max_gramas": 300},
        "dias": {"treino": [
            {"id": "r1", "time": "08:00", "name": "Café", "itens": [
                {"txt": "Ovos — 2 un", "alimento": "ovo", "g": 100},
                {"alimento": "azeite", "g": 5},
                {"txt": "Café preto"}]},
            {"id": "r2", "time": "12:00", "name": "Almoço", "itens": [
                {"txt": "Arroz 200g", "alimento": "arroz", "g": 200},
                {"txt": "Frango 150g", "alimento": "frango", "g": 150},
                {"txt": "Salada"}, {"txt": "Suco"}]},
        ]},
        "substituicoes": [{"prefixo": "R1", "nome": "Op 1", "desc": "x", "itens": {"clara": 100}}],
    }
    dieta = gerar_dieta.gerar(spec)
    r1 = dieta["treino"][0]
    assert r1["items"] == ["Ovos — 2 un", "Café preto"]  # item sem txt não aparece
    assert r1["macros"] == "P 13g • C 1g • G 14g • 187 kcal"
    assert dieta["substituicoes"] == ["R1 — Op 1: x (P 11g • C 1g • G 0g • 48 kcal)"]

    avisos = gerar_dieta.checar_volume(spec)
    assert len(avisos) == 2 and all("r2" in a for a in avisos)

    path = tmp_path / "spec.json"
    path.write_text(json.dumps(spec), encoding="utf-8")
    proc = subprocess.run([sys.executable, str(SCRIPTS_DIR / "gerar_dieta.py"), "--perfil", "x",
                           "--spec", str(path), "--estrito"], capture_output=True, text=True)
    assert proc.returncode == 1 and "AVISO volume" in proc.stderr


def _perfil_teste(**kw):
    cfg = {"basico": {"peso_inicial_kg": 80, "altura_cm": 180, "idade": 30, "sexo": "M"},
           "objetivo": {"principal": "hipertrofia"}, "calculo_inicial": {"tdee_kcal": 2800},
           "disponibilidade": {"minutos_por_sessao": 60}}
    cfg.update(kw)
    return cfg


def test_auditoria_abne_faixas_folga_e_excecoes():
    import auditoria

    cfg = _perfil_teste()
    ok = auditoria.auditar({"treino": (150, 400, 80, 2920), "descanso": (150, 300, 80, 2520)}, cfg, 80)
    assert not [a for a in ok if a[0] == "AVISO"]

    ruim = {"treino": (100, 150, 30, 1270), "descanso": (100, 200, 30, 1470)}
    chaves = " ".join(m for _, m in auditoria.auditar(ruim, cfg, 80))
    for termo in ("proteína 1.2", "carbo 1.9", "disponibilidade", "abaixo da manutenção", "déficit", "folga"):
        assert termo in chaves

    exc = {"carbo": "volume", "proteina": "x", "ea": "x", "hipertrofia": "x", "deficit": "x",
           "folga_maior": "x", "gordura": "x"}
    assert all(n == "INFO" for n, _ in auditoria.auditar(ruim, cfg, 80, exc))

    cfg_med = _perfil_teste(saude={"medicacoes": ["isrs"]})
    assert any("interacoes.md" in m for _, m in auditoria.auditar({"treino": (150, 400, 80, 2920)}, cfg_med, 80))


def test_gerar_dieta_markdown_e_mercado():
    import gerar_dieta

    spec = {"dias": {"treino": [{"id": "r1", "time": "12:00", "name": "Almoço", "itens": [
                {"txt": "Arroz 200g", "alimento": "arroz", "g": 200},
                {"txt": "Frango 150g", "alimento": "frango", "g": 150},
                {"txt": "Ovos", "alimento": "ovo", "g": 100}]}],
             "descanso": [{"id": "r1", "time": "12:00", "name": "Almoço", "itens": [
                {"txt": "Frango 150g", "alimento": "frango", "g": 150}]}]}}
    md = gerar_dieta.markdown(spec, [("AVISO", "teste-achado")])
    assert "Almoço" in md and "teste-achado" in md
    lista = gerar_dieta.mercado(spec, 4)
    assert "arroz" in lista and "1.40 kg" in lista  # frango 150 g x 7 dias x 1,33 cru
    assert "— 8 un" in lista  # 4 treinos x 100 g de ovo / 50 g


def test_ajuste_kcal_semanal_por_objetivo():
    aj = analise_progresso.ajuste_kcal_semanal
    cut = {"objetivo": {"principal": "emagrecimento"}}
    assert aj(-1.5, 14, cut)["kcal"] == 150
    assert aj(-0.1, 21, cut)["kcal"] == -125
    assert aj(-0.1, 10, cut)["kcal"] == 0  # platô só depois de 14 dias
    assert aj(-0.6, 21, cut)["kcal"] == 0
    assert "médico" in aj(-0.1, 21, {**cut, "saude": {"medicacoes": ["x"]}})["motivo"]
    bulk = {"objetivo": {"principal": "hipertrofia"}}
    assert aj(-0.2, 14, bulk)["kcal"] == 150 and aj(0.8, 14, bulk)["kcal"] == -100
    assert aj(None, 0, bulk) is None


def test_aderencia_importada_trava_corte(tmp_path: Path, monkeypatch):
    db_path = tmp_path / "progress.sqlite"
    monkeypatch.setattr(profile, "db_path_for", lambda p: db_path)
    payload = {"aderencia": [{"data": "2026-12-01", "tipo": "treino", "feitas": 2, "previstas": 5},
                             {"data": "2026-12-02", "tipo": "descanso", "feitas": 3, "previstas": 5},
                             {"data": "ruim"}]}
    monkeypatch.setattr(sync, "_http_json", lambda url, headers: payload)
    assert sync._sync_from_app("http://127.0.0.1:8090", "teste", None, dry_run=False) == (2, 0)
    sync._sync_from_app("http://127.0.0.1:8090", "teste", None, dry_run=False)  # reimportar não duplica
    conn = db.connect(db_path)
    try:
        assert conn.execute("SELECT COUNT(*) FROM aderencia").fetchone()[0] == 2
        from datetime import date
        pct = analise_progresso.aderencia_pct(conn, date(2026, 12, 2))
    finally:
        conn.close()
    assert pct == 50
    cut = {"objetivo": {"principal": "emagrecimento"}}
    travado = analise_progresso.ajuste_kcal_semanal(-0.1, 21, cut, pct)
    assert travado["kcal"] == 0 and "aderência 50%" in travado["motivo"]
    assert analise_progresso.ajuste_kcal_semanal(-0.1, 21, cut, 90)["kcal"] == -125
    assert "sem registro" in analise_progresso.ajuste_kcal_semanal(-0.1, 21, cut, None)["motivo"]


def test_equivalente_micros_e_exames():
    import alimentos
    import auditoria
    from datetime import date

    assert set(alimentos.MICRO) == set(alimentos.TABELA)
    assert alimentos.equivalente("arroz", "mandioca", 150) == 140  # mesmo carbo
    assert alimentos.equivalente("frango", "tilapia", 120, "p") == 150
    fib, na, ca, fe = alimentos.somar_micro({"feijao": 100})
    assert fib == 8.5 and ca == 27

    cfg = _perfil_teste(basico={"peso_inicial_kg": 60, "altura_cm": 165, "idade": 28, "sexo": "F"})
    micros = " ".join(m for _, m in auditoria.auditar_micros({"treino": {"frango": 200, "arroz": 200}}, cfg))
    assert "fibra" in micros and "cálcio" in micros and "< 18 mg" in micros

    assert "sem exames" in auditoria.auditar_exames(cfg)[0][1]
    cfg["saude"] = {"medicacoes": ["metformina 850"],
                    "exames": [{"data": "2025-01-10", "vitamina_d": 15, "ferritina": 20, "tsh": 6}]}
    ex = " ".join(m for _, m in auditoria.auditar_exames(cfg, date(2026, 12, 10)))
    for termo in ("12 meses", "vitamina D 15", "ferritina 20", "TSH 6", "metformina"):
        assert termo in ex


def test_ajuste_carbo_custo_e_dias_reais(tmp_path: Path):
    import gerar_dieta

    spec = {"dias": {"treino": [{"id": "r1", "time": "12:00", "name": "Almoço", "itens": [
                {"txt": "Arroz — 200g", "alimento": "arroz", "g": 200},
                {"txt": "Frango 150g", "alimento": "frango", "g": 150}]}]}}
    mud = gerar_dieta.ajustar_carbo(spec, -124)  # 200 g arroz ≈ 248 kcal → metade
    assert mud == ["treino: arroz 200 → 100 g"]
    assert spec["dias"]["treino"][0]["itens"][0]["txt"] == "Arroz — 100g"
    assert spec["dias"]["treino"][0]["itens"][1]["g"] == 150  # proteína intocada

    lista = gerar_dieta.mercado(spec, 4, {"arroz (cru)": 10, "peito de frango (cru)": 30}, 20)
    assert "Custo da semana: R$ 44.68" in lista and "orçamento" in lista  # 0,28 kg×10 + 1,396 kg×30

    db_path = tmp_path / "progress.sqlite"
    conn = db.connect(db_path)
    db.ensure_schema(conn)
    conn.executemany("INSERT INTO treinos_executados (data, exercicio) VALUES (date('now', ?), 'agacho')",
                     [(f"-{d} days",) for d in range(0, 28, 2)])  # 14 dias em 4 semanas
    conn.commit()
    conn.close()
    assert gerar_dieta.dias_treino_semana({"treino": {"dias_por_semana": 5}}, db_path) == 4
    assert gerar_dieta.dias_treino_semana({"treino": {"dias_por_semana": 5}}, tmp_path / "x.sqlite") == 5


def test_auditoria_treino_volume_selecao_e_lesao():
    import auditoria_treino as at

    def ex(nome, n):
        return {"name": nome, "sets": [{"type": "warmup"}] + [{"type": "normal"}] * n}

    rotinas = [{"title": "A", "exercises": [ex("Triceps Pushdown", 4), ex("Standing Calf Raise", 3),
                                            ex("Lying Leg Curl", 6), ex("Seated Leg Curl", 6)]}]
    volume, achados = at.auditar_treino(rotinas)
    assert volume["Triceps"] == 4  # aquecimento não conta
    assert any(n == "AVISO" and "Triceps" in m for n, m in achados)
    assert ("INFO", "Triceps: falta extensão acima da cabeça (overhead no cabo/halter): Maeo 2023, overhead > pushdown") in achados
    assert not any("Posterior" in m and n == "AVISO" for n, m in achados)

    _, achados = at.auditar_treino(rotinas, {"saude": {"lesoes": ["tendinite no tornozelo"]}})
    pant = [(n, m) for n, m in achados if m.startswith("Panturrilha")]
    assert pant and all(n == "INFO" and "lesão" in m for n, m in pant)



def test_auditoria_treino_gluteo_extensao_e_abducao():
    import auditoria_treino as at

    def ex(nome):
        return {"name": nome, "sets": [{"type": "normal"}] * 4}

    def gluteo(nomes):
        return [m for _, m in at.auditar_treino([{"exercises": [ex(n) for n in nomes]}])[1] if m.startswith("Gluteo:")]

    assert any("falta abdução" in m for m in gluteo(["Hip Thrust (Barbell)"]))
    assert any("só abdução" in m for m in gluteo(["Hip Abduction (Machine)"]))
    assert not any("falta" in m or "só" in m for m in gluteo(["Hip Thrust (Barbell)", "Hip Abduction (Machine)"]))

def test_auditoria_treino_aquecimento():
    import auditoria_treino as at

    def ex(nome, aq, n=3):
        return {"name": nome, "sets": [{"type": "warmup"}] * aq + [{"type": "normal"}] * n}

    sem = [{"title": "Full", "exercises": [ex("Bench Press (Barbell)", 1), ex("Squat (Barbell)", 0)]}]
    msgs = [m for _, m in at.auditar_aquecimento(sem)]
    assert any("Bench Press" in m and "1 série" in m for m in msgs)
    assert any("Squat" in m and "re-aquecimento" in m for m in msgs)
    ok = [{"title": "Full", "exercises": [ex("Bench Press (Barbell)", 2), ex("Squat (Barbell)", 2)]}]
    assert at.auditar_aquecimento(ok) == []


def test_treino_calc_gasto_e_recuperacao():
    import treino_calc

    g = treino_calc.gasto_treino(1600, 60, "musculacao_vigorosa", sessoes_semana=4, fator_base=1.2)
    assert g["kcal_sessao_bruto"] == 400
    assert g["kcal_sessao_liquido"] == 333
    assert g["tdee_kcal"] == round(1600 * 1.2 + 333.33 * 4 / 7)
    with pytest.raises(ValueError):
        treino_calc.gasto_treino(1600, 60, "zumba")

    assert treino_calc.recuperacao_horas(2, 6)["horas"] == 24
    assert treino_calc.recuperacao_horas(0, 6)["horas"] == 48
    falha_volume_novo = treino_calc.recuperacao_horas(0, 12, novo=True)
    assert falha_volume_novo["horas"] == 96
    assert falha_volume_novo["max_sessoes_semana_musculo"] == 1
