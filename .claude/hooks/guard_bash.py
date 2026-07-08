#!/usr/bin/env python
"""PreToolUse guard para comandos Bash — rede de seguranca.

Bloqueia apenas comandos comprovadamente catastroficos que nunca aparecem no
fluxo normal do FlowNC. Exit 2 = bloqueia e devolve o motivo ao modelo.
Projetado para NAO dar falso-positivo: um 'rm -rf build/' normal passa; so
barra quando o alvo e a raiz do disco, o home, o diretorio atual ou um curinga.
"""
import json
import re
import sys

# rm recursivo+forcado (flags r e f em qualquer ordem) mirando alvo catastrofico.
RM_FLAGS = r"rm\s+(?:-\w*\s+)*-\w*(?:rf|fr)\w*\s+"
RM_TARGET = r"(?:/|~|\.|\*|\$HOME|\$\{HOME\})\s*(?:$|[;&|])"
RM_DANGER = re.compile(RM_FLAGS + RM_TARGET)

# push forcado na master/main.
PUSH_FORCE = re.compile(
    r"git\s+push\b(?=.*(?:--force\b|--force-with-lease\b|\s-f\b))(?=.*\b(?:master|main)\b)"
)


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0  # sem payload valido, nao atrapalha
    cmd = (payload.get("tool_input") or {}).get("command", "")
    if RM_DANGER.search(cmd):
        print("BLOQUEADO: rm -rf mirando raiz/home/curinga — apague manualmente se for a intencao.", file=sys.stderr)
        return 2
    if PUSH_FORCE.search(cmd):
        print("BLOQUEADO: push forcado na master/main — proibido pela regra do projeto.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
