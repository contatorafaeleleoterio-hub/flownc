"""RailWidget: menu lateral claro retrátil (sbnav WSD v2.0).

Gaveta de navegação clara (substitui o rail escuro v4). Itens com ícone + rótulo
na horizontal; o ativo recebe fundo laranja + texto escuro (`--on-accent`). Pode
recolher para ~60px (só ícones) via ``set_collapsed`` — o estado é exposto por
``toggled`` para o maestro lembrar.

Lugares fixos (índices fixos — mesma ordem do QStackedWidget do maestro):
0=Lote · 1=Editor · 2=Códigos · 3=Histórico. Funções futuras aparecem como itens
**desabilitados** ("em breve"), conforme decisão de produto. Emite
``tela_mudou(int)`` ao clicar num lugar ativo. O botão Editor exibe uma bolinha
laranja quando há alteração não salva (``set_editor_dirty``).
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QIcon, QResizeEvent
from PySide6.QtWidgets import (
    QButtonGroup,
    QLabel,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from ui import theme
from ui.icons import icon_pixmap

# Índices-lugar (espelham a ordem das telas no QStackedWidget do maestro)
LOTE = 0
EDITOR = 1
CODIGOS = 2
HISTORICO = 3
VERIFICACAO = 4

_ITENS = [
    (LOTE, "grid", "Lote"),
    (EDITOR, "pencil", "Editor"),
    (CODIGOS, "tag", "Códigos"),
    (HISTORICO, "clock", "Histórico"),
    (VERIFICACAO, "check", "Verificar"),
]

# Funções futuras (decisão de produto): itens visíveis, desabilitados, "em breve".
_FUTUROS = [
    ("copy", "Parâmetros"),
    ("folder", "Tabelas ISO"),
]

_ICON_SIZE = 20


def _repolish(w: QWidget) -> None:
    """Reaplica o QSS após mudar uma propriedade dinâmica (active/dot)."""
    style = w.style()
    style.unpolish(w)
    style.polish(w)


class RailWidget(QWidget):
    """Menu lateral claro retrátil; troca de tela por ``tela_mudou(int)``."""

    tela_mudou = Signal(int)
    toggled = Signal(bool)  # True = recolhido

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("Rail")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._collapsed = False
        self.setFixedWidth(theme.SBNAV_W)
        self._botoes: list[QToolButton] = []
        self._icones: list[tuple[QIcon, QIcon]] = []  # (normal, ativo)
        self._grupos: list[QLabel] = []
        self._futuros: list[QToolButton] = []
        self._build_ui()
        self.set_tela_ativa(LOTE)

    def _build_ui(self) -> None:
        lay = QVBoxLayout(self)
        lay.setContentsMargins(theme.SP_8, theme.SP_8, theme.SP_8, theme.SP_8)
        lay.setSpacing(2)

        grp = QLabel("NAVEGAÇÃO")
        grp.setObjectName("RailGroup")
        lay.addWidget(grp)
        self._grupos.append(grp)

        grupo = QButtonGroup(self)
        grupo.setExclusive(True)
        for idx, icone, texto in _ITENS:
            btn = self._make_item(icone, texto)
            btn.setCheckable(True)
            btn.clicked.connect(lambda _checked=False, i=idx: self._on_click(i))
            grupo.addButton(btn, idx)
            self._botoes.append(btn)
            normal = QIcon(icon_pixmap(icone, _ICON_SIZE, theme.COLOR_TEXT_TERTIARY))
            ativo = QIcon(icon_pixmap(icone, _ICON_SIZE, theme.COLOR_ON_ACCENT))
            self._icones.append((normal, ativo))
            btn.setIcon(normal)
            lay.addWidget(btn)

        grp2 = QLabel("EM BREVE")
        grp2.setObjectName("RailGroup")
        lay.addWidget(grp2)
        self._grupos.append(grp2)
        for icone, texto in _FUTUROS:
            btn = self._make_item(icone, texto)
            btn.setEnabled(False)
            btn.setProperty("soon", True)
            btn.setIcon(QIcon(icon_pixmap(icone, _ICON_SIZE, theme.COLOR_TEXT_TERTIARY)))
            self._futuros.append(btn)
            lay.addWidget(btn)

        lay.addStretch(1)

        foot = QLabel("FlowNC")
        foot.setObjectName("RailFoot")
        foot.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.addWidget(foot)
        self._foot = foot

        # Bolinha de status (alteração não salva) sobreposta ao botão Editor.
        self._dot = QLabel(self._botoes[EDITOR])
        self._dot.setObjectName("RailDot")
        self._dot.setFixedSize(8, 8)
        self._dot.hide()

    def _make_item(self, icone: str, texto: str) -> QToolButton:
        btn = QToolButton()
        btn.setObjectName("RailItem")
        btn.setText("  " + texto)
        btn.setIconSize(QSize(_ICON_SIZE, _ICON_SIZE))
        btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setToolTip(texto)
        return btn

    def _on_click(self, idx: int) -> None:
        self.set_tela_ativa(idx)
        self.tela_mudou.emit(idx)

    def set_tela_ativa(self, idx: int) -> None:
        """Marca o botão `idx` como ativo (fundo laranja) e os demais como inativos."""
        for i, btn in enumerate(self._botoes):
            ativo = i == idx
            btn.setChecked(ativo)
            btn.setProperty("active", ativo)
            btn.setIcon(self._icones[i][1] if ativo else self._icones[i][0])
            _repolish(btn)

    def set_editor_dirty(self, dirty: bool) -> None:
        """Liga/desliga a bolinha de alteração não salva no botão Editor."""
        self._dot.setVisible(dirty)
        if dirty:
            self._position_dot()

    def set_collapsed(self, collapsed: bool) -> None:
        """Recolhe (~60px, só ícones) ou expande (~232px, ícone+rótulo) a gaveta."""
        self._collapsed = collapsed
        self.setFixedWidth(theme.SBNAV_W_COL if collapsed else theme.SBNAV_W)
        estilo = (
            Qt.ToolButtonStyle.ToolButtonIconOnly if collapsed
            else Qt.ToolButtonStyle.ToolButtonTextBesideIcon
        )
        for btn in (*self._botoes, *self._futuros):
            btn.setToolButtonStyle(estilo)
        for g in self._grupos:
            g.setVisible(not collapsed)
        self._foot.setVisible(not collapsed)
        self._position_dot()
        self.toggled.emit(collapsed)

    def toggle(self) -> None:
        self.set_collapsed(not self._collapsed)

    def _position_dot(self) -> None:
        btn = self._botoes[EDITOR]
        self._dot.move(btn.width() - 16, 8)

    def resizeEvent(self, event: QResizeEvent) -> None:  # noqa: N802 (Qt override)
        super().resizeEvent(event)
        self._position_dot()
