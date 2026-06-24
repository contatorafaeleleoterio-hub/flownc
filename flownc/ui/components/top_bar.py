"""TopBar: topo global claro do WSD v2.0, presente em todas as telas.

Estrutura (esquerda→direita): botão de menu (recolhe a gaveta) · logo oficial ·
divisória · título (breadcrumb + nome da tela) · espaçador · chip da pasta-fonte.
A logo é o **ativo oficial** (`assets/brand/logo_flownc.png`); se faltar, cai no
texto "FlowNC". O nome da tela e a pasta são atualizados pelo maestro.
"""
from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from app_paths import resource_dir
from ui import theme
from ui.icons import icon_pixmap


class TopBar(QWidget):
    """Topo global claro: menu · marca · título da tela · chip da pasta."""

    menu_toggled = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("TopBar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(theme.DIM_TOP)
        self._build_ui()

    def _build_ui(self) -> None:
        lay = QHBoxLayout(self)
        lay.setContentsMargins(theme.SP_12, 0, theme.SP_16, 0)
        lay.setSpacing(theme.SP_12)

        # Botão de menu (recolhe/expande a gaveta lateral).
        self._menu_btn = QToolButton()
        self._menu_btn.setObjectName("TopIconBtn")
        self._menu_btn.setIcon(icon_pixmap("grid", 18, theme.COLOR_TEXT_SECONDARY))
        self._menu_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._menu_btn.setToolTip("Recolher/expandir menu")
        self._menu_btn.clicked.connect(self.menu_toggled.emit)
        lay.addWidget(self._menu_btn)

        # Marca (logo oficial; se faltar, texto "FlowNC").
        marca = QLabel()
        marca.setObjectName("TopBrandName")
        logo = QPixmap(str(resource_dir() / "assets" / "brand" / "logo_flownc.png"))
        if not logo.isNull():
            marca.setPixmap(
                logo.scaledToHeight(24, Qt.TransformationMode.SmoothTransformation)
            )
        else:
            marca.setText("FlowNC")
        lay.addWidget(marca)

        div = QLabel()
        div.setObjectName("TopDivider")
        div.setFixedSize(1, 26)
        lay.addWidget(div)

        # Título: breadcrumb (fixo) + nome da tela (atualizável).
        titulo = QVBoxLayout()
        titulo.setContentsMargins(0, 0, 0, 0)
        titulo.setSpacing(1)
        self._crumb = QLabel("FlowNC")
        self._crumb.setObjectName("TopCrumb")
        titulo.addWidget(self._crumb)
        self._screen = QLabel("Edições em Lote")
        self._screen.setObjectName("TopScreen")
        titulo.addWidget(self._screen)
        lay.addLayout(titulo)

        lay.addStretch(1)

        # Chip da pasta-fonte (aparece uma vez, no topo).
        self._folder = QLabel("Nenhuma pasta")
        self._folder.setObjectName("TopFolder")
        self._folder.setProperty("empty", True)
        lay.addWidget(self._folder)

    def set_screen_name(self, nome: str) -> None:
        self._screen.setText(nome)

    def set_pasta(self, texto: str) -> None:
        vazio = not texto
        self._folder.setText(texto or "Nenhuma pasta")
        self._folder.setProperty("empty", vazio)
        style = self._folder.style()
        style.unpolish(self._folder)
        style.polish(self._folder)
