# -*- coding: utf-8 -*-
"""Monta demo-video01.html: o contrato visual REAL + fixture de 30 programas
+ a logo oficial em data-URI + o motor auto-player.js.
NUNCA edita o contrato original nem o HTML gerado (este script é a fonte).

Fixture: todos os 30 programas contêm G54, T1 M06, S1500 e M09 — assim qualquer
subconjunto que receba as 4 edições do roteiro fica SEM aviso âmbar (caminho feliz).

Rodar: flownc/.venv/Scripts/python.exe docs/site/LP_v4/VIDEO-01/build.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
SRC = os.path.join(ROOT, "docs", "_canonico", "01-PAINEL-CONTRATO-VISUAL.html")
JS = os.path.join(HERE, "auto-player.js")
LOGO_B64 = os.path.join(ROOT, "docs", "logo", "logo_flownc.b64.txt")
OUT = os.path.join(HERE, "demo-video01.html")

N = 30  # O2500..O2529

EMPTY_STATE = """{
  version: 1,
  screen: 'lote',
  folder: null,
  programs: [],
  edits: [],
  selectedProgramIds: [],
  summary: {},
  modal: null
}"""


def build_gc():
    bs_n = chr(92) + "n"  # os dois caracteres \ e n (quebra de linha em template JS)
    rows = []
    for i in range(N):
        pid = f"O{2500 + i}"
        body = (
            f"{pid} (PECA_{i + 1}){bs_n}"
            f"G21 G90{bs_n}T1 M06{bs_n}"
            f"G54 G00 X{i * 10} Y{i * 10} S1500 M03{bs_n}"
            f"G43 H1 Z10{bs_n}G01 Z-5 F200{bs_n}M09{bs_n}M30"
        )
        rows.append(f"  {pid}:`{body}`")
    return "{\n" + ",\n".join(rows) + "\n}"


def build_folder():
    rows = []
    for i in range(N):
        pid = f"O{2500 + i}"
        day = 20 - i // 2
        hour = 14 - (i % 2)
        minute = (37 * (i + 1)) % 60
        size = f"{1.2 + (i % 15) * 0.1:.1f}".replace(".", ",")
        rows.append(f"  {{id:'{pid}',mod:'{day:02d}/06 {hour:02d}:{minute:02d}',size:'{size} KB'}}")
    return "{path:'C:\\\\CNC\\\\FUROS\\\\', programs:[\n" + ",\n".join(rows) + "\n]}"


def find_balanced(s, i):
    depth = 0
    instr = False
    q = None
    esc = False
    while i < len(s):
        c = s[i]
        if esc:
            esc = False
        elif c == "\\":
            esc = True
        elif c in "'\"`":
            if not instr:
                instr, q = True, c
            elif q == c:
                instr = False
        elif not instr:
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return i
        i += 1
    return -1


def replace_block(s, marker, repl):
    p = s.find(marker)
    if p == -1:
        raise ValueError(f"marcador ausente: {marker}")
    a = s.find("{", p)
    b = find_balanced(s, a)
    return s[:a] + repl + s[b + 1:]


def main():
    with open(SRC, encoding="utf-8") as f:
        html = f.read()
    html = replace_block(html, "const DEMO_STATE = {", EMPTY_STATE)
    html = replace_block(html, "const GC = {", build_gc())
    html = replace_block(html, "const FOLDER = {", build_folder())
    with open(JS, encoding="utf-8") as f:
        js = f.read()
    # Logo OFICIAL embutida como data-URI (docs/logo/) — o vídeo não depende de
    # arquivo externo e a marca nunca é redesenhada em CSS (regra do manual).
    with open(LOGO_B64, encoding="utf-8") as f:
        logo = f.read().strip()
    inject = (
        f"<script>window.__FLOWNC_LOGO__={json.dumps(logo)};</script>\n"
        f'<script id="auto-player">\n{js}\n</script>\n</body>'
    )
    html = html.replace("</body>", inject)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"OK -> {OUT}  (logo {len(logo) // 1024} KB embutida)")


if __name__ == "__main__":
    main()
