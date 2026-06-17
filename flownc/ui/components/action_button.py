from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QPushButton, QWidget

from ui.icons import icon_pixmap
import ui.theme as theme


class ActionButton(QPushButton):
    """Botão de ação padronizado com ícone vetorial + texto (Editar, Duplicar, Excluir)."""

    def __init__(self, kind: str, label: str, parent: QWidget | None = None) -> None:
        super().__init__(label, parent)
        self.setObjectName("ActBtn")
        self.setProperty("kind", kind)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        # Determina a cor e nome do ícone
        if kind == "edit":
            icon_name = "pencil"
            icon_color = theme.COLOR_TEXT_SECONDARY
            tooltip = "Editar"
        elif kind == "dup":
            icon_name = "copy"
            icon_color = theme.COLOR_TEXT_SECONDARY
            tooltip = "Duplicar"
        elif kind == "del":
            icon_name = "trash"
            icon_color = theme.COLOR_DANGER
            tooltip = "Excluir"
        else:
            icon_name = "pencil"
            icon_color = theme.COLOR_TEXT_SECONDARY
            tooltip = ""

        # Seta o ícone
        pixmap = icon_pixmap(icon_name, 14, icon_color)
        self.setIcon(QIcon(pixmap))
        self.setIconSize(QSize(14, 14))
        if tooltip:
            self.setToolTip(tooltip)
