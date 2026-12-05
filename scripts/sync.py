#!/usr/bin/env python3
"""Sync unificado multi-perfil e multi-API (força + cardio) para o SQLite local.

Providers suportados:
  - hevy:          Hevy Pro API v1 (força + sets de cardio)
  - intervals_icu: Intervals.icu API v1 (cardio/endurance com FC, zonas, potência)
  - strava:        Strava API v3 (corrida, bike, natação, caminhada, etc.)
  - custom:        Endpoint REST JSON configurável por perfil em integrations.json

Exemplos:
  sync.py                                  # sincroniza todas as APIs ativas do perfil default
  sync.py --perfil joao                    # sincroniza todas as APIs ativas do perfil joao
  sync.py --perfil joao --provider strava  # sincroniza apenas Strava do perfil joao
  sync.py --desde 2026-10-01 --dry-run
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).parent))
import db
import hevy_push
import hevy_sync
import profile


def _http_json(url: str, headers: dict[str, str]) -> dict | list:
    req = urllib.request.Request(url, headers={"accept": "application/json", "user-agent": "nutri-personal-sync/2.0", **headers})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", errors="replace")[:400]
        raise SystemExit(f"erro HTTP {e.code} em {url}: {msg}")
    except urllib.error.URLError as e:
        raise SystemExit(f"erro de rede em {url}: {e.reason}")


def _cardio_exists(conn, fonte: str, external_id: str | None, data_iso: str, modalidade: str, duracao_min: float | None) -> bool:
    if external_id:
        row = conn.execute(
            "SELECT 1 FROM cardio_executado WHERE fonte = ? AND external_id = ? LIMIT 1",
            (fonte, external_id),
        ).fetchone()
        if row:
            return True
    row = conn.execute(
        """
        SELECT 1 FROM cardio_executado
        WHERE data = ? AND modalidade = ? AND fonte = ?
          AND IFNULL(ROUND(duracao_min, 2), -1) = IFNULL(ROUND(?, 2), -1)
        LIMIT 1
        """,
        (data_iso, modalidade, fonte, duracao_min),
    ).fetchone()
    return row is not None


def _sync_intervals_icu(perfil: str | None, desde: date | None, dry_run: bool) -> tuple[int, int]:
    api_key = profile.load_api_key("intervals_icu", perfil=perfil, env_var="INTERVALS_API_KEY", required=True)
    integs = profile.load_integrations(perfil)
    athlete_id = integs.get("intervals_icu", {}).get("athlete_id") or "0"
    oldest = (desde or (date.today() - timedelta(days=30))).isoformat()
    newest = date.today().isoformat()

    token = base64.b64encode(f"API_KEY:{api_key}".encode("utf-8")).decode("ascii")
    url = f"https://intervals.icu/api/v1/athlete/{athlete_id}/activities?{urlencode({'oldest': oldest, 'newest': newest})}"
    activities = _http_json(url, {"Authorization": f"Basic {token}"})
    if not isinstance(activities, list):
        activities = []

    conn = db.connect(profile.db_path_for(perfil))
    db.ensure_schema(conn)
    inseridos, pulados = 0, 0

    for act in activities:
        start_raw = act.get("start_date_local") or act.get("start_date") or ""
        data_iso = start_raw[:10] if len(start_raw) >= 10 else None
        if not data_iso:
            continue
        ext_id = str(act.get("id") or "") or None
        modalidade = act.get("type") or "Cardio"
        moving = act.get("moving_time") or act.get("elapsed_time")
        dur_min = round(float(moving) / 60.0, 2) if moving is not None else None
        dist_m = act.get("distance")
        dist_km = round(float(dist_m) / 1000.0, 3) if dist_m is not None else None

        if _cardio_exists(conn, "intervals_icu", ext_id, data_iso, modalidade, dur_min):
            pulados += 1
            continue

        row = {
            "data": data_iso,
            "modalidade": modalidade,
            "zona": None,
            "duracao_min": dur_min,
            "distancia_km": dist_km,
            "fc_media_bpm": int(act["average_heartrate"]) if act.get("average_heartrate") else None,
            "fc_max_bpm": int(act["max_heartrate"]) if act.get("max_heartrate") else None,
            "potencia_w": float(act["icu_average_watts"]) if act.get("icu_average_watts") else None,
            "rpe": float(act["icu_rpe"]) if act.get("icu_rpe") is not None else None,
            "calorias_kcal": int(act["calories"]) if act.get("calories") else None,
            "fonte": "intervals_icu",
            "external_id": ext_id,
            "notas": act.get("name"),
        }
        if dry_run:
            print(f"[dry-intervals] {row['data']} {row['modalidade']} {row['duracao_min']}min {row['distancia_km']}km FC={row['fc_media_bpm']}")
        else:
            db.add_cardio(conn, **row)
        inseridos += 1

    conn.close()
    if not dry_run:
        profile.update_perfil_integration("intervals_icu", perfil=perfil, ativo=True, ultimo_sync=datetime.now().isoformat(timespec="seconds"))
    return inseridos, pulados


def _sync_strava(perfil: str | None, desde: date | None, paginas: int, dry_run: bool) -> tuple[int, int]:
    token = profile.load_api_key("strava", perfil=perfil, env_var="STRAVA_ACCESS_TOKEN", required=True)
    conn = db.connect(profile.db_path_for(perfil))
    db.ensure_schema(conn)
    inseridos, pulados = 0, 0

    params_base: dict[str, int] = {"per_page": 30}
    if desde:
        params_base["after"] = int(datetime.combine(desde, datetime.min.time()).timestamp())

    for page in range(1, paginas + 1):
        params = {**params_base, "page": page}
        url = f"https://www.strava.com/api/v3/athlete/activities?{urlencode(params)}"
        activities = _http_json(url, {"Authorization": f"Bearer {token}"})
        if not isinstance(activities, list) or not activities:
            break

        for act in activities:
            start_raw = act.get("start_date_local") or act.get("start_date") or ""
            data_iso = start_raw[:10] if len(start_raw) >= 10 else None
            if not data_iso:
                continue
            ext_id = str(act.get("id") or "") or None
            modalidade = act.get("sport_type") or act.get("type") or "Cardio"
            moving = act.get("moving_time") or act.get("elapsed_time")
            dur_min = round(float(moving) / 60.0, 2) if moving is not None else None
            dist_m = act.get("distance")
            dist_km = round(float(dist_m) / 1000.0, 3) if dist_m is not None else None

            if _cardio_exists(conn, "strava", ext_id, data_iso, modalidade, dur_min):
                pulados += 1
                continue

            row = {
                "data": data_iso,
                "modalidade": modalidade,
                "zona": None,
                "duracao_min": dur_min,
                "distancia_km": dist_km,
                "fc_media_bpm": int(act["average_heartrate"]) if act.get("average_heartrate") else None,
                "fc_max_bpm": int(act["max_heartrate"]) if act.get("max_heartrate") else None,
                "potencia_w": float(act["average_watts"]) if act.get("average_watts") else None,
                "rpe": float(act["perceived_exertion"]) if act.get("perceived_exertion") is not None else None,
                "calorias_kcal": int(act["kilojoules"]) if act.get("kilojoules") else None,
                "fonte": "strava",
                "external_id": ext_id,
                "notas": act.get("name"),
            }
            if dry_run:
                print(f"[dry-strava] {row['data']} {row['modalidade']} {row['duracao_min']}min {row['distancia_km']}km FC={row['fc_media_bpm']}")
            else:
                db.add_cardio(conn, **row)
            inseridos += 1

    conn.close()
    if not dry_run:
        profile.update_perfil_integration("strava", perfil=perfil, ativo=True, ultimo_sync=datetime.now().isoformat(timespec="seconds"))
    return inseridos, pulados


def _sync_custom(perfil: str | None, desde: date | None, dry_run: bool) -> tuple[int, int]:
    integs = profile.load_integrations(perfil)
    cfg = integs.get("custom", {})
    base_url = cfg.get("base_url")
    if not base_url:
        raise SystemExit("erro: provider 'custom' requer --base-url configurado via api_config.py.")
    workouts_path = cfg.get("workouts_path", "/workouts")
    auth_header = cfg.get("auth_header", "Authorization")
    auth_prefix = cfg.get("auth_prefix", "Bearer")
    key = profile.load_api_key("custom", perfil=perfil, required=False)

    headers: dict[str, str] = {}
    if key:
        headers[auth_header] = f"{auth_prefix} {key}".strip() if auth_prefix else key

    url = f"{base_url.rstrip('/')}/{workouts_path.lstrip('/')}"
    payload = _http_json(url, headers)
    items = payload if isinstance(payload, list) else (payload.get("activities") or payload.get("workouts") or payload.get("data") or [])

    conn = db.connect(profile.db_path_for(perfil))
    db.ensure_schema(conn)
    inseridos, pulados = 0, 0

    for item in items:
        data_iso = (item.get("data") or item.get("date") or item.get("start_date") or "")[:10]
        if not data_iso:
            continue
        if desde and data_iso < desde.isoformat():
            continue
        ext_id = str(item.get("id") or "") or None
        modalidade = item.get("modalidade") or item.get("type") or item.get("sport") or "Cardio"
        dur_min = item.get("duracao_min") or item.get("duration_min")
        if dur_min is None and item.get("duration_seconds") is not None:
            dur_min = round(float(item["duration_seconds"]) / 60.0, 2)
        dist_km = item.get("distancia_km") or item.get("distance_km")

        if _cardio_exists(conn, "custom", ext_id, data_iso, modalidade, dur_min):
            pulados += 1
            continue

        row = {
            "data": data_iso,
            "modalidade": modalidade,
            "zona": item.get("zona") or item.get("zone"),
            "duracao_min": float(dur_min) if dur_min is not None else None,
            "distancia_km": float(dist_km) if dist_km is not None else None,
            "fc_media_bpm": item.get("fc_media_bpm") or item.get("avg_hr"),
            "fc_max_bpm": item.get("fc_max_bpm") or item.get("max_hr"),
            "potencia_w": item.get("potencia_w") or item.get("avg_watts"),
            "rpe": item.get("rpe"),
            "calorias_kcal": item.get("calorias_kcal") or item.get("calories"),
            "fonte": "custom",
            "external_id": ext_id,
            "notas": item.get("notas") or item.get("notes") or item.get("name"),
        }
        if dry_run:
            print(f"[dry-custom] {row['data']} {row['modalidade']} {row['duracao_min']}min")
        else:
            db.add_cardio(conn, **row)
        inseridos += 1

    conn.close()
    if not dry_run:
        profile.update_perfil_integration("custom", perfil=perfil, ativo=True, ultimo_sync=datetime.now().isoformat(timespec="seconds"))
    return inseridos, pulados


def _detect_active_providers(perfil: str | None) -> list[str]:
    integs = profile.load_integrations(perfil)
    active: list[str] = []
    for prov in profile.SUPPORTED_PROVIDERS:
        cfg = integs.get(prov, {})
        has_key = profile.load_api_key(
            prov,
            perfil=perfil,
            env_var="HEVY_API_KEY" if prov == "hevy" else None,
            required=False,
        ) is not None
        if cfg.get("ativo") or has_key:
            active.append(prov)
    return active


def main() -> int:
    p = argparse.ArgumentParser(description="Sync multi-perfil e multi-API → SQLite local")
    p.add_argument("--perfil", type=str, default=None, help="Nome do perfil (padrão: default)")
    p.add_argument("--provider", choices=profile.SUPPORTED_PROVIDERS, help="Sincroniza apenas um provider específico")
    p.add_argument("--paginas", type=int, default=1, help="Páginas para APIs paginadas (Hevy/Strava)")
    p.add_argument("--desde", type=lambda s: datetime.strptime(s, "%Y-%m-%d").date(), help="Data inicial (YYYY-MM-DD)")
    p.add_argument("--push-hevy", action="store_true", help="Após sincronizar, envia cardios novos para o perfil no Hevy (POST /v1/workouts)")
    p.add_argument("--dry-run", action="store_true", help="Mostra sem gravar no banco")
    args = p.parse_args()

    providers = [args.provider] if args.provider else _detect_active_providers(args.perfil)
    if not providers:
        prof = args.perfil or "default"
        print(f"Nenhum provider configurado para o perfil '{prof}'. Use scripts/api_config.py --perfil {prof} set ...")
        return 1

    total_ins, total_pul = 0, 0
    for prov in providers:
        if prov == "hevy":
            ins, pul = hevy_sync.sincronizar(args.paginas, args.desde, args.dry_run, perfil=args.perfil)
        elif prov == "intervals_icu":
            ins, pul = _sync_intervals_icu(args.perfil, args.desde, args.dry_run)
        elif prov == "strava":
            ins, pul = _sync_strava(args.perfil, args.desde, args.paginas, args.dry_run)
        elif prov == "custom":
            ins, pul = _sync_custom(args.perfil, args.desde, args.dry_run)
        else:
            continue
        print(f"[{prov}] {'simularia' if args.dry_run else 'inseridos'}: {ins} | pulados: {pul}")
        total_ins += ins
        total_pul += pul

    print(f"Total ({args.perfil or 'default'}): {total_ins} novos | {total_pul} pulados")

    if args.push_hevy:
        desde_str = args.desde.isoformat() if args.desde else None
        enviados, _ = hevy_push.push_cardio_from_db(
            perfil=args.perfil,
            desde=desde_str,
            dry_run=args.dry_run,
        )
        acao = "simularia enviar" if args.dry_run else "enviados"
        print(f"[hevy-push-cardio] {acao}: {enviados} treinos")

    return 0


if __name__ == "__main__":
    sys.exit(main())
