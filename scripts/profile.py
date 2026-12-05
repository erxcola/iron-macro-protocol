#!/usr/bin/env python3
"""Resolução de diretórios, credenciais e configurações de API por perfil.

Cada perfil vive isolado em:
  - default: ~/.nutri-personal/
  - <nome>:  ~/.nutri-personal/profiles/<nome>/

Credenciais nunca são logadas nem impressas em claro.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

BASE_ROOT = Path.home() / ".nutri-personal"

SUPPORTED_PROVIDERS = ("hevy", "intervals_icu", "strava", "custom")


def resolve_root(perfil: str | None = None) -> Path:
    if not perfil or perfil.strip() in ("", "default"):
        return BASE_ROOT
    safe = "".join(c for c in perfil.strip() if c.isalnum() or c in ("-", "_"))
    if not safe:
        raise SystemExit("Nome de perfil inválido.")
    return BASE_ROOT / "profiles" / safe


def db_path_for(perfil: str | None = None) -> Path:
    return resolve_root(perfil) / "progress.sqlite"


def perfil_json_path(perfil: str | None = None) -> Path:
    return resolve_root(perfil) / "perfil.json"


def integrations_path(perfil: str | None = None) -> Path:
    return resolve_root(perfil) / "integrations.json"


def keys_dir(perfil: str | None = None) -> Path:
    return resolve_root(perfil) / "keys"


def key_file_for(provider: str, perfil: str | None = None) -> Path:
    return keys_dir(perfil) / f"{provider}.key"


def load_integrations(perfil: str | None = None) -> dict:
    p = integrations_path(perfil)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def save_integrations(data: dict, perfil: str | None = None) -> Path:
    p = integrations_path(perfil)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    try:
        os.chmod(p, 0o600)
    except OSError:
        pass
    return p


def load_api_key(
    provider: str,
    perfil: str | None = None,
    env_var: str | None = None,
    required: bool = True,
) -> str | None:
    """Resolve a chave/token de um provider para o perfil informado.

    Ordem de precedência:
      1. <profile_root>/keys/<provider>.key
      2. <profile_root>/<provider>.key (legado, ex: ~/.nutri-personal/hevy.key)
      3. Variável de ambiente específica do perfil: NUTRI_<PERFIL>_<PROVIDER>_KEY
      4. Variável de ambiente padrão (apenas se perfil for default/None, ou fallback)
    """
    root = resolve_root(perfil)

    kf = key_file_for(provider, perfil)
    if kf.exists():
        val = kf.read_text(encoding="utf-8").strip()
        if val:
            return val

    legacy_kf = root / f"{provider}.key"
    if legacy_kf.exists():
        val = legacy_kf.read_text(encoding="utf-8").strip()
        if val:
            return val

    if perfil and perfil.strip() not in ("", "default"):
        safe_p = "".join(c if c.isalnum() else "_" for c in perfil.strip()).upper()
        safe_prov = provider.upper()
        scoped_env = os.environ.get(f"NUTRI_{safe_p}_{safe_prov}_KEY")
        if scoped_env:
            return scoped_env.strip()
    elif env_var:
        val = os.environ.get(env_var)
        if val:
            return val.strip()

    if required:
        prof_label = perfil or "default"
        raise SystemExit(
            f"erro: credencial '{provider}' não encontrada para o perfil '{prof_label}'. "
            f"Configure com: python3 scripts/api_config.py --perfil {prof_label} set --provider {provider} --key <CHAVE>"
        )
    return None


def save_api_key(provider: str, key: str, perfil: str | None = None) -> Path:
    kdir = keys_dir(perfil)
    kdir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(kdir, 0o700)
    except OSError:
        pass
    kf = key_file_for(provider, perfil)
    kf.write_text(key.strip() + "\n", encoding="utf-8")
    try:
        os.chmod(kf, 0o600)
    except OSError:
        pass
    return kf


def mask_key(key: str | None) -> str:
    if not key:
        return "(não configurada)"
    if len(key) <= 6:
        return "****"
    return f"****{key[-4:]}"


def update_perfil_integration(
    provider: str,
    perfil: str | None = None,
    ativo: bool = True,
    ultimo_sync: str | None = None,
    extra: dict | None = None,
) -> None:
    p = perfil_json_path(perfil)
    if not p.exists():
        return
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        integ = data.setdefault("integracoes", {}).setdefault(provider, {})
        integ["ativo"] = ativo
        if ultimo_sync is not None:
            integ["ultimo_sync"] = ultimo_sync
        if extra:
            integ.update(extra)
        p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except (json.JSONDecodeError, OSError):
        pass
