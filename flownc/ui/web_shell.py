"""Shell experimental da Web UI do FlowNC.

Este modulo carrega o contrato visual canonico diretamente em QWebEngineView.
Ele fica isolado da MainWindow atual enquanto a migracao por gates ainda esta
em andamento.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import QApplication, QMainWindow

from ui.web_bridge import FlowNCBridge


def _resource_root() -> Path:
    """Raiz para localizar recursos (o HTML do contrato e o que ele referencia).

    No EXE (PyInstaller) os dados empacotados ficam sob ``sys._MEIPASS``; em
    desenvolvimento, na raiz do repositório (3 níveis acima deste arquivo).
    """
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        return Path(meipass)
    return Path(__file__).resolve().parents[2]


PROJECT_ROOT = _resource_root()
CONTRACT_HTML = PROJECT_ROOT / "docs" / "_canonico" / "01-PAINEL-CONTRATO-VISUAL.html"


class FlowNCWebShell(QMainWindow):
    """Janela minima para provar o contrato HTML dentro do PySide6."""

    def __init__(
        self,
        contract_path: Path = CONTRACT_HTML,
        startup_flags: dict | None = None,
    ) -> None:
        super().__init__()
        self.contract_path = contract_path
        self.setWindowTitle("FlowNC - Web UI experimental")
        self.resize(1180, 720)

        self.view = QWebEngineView(self)
        self.bridge = FlowNCBridge(startup_flags=startup_flags)
        self.channel = QWebChannel(self.view.page())
        self.channel.registerObject("flowNCBridge", self.bridge)
        self.view.page().setWebChannel(self.channel)
        self.setCentralWidget(self.view)
        self.view.setUrl(QUrl.fromLocalFile(str(self.contract_path)))


def main() -> int:
    app = QApplication(sys.argv)
    window = FlowNCWebShell()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
