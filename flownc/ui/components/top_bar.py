"""TopBar: topo global do v4, presente em todas as telas.

Contém apenas a marca FlowNC. Salvar/abrir configurações (change
`lote-configuracoes-salvas`) e a escolha da pasta de backup (change
`backup-antes-de-executar`) migraram para a tela Lote — o topo guarda só a marca.
"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from app_paths import resource_dir
from ui import theme


class TopBar(QWidget):
    """Topo global: marca FlowNC."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("TopBar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(theme.DIM_TOP)
        self._build_ui()

    def _build_ui(self) -> None:
        lay = QHBoxLayout(self)
        lay.setContentsMargins(theme.SP_16, 0, theme.SP_16, 0)
        lay.setSpacing(theme.SP_12)

        # Marca (logo + subtítulo); se o PNG faltar, cai no texto "FlowNC".
        brand = QVBoxLayout()
        brand.setContentsMargins(0, 0, 0, 0)
        brand.setSpacing(0)
        nome = QLabel("FlowNC")
        nome.setObjectName("TopBrandName")
        nome.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        logo = QPixmap(str(resource_dir() / "assets" / "logo" / "logo_flownc.png"))
        if not logo.isNull():
            nome.setPixmap(
                logo.scaledToHeight(22, Qt.TransformationMode.SmoothTransformation)
            )
        brand.addWidget(nome, 0, Qt.AlignmentFlag.AlignLeft)
        sub = QLabel("Editor de Lotes")
        sub.setObjectName("TopBrandSub")
        sub.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        brand.addWidget(sub, 0, Qt.AlignmentFlag.AlignLeft)
        # Bloco da marca centralizado na vertical do topo, encostado à esquerda.
        lay.addLayout(brand)
        lay.setAlignment(brand, Qt.AlignmentFlag.AlignVCenter)

        lay.addStretch(1)
