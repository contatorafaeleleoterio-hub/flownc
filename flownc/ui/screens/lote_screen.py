"""Tela Lote (mockup v4): Programas (esquerda) + Compositor/Lote de edições (direita).

Bloco 4: o painel direito ganhou o `CompositorV4` (abas Trocar código / ➕ Inserir
bloco), a lista de edições como cartões numerados (✎ ⧉ ✕, conflito âmbar), o chip
de estado do lote e o CTA "Conferir lote →" com a regra de habilitação. O modal de
Conferência liga no CTA pelo sinal `conferir_solicitado` (Bloco 5).
"""
from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from PySide6.QtCore import (
    QEasingCurve,
    QEvent,
    QPropertyAnimation,
    QRect,
    Qt,
    QTimer,
    Signal,
)

from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QMenu,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from core import config_store
from ui import theme
from ui.icons import icon_pixmap
from ui.editor_panel import EditorPanel
from ui.components.compositor_v4 import CompositorV4, Edicao
from ui.components.program_list_v4 import ProgramListV4
from ui.components import ActionButton, FileRow


def _repolish(w: QWidget) -> None:
    style = w.style()
    style.unpolish(w)
    style.polish(w)


class _CtaButton(QFrame):
    """CTA de duas linhas (título + subtítulo) clicável — layout garantido.

    Usa QFrame em vez de QPushButton porque empilhar dois QLabel dentro de um
    QPushButton estilizado faz o texto se sobrepor em alguns temas do Qt.
    """

    clicado = Signal()

    def __init__(self, titulo: str, subtitulo: str, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("CtaConf")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(56)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 6, 16, 6)
        lay.setSpacing(2)
        lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.big = QLabel(titulo)
        self.big.setObjectName("CtaBig")
        self.big.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.small = QLabel(subtitulo)
        self.small.setObjectName("CtaSmall")
        self.small.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.addWidget(self.big)
        lay.addWidget(self.small)

    def setEnabled(self, on: bool) -> None:  # noqa: N802 (Qt-style API)
        super().setEnabled(on)
        self.setProperty("off", not on)
        for lbl in (self.big, self.small):
            lbl.setProperty("off", not on)
            _repolish(lbl)
        _repolish(self)

    def mousePressEvent(self, event) -> None:  # noqa: N802, ANN001
        if self.isEnabled() and event.button() == Qt.MouseButton.LeftButton:
            self.clicado.emit()
        super().mousePressEvent(event)


class _EdicaoCard(QFrame):
    """Cartão numerado de uma edição do lote.

    Resumo textual read-only para todos os tipos (Swap, Block, Rename).
    Mostra **"N programas"** (abre o popup com desfazer, emite `programas_alterados`),
    botões de ação padronizados ActionButton (Editar, Duplicar, Excluir).
    """

    editar = Signal()
    duplicar = Signal()
    excluir = Signal()
    atribuir_marcados = Signal()
    programas_alterados = Signal(tuple)   # programas restantes
    expandido_alterado = Signal(bool)     # acordeão abriu/fechou

    def __init__(
        self,
        indice: int,
        ed: Edicao,
        conflito: bool,
        biblioteca: list[tuple[str, str]] | None = None,
        frequentes: list[str] | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("RCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._ed = ed
        is_rename = ed.tipo == "rename"
        sem_prog = len(ed.programas) == 0 and not is_rename
        self.setProperty("warn", conflito or sem_prog)
        self.setProperty("editing", False)
        self._riscados: set[int] = set()
        self._prog_rows: list[FileRow] = []
        self._expanded = False

        lay = QVBoxLayout(self)
        lay.setContentsMargins(12, 8, 12, 8)
        lay.setSpacing(8)

        linha = QHBoxLayout()
        linha.setSpacing(8)
        
        idx = QLabel(f"{indice + 1:02d}")
        idx.setObjectName("RIdx")
        linha.addWidget(idx)

        # Fórmula read-only
        formula = QLabel(self._formula(ed))
        formula.setObjectName("RFormula")
        formula.setTextFormat(Qt.TextFormat.RichText)
        linha.addWidget(formula)

        # Tag "editando..."
        self._lbl_editing = QLabel("editando…")
        self._lbl_editing.setObjectName("RcEditing")
        self._lbl_editing.setVisible(False)
        linha.addWidget(self._lbl_editing)

        linha.addStretch(1)

        # "N programas ▾"
        if not is_rename:
            self._btn_prog = QPushButton()
            self._btn_prog.setObjectName("RcProg")
            self._btn_prog.setProperty("warn", sem_prog)
            self._btn_prog.setCursor(Qt.CursorShape.PointingHandCursor)
            self._btn_prog.setToolTip("Ver/editar os programas desta edição")
            self._btn_prog.clicked.connect(self._toggle_prog)
            linha.addWidget(self._btn_prog)

        # Grupo de ações padronizado (ActionButton)
        self.btn_edit = ActionButton("edit", "Editar")
        self.btn_edit.clicked.connect(self.editar.emit)
        linha.addWidget(self.btn_edit)

        if not is_rename:
            self.btn_dup = ActionButton("dup", "Duplicar")
            self.btn_dup.clicked.connect(self.duplicar.emit)
            linha.addWidget(self.btn_dup)

        self.btn_del = ActionButton("del", "Excluir")
        self.btn_del.clicked.connect(self.excluir.emit)
        linha.addWidget(self.btn_del)

        lay.addLayout(linha)

        if sem_prog:
            aviso_widget = QWidget()
            aviso_lay = QVBoxLayout(aviso_widget)
            aviso_lay.setContentsMargins(0, 0, 0, 0)
            aviso_lay.setSpacing(6)

            aviso = QLabel("Sem programas — associe programas ou remova esta edição.")
            aviso.setObjectName("RcConflict")
            aviso.setWordWrap(True)
            aviso_lay.addWidget(aviso)

            btn_lay = QHBoxLayout()
            btn_lay.setContentsMargins(0, 0, 0, 0)
            btn_lay.setSpacing(8)

            btn_atribuir = QPushButton("Atribuir marcados")
            btn_atribuir.setObjectName("GhostBtnV4")
            btn_atribuir.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_atribuir.clicked.connect(self.atribuir_marcados.emit)

            btn_remover = QPushButton("Remover edição")
            btn_remover.setObjectName("GhostBtnV4")
            btn_remover.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_remover.clicked.connect(self.excluir.emit)

            btn_lay.addWidget(btn_atribuir)
            btn_lay.addWidget(btn_remover)
            btn_lay.addStretch(1)
            aviso_lay.addLayout(btn_lay)

            lay.addWidget(aviso_widget)
        elif conflito and is_rename:
            aviso = QLabel("Nome repetido — dois programas ficariam com o mesmo nome.")
            aviso.setObjectName("RcConflict")
            lay.addWidget(aviso)
        elif conflito:
            aviso = QLabel(
                f"Conflito: <b>{ed.origem}</b> é alterado por mais de uma edição.")
            aviso.setObjectName("RcConflict")
            aviso.setTextFormat(Qt.TextFormat.RichText)
            lay.addWidget(aviso)

        if not is_rename:
            self._prog_expand = self._build_prog_expand()
            self._prog_expand.setVisible(False)
            lay.addWidget(self._prog_expand)
            self._sync_btn_prog()

    def set_editing(self, active: bool) -> None:
        self.setProperty("editing", active)
        self._lbl_editing.setVisible(active)
        _repolish(self)

    def _build_prog_expand(self) -> QWidget:
        host = QFrame()
        host.setObjectName("RcProgExpand")
        host.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        lst = QVBoxLayout(host)
        lst.setContentsMargins(8, 8, 8, 8)
        lst.setSpacing(2)
        if not self._ed.programas:
            vazio = QLabel("Nenhum programa nesta edição")
            vazio.setObjectName("RcProgEmpty")
            lst.addWidget(vazio)
            return host
        for i, prog in enumerate(self._ed.programas):
            row = FileRow(Path(prog), checkbox_visible=False, chips_visible=False, action_type="delete")
            row.set_cols_visible(False)
            row.action_triggered.connect(lambda idx=i, r=row: self._toggle_risca(idx, r))
            self._prog_rows.append(row)
            lst.addWidget(row)
        return host


    def _sync_btn_prog(self) -> None:
        n = len(self._ed.programas)
        caret = "▴" if self._expanded else "▾"
        self._btn_prog.setText(f"{n} programa{'s' if n != 1 else ''}  {caret}")

    def _toggle_prog(self) -> None:
        if self._expanded:
            self._recolher()
        else:
            self._expanded = True
            self._prog_expand.setVisible(True)
            self._sync_btn_prog()
            self.expandido_alterado.emit(True)

    def _recolher(self) -> None:
        """Recolhe o acordeão e efetiva as remoções (programas riscados saem)."""
        self._expanded = False
        self._prog_expand.setVisible(False)
        self._sync_btn_prog()
        self.expandido_alterado.emit(False)
        if self._riscados:
            restantes = tuple(
                p for i, p in enumerate(self._ed.programas) if i not in self._riscados)
            self.programas_alterados.emit(restantes)

    def set_expandido(self, on: bool) -> None:
        """Reabre o acordeão após um re-render (preserva o estado do usuário)."""
        if on and not self._expanded and self._ed.programas:
            self._expanded = True
            self._prog_expand.setVisible(True)
            self._sync_btn_prog()

    def _toggle_risca(self, idx: int, row: FileRow) -> None:
        if idx in self._riscados:
            self._riscados.discard(idx)
            row.set_strikeout(False)
            row.set_action_text("×")
            row.set_action_tooltip("Remover desta edição")
        else:
            self._riscados.add(idx)
            row.set_strikeout(True)
            row.set_action_text("desfazer")
            row.set_action_tooltip("Manter na edição")


    @staticmethod
    def _formula(ed: Edicao) -> str:
        if ed.tipo == "rename":
            atual = Path(ed.programas[0]).name if ed.programas else "?"
            ext = Path(ed.programas[0]).suffix if ed.programas else ""
            return f"✎ {atual} → {ed.novo_nome}{ext}"
        if ed.tipo == "ins":
            n = len(ed.texto.split("\n")) if ed.texto else 0
            plural = "s" if n > 1 else ""
            ancora = (
                f"após {ed.codigo}" if ed.modo == "code" else f"após a linha {ed.linha}")
            cor = theme.COLOR_TEXT_TERTIARY
            return (
                f"+ bloco · {n} linha{plural} "
                f"<span style='color:{cor};'>{ancora}</span>"
            )
        if ed.remover:
            return (
                f"{ed.origem} → "
                f"<span style='color:{theme.COLOR_DANGER};'>remover</span>"
            )
        return f"{ed.origem} → {ed.destino}"

    def flash(self) -> None:
        """Pisca brevemente (cartão recém-adicionado)."""
        self.setProperty("flash", True)
        _repolish(self)

        def apagar() -> None:
            self.setProperty("flash", False)
            _repolish(self)

        QTimer.singleShot(900, apagar)


class LoteScreen(QWidget):
    """Tela-lugar 'Lote' (índice 0 do QStackedWidget)."""

    abrir_arquivo = Signal(str)
    conferir_solicitado = Signal()
    cadastrar_codigo = Signal(str)
    abrir_verificador = Signal()
    abrir_codigos = Signal()
    abrir_historico = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("LoteScreen")
        self._edicoes: list[Edicao] = []
        self._cards: list[_EdicaoCard] = []
        self._biblioteca: list[tuple[str, str]] | None = None
        self._frequentes: list[str] | None = None
        self._config_nome: str = "sem configuração"
        self._expandido_idx: int | None = None  # cartão com acordeão aberto
        self._editing_idx: int | None = None  # cartão sob edição ativa

        # Layout raiz — conteúdo centralizado, largura máx ~1240px (zonas WSD v2.0).
        outer = QHBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)
        outer.addStretch(1)

        content = QWidget()
        content.setObjectName("LoteContent")
        content.setMaximumWidth(theme.DIM_CONTENT_MAX)
        content.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        col = QVBoxLayout(content)
        col.setContentsMargins(theme.SP_24, theme.SP_16, theme.SP_24, theme.SP_16)
        col.setSpacing(theme.SP_12)
        col.addWidget(self._build_editor_zone())       # zona 1: Editor de Lote (topo)
        col.addWidget(self._build_work_zone(), stretch=1)  # zona 2: Área de Trabalho
        col.addWidget(self._build_footer_zone())       # zona 3: rodapé de resumo

        outer.addWidget(content, stretch=20)
        outer.addStretch(1)

        # Painel direito deslizante (esqueleto) — overlay sobre a tela.
        self._build_slide_panel()
        self._update_work_count()
        self._render_lote()

    # ============ construção (zonas WSD v2.0) ============
    def _build_editor_zone(self) -> QWidget:
        zona = QFrame()
        zona.setObjectName("LoteEditorZone")
        zona.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        rlay = QVBoxLayout(zona)
        rlay.setContentsMargins(theme.SP_16, theme.SP_16, theme.SP_16, theme.SP_16)
        rlay.setSpacing(theme.SP_12)

        # Cabeçalho: título + chip de estado + abrir/salvar configuração
        phead = QHBoxLayout()
        phead.setSpacing(theme.SP_12)
        titulo = QLabel("Editar Lote")
        titulo.setObjectName("PTitle")
        phead.addWidget(titulo)
        self._chip = QLabel("vazio")
        self._chip.setObjectName("LoteChip")
        self._chip.setProperty("estado", "mut")
        phead.addWidget(self._chip)
        phead.addStretch(1)
        self._btn_codigos = QPushButton("Códigos")
        self._btn_codigos.setObjectName("GhostBtnV4")
        self._btn_codigos.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_codigos.setToolTip("Abrir a biblioteca de códigos")
        self._btn_codigos.clicked.connect(self.abrir_codigos.emit)
        phead.addWidget(self._btn_codigos)
        self._btn_historico = QPushButton("Histórico")
        self._btn_historico.setObjectName("GhostBtnV4")
        self._btn_historico.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_historico.setToolTip("Ver o histórico de publicações")
        self._btn_historico.clicked.connect(self.abrir_historico.emit)
        phead.addWidget(self._btn_historico)
        self._btn_abrir = QPushButton("Abrir configuração")
        self._btn_abrir.setObjectName("GhostBtnV4")
        self._btn_abrir.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_abrir.setToolTip("Carregar um conjunto de edições salvo")
        self._btn_abrir.clicked.connect(self._on_abrir_config)
        phead.addWidget(self._btn_abrir)
        self._btn_salvar = QPushButton("Salvar configuração")
        self._btn_salvar.setObjectName("GhostBtnV4")
        self._btn_salvar.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_salvar.setToolTip("Salvar as edições atuais com um nome (sem os programas)")
        self._btn_salvar.clicked.connect(self._on_salvar_config)
        phead.addWidget(self._btn_salvar)
        rlay.addLayout(phead)

        # Banner de edição ativa
        self.edit_banner = QFrame()
        self.edit_banner.setObjectName("CompEditBanner")
        self.edit_banner.setVisible(False)
        eb_lay = QHBoxLayout(self.edit_banner)
        eb_lay.setContentsMargins(12, 8, 12, 8)
        self.edit_banner_label = QLabel("Editando edição 01")
        self.edit_banner_label.setObjectName("CebTxt")
        eb_lay.addWidget(self.edit_banner_label)
        eb_lay.addStretch(1)
        self.btn_cancel_edit = QPushButton("Cancelar")
        self.btn_cancel_edit.setObjectName("GhostBtnV4")
        self.btn_cancel_edit.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_cancel_edit.clicked.connect(self._on_cancelar_edicao)
        eb_lay.addWidget(self.btn_cancel_edit)
        rlay.addWidget(self.edit_banner)

        # Compositor com abas (monta a edição ativa)
        self.compositor = CompositorV4()
        self.compositor.adicionar.connect(self._on_adicionar)
        self.compositor.cadastrar_codigo.connect(self.cadastrar_codigo.emit)
        rlay.addWidget(self.compositor)
        return zona

    def _build_work_zone(self) -> QWidget:
        zona = QFrame()
        zona.setObjectName("LoteWorkZone")
        zona.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        wlay = QVBoxLayout(zona)
        wlay.setContentsMargins(0, 0, 0, 0)
        wlay.setSpacing(0)

        # Toolbar do cartão: contador de programas + ação auxiliar.
        tb = QFrame()
        tb.setObjectName("LoteWorkToolbar")
        tb.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        tlay = QHBoxLayout(tb)
        tlay.setContentsMargins(theme.SP_16, theme.SP_12, theme.SP_16, theme.SP_12)
        tlay.setSpacing(theme.SP_12)
        self._work_count = QLabel("0 programas na área de trabalho")
        self._work_count.setObjectName("WorkCount")
        tlay.addWidget(self._work_count)
        tlay.addStretch(1)
        self._btn_addprog = QPushButton("+ Adicionar programas")
        self._btn_addprog.setObjectName("BtnAddProg")
        self._btn_addprog.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_addprog.setToolTip("Importar programas da pasta para a área de trabalho")
        self._btn_addprog.clicked.connect(self.open_slide_import)
        tlay.addWidget(self._btn_addprog)
        wlay.addWidget(tb)

        # Programas (área de trabalho — linha por programa).
        self.program_list = ProgramListV4()
        # Lápis na linha = Editar rápido no painel deslizante (Editor completo = menu).
        self.program_list.abrir_arquivo.connect(self.open_slide_editor)
        self.program_list.selecao_alterada.connect(self._on_selecao_alterada)
        self.program_list.programas_alterados.connect(self._on_selecao_alterada)
        self.program_list.programas_alterados.connect(self._update_work_count)
        self.program_list.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        wlay.addWidget(self.program_list, stretch=2)

        # Lote de edições (cartões) — transitório; vira chips por linha na Seção 4.
        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        host = QWidget()
        self._lista_lay = QVBoxLayout(host)
        self._lista_lay.setContentsMargins(theme.SP_8, theme.SP_8, theme.SP_8, theme.SP_8)
        self._lista_lay.setSpacing(8)
        self._lista_lay.addStretch(1)
        self._scroll.setWidget(host)
        wlay.addWidget(self._scroll, stretch=1)

        self._empty = self._build_empty()
        wlay.addWidget(self._empty, stretch=1)
        return zona

    def _build_footer_zone(self) -> QWidget:
        zona = QFrame()
        zona.setObjectName("LoteFooter")
        zona.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        zona.setFixedHeight(theme.DIM_BOTTOM)
        flay = QHBoxLayout(zona)
        flay.setContentsMargins(theme.SP_24, theme.SP_8, theme.SP_16, theme.SP_8)
        flay.setSpacing(theme.SP_16)
        self._facts = QLabel()
        self._facts.setObjectName("LoteFacts")
        flay.addWidget(self._facts)
        flay.addStretch(1)
        self._btn_verif = QPushButton("Abrir no Verificador")
        self._btn_verif.setObjectName("BtnVerif")
        self._btn_verif.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_verif.setToolTip("Verificação dedicada (tela própria)")
        self._btn_verif.setEnabled(False)
        self._btn_verif.clicked.connect(self.abrir_verificador.emit)
        flay.addWidget(self._btn_verif)
        # Divisor: separa o risco do Verificador (não grava) do Executar (grava).
        div = QLabel()
        div.setObjectName("FooterDivider")
        div.setFixedSize(1, 32)
        flay.addWidget(div)
        self._cta = _CtaButton(
            "EXECUTAR →",
            "confirma o lote, grava os programas e mostra o relatório")
        self._cta.clicado.connect(self.conferir_solicitado.emit)
        flay.addWidget(self._cta)
        return zona

    def _build_slide_panel(self) -> None:
        """Painel direito deslizante: dois modos (Editar G-code · Importar pasta)."""
        self._scrim = QWidget(self)
        self._scrim.setObjectName("LoteScrim")
        self._scrim.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self._scrim.installEventFilter(self)
        self._scrim.hide()

        self._slide = QFrame(self)
        self._slide.setObjectName("LoteSlide")
        self._slide.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        slay = QVBoxLayout(self._slide)
        slay.setContentsMargins(0, 0, 0, 0)
        slay.setSpacing(0)

        self._slide_stack = QStackedWidget()
        # Modo 0 — Editar G-code (motor compartilhado; tem cabeçalho/Salvar próprios).
        self._slide_editor = EditorPanel(library=[])
        self._slide_editor.closeRequested.connect(self.close_slide)
        self._slide_stack.addWidget(self._slide_editor)
        # Modo 1 — Importar pasta (placeholder; usa o seletor nativo por ora).
        imp = QWidget()
        imp_lay = QVBoxLayout(imp)
        imp_lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        imp_lay.setSpacing(theme.SP_12)
        imp_t = QLabel("Importar programas")
        imp_t.setObjectName("EmptyT1")
        imp_t.setAlignment(Qt.AlignmentFlag.AlignCenter)
        imp_btn = QPushButton("Escolher programas…")
        imp_btn.setObjectName("CompAddBtn")
        imp_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        imp_btn.clicked.connect(
            lambda: (self.program_list.adicionar_dialogo(), self.close_slide()))
        imp_lay.addWidget(imp_t)
        imp_lay.addWidget(imp_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        self._slide_stack.addWidget(imp)
        slay.addWidget(self._slide_stack)

        self._slide.hide()
        self._slide_anim = QPropertyAnimation(self._slide, b"geometry")
        self._slide_anim.setDuration(180)
        self._slide_anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    def _slide_geoms(self) -> tuple[QRect, QRect]:
        """Retorna (fora-da-tela, na-tela) para a largura ~½ atual."""
        largura = max(560, min(int(self.width() * 0.5), 980))
        dentro = QRect(self.width() - largura, 0, largura, self.height())
        fora = QRect(self.width(), 0, largura, self.height())
        return fora, dentro

    def _abrir_slide(self) -> None:
        self._scrim.setGeometry(0, 0, self.width(), self.height())
        self._scrim.show()
        self._scrim.raise_()
        fora, dentro = self._slide_geoms()
        self._slide.setGeometry(fora)
        self._slide.show()
        self._slide.raise_()
        self._slide_anim.stop()
        self._slide_anim.setStartValue(fora)
        self._slide_anim.setEndValue(dentro)
        self._slide_anim.start()

    def open_slide_editor(self, caminho: str) -> None:
        """Abre o painel no modo Editar G-code com o arquivo carregado."""
        self._slide_stack.setCurrentIndex(0)
        self._slide_editor.abrir(Path(caminho))
        self._abrir_slide()

    def open_slide_import(self) -> None:
        """Abre o painel no modo Importar pasta."""
        self._slide_stack.setCurrentIndex(1)
        self._abrir_slide()

    def close_slide(self) -> None:
        if not self._slide.isVisible():
            return
        fora, _ = self._slide_geoms()
        self._slide_anim.stop()
        self._slide_anim.setStartValue(self._slide.geometry())
        self._slide_anim.setEndValue(fora)

        def _fim() -> None:
            self._slide.hide()
            self._scrim.hide()
            self._slide_anim.finished.disconnect(_fim)

        self._slide_anim.finished.connect(_fim)
        self._slide_anim.start()

    def eventFilter(self, obj, event) -> bool:  # noqa: N802, ANN001 (Qt override)
        if obj is self._scrim and event.type() == QEvent.Type.MouseButtonPress:
            self.close_slide()
            return True
        return super().eventFilter(obj, event)

    def _update_work_count(self) -> None:
        n = len(self.program_list.get_paths())
        plural = "" if n == 1 else "s"
        self._work_count.setText(f"{n} programa{plural} na área de trabalho")
        self.compositor.set_await_import(n == 0)

    def _reposition_slide(self) -> None:
        if not hasattr(self, "_slide"):
            return
        self._scrim.setGeometry(0, 0, self.width(), self.height())
        largura = max(560, min(int(self.width() * 0.5), 980))
        self._slide.setGeometry(self.width() - largura, 0, largura, self.height())

    def resizeEvent(self, event) -> None:  # noqa: N802, ANN001 (Qt override)
        super().resizeEvent(event)
        self._reposition_slide()

    def _build_empty(self) -> QWidget:
        box = QFrame()
        box.setObjectName("EmptyState")
        lay = QVBoxLayout(box)
        lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.setSpacing(12)
        ic = QLabel()
        ic.setObjectName("EmptyIcon")
        ic.setPixmap(icon_pixmap("grid", 36, theme.COLOR_TEXT_TERTIARY))
        ic.setAlignment(Qt.AlignmentFlag.AlignCenter)
        t1 = QLabel("Lote vazio")
        t1.setObjectName("EmptyT1")
        t1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        t2 = QLabel(
            "Monte uma edição acima — troca de código ou bloco a inserir — e clique em "
            "“+ Adicionar ao lote”. Ou carregue uma configuração salva no topo.")
        t2.setObjectName("EmptyT2")
        t2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        t2.setWordWrap(True)
        lay.addWidget(ic)
        lay.addWidget(t1)
        lay.addWidget(t2)
        return box

    # ============ API pública (Blocos 5/6 usam) ============
    def set_biblioteca(
        self, biblioteca: list[tuple[str, str]], frequentes: list[str] | None = None
    ) -> None:
        """Biblioteca real (código, descrição) para o compositor e os dropdowns
        inline dos cartões de troca."""
        self._biblioteca = list(biblioteca)
        self._frequentes = list(frequentes) if frequentes is not None else None
        self.compositor.set_biblioteca(biblioteca, frequentes)
        self._render_lote()

    def get_edicoes(self) -> list[Edicao]:
        return list(self._edicoes)

    def limpar_edicoes(self) -> None:
        self._edicoes = []
        self._render_lote()

    def set_edicoes(self, edicoes: list[Edicao]) -> None:
        """Substitui o lote de edições (ex.: ao carregar uma receita salva)."""
        self._edicoes = list(edicoes)
        self._render_lote()

    def tem_edicoes(self) -> bool:
        return bool(self._edicoes)

    def config_nome(self) -> str:
        """Nome da configuração ativa (rótulo da publicação no Histórico)."""
        return self._config_nome

    # ============ configurações salvas (salvar/abrir) ============
    def _on_salvar_config(self) -> None:
        troca = self.compositor.troca_atual()
        if troca is None:
            QMessageBox.information(
                self,
                "Salvar configuração",
                "Campos da aba ativa vazios ou inválidos. Preencha-os antes de salvar.")
            return
        nome, ok = QInputDialog.getText(
            self, "Salvar configuração", "Nome da configuração:")
        nome = nome.strip()
        if not ok or not nome:
            return
        if config_store.config_exists(nome):
            resp = QMessageBox.question(
                self,
                "Sobrescrever?",
                f"Já existe a configuração “{nome}”. Sobrescrever?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            )
            if resp != QMessageBox.StandardButton.Yes:
                return
        try:
            config_store.save_config(nome, troca)
        except config_store.ConfigError as exc:
            QMessageBox.warning(self, "Nome inválido", str(exc))
            return
        self._config_nome = nome

    def _on_abrir_config(self) -> None:
        nomes = config_store.list_configs()
        if not nomes:
            QMessageBox.information(
                self, "Abrir configuração", "Nenhuma configuração salva ainda.")
            return
        menu = QMenu(self)
        for nome in nomes:
            menu.addAction(nome, lambda n=nome: self._carregar_config(n))
        menu.exec(self._btn_abrir.mapToGlobal(self._btn_abrir.rect().bottomLeft()))

    def _carregar_config(self, nome: str) -> None:
        try:
            troca = config_store.load_config(nome)
        except config_store.ConfigError as exc:
            QMessageBox.warning(self, "Configuração inválida", str(exc))
            return
        # Carrega a troca nos campos do compositor — NÃO vira cartão. O operador
        # confere, marca os programas e clica "+ Adicionar ao lote".
        self._config_nome = nome
        self.compositor.carregar_edicao(troca, como_edicao=False)

    # ============ atribuir aos marcados ============
    def _on_atribuir_marcados(self, idx: int) -> None:
        marcados = tuple(str(p) for p in self.program_list.get_marcados())
        if not marcados:
            return
        self._edicoes[idx] = replace(self._edicoes[idx], programas=marcados)
        self._render_lote()

    # ============ lote de edições ============
    def _conflitos_por_origem(self) -> dict[str, int]:
        contagem: dict[str, int] = {}
        for ed in self._edicoes:
            if ed.tipo == "swap":
                contagem[ed.origem] = contagem.get(ed.origem, 0) + 1
        return contagem

    @staticmethod
    def _nome_final(ed: Edicao) -> str | None:
        """Nome final (com extensão) de uma renomeação, minúsculo; None se N/A."""
        if ed.tipo != "rename" or not ed.programas:
            return None
        return (ed.novo_nome + Path(ed.programas[0]).suffix).lower()

    def _conflitos_por_nome(self) -> dict[str, int]:
        contagem: dict[str, int] = {}
        for ed in self._edicoes:
            final = self._nome_final(ed)
            if final is not None:
                contagem[final] = contagem.get(final, 0) + 1
        return contagem

    def _build_chips_map(self) -> dict[str, list[tuple[str, str, bool]]]:
        """Mapa caminho-do-programa → lista de chips ``(op, rótulo, conflito)``."""
        origem = self._conflitos_por_origem()
        nomes = self._conflitos_por_nome()
        mapa: dict[str, list[tuple[str, str, bool]]] = {}
        for ed in self._edicoes:
            if ed.tipo == "rename":
                final = self._nome_final(ed)
                conflito = final is not None and nomes.get(final, 0) > 1
                op, rotulo = "ren", "Renomear"
            elif ed.tipo == "ins":
                conflito = False
                op, rotulo = "ins", "Inserir"
            else:  # swap (ou remover = troca por vazio)
                conflito = origem.get(ed.origem, 0) > 1
                op, rotulo = ("rem", "Remover") if ed.remover else ("sub", "Substituir")
            for prog in ed.programas:
                mapa.setdefault(prog, []).append((op, rotulo, conflito))
        return mapa

    def _on_adicionar(self, ed: Edicao) -> None:
        if self._editing_idx is not None:
            self._edicoes[self._editing_idx] = ed
            self._editing_idx = None
            self.edit_banner.setVisible(False)
            self.program_list.desmarcar_todos()
            self._render_lote()
        else:
            self._edicoes.append(ed)
            # Renomear é 1 por vez: limpa a seleção única para preparar a próxima.
            if ed.tipo == "rename":
                self.program_list.desmarcar_todos()
            self._render_lote(flash=True)

    def _on_excluir(self, i: int) -> None:
        del self._edicoes[i]
        if self._editing_idx is not None:
            if i == self._editing_idx:
                self._on_cancelar_edicao()
            elif i < self._editing_idx:
                self._editing_idx -= 1
        self._render_lote()

    def _on_duplicar(self, i: int) -> None:
        self._edicoes.insert(i + 1, self._edicoes[i].duplicada())
        if self._editing_idx is not None:
            if i <= self._editing_idx:
                self._editing_idx += 1
        self._render_lote()

    def _on_editar(self, i: int) -> None:
        self._editing_idx = i
        ed = self._edicoes[i]
        self.compositor.carregar_edicao(ed, como_edicao=True)
        if ed.tipo == "rename" and ed.programas:
            self.program_list.marcar_apenas(Path(ed.programas[0]))
        else:
            self.program_list.set_marcados(ed.programas)
        self.edit_banner_label.setText(f"Editando edição {i + 1:02d}")
        self.edit_banner.setVisible(True)
        self._render_lote()

    def _on_cancelar_edicao(self) -> None:
        self._editing_idx = None
        self.compositor.clear()
        self.edit_banner.setVisible(False)
        self.program_list.desmarcar_todos()
        self._render_lote()

    def _on_origem(self, i: int, code: str) -> None:
        if 0 <= i < len(self._edicoes) and self._edicoes[i].origem != code:
            self._edicoes[i] = replace(self._edicoes[i], origem=code)
            self._render_lote()

    def _on_destino(self, i: int, code: str, remover: bool) -> None:
        if 0 <= i < len(self._edicoes):
            ed = self._edicoes[i]
            if ed.destino != code or ed.remover != remover:
                self._edicoes[i] = replace(ed, destino=code, remover=remover)
                self._render_lote()

    def _on_programas(self, i: int, programas: tuple[str, ...]) -> None:
        if 0 <= i < len(self._edicoes) and self._edicoes[i].programas != programas:
            self._edicoes[i] = replace(self._edicoes[i], programas=tuple(programas))
            self._render_lote()

    def _on_expandido(self, i: int, on: bool) -> None:
        self._expandido_idx = i if on else None

    def _render_lote(self, flash: bool = False) -> None:
        for card in self._cards:
            card.setParent(None)
            card.deleteLater()
        self._cards = []

        origem = self._conflitos_por_origem()
        nomes = self._conflitos_por_nome()
        for i, ed in enumerate(self._edicoes):
            if ed.tipo == "rename":
                final = self._nome_final(ed)
                conflito = final is not None and nomes.get(final, 0) > 1
            else:
                conflito = ed.tipo == "swap" and origem.get(ed.origem, 0) > 1
            card = _EdicaoCard(
                i, ed, conflito, self._biblioteca, self._frequentes)
            card.set_editing(i == self._editing_idx)
            card.editar.connect(lambda i=i: self._on_editar(i))
            card.duplicar.connect(lambda i=i: self._on_duplicar(i))
            card.excluir.connect(lambda i=i: self._on_excluir(i))
            card.atribuir_marcados.connect(
                lambda i=i: self._on_atribuir_marcados(i))
            card.programas_alterados.connect(
                lambda progs, i=i: self._on_programas(i, progs))
            card.expandido_alterado.connect(
                lambda on, i=i: self._on_expandido(i, on))
            self._lista_lay.insertWidget(self._lista_lay.count() - 1, card)
            self._cards.append(card)

        # Reabre o acordeão que o usuário tinha aberto antes do re-render.
        if self._expandido_idx is not None and 0 <= self._expandido_idx < len(self._cards):
            self._cards[self._expandido_idx].set_expandido(True)

        tem = bool(self._edicoes)
        self._scroll.setVisible(tem)
        self._empty.setVisible(not tem)
        if flash and self._cards:
            ultimo = self._cards[-1]
            ultimo.flash()
            QTimer.singleShot(0, lambda: self._scroll.ensureWidgetVisible(ultimo))

        self.program_list.set_chips_por_programa(self._build_chips_map())
        self._update_chip()
        self._refresh_cta()

    def _update_chip(self) -> None:
        if not self._edicoes:
            texto, estado = "vazio", "mut"
        else:
            origem = self._conflitos_por_origem()
            nomes = self._conflitos_por_nome()
            n_conf = (
                sum(1 for n in origem.values() if n > 1)
                + sum(1 for n in nomes.values() if n > 1)
            )
            if n_conf:
                plural = "s" if n_conf > 1 else ""
                texto, estado = f"! {n_conf} conflito{plural}", "warn"
            else:
                n = len(self._edicoes)
                texto = f"{n} edição" if n == 1 else f"{n} edições"
                estado = "ok"
        self._chip.setText(texto)
        self._chip.setProperty("estado", estado)
        _repolish(self._chip)

    # ============ CTA ============
    def _on_selecao_alterada(self) -> None:
        self.compositor.set_marcados(self.program_list.get_marcados())
        self._refresh_cta()

    def _refresh_cta(self) -> None:
        n = len(self._edicoes)
        total = sum(len(ed.programas) for ed in self._edicoes)
        origem = self._conflitos_por_origem()
        nomes = self._conflitos_por_nome()
        n_avisos = (
            sum(1 for c in origem.values() if c > 1)
            + sum(1 for c in nomes.values() if c > 1)
        )
        ed_txt = "1 edição" if n == 1 else f"{n} edições"
        pr_txt = (
            "1 programa no total" if total == 1
            else f"{total} programas no total")
        av_txt = "1 aviso" if n_avisos == 1 else f"{n_avisos} avisos"
        self._facts.setText(f"{ed_txt} · {pr_txt} · {av_txt}")

        sem_prog = [i for i, ed in enumerate(self._edicoes) if not ed.programas]
        habilita = n > 0 and not sem_prog
        self._cta.setEnabled(habilita)
        if n == 0:
            self._cta.setToolTip("Adicione ao menos 1 edição ao lote")
        elif sem_prog:
            self._cta.setToolTip(
                f"A edição {sem_prog[0] + 1:02d} está sem programas — "
                "abra “programas” no cartão e desfaça as remoções, ou exclua a edição")
        else:
            self._cta.setToolTip("Varre os programas de cada edição e mostra a conferência")

        marcados = self.program_list.get_marcados()
        self._btn_verif.setEnabled(len(marcados) > 0)
        if len(marcados) > 0:
            self._btn_verif.setToolTip("Abrir o relatório de verificação dedicada")
        else:
            self._btn_verif.setToolTip("Selecione ao menos um programa na Área de Trabalho para habilitar o Verificador")
