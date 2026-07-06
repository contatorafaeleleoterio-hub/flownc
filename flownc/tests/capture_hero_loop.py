"""Gera o vídeo HERO-01b: loop de 4-6s do fluxo real em tema claro.
Importa os arquivos, digita M08 -> M07, adiciona à fila, os chips brotam e o botão Executar acende.
Usa frame-by-frame grab + ffmpeg para compilar o MP4 e WebM.
"""
from __future__ import annotations

import json
import os
import sys
import shutil
import subprocess
from pathlib import Path

# Configura a flag do chromium para evitar telas em branco na captura
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--disable-gpu"

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

FLOWNC = Path(__file__).resolve().parents[1]
REPO = FLOWNC.parent
if str(FLOWNC) not in sys.path:
    sys.path.insert(0, str(FLOWNC))
sys.path.insert(0, str(FLOWNC / "tests"))

from PySide6.QtWidgets import QApplication  # noqa: E402
from PySide6.QtCore import QTimer  # noqa: E402

import ui.web_bridge as web_bridge  # noqa: E402
from qa_agent_test import Harness  # noqa: E402

# Diretórios
FRAMES_DIR = REPO / "screenshots" / "_hero_frames"
OUT_DIR = REPO / "site" / "v2" / "assets" / "img"
FRAMES_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Dados encenados
GCODE = """%
{oname} ({desc})
N10 G17 G21 G40 G49 G80 G90
N20 G54
N30 T01 M06 (FRESA TOPO D12)
N40 S2500 M03
N50 G43 H01 Z50.
N60 M08
N70 G00 X-15. Y-15.
N80 G01 Z-2.5 F180.
N90 G01 X120.5 Y-80.0 F450.
N100 G02 X135.0 Y-65.5 R14.5
N110 G01 Y40.0
N120 G01 X-15.
N130 G00 Z50. M09
N140 M05
N150 G28 G91 Z0.
N160 M30
%
"""

DESCS = ["TAMPA-MOLDE-01", "TAMPA-MOLDE-02", "EIXO-PINHAO-OP1", "EIXO-PINHAO-OP2",
         "FLANGE-BOMBA", "SUPORTE-MANCAL", "GUIA-LINEAR-OP1", "CARCACA-REDUTOR"]

def make_folder(tmp: Path, n: int = 8) -> Path:
    if tmp.exists():
        shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True, exist_ok=True)
    for i in range(n):
        nm = f"O{2583 + i}"
        (tmp / f"{nm}.nc").write_text(
            GCODE.format(oname=nm, desc=DESCS[i % len(DESCS)]), encoding="utf-8")
    return tmp

# JS para controlar o cursor de marketing
CURSOR_JS = """
(function(){
  var c=document.getElementById('__mkt_cursor');
  if(!c){
    c=document.createElement('div');
    c.id='__mkt_cursor';
    c.style.cssText='position:fixed;z-index:99999;width:24px;height:24px;pointer-events:none;display:none;';
    c.innerHTML='<svg viewBox=\"0 0 24 24\" width=\"24\" height=\"24\">'
      +'<path d=\"M5 2l14 12-6.5 0.8L16 21l-3 1.3-3.4-6.4L5 20z\" fill=\"#E85D04\" stroke=\"#ffffff\" stroke-width=\"1.8\"/></svg>';
    document.body.appendChild(c);
  }
  return true;
})()
"""

SET_CURSOR_POS_JS = """
(function(){
  var c=document.getElementById('__mkt_cursor');
  if(c){
    c.style.left=%X%+'px';
    c.style.top=%Y%+'px';
    c.style.display='block';
    return true;
  }
  return false;
})()
"""

def init_cursor(h: Harness):
    h.js(CURSOR_JS)

def set_cursor_pos(h: Harness, x: float, y: float):
    h.js(SET_CURSOR_POS_JS.replace("%X%", str(int(x))).replace("%Y%", str(int(y))))

def get_element_center(h: Harness, selector: str) -> tuple[float, float] | None:
    res = h.js(f"""
    (function(){{
        var el = document.querySelector({json.dumps(selector)});
        if(!el) return null;
        var r = el.getBoundingClientRect();
        return [r.left + r.width / 2, r.top + r.height / 2];
    }})()
    """)
    if res and len(res) == 2:
        return (res[0], res[1])
    return None

class FrameCapturer:
    def __init__(self, h: Harness, out_dir: Path):
        self.h = h
        self.out_dir = out_dir
        self.frame_idx = 0
        
    def capture(self, times: int = 1):
        self.h._sleep(30)
        img = self.h.win.view.grab()
        for _ in range(times):
            p = self.out_dir / f"frame_{self.frame_idx:04d}.png"
            img.save(str(p))
            self.frame_idx += 1

def move_cursor_smoothly(h: Harness, capturer: FrameCapturer, start_pos: tuple[float, float], end_pos: tuple[float, float], steps: int = 12):
    for step in range(steps):
        t = step / (steps - 1)
        # Easing quadrático (in-out)
        t_ease = 2 * t * t if t < 0.5 else 1 - 2 * (1 - t) * (1 - t)
        x = start_pos[0] + (end_pos[0] - start_pos[0]) * t_ease
        y = start_pos[1] + (end_pos[1] - start_pos[1]) * t_ease
        set_cursor_pos(h, x, y)
        capturer.capture(1)

def simulate_typing(h: Harness, capturer: FrameCapturer, input_id: str, text: str):
    h.js(f"document.getElementById('{input_id}').focus();")
    capturer.capture(2)
    current_val = ""
    for char in text:
        current_val += char
        h.js(f"""
        (function(){{
            var el = document.getElementById('{input_id}');
            el.value = {json.dumps(current_val)};
            el.dispatchEvent(new Event('input', {{ bubbles: true }}));
        }})()
        """)
        capturer.capture(3)
    h.js(f"document.getElementById('{input_id}').blur();")
    capturer.capture(2)

def main() -> int:
    print("--- INICIANDO CAPTURA DO LOOP HERO-01b ---")
    work = make_folder(REPO / "screenshots" / "_mkt_sandbox", 8)

    class FakeDialog:
        @staticmethod
        def getExistingDirectory(*a, **k):
            return str(work)

        @staticmethod
        def getOpenFileNames(*a, **k):
            return ([str(p) for p in sorted(work.glob("*.nc"))], "")

    web_bridge.QFileDialog = FakeDialog

    h = Harness()
    capturer = FrameCapturer(h, FRAMES_DIR)

    # Configura viewport exata de 1600x900 físicos
    dpr = h.js("window.devicePixelRatio") or 1.0
    print(f"Device Pixel Ratio: {dpr}")
    css_w, css_h = int(round(1600 / dpr)), int(round(900 / dpr))
    h.win.resize(css_w, css_h)
    h._sleep(300)
    vw = h.js("window.innerWidth") or css_w
    vh = h.js("window.innerHeight") or css_h
    h.win.resize(css_w + (css_w - int(vw)), css_h + (css_h - int(vh)))
    h._sleep(400)
    
    print(f"Viewport final configurada: {h.js('window.innerWidth')}x{h.js('window.innerHeight')}")

    # Vai para a tela de Lote e importa os programas
    h.js("goScreen('lote')")
    h._sleep(300)
    h.js("openImporter()")
    h.wait_for("document.getElementById('side-panel').classList.contains('open')", 4000)
    h.js("document.querySelectorAll('#imp-list .imp-row').forEach(function(r){"
         "var id=r.querySelector('.imp-nm').textContent; if(window.toggleImport) toggleImport(id);});")
    h.js("addImportedToWorkspace()")
    h.wait_for("document.querySelectorAll('#file-rows .file-entry').length>=8", 5000)
    h.js("var sp=document.getElementById('side-panel'); if(sp) sp.classList.remove('open');"
         "if(window.closeImporter) try{closeImporter()}catch(e){}")
    h._sleep(300)

    # Garante que todos estejam selecionados
    h.js("files.forEach(function(f,i){ if(!f.sel) toggleSel(i); });")
    h._sleep(200)

    # Inicializa cursor
    init_cursor(h)
    
    # 1. PAUSA INICIAL: Tela limpa e pronta (25 frames ~ 1 segundo a 25fps)
    # Cursor em uma posição neutra (ex: centro-direita)
    cursor_pos = (950.0, 450.0)
    set_cursor_pos(h, cursor_pos[0], cursor_pos[1])
    capturer.capture(25)

    # 2. MOVER PARA O CAMPO BUSCAR ("sub-from")
    dest_from = get_element_center(h, "#sub-from") or (420.0, 160.0)
    print(f"Mover para Buscar em: {dest_from}")
    move_cursor_smoothly(h, capturer, cursor_pos, dest_from, steps=15)
    cursor_pos = dest_from

    # 3. DIGITAR "M08" no Buscar
    simulate_typing(h, capturer, "sub-from", "M08")
    
    # 4. MOVER PARA O CAMPO TROCAR POR ("sub-to")
    dest_to = get_element_center(h, "#sub-to") or (640.0, 160.0)
    print(f"Mover para Trocar por em: {dest_to}")
    move_cursor_smoothly(h, capturer, cursor_pos, dest_to, steps=10)
    cursor_pos = dest_to

    # 5. DIGITAR "M07" no Trocar por
    simulate_typing(h, capturer, "sub-to", "M07")

    # 6. MOVER PARA O BOTÃO "ADICIONAR" ("btn-add")
    dest_add = get_element_center(h, "#btn-add") or (840.0, 160.0)
    print(f"Mover para Adicionar em: {dest_add}")
    move_cursor_smoothly(h, capturer, cursor_pos, dest_add, steps=12)
    cursor_pos = dest_add

    # Simula hover leve no botão
    h.js("document.getElementById('btn-add').classList.add('hover');")
    capturer.capture(3)

    # Clica
    h.js("document.getElementById('btn-add').click();")
    h.js("document.getElementById('btn-add').classList.remove('hover');")
    capturer.capture(1)

    # 7. CHIPS BROTANDO (Grava frames sequenciais a cada 40ms por 1.5s ~ 38 frames)
    # A animação CSS/JS vai rodar. Vamos capturar a cada 40ms
    for _ in range(38):
        capturer.capture(1)

    # 8. MOVER PARA O BOTÃO EXECUTAR ("btn-exec")
    dest_exec = get_element_center(h, "#btn-exec") or (640.0, 830.0)
    print(f"Mover para Executar em: {dest_exec}")
    move_cursor_smoothly(h, capturer, cursor_pos, dest_exec, steps=18)
    cursor_pos = dest_exec

    # Hover no Executar
    h.js("document.getElementById('btn-exec').classList.add('hover');")
    capturer.capture(3)

    # 9. PAUSA FINAL: Ver os chips aplicados e botão Executar aceso (40 frames ~ 1.6 segundos)
    capturer.capture(40)
    
    h.close()
    
    # Remove pasta sandbox
    shutil.rmtree(work, ignore_errors=True)
    
    # Compilação dos vídeos via FFMPEG
    print("\n--- COMPILANDO VÍDEOS COM FFMPEG ---")
    
    mp4_out = OUT_DIR / "hero-demo-loop.mp4"
    webm_out = OUT_DIR / "hero-demo-loop.webm"
    
    # Comando MP4 (H.264 baseline/main leve e compatível em loop de 25fps)
    cmd_mp4 = [
        "ffmpeg", "-y",
        "-framerate", "25",
        "-i", str(FRAMES_DIR / "frame_%04d.png"),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-profile:v", "main",
        "-crf", "24",
        "-movflags", "+faststart",
        str(mp4_out)
    ]
    
    # Comando WebM (VP9 leve)
    cmd_webm = [
        "ffmpeg", "-y",
        "-framerate", "25",
        "-i", str(FRAMES_DIR / "frame_%04d.png"),
        "-c:v", "libvpx-vp9",
        "-crf", "30",
        "-b:v", "0",
        str(webm_out)
    ]

    print(f"Executando MP4: {' '.join(cmd_mp4)}")
    subprocess.run(cmd_mp4, check=True)
    
    print(f"Executando WebM: {' '.join(cmd_webm)}")
    subprocess.run(cmd_webm, check=True)

    print("\n--- LIMPEZA ---")
    shutil.rmtree(FRAMES_DIR, ignore_errors=True)

    print(f"Vídeos gerados com sucesso:\n- MP4: {mp4_out} ({mp4_out.stat().st_size / 1024:.1f} KB)\n- WebM: {webm_out} ({webm_out.stat().st_size / 1024:.1f} KB)")
    
    QTimer.singleShot(50, QApplication.instance().quit)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
