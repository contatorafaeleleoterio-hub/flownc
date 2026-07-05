"""Capturas REAIS do app para o site v2 (fichas HERO-01, SOL-01..04 do
docs/marketing/03-SPEC-IMAGENS.md). Proibido IA nesta etapa: dirigimos o
FlowNC de verdade (HTML no QWebEngine) com dados encenados de chão de fábrica
(O2583.nc..O2590.nc) e fotografamos com QWidget.grab().

Uso:
    flownc/.venv/Scripts/python.exe flownc/tests/capture_marketing_shots.py

Saída: <repo>/screenshots/_marketing/*.png (brutos @ alta resolução)
       + _capture_log.json com medidas e textos lidos do DOM.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:  # noqa: BLE001
    pass

FLOWNC = Path(__file__).resolve().parents[1]
REPO = FLOWNC.parent
if str(FLOWNC) not in sys.path:
    sys.path.insert(0, str(FLOWNC))
sys.path.insert(0, str(FLOWNC / "tests"))

OUT = REPO / "screenshots" / "_marketing"
OUT.mkdir(parents=True, exist_ok=True)
LOG: dict = {}

import shutil  # noqa: E402

from PySide6.QtWidgets import QApplication  # noqa: E402
from PySide6.QtCore import QTimer  # noqa: E402

import ui.web_bridge as web_bridge  # noqa: E402
from qa_agent_test import Harness  # noqa: E402

# ---------------------------------------------------------------- dados encenados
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


CURSOR_JS = """
(function(){
  var c=document.getElementById('__mkt_cursor');
  if(!c){c=document.createElement('div');c.id='__mkt_cursor';
    c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;pointer-events:none;';
    c.innerHTML='<svg viewBox="0 0 24 24" width="22" height="22">'
      +'<path d="M5 2l14 12-6.5 0.8L16 21l-3 1.3-3.4-6.4L5 20z" fill="#fff" stroke="#111" stroke-width="1.4"/></svg>';
    document.body.appendChild(c);}
  var el=document.querySelector(%SEL%);
  if(!el) return 'no-el';
  var r=el.getBoundingClientRect();
  c.style.left=(r.left+r.width*%FX%)+'px';
  c.style.top=(r.top+r.height*%FY%)+'px';
  c.style.display='block';
  return r.left+','+r.top;
})()
"""


def put_cursor(h: Harness, selector: str, fx: float = 0.55, fy: float = 0.6):
    js = CURSOR_JS.replace("%SEL%", json.dumps(selector)).replace("%FX%", str(fx)).replace("%FY%", str(fy))
    return h.js(js)


def hide_cursor(h: Harness):
    h.js("var c=document.getElementById('__mkt_cursor'); if(c) c.style.display='none';")


def shot(h: Harness, name: str) -> str:
    h.js("var t=document.getElementById('toast'); if(t) t.classList.remove('on');")
    h._sleep(250)
    p = OUT / f"{name}.png"
    img = h.win.view.grab()
    img.save(str(p))
    LOG.setdefault("shots", {})[name] = {"w": img.width(), "h": img.height()}
    print(f"[SHOT] {name}: {img.width()}x{img.height()}")
    return str(p)


def main() -> int:
    work = make_folder(REPO / "screenshots" / "_mkt_sandbox", 8)

    class FakeDialog:
        @staticmethod
        def getExistingDirectory(*a, **k):
            return str(work)

        @staticmethod
        def getOpenFileNames(*a, **k):
            return ([str(p) for p in sorted(work.glob("*.nc"))], "")

    web_bridge.QFileDialog = FakeDialog  # type: ignore[assignment]

    # 2ª máquina real p/ a ficha SOL-04 (store de dev = flownc/data/maquinas; backup + restore)
    maq_dir = FLOWNC / "data" / "maquinas"
    backup = REPO / "screenshots" / "_maquinas_backup"
    if backup.exists():
        shutil.rmtree(backup, ignore_errors=True)
    if maq_dir.exists():
        shutil.copytree(maq_dir, backup)
    import core.machine_store as ms
    ms.ensure_machine_store_initialized()
    if not any(m.get("name") == "Centro Romi" for m in ms.list_machines()):
        ms.create_machine("Centro Romi")
    LOG["machines_before"] = [m.get("name") for m in ms.list_machines()]

    h = Harness()

    # dimensiona a viewport: alvo 16:9 (1600x900 físicos)
    dpr = h.js("window.devicePixelRatio") or 1.0
    LOG["dpr"] = dpr
    css_w, css_h = int(round(1600 / dpr)), int(round(900 / dpr))
    # compensa moldura da janela: mede o delta view vs janela
    h.win.resize(css_w, css_h)
    h._sleep(300)
    vw = h.js("window.innerWidth") or css_w
    vh = h.js("window.innerHeight") or css_h
    h.win.resize(css_w + (css_w - int(vw)), css_h + (css_h - int(vh)))
    h._sleep(300)
    LOG["viewport"] = {"innerW": h.js("window.innerWidth"), "innerH": h.js("window.innerHeight")}

    # --- estado base: tela Lote, importa os 8 programas ---
    h.js("goScreen('lote')")
    h._sleep(300)
    h.js("openImporter()")
    h.wait_for("document.getElementById('side-panel').classList.contains('open')", 4000)
    h.js("document.querySelectorAll('#imp-list .imp-row').forEach(function(r){"
         "var id=r.querySelector('.imp-nm').textContent; if(window.toggleImport) toggleImport(id);});")
    h.js("addImportedToWorkspace()")
    ok = h.wait_for("document.querySelectorAll('#file-rows .file-entry').length>=8", 5000)
    LOG["import_ok"] = bool(ok)
    h.js("var sp=document.getElementById('side-panel'); if(sp) sp.classList.remove('open');"
         "if(window.closeImporter) try{closeImporter()}catch(e){}")
    h._sleep(300)

    # --- HERO-01: 4 chips M08->M07 + 1 chip Renomear = Executar (5) ---
    # seleciona os 4 primeiros
    h.js("files.forEach(function(f,i){ if(f.sel) toggleSel(i); });")
    h.js("[0,1,2,3].forEach(function(i){ toggleSel(i); });")
    h.js("switchTab('sub');"
         "document.getElementById('sub-from').value='M08';"
         "document.getElementById('sub-to').value='M07';")
    h.js("addEdit()")
    h.wait_for("files && files.filter(function(f){return f.chips.length>0}).length>=4", 4000)
    # renomear o 5º
    h.js("files.forEach(function(f,i){ if(f.sel) toggleSel(i); });")
    h.js("toggleSel(4);")
    h.js("switchTab('ren');"
         "document.getElementById('ren-prefix').value='O';"
         "document.getElementById('ren-num').value='4500';")
    LOG["ren_preview"] = h.js("(document.getElementById('ren-preview')||{}).textContent")
    h.js("addEdit()")
    h._sleep(300)
    # deixa a aba Substituir ativa com os campos preenchidos (ficha HERO-01)
    h.js("switchTab('sub');"
         "document.getElementById('sub-from').value='M08';"
         "document.getElementById('sub-to').value='M07';")
    # re-seleciona os 5 com chip para o botão contar (5)
    h.js("files.forEach(function(f,i){ if(f.sel) toggleSel(i); });")
    h.js("[0,1,2,3,4].forEach(function(i){ toggleSel(i); });")
    h._sleep(200)
    LOG["btn_exec_txt"] = h.js("(document.getElementById('btn-exec')||{}).textContent")
    LOG["chips_txt"] = h.js(
        "JSON.stringify(files.map(function(f){return f.chips.map(function(c){return c.label||c.txt||JSON.stringify(c)})}))")
    put_cursor(h, "#btn-exec", 0.5, 0.55)
    shot(h, "HERO-01_full")
    hide_cursor(h)

    # --- SOL-01: cursor no lápis do 1º chip (crop depois, offline) ---
    put_cursor(h, "#file-rows .file-entry .chip, #file-rows .chip", 0.9, 0.5)
    shot(h, "SOL-01_base")
    hide_cursor(h)

    # --- SOL-04: seletor de máquina no topo, dropdown ABERTO ---
    h.js("var b=document.querySelector('#machine-select .machine-select__btn');"
         "if(b){var ev=new MouseEvent('click',{bubbles:true});b.dispatchEvent(ev);}")
    h._sleep(400)
    LOG["machine_options"] = h.js(
        "JSON.stringify(Array.from(document.querySelectorAll('#machine-select [role=option],"
        "#machine-select li,#machine-select .machine-select__opt')).map(function(e){"
        "return e.textContent.trim().slice(0,60)}))")
    put_cursor(h, "#machine-select", 0.5, 0.85)
    shot(h, "SOL-04_seletor_aberto")
    hide_cursor(h)
    h.js("document.body.click();")
    h._sleep(200)

    # --- SOL-03: editor 2D com sintaxe colorida ---
    h.js("if(window.openEditor2D){openEditor2D(0)}else{goScreen('editor')}")
    h.wait_for("document.getElementById('sc-lote').classList.contains('editing')", 4000)
    h.js("if(window.medirEditor2D) medirEditor2D();")
    h._sleep(600)
    shot(h, "SOL-03_editor")
    h.js("if(window.closeEditor2D) closeEditor2D();")
    h._sleep(300)

    # --- SOL-02: relatório "N de N programas alterados" + badge âmbar ---
    # conflito âmbar: código inexistente no 6º programa
    h.js("files.forEach(function(f,i){ if(f.sel) toggleSel(i); });")
    h.js("toggleSel(5);")
    h.js("switchTab('sub');document.getElementById('sub-from').value='G99';"
         "document.getElementById('sub-to').value='G56';addEdit();")
    h.wait_for("files && files.some(function(f){return f.chips.some(function(c){return c.conflict})})", 4000)
    shot(h, "SOL-02_badge_ambar")
    # executa os 5 com chip válido (re-seleciona 0..4)
    h.js("files.forEach(function(f,i){ if(f.sel) toggleSel(i); });")
    h.js("[0,1,2,3,4].forEach(function(i){ toggleSel(i); });")
    h.js("openConfirm()")
    h.wait_for("document.getElementById('modal-confirm').classList.contains('on')", 4000)
    shot(h, "SOL-02_confirmar")
    h.js("executeAll()")
    h.wait_for("document.getElementById('modal-report').classList.contains('on')", 8000)
    LOG["report_txt"] = h.js("(document.getElementById('report-sub')||{}).textContent")
    shot(h, "SOL-02_relatorio")
    h.js("closeReport()")

    LOG["console_errors"] = h.errors()
    (OUT / "_capture_log.json").write_text(
        json.dumps(LOG, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in LOG.items() if k != "chips_txt"},
                     ensure_ascii=False, indent=2))
    h.close()
    # restaura o store de máquinas ao estado anterior
    if backup.exists():
        shutil.rmtree(maq_dir, ignore_errors=True)
        shutil.copytree(backup, maq_dir)
        shutil.rmtree(backup, ignore_errors=True)
    QTimer.singleShot(50, QApplication.instance().quit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
