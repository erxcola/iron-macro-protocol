#!/usr/bin/env python3
"""Gerenciador de integrações e chaves de API por perfil.

Exemplos:
  api_config.py --perfil default list
  api_config.py --perfil joao set --provider hevy --key <CHAVE>
  api_config.py --perfil joao set --provider intervals_icu --key <CHAVE> --athlete-id i12345
  api_config.py --perfil maria set --provider strava --key <ACCESS_TOKEN>
  api_config.py --perfil maria set --provider custom --key <TOKEN> --base-url https://api.exemplo.com/v1 --workouts-path /activities
  api_config.py --perfil joao remove --provider strava
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import profile


def cmd_list(args: argparse.Namespace) -> int:
    perfil_name = args.perfil or "default"
    root = profile.resolve_root(args.perfil)
    integs = profile.load_integrations(args.perfil)
    print(f"Perfil: {perfil_name} ({root})")

    found = False
    for prov in profile.SUPPORTED_PROVIDERS:
        key = profile.load_api_key(prov, perfil=args.perfil, required=False)
        cfg = integs.get(prov, {})
        if key or cfg:
            found = True
            ativo = cfg.get("ativo", bool(key))
            extra_parts = []
            for k in ("athlete_id", "base_url", "workouts_path", "auth_header", "ultimo_sync"):
                if cfg.get(k):
                    extra_parts.append(f"{k}={cfg[k]}")
            extra_str = f" | {', '.join(extra_parts)}" if extra_parts else ""
            print(f"  - {prov}: ativo={ativo} | key={profile.mask_key(key)}{extra_str}")

    if not found:
        print("  (nenhuma integração configurada)")
    return 0


def cmd_set(args: argparse.Namespace) -> int:
    key = args.key
    if args.key_stdin:
        key = sys.stdin.read().strip()

    if key:
        kf = profile.save_api_key(args.provider, key, perfil=args.perfil)
        print(f"Chave salva em {kf} (perm 0600, {profile.mask_key(key)})")

    integs = profile.load_integrations(args.perfil)
    cfg = integs.setdefault(args.provider, {})
    cfg["ativo"] = True

    if args.athlete_id:
        cfg["athlete_id"] = args.athlete_id
    if args.base_url:
        cfg["base_url"] = args.base_url.rstrip("/")
    if args.workouts_path:
        cfg["workouts_path"] = args.workouts_path
    if args.auth_header:
        cfg["auth_header"] = args.auth_header
    if args.auth_prefix is not None:
        cfg["auth_prefix"] = args.auth_prefix

    cfg_path = profile.save_integrations(integs, perfil=args.perfil)
    profile.update_perfil_integration(args.provider, perfil=args.perfil, ativo=True)
    print(f"Configuração atualizada em {cfg_path}")
    return 0


def cmd_remove(args: argparse.Namespace) -> int:
    kf = profile.key_file_for(args.provider, args.perfil)
    if kf.exists():
        kf.unlink()
        print(f"Chave removida: {kf}")

    integs = profile.load_integrations(args.perfil)
    if args.provider in integs:
        del integs[args.provider]
        profile.save_integrations(integs, perfil=args.perfil)
        print(f"Integração '{args.provider}' removida de integrations.json")

    profile.update_perfil_integration(args.provider, perfil=args.perfil, ativo=False)
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Configura APIs e chaves por perfil")
    p.add_argument("--perfil", type=str, default=None, help="Nome do perfil (padrão: default)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Lista integrações do perfil (sem expor chaves)")

    s = sub.add_parser("set", help="Adiciona ou atualiza uma integração/API para o perfil")
    s.add_argument("--provider", required=True, choices=profile.SUPPORTED_PROVIDERS)
    s.add_argument("--key", type=str, help="API key ou Bearer token")
    s.add_argument("--key-stdin", action="store_true", help="Lê a chave via stdin (evita histórico do shell)")
    s.add_argument("--athlete-id", type=str, help="ID do atleta (ex: Intervals.icu; padrão: 0)")
    s.add_argument("--base-url", type=str, help="Base URL para provider 'custom'")
    s.add_argument("--workouts-path", type=str, help="Path de atividades para provider 'custom' (padrão: /workouts)")
    s.add_argument("--auth-header", type=str, help="Header de auth para 'custom' (padrão: Authorization)")
    s.add_argument("--auth-prefix", type=str, default=None, help="Prefixo do header para 'custom' (padrão: Bearer)")

    r = sub.add_parser("remove", help="Remove credencial e configuração de um provider")
    r.add_argument("--provider", required=True, choices=profile.SUPPORTED_PROVIDERS)

    args = p.parse_args()
    if args.cmd == "list":
        return cmd_list(args)
    if args.cmd == "set":
        return cmd_set(args)
    if args.cmd == "remove":
        return cmd_remove(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
