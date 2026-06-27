from __future__ import annotations

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QWidget,
)

_COL_MOD = 116
_COL_SIZE = 84


class ClickableChip(QLabel):
    """QLabel interativo que atua como chip clicável para edições de lote."""
    clicked = Signal(int)  # emite o ed_idx

    def __init__(
        self,
        op: str,
        rotulo: str,
        conflito: bool,
        ed_idx: int,
        parent: QWidget | None = None,
    ) -> None:
        texto = f"⚠ {rotulo}" if conflito else rotulo
        super().__init__(texto, parent)
        self.setObjectName("Chip")
        self.setProperty("op", "warn" if conflito else op)
        self.ed_idx = ed_idx
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.ed_idx)
            event.accept()
            return
        super().mousePressEvent(event)


def _repolish(w: QWidget) -> None:
    style = w.style()
    style.unpolish(w)
    style.polish(w)


def _fmt_size(path: Path) -> str:
    try:
        n = path.stat().st_size
    except OSError:
        return "—"
    if n < 1024:
        return f"{n} B"
    if n < 1024 * 1024:
        return f"{n / 1024:.1f} KB"
    return f"{n / (1024 * 1024):.1f} MB"


def _fmt_mtime(path: Path) -> str:
    try:
        ts = path.stat().st_mtime
    except OSError:
        return "—"
    return datetime.fromtimestamp(ts).strftime("%d/%m/%Y %H:%M")


class FileRow(QFrame):
    """Componente unificado de linha de arquivo para listagens no FlowNC."""

    toggled = Signal()
    action_triggered = Signal()
    chip_clicked = Signal(int)  # ed_idx

    def __init__(
        self,
        path: Path,
        checkbox_visible: bool = True,
        chips_visible: bool = True,
        action_type: str = "edit",
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("FileRow")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(50)
        self._path = path
        self._marcado = False
        self._checkbox_visible = checkbox_visible
        self._chips_visible = chips_visible
        self._action_type = action_type
        self._build()
        self._sync()

    def _build(self) -> None:
        lay = QHBoxLayout(self)
        lay.setContentsMargins(12, 0, 12, 0)
        lay.setSpacing(12)

        # Checkbox
        if self._checkbox_visible:
            self._chk = QLabel()
            self._chk.setObjectName("Chk")
            self._chk.setFixedSize(20, 20)
            self._chk.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._chk.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
            lay.addWidget(self._chk)

        # Nome do arquivo
        self._name = QLabel(self._path.name)
        if self._action_type == "delete":
            self._name.setObjectName("ProgPopName")
        else:
            self._name.setObjectName("FName")
        self._name.setToolTip(str(self._path))
        self._name.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        lay.addWidget(self._name)

        # Chips de edições anexadas (se visíveis)
        if self._chips_visible:
            self._chips_host = QWidget()
            self._chips_lay = QHBoxLayout(self._chips_host)
            self._chips_lay.setContentsMargins(0, 0, 0, 0)
            self._chips_lay.setSpacing(6)
            lay.addWidget(self._chips_host)

        lay.addStretch(1)

        # Metadados: modificado e tamanho
        self._mod = QLabel(_fmt_mtime(self._path))
        self._mod.setObjectName("FCol")
        self._mod.setFixedWidth(_COL_MOD)
        self._mod.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        lay.addWidget(self._mod)

        self._size = QLabel(_fmt_size(self._path))
        self._size.setObjectName("FCol")
        self._size.setFixedWidth(_COL_SIZE)
        self._size.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        lay.addWidget(self._size)

        # Botão de Ação
        self._btn_action = None
        if self._action_type == "edit":
            self._btn_action = QPushButton("Editar")
            self._btn_action.setObjectName("RowEditBtn")
            self._btn_action.setCursor(Qt.CursorShape.PointingHandCursor)
            self._btn_action.setToolTip("Editar este programa no Editor")
            self._btn_action.clicked.connect(self.action_triggered.emit)
            lay.addWidget(self._btn_action)
        elif self._action_type == "delete":
            self._btn_action = QPushButton("×")
            self._btn_action.setObjectName("ProgPopX")
            self._btn_action.setFixedHeight(24)
            self._btn_action.setMinimumWidth(72)
            self._btn_action.setCursor(Qt.CursorShape.PointingHandCursor)
            self._btn_action.setToolTip("Remover desta edição")
            self._btn_action.clicked.connect(self.action_triggered.emit)
            lay.addWidget(self._btn_action)

    def set_chips(self, chips: list[tuple[str, str, bool, int]]) -> None:
        """Renderiza os chips de edição da linha."""
        if not self._chips_visible:
            return

        while self._chips_lay.count():
            item = self._chips_lay.takeAt(0)
            if item is not None:
                w = item.widget()
                if w is not None:
                    w.deleteLater()

        if not chips:
            none = QLabel("(sem edições)")
            none.setObjectName("ChipNone")
            none.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
            self._chips_lay.addWidget(none)
            return

        warn = [c for c in chips if c[2]]
        normal = [c for c in chips if not c[2]]
        visiveis: list[tuple[str, str, bool, int]] = list(warn)
        ocultos: list[tuple[str, str, bool, int]] = []
        for c in normal:
            (visiveis if len(visiveis) < 2 else ocultos).append(c)

        for op, rotulo, conflito, ed_idx in visiveis:
            chip = ClickableChip(op, rotulo, conflito, ed_idx)
            chip.clicked.connect(self.chip_clicked.emit)
            self._chips_lay.addWidget(chip)
        if ocultos:
            mais = ClickableChip("more", f"+{len(ocultos)}", False, ocultos[0][3])
            mais.setObjectName("ChipMore")
            mais.setToolTip(
                "  ·  ".join(f"{r}" for _, r, _, _ in ocultos))
            mais.clicked.connect(self.chip_clicked.emit)
            self._chips_lay.addWidget(mais)

    def set_cols_visible(self, on: bool) -> None:
        """Mostra/esconde as colunas Modificado e Tamanho (responsividade)."""
        self._mod.setVisible(on)
        self._size.setVisible(on)

    @property
    def path(self) -> Path:
        return self._path

    @property
    def marcado(self) -> bool:
        return self._marcado

    def set_marcado(self, valor: bool) -> None:
        self._marcado = valor
        self._sync()

    def _sync(self) -> None:
        self.setProperty("marcado", self._marcado)
        if self._checkbox_visible:
            self._chk.setProperty("marcado", self._marcado)
            self._chk.setText("✓" if self._marcado else "")
            _repolish(self._chk)
        _repolish(self)

    def mousePressEvent(self, event: QMouseEvent) -> None:  # noqa: N802 (Qt override)
        if self._checkbox_visible and event.button() == Qt.MouseButton.LeftButton:
            self.toggled.emit()
        super().mousePressEvent(event)

    def set_strikeout(self, value: bool) -> None:
        font = self._name.font()
        font.setStrikeOut(value)
        self._name.setFont(font)

    def set_action_text(self, text: str) -> None:
        if self._btn_action:
            self._btn_action.setText(text)

    def set_action_tooltip(self, tooltip: str) -> None:
        if self._btn_action:
            self._btn_action.setToolTip(tooltip)

    @property
    def action_button(self) -> QPushButton | None:
        return self._btn_action
