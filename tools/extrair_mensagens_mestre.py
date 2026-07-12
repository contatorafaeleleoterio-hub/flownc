"""Extrai as mensagens reais do Mestre dos transcripts locais do Claude Code.

Uso:
    python tools/extrair_mensagens_mestre.py --n 20
    python tools/extrair_mensagens_mestre.py --desde 2026-07-03
    python tools/extrair_mensagens_mestre.py --n 20 --so-atrito

Companheiro do PROTOCOLO-AUDITORIA-PADROES (docs/operacional/). Filtra type=user,
descarta tool_result e blocos de sistema (<system-reminder>, <command-*>), e imprime
só o que o Mestre digitou/ditou. --so-atrito pré-filtra sinais de correção pra economizar tokens.
"""
from __future__ import annotations
import argparse
import glob
import json
import os
import sys
from datetime import datetime

# Transcripts deste projeto (um .jsonl por sessão).
TRANSCRIPTS_DIR = os.path.expanduser(
    "~/.claude/projects/"
    "C--Users-USUARIO-Desktop-Projetos-Sistema-verificador-codigos-cnc"
)

# Sinais de correção/atrito — usados por --so-atrito.
SINAIS_ATRITO = [
    "de novo", "já pedi", "ja pedi", "já falei", "ja falei", "não é isso",
    "nao e isso", "não era", "nao era", "errado", "não faça", "nao faca",
    "não precisa", "nao precisa", "outra vez", "repetindo", "de novo não",
    "você perdeu", "voce perdeu", "sumiu", "não some", "regrediu", "voltou a",
    "eu não pedi", "eu nao pedi", "pare de", "não quero", "nao quero",
]


def _texto_do_usuario(obj: dict) -> str | None:
    """Devolve o texto real do Mestre, ou None se for tool_result/sistema/vazio."""
    if obj.get("type") != "user":
        return None
    conteudo = obj.get("message", {}).get("content")
    if isinstance(conteudo, str):
        texto = conteudo
    elif isinstance(conteudo, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in conteudo):
            return None
        texto = " ".join(
            b.get("text", "") for b in conteudo
            if isinstance(b, dict) and b.get("type") == "text"
        )
    else:
        return None
    texto = texto.strip()
    if not texto or texto.startswith("<"):  # <system-reminder>, <command-name> etc.
        return None
    return texto


def _sessoes(dir_: str) -> list[str]:
    return sorted(glob.glob(os.path.join(dir_, "*.jsonl")), key=os.path.getmtime)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=20, help="últimas N sessões (default 20)")
    ap.add_argument("--desde", type=str, default=None, help="data AAAA-MM-DD; ignora --n")
    ap.add_argument("--so-atrito", action="store_true", help="só mensagens com sinal de correção")
    ap.add_argument("--dir", type=str, default=TRANSCRIPTS_DIR)
    args = ap.parse_args()

    sessoes = _sessoes(args.dir)
    if not sessoes:
        print(f"Nenhum .jsonl em {args.dir}", file=sys.stderr)
        return 1

    if args.desde:
        limite = datetime.strptime(args.desde, "%Y-%m-%d").timestamp()
        sessoes = [s for s in sessoes if os.path.getmtime(s) >= limite]
    else:
        sessoes = sessoes[-args.n:]

    total = 0
    for caminho in sessoes:
        data = datetime.fromtimestamp(os.path.getmtime(caminho)).strftime("%Y-%m-%d %H:%M")
        cabecalho_impresso = False
        for linha in open(caminho, encoding="utf-8"):
            try:
                obj = json.loads(linha)
            except json.JSONDecodeError:
                continue
            texto = _texto_do_usuario(obj)
            if texto is None:
                continue
            if args.so_atrito and not any(s in texto.lower() for s in SINAIS_ATRITO):
                continue
            if not cabecalho_impresso:
                print(f"\n=== {data} | {os.path.basename(caminho)} ===")
                cabecalho_impresso = True
            print(f"- {texto}")
            total += 1

    print(f"\n[{total} mensagens do Mestre em {len(sessoes)} sessões]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
