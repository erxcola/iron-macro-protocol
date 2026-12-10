#!/usr/bin/env python3
"""Publica um diet.json no container do IronMacro via SSH, com backup e verificação.

  publicar_dieta.py --perfil fulano --arquivo diet.json --ssh usuario@host
  (ou NUTRI_APP_SSH=usuario@host)

Passos: scp para /tmp do host → backup do diet.json atual dentro do container →
docker cp → confere o sha256 do arquivo no container. --dry-run só mostra os comandos.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shlex
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def comandos(perfil: str, arquivo: Path, ssh: str, container: str, base: str) -> list[list[str]]:
    tmp = f"/tmp/diet-{perfil}.json"
    destino = f"{base.rstrip('/')}/{perfil}/diet.json"
    backup = f"{base.rstrip('/')}/{perfil}/diet.backup-{datetime.now():%Y%m%d-%H%M%S}.json"
    q = shlex.quote
    return [
        ["scp", "-q", str(arquivo), f"{ssh}:{tmp}"],
        ["ssh", ssh, f"docker exec {q(container)} sh -c {q(f'[ ! -f {destino} ] || cp {destino} {backup}')}"],
        ["ssh", ssh, f"docker cp {q(tmp)} {q(container)}:{q(destino)} && rm -f {q(tmp)}"],
        ["ssh", ssh, f"docker exec {q(container)} sha256sum {q(destino)}"],
    ]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--perfil", required=True)
    ap.add_argument("--arquivo", type=Path, required=True, help="diet.json gerado por gerar_dieta.py --saida")
    ap.add_argument("--ssh", default=os.environ.get("NUTRI_APP_SSH"), help="usuario@host (ou NUTRI_APP_SSH)")
    ap.add_argument("--container", default=os.environ.get("NUTRI_APP_CONTAINER", "iron-macro-app"))
    ap.add_argument("--base", default="/app/data/profiles", help="pasta dos perfis dentro do container")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if not a.ssh:
        print("erro: informe --ssh usuario@host ou NUTRI_APP_SSH", file=sys.stderr)
        return 2
    if "/" in a.perfil or a.perfil.startswith("."):
        print("erro: nome de perfil inválido", file=sys.stderr)
        return 2
    dados = a.arquivo.read_bytes()
    json.loads(dados)  # não publica arquivo quebrado
    cmds = comandos(a.perfil, a.arquivo, a.ssh, a.container, a.base)
    if a.dry_run:
        print("\n".join(shlex.join(c) for c in cmds))
        return 0
    for c in cmds[:-1]:
        subprocess.run(c, check=True)
    saida = subprocess.run(cmds[-1], check=True, capture_output=True, text=True).stdout.split()
    ok = bool(saida) and saida[0] == hashlib.sha256(dados).hexdigest()
    print("publicado e verificado" if ok else f"ATENÇÃO: hash diferente no container ({saida[:1]})")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
