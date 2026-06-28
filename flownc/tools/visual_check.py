"""Trava visual automatizada da Web UI (Gate 5 do plano HTML-como-UI-real).

Renderiza o contrato `01-PAINEL-CONTRATO-VISUAL.html` dentro do `QWebEngineView`
em estados controlados (via `window.FlowNC.render(state)`), captura screenshots e
compara com a baseline pixel a pixel.

Uso:
    python tools/visual_check.py baseline   # (re)gera a baseline dos estados
    python tools/visual_check.py check      # compara com a baseline (falha se diferir)

Saida e codigo de saida:
    check retorna 0 se todos os estados batem com a baseline; 1 se algum diverge.

Os estados aqui sao "data-driven" (programas, selecao, chips, conflito, gaveta,
rodape, rail colapsado). Estados que dependem de campos de input do compositor
(abas Substituir/Inserir preenchidas) entram numa proxima leva.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PySide6.QtCore import QEventLoop, QTimer, QUrl
from PySide6.QtWidgets import QApplication

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "docs" / "_canonico" / "01-PAINEL-CONTRATO-VISUAL.html"
BASELINE_DIR = ROOT / "_descarte" / "openspec-changes" / "usar-html-contrato-como-ui-real" / "baseline"
VIEWPORT = (1180, 720)

_FOLDER = "C:\\CNC\\FUROS\\"


def _prog(pid: str, chips: list | None = None, expanded=None) -> dict:
    return {
        "id": pid, "name": f"{pid}.nc", "path": _FOLDER,
        "mod": "20/06 14:32", "size": "2,1 KB",
        "chips": chips or [], "expanded": expanded,
    }


def _summary(programs: list[dict]) -> dict:
    we = sum(1 for p in programs if p["chips"])
    pe = sum(len(p["chips"]) for p in programs)
    wa = sum(1 for p in programs for c in p["chips"] if c.get("conflict"))
    return {"programsWithEdits": we, "plannedEdits": pe, "warnings": wa}


def _state(programs: list[dict], selected: list[str] | None = None, folder: str = _FOLDER) -> dict:
    return {
        "version": 1, "screen": "lote", "folder": folder,
        "programs": programs, "edits": [],
        "selectedProgramIds": selected or [],
        "summary": _summary(programs), "modal": None,
    }


_SUB = {"type": "sub", "from": "G54", "to": "G55", "conflict": False}
_CONF = {"type": "sub", "from": "G54", "to": "G55", "conflict": True,
         "conflictMsg": "G54 nao encontrado em O2502"}


def states() -> dict[str, tuple[dict, str | None]]:
    """Mapa nome -> (estado JSON, js_extra_apos_render | None)."""
    progs = [_prog("O2500"), _prog("O2501"), _prog("O2502"), _prog("O2503")]
    chips = [_prog("O2500", [_SUB]), _prog("O2501"),
             _prog("O2502", [_CONF]), _prog("O2503")]
    gaveta = [_prog("O2500", [_SUB], expanded=0), _prog("O2501"),
              _prog("O2502", [_CONF]), _prog("O2503")]
    return {
        "lote-vazio": (_state([], folder=""), None),
        "lote-programas": (_state(progs), None),
        "lote-selecionados": (_state(progs, ["O2500", "O2502"]), None),
        "lote-chips": (_state(chips), None),
        "lote-conflito": (_state([_prog("O2502", [_CONF])]), None),
        "lote-gaveta": (_state(gaveta), None),
        "rail-colapsado": (_state(progs), "toggleNav();"),
    }


def _run(mode: str) -> int:
    from PySide6.QtWebEngineWidgets import QWebEngineView

    _app = QApplication.instance() or QApplication(sys.argv)  # noqa: F841 — mantem o app vivo
    view = QWebEngineView()
    view.resize(*VIEWPORT)
    view.show()

    loop = QEventLoop()
    view.loadFinished.connect(lambda ok: loop.quit())
    view.setUrl(QUrl.fromLocalFile(str(CONTRACT)))
    loop.exec()

    # Desliga transicoes/animacoes CSS: capturas deixam de depender do instante
    # exato do paint (causa raiz da instabilidade entre rodadas).
    view.page().runJavaScript(
        "var s=document.createElement('style');"
        "s.textContent='*,*::before,*::after{transition:none !important;animation:none !important;}';"
        "document.head.appendChild(s);"
    )

    # Aquecimento: o primeiro paint pode pegar fontes/layout ainda assentando.
    # Renderiza um estado descartavel e espera estabilizar antes de capturar.
    view.page().runJavaScript('window.FlowNC.render({"version":1,"screen":"lote","folder":"","programs":[],"edits":[],"selectedProgramIds":[],"summary":{"programsWithEdits":0,"plannedEdits":0,"warnings":0},"modal":null});')
    QTimer.singleShot(1500, loop.quit)
    loop.exec()

    def render_and_grab(state: dict, js_extra: str | None) -> Path:
        view.page().runJavaScript(f"window.FlowNC.render({json.dumps(state)});" + (js_extra or ""))
        # espera o WebEngine repintar (folga generosa: o detalhe da gaveta assenta tarde)
        QTimer.singleShot(1400, loop.quit)
        loop.exec()
        out = ROOT / "openspec" / "changes" / "usar-html-contrato-como-ui-real" / "_tmp_shot.png"
        view.grab().save(str(out), "PNG")
        return out

    BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    diffs: list[str] = []
    for name, (state, js_extra) in states().items():
        shot = render_and_grab(state, js_extra)
        target = BASELINE_DIR / f"{name}.png"
        if mode == "baseline":
            shot.replace(target)
            print(f"baseline: {name}")
        else:
            n = _diff_pixels(shot, target)
            shot.unlink(missing_ok=True)
            if n is None:
                diffs.append(f"{name}: baseline ausente")
            elif n > 0:
                diffs.append(f"{name}: {n} pixels divergentes")
            else:
                print(f"ok: {name}")

    if mode == "check":
        if diffs:
            print("FALHA visual:\n  " + "\n  ".join(diffs))
            return 1
        print("Todos os estados batem com a baseline.")
    return 0


def _diff_pixels(a: Path, b: Path) -> int | None:
    from PIL import Image, ImageChops

    if not b.exists():
        return None
    ia, ib = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if ia.size != ib.size:
        return ia.size[0] * ia.size[1]
    bbox = ImageChops.difference(ia, ib).getbbox()
    if bbox is None:
        return 0
    # conta pixels efetivamente diferentes dentro do bbox
    diff = ImageChops.difference(ia, ib).crop(bbox)
    return sum(1 for px in diff.getdata() if any(px))


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode not in ("baseline", "check"):
        print("uso: python tools/visual_check.py [baseline|check]")
        return 2
    return _run(mode)


if __name__ == "__main__":
    raise SystemExit(main())
