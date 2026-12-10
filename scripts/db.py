#!/usr/bin/env python3
"""DB wrapper para nutri-personal. SQLite em ~/.nutri-personal/progress.sqlite.

CLI:
  db.py init                        aplica schema (idempotente)
  db.py read --last N               últimos N registros por tabela (default medicoes)
  db.py read --table T --last N
  db.py add-medicao --data YYYY-MM-DD --peso 85.2 [--bf-min 18 --bf-max 22 ...]
  db.py add-treino --data YYYY-MM-DD --exercicio "agachamento" --series 4 --reps 8 --carga 100 [--rpe 8]
  db.py add-foto --data YYYY-MM-DD --angulo frontal --caminho /abs/path
  db.py add-plano --data-inicio YYYY-MM-DD --objetivo cutting --caminho-md /abs/path --tdee 2800 --kcal 2300 --p 180 --c 220 --g 70

API Python: import db; conn = db.connect(); db.ensure_schema(conn); ...
"""

from __future__ import annotations

import argparse
import contextlib
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import profile

ROOT = Path.home() / ".nutri-personal"
DB_PATH = ROOT / "progress.sqlite"

SCHEMA = """
CREATE TABLE IF NOT EXISTS medicoes (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  peso_kg REAL,
  bf_estimado_min REAL,
  bf_estimado_max REAL,
  circ_cintura_cm REAL,
  circ_quadril_cm REAL,
  circ_braco_cm REAL,
  circ_coxa_cm REAL,
  circ_peitoral_cm REAL,
  notas TEXT
);

CREATE TABLE IF NOT EXISTS treinos_executados (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  exercicio TEXT NOT NULL,
  series INTEGER,
  reps INTEGER,
  carga_kg REAL,
  rpe REAL,
  notas TEXT
);

CREATE TABLE IF NOT EXISTS sono_bemestar (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  sono_horas REAL,
  sono_score REAL,
  fc_repouso_bpm INTEGER,
  hrv_ms REAL,
  passos INTEGER,
  estresse INTEGER,
  fonte TEXT,
  notas TEXT
);

CREATE TABLE IF NOT EXISTS fotos (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  angulo TEXT CHECK(angulo IN ('frontal','lateral','dorsal','outro')),
  caminho TEXT NOT NULL,
  observacoes TEXT
);

CREATE TABLE IF NOT EXISTS planos (
  id INTEGER PRIMARY KEY,
  data_inicio DATE NOT NULL,
  data_fim DATE,
  objetivo TEXT,
  caminho_md TEXT NOT NULL,
  tdee_kcal INTEGER,
  calorias_alvo INTEGER,
  proteina_g INTEGER,
  carbo_g INTEGER,
  gordura_g INTEGER
);

CREATE TABLE IF NOT EXISTS cardio_executado (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  modalidade TEXT NOT NULL,
  zona TEXT,
  duracao_min REAL,
  distancia_km REAL,
  fc_media_bpm INTEGER,
  fc_max_bpm INTEGER,
  potencia_w REAL,
  rpe REAL,
  calorias_kcal INTEGER,
  fonte TEXT,
  external_id TEXT,
  hevy_workout_id TEXT,
  notas TEXT
);

CREATE TABLE IF NOT EXISTS aderencia (
  data DATE PRIMARY KEY,
  tipo TEXT,
  feitas INTEGER NOT NULL,
  previstas INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_medicoes_data ON medicoes(data);
CREATE INDEX IF NOT EXISTS idx_treinos_data ON treinos_executados(data);
CREATE INDEX IF NOT EXISTS idx_treinos_exercicio ON treinos_executados(exercicio);
CREATE INDEX IF NOT EXISTS idx_cardio_data ON cardio_executado(data);
CREATE INDEX IF NOT EXISTS idx_cardio_modalidade ON cardio_executado(modalidade);
CREATE INDEX IF NOT EXISTS idx_cardio_ext ON cardio_executado(fonte, external_id);
CREATE INDEX IF NOT EXISTS idx_sono_data ON sono_bemestar(data);
CREATE INDEX IF NOT EXISTS idx_fotos_data ON fotos(data);
CREATE INDEX IF NOT EXISTS idx_planos_inicio ON planos(data_inicio);
"""

TABLES = ("medicoes", "treinos_executados", "cardio_executado", "sono_bemestar", "fotos", "planos", "aderencia")


def connect(db_path: Path = DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def ensure_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    # Migração leve para bancos existentes sem hevy_workout_id
    cols = {r[1] for r in conn.execute("PRAGMA table_info(cardio_executado)").fetchall()}
    if "hevy_workout_id" not in cols:
        conn.execute("ALTER TABLE cardio_executado ADD COLUMN hevy_workout_id TEXT")
    conn.commit()


def read_last(conn: sqlite3.Connection, table: str, n: int) -> list[dict]:
    if table not in TABLES:
        raise ValueError(f"tabela inválida: {table}")
    if n < 1:
        raise ValueError("n deve ser >= 1")
    order_col = "data_inicio" if table == "planos" else "data"
    rows = conn.execute(
        f"SELECT * FROM {table} ORDER BY {order_col} DESC, id DESC LIMIT ?", (n,)
    ).fetchall()
    return [dict(r) for r in rows]


def add_medicao(conn: sqlite3.Connection, **kw) -> int:
    cols = (
        "data", "peso_kg", "bf_estimado_min", "bf_estimado_max",
        "circ_cintura_cm", "circ_quadril_cm", "circ_braco_cm",
        "circ_coxa_cm", "circ_peitoral_cm", "notas",
    )
    vals = [kw.get(c) for c in cols]
    cur = conn.execute(
        f"INSERT INTO medicoes ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
        vals,
    )
    conn.commit()
    return cur.lastrowid


def add_treino(conn: sqlite3.Connection, **kw) -> int:
    cols = ("data", "exercicio", "series", "reps", "carga_kg", "rpe", "notas")
    vals = [kw.get(c) for c in cols]
    cur = conn.execute(
        f"INSERT INTO treinos_executados ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
        vals,
    )
    conn.commit()
    return cur.lastrowid


def add_cardio(conn: sqlite3.Connection, **kw) -> int:
    cols = (
        "data", "modalidade", "zona", "duracao_min", "distancia_km",
        "fc_media_bpm", "fc_max_bpm", "potencia_w", "rpe",
        "calorias_kcal", "fonte", "external_id", "hevy_workout_id", "notas",
    )
    vals = [kw.get(c) for c in cols]
    cur = conn.execute(
        f"INSERT INTO cardio_executado ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
        vals,
    )
    conn.commit()
    return cur.lastrowid


def add_sono(conn: sqlite3.Connection, **kw) -> int:
    data = kw["data"]
    fonte = (kw.get("fonte") or "manual").strip() or "manual"
    existing = conn.execute(
        "SELECT id FROM sono_bemestar WHERE data = ? AND IFNULL(fonte, 'manual') = ? LIMIT 1",
        (data, fonte),
    ).fetchone()
    cols = ("data", "sono_horas", "sono_score", "fc_repouso_bpm", "hrv_ms", "passos", "estresse", "fonte", "notas")
    if existing:
        sets = []
        vals = []
        for c in cols[1:]:
            v = fonte if c == "fonte" else kw.get(c)
            if v is not None:
                sets.append(f"{c} = ?")
                vals.append(v)
        if sets:
            vals.append(existing["id"])
            conn.execute(f"UPDATE sono_bemestar SET {', '.join(sets)} WHERE id = ?", vals)
            conn.commit()
        return existing["id"]
    vals = [fonte if c == "fonte" else kw.get(c) for c in cols]
    cur = conn.execute(
        f"INSERT INTO sono_bemestar ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
        vals,
    )
    conn.commit()
    return cur.lastrowid


def add_foto(conn: sqlite3.Connection, **kw) -> int:
    cols = ("data", "angulo", "caminho", "observacoes")
    vals = [kw.get(c) for c in cols]
    cur = conn.execute(
        f"INSERT INTO fotos ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
        vals,
    )
    conn.commit()
    return cur.lastrowid


def add_plano(conn: sqlite3.Connection, **kw) -> int:
    cols = (
        "data_inicio", "data_fim", "objetivo", "caminho_md",
        "tdee_kcal", "calorias_alvo", "proteina_g", "carbo_g", "gordura_g",
    )
    vals = [kw.get(c) for c in cols]
    cur = conn.execute(
        f"INSERT INTO planos ({','.join(cols)}) VALUES ({','.join('?' * len(cols))})",
        vals,
    )
    conn.commit()
    return cur.lastrowid


def _emit(rows: list[dict]) -> None:
    json.dump(rows, sys.stdout, ensure_ascii=False, indent=2, default=str)
    sys.stdout.write("\n")


def main() -> int:
    p = argparse.ArgumentParser(description="nutri-personal DB wrapper")
    p.add_argument("--perfil", type=str, default=None, help="Nome do perfil (padrão: default)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="aplica schema (idempotente)")

    r = sub.add_parser("read", help="lê últimos registros")
    r.add_argument("--table", default="medicoes", choices=TABLES)
    r.add_argument("--last", type=int, default=3)

    m = sub.add_parser("add-medicao")
    m.add_argument("--data", required=True)
    m.add_argument("--peso", type=float)
    m.add_argument("--bf-min", type=float)
    m.add_argument("--bf-max", type=float)
    m.add_argument("--cintura", type=float)
    m.add_argument("--quadril", type=float)
    m.add_argument("--braco", type=float)
    m.add_argument("--coxa", type=float)
    m.add_argument("--peitoral", type=float)
    m.add_argument("--notas")

    t = sub.add_parser("add-treino")
    t.add_argument("--data", required=True)
    t.add_argument("--exercicio", required=True)
    t.add_argument("--series", type=int)
    t.add_argument("--reps", type=int)
    t.add_argument("--carga", type=float)
    t.add_argument("--rpe", type=float)
    t.add_argument("--notas")

    c = sub.add_parser("add-cardio")
    c.add_argument("--data", required=True)
    c.add_argument("--modalidade", required=True)
    c.add_argument("--zona")
    c.add_argument("--duracao", type=float, help="duração em minutos")
    c.add_argument("--distancia", type=float, help="distância em km")
    c.add_argument("--fc-media", type=int)
    c.add_argument("--fc-max", type=int)
    c.add_argument("--potencia", type=float, help="potência média em watts")
    c.add_argument("--rpe", type=float)
    c.add_argument("--calorias", type=int)
    c.add_argument("--fonte", default="manual")
    c.add_argument("--external-id")
    c.add_argument("--notas")

    sn = sub.add_parser("add-sono")
    sn.add_argument("--data", required=True)
    sn.add_argument("--horas", type=float, help="duração do sono em horas (ex: 7.5)")
    sn.add_argument("--score", type=float, help="pontuação do sono (0-100)")
    sn.add_argument("--fc-repouso", type=int, help="FC de repouso (bpm)")
    sn.add_argument("--hrv", type=float, help="HRV em ms")
    sn.add_argument("--passos", type=int, help="contagem de passos")
    sn.add_argument("--estresse", type=int, help="nível de estresse (1-10)")
    sn.add_argument("--fonte", default="manual")
    sn.add_argument("--notas")

    f = sub.add_parser("add-foto")
    f.add_argument("--data", required=True)
    f.add_argument("--angulo", required=True, choices=["frontal", "lateral", "dorsal", "outro"])
    f.add_argument("--caminho", required=True)
    f.add_argument("--observacoes")

    pl = sub.add_parser("add-plano")
    pl.add_argument("--data-inicio", required=True)
    pl.add_argument("--data-fim")
    pl.add_argument("--objetivo")
    pl.add_argument("--caminho-md", required=True)
    pl.add_argument("--tdee", type=int)
    pl.add_argument("--kcal", type=int)
    pl.add_argument("--p", type=int, help="proteína g")
    pl.add_argument("--c", type=int, help="carbo g")
    pl.add_argument("--g", type=int, help="gordura g")

    args = p.parse_args()
    db_path = profile.db_path_for(args.perfil)
    with contextlib.closing(connect(db_path)) as conn:
        ensure_schema(conn)
        return _dispatch_cli(args, conn, db_path)


def _dispatch_cli(args: argparse.Namespace, conn: sqlite3.Connection, db_path: Path) -> int:

    if args.cmd == "init":
        print(f"schema aplicado em {db_path}")
        return 0

    if args.cmd == "read":
        _emit(read_last(conn, args.table, args.last))
        return 0

    if args.cmd == "add-medicao":
        rid = add_medicao(
            conn,
            data=args.data, peso_kg=args.peso,
            bf_estimado_min=args.bf_min, bf_estimado_max=args.bf_max,
            circ_cintura_cm=args.cintura, circ_quadril_cm=args.quadril,
            circ_braco_cm=args.braco, circ_coxa_cm=args.coxa,
            circ_peitoral_cm=args.peitoral, notas=args.notas,
        )
        print(rid)
        return 0

    if args.cmd == "add-treino":
        rid = add_treino(
            conn,
            data=args.data, exercicio=args.exercicio,
            series=args.series, reps=args.reps,
            carga_kg=args.carga, rpe=args.rpe, notas=args.notas,
        )
        print(rid)
        return 0

    if args.cmd == "add-cardio":
        rid = add_cardio(
            conn,
            data=args.data, modalidade=args.modalidade, zona=args.zona,
            duracao_min=args.duracao, distancia_km=args.distancia,
            fc_media_bpm=args.fc_media, fc_max_bpm=args.fc_max,
            potencia_w=args.potencia, rpe=args.rpe,
            calorias_kcal=args.calorias, fonte=args.fonte,
            external_id=args.external_id, notas=args.notas,
        )
        print(rid)
        return 0

    if args.cmd == "add-sono":
        rid = add_sono(
            conn,
            data=args.data, sono_horas=args.horas, sono_score=args.score,
            fc_repouso_bpm=args.fc_repouso, hrv_ms=args.hrv,
            passos=args.passos, estresse=args.estresse,
            fonte=args.fonte, notas=args.notas,
        )
        print(rid)
        return 0

    if args.cmd == "add-foto":
        rid = add_foto(
            conn, data=args.data, angulo=args.angulo,
            caminho=args.caminho, observacoes=args.observacoes,
        )
        print(rid)
        return 0

    if args.cmd == "add-plano":
        rid = add_plano(
            conn,
            data_inicio=args.data_inicio, data_fim=args.data_fim,
            objetivo=args.objetivo, caminho_md=args.caminho_md,
            tdee_kcal=args.tdee, calorias_alvo=args.kcal,
            proteina_g=args.p, carbo_g=args.c, gordura_g=args.g,
        )
        print(rid)
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
