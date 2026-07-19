import os
import re

base_dir = r"c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc"
contrato_path = os.path.join(base_dir, "docs", "_canonico", "01-PAINEL-CONTRATO-VISUAL.html")
out_path = os.path.join(base_dir, "docs", "site", "LP_v4", "LP_v4_nimacao_30_programas", "demo-anim-improved.html")
auto_player_js_path = os.path.join(base_dir, "docs", "site", "LP_v4", "LP_v4_nimacao_30_programas", "auto-player-30.js")

# Literal backslash-n for JS template strings
BS_N = chr(92) + 'n'  # produces the two characters: \ and n

def run():
    with open(contrato_path, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Replace DEMO_STATE
    demo_state_repl = (
        "const DEMO_STATE = {\n"
        "  version: 1,\n"
        "  screen: 'lote',\n"
        "  folder: null,\n"
        "  programs: [],\n"
        "  edits: [],\n"
        "  selectedProgramIds: [],\n"
        "  summary: {},\n"
        "  modal: null\n"
        "};"
    )
    html = re.sub(r'const DEMO_STATE = \{.*?\};', demo_state_repl, html, flags=re.DOTALL)

    # 2. Replace GC with 30 programs containing G54
    gc_lines = ["const GC = {"]
    for i in range(1001, 1031):
        sep = "," if i < 1030 else ""
        n = BS_N
        prog_content = (
            f"O{i} (PROG_{i}){n}"
            f"G17 G20 G90 G94{n}"
            f"G28 G91 Z0.{n}"
            f"T01 M06{n}"
            f"G0 G90 G54 X1.25 Y-0.75{n}"
            f"G43 H01 Z0.1{n}"
            f"S2500 F15.{n}"
            f"M03{n}"
            f"G98 G81 Z-0.75 R0.1 F15.{n}"
            f"G80{n}"
            f"G28 G91 Z0.{n}"
            f"M09{n}"
            f"M30"
        )
        gc_lines.append(f"  O{i}:`{prog_content}`{sep}")
    gc_lines.append("};")
    gc_block = "\n".join(gc_lines)

    # Use string.replace instead of re.sub to avoid backslash interpretation
    # Find the original GC block boundaries
    gc_start = html.find('const GC = {')
    gc_end = html.find('};', gc_start) + 2  # include the };
    if gc_start == -1 or gc_end == 1:
        print("ERROR: Could not find GC block in contrato")
        return
    html = html[:gc_start] + gc_block + html[gc_end:]

    # 3. Add auto-player script before </body>
    if os.path.exists(auto_player_js_path):
        with open(auto_player_js_path, 'r', encoding='utf-8') as f:
            auto_player = f.read()
    else:
        auto_player = "console.log('Auto player script not found');"

    script_tag = '\n<script id="auto-player">\n' + auto_player + '\n</script>\n</body>'
    html = html.replace('</body>', script_tag)

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Build successful.")

if __name__ == '__main__':
    run()
