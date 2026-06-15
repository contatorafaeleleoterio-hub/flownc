"""Tela Lote (mockup v4): Programas (esquerda) + Compositor/Lote de edições (direita).

Bloco 4: o painel direito ganhou o `CompositorV4` (abas Trocar código / ➕ Inserir
bloco), a lista de edições como cartões numerados (✎ ⧉ ✕, conflito âmbar), o chip
de estado do lote e o CTA "Conferir lote →" com a regra de habilitação. O modal de
Conferência liga no CTA pelo sinal `conferir_solicitado` (Bloco 5).
"""
from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QIcon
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
    QVBoxLayout,
    QWidget,
)

from core import config_store
from ui import theme
from ui.icons import icon_pixmap
from ui.components.compositor_v4 import CompositorV4, Edicao, LibDropdown
from ui.components.program_list_v4 import ProgramListV4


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
        self.setMinimumHeight(64)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 10, 16, 10)
        lay.setSpacing(4)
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

    Troca (`swap`): origem e destino são dropdowns editáveis inline; emite
    `origem_alterada`/`destino_alterada`. Bloco (`ins`): resumo textual + ✎ que
    volta ao compositor. Os dois mostram **"N programas"** (abre o popup com
    desfazer, emite `programas_alterados`), ⧉ duplicar e ✕ excluir.
    """

    editar = Signal()
    duplicar = Signal()
    excluir = Signal()
    origem_alterada = Signal(str)
    destino_alterada = Signal(str, bool)  # (codigo, remover)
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
        # Renomear sempre carrega 1 programa (o alvo); não usa o estado "sem programas".
        sem_prog = len(ed.programas) == 0 and not is_rename
        self.setProperty("warn", conflito or sem_prog)
        self._riscados: set[int] = set()
        self._prog_labels: list[QLabel] = []
        self._expanded = False

        lay = QVBoxLayout(self)
        lay.setContentsMargins(12, 8, 12, 8)
        lay.setSpacing(8)

        linha = QHBoxLayout()
        linha.setSpacing(8)
        idx = QLabel(f"{indice + 1:02d}")
        idx.setObjectName("RIdx")
        linha.addWidget(idx)

        if ed.tipo == "swap":
            self.drop_o = LibDropdown(big=False)
            self.drop_o.setFixedWidth(128)
            if biblioteca is not None:
                self.drop_o.set_biblioteca(biblioteca, frequentes)
            self.drop_o.set_value(ed.origem)
            self.drop_o.alterado.connect(
                lambda: self.origem_alterada.emit(self.drop_o.value()))
            linha.addWidget(self.drop_o)
            seta = QLabel("→")
            seta.setObjectName("RArrow")
            linha.addWidget(seta)
            self.drop_d = LibDropdown(big=False, com_remover=True)
            self.drop_d.setFixedWidth(128)
            if biblioteca is not None:
                self.drop_d.set_biblioteca(biblioteca, frequentes)
            self.drop_d.set_value(ed.destino, remover=ed.remover)
            self.drop_d.alterado.connect(
                lambda: self.destino_alterada.emit(
                    self.drop_d.value(), self.drop_d.is_remove()))
            linha.addWidget(self.drop_d)
            linha.addStretch(1)
        else:
            formula = QLabel(self._formula(ed))
            formula.setObjectName("RFormula")
            formula.setTextFormat(Qt.TextFormat.RichText)
            linha.addWidget(formula, stretch=1)
            btn_ed = QPushButton()
            btn_ed.setObjectName("RcAct")
            btn_ed.setIcon(QIcon(icon_pixmap("pencil", 16, theme.COLOR_TEXT_SECONDARY)))
            btn_ed.setFixedSize(32, 32)
            btn_ed.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_ed.setToolTip("Editar (volta ao compositor)")
            btn_ed.clicked.connect(self.editar.emit)
            linha.addWidget(btn_ed)

        # "N programas ▾" — expande/recolhe a lista de programas dentro do cartão.
        # Renomear é 1 programa fixo (sem escopo) e não oferece esse seletor.
        if not is_rename:
            self._btn_prog = QPushButton()
            self._btn_prog.setObjectName("RcProg")
            self._btn_prog.setProperty("warn", sem_prog)
            self._btn_prog.setCursor(Qt.CursorShape.PointingHandCursor)
            self._btn_prog.setToolTip("Ver/editar os programas desta edição")
            self._btn_prog.clicked.connect(self._toggle_prog)
            linha.addWidget(self._btn_prog)

            # Duplicar (ícone) — renomear não duplica (geraria nome igual).
            btn_dup = QPushButton()
            btn_dup.setObjectName("RcAct")
            btn_dup.setIcon(QIcon(icon_pixmap("copy", 16, theme.COLOR_TEXT_SECONDARY)))
            btn_dup.setFixedSize(32, 32)
            btn_dup.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_dup.setToolTip("Duplicar")
            btn_dup.clicked.connect(self.duplicar.emit)
            linha.addWidget(btn_dup)
        # excluir ("×" latin-1, presente em qualquer fonte).
        btn_x = QPushButton("×")
        btn_x.setObjectName("RcActDel")
        btn_x.setFixedSize(32, 32)
        btn_x.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_x.setToolTip("Remover do lote")
        btn_x.clicked.connect(self.excluir.emit)
        linha.addWidget(btn_x)
        lay.addLayout(linha)

        if sem_prog:
            aviso = QLabel(
                "Sem programas — adicione programas (em “+ programas”) ou remova esta edição.")
            aviso.setObjectName("RcConflict")
            lay.addWidget(aviso)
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

        # Área expansível (acordeão): a lista de programas desta edição, em
        # largura total, oculta por padrão. Renomear não tem escopo (1 programa).
        if not is_rename:
            self._prog_expand = self._build_prog_expand()
            self._prog_expand.setVisible(False)
            lay.addWidget(self._prog_expand)
            self._sync_btn_prog()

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
            row = QHBoxLayout()
            row.setSpacing(8)
            nome = QLabel(Path(prog).name)
            nome.setObjectName("ProgPopName")
            nome.setToolTip(prog)
            self._prog_labels.append(nome)
            row.addWidget(nome, stretch=1)
            btn = QPushButton("×")
            btn.setObjectName("ProgPopX")
            btn.setFixedHeight(24)
            btn.setMinimumWidth(72)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setToolTip("Remover desta edição")
            btn.clicked.connect(lambda _=False, idx=i, b=btn: self._toggle_risca(idx, b))
            row.addWidget(btn)
            wrap = QWidget()
            wrap.setLayout(row)
            lst.addWidget(wrap)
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

    def _toggle_risca(self, idx: int, btn: QPushButton) -> None:
        lbl = self._prog_labels[idx]
        fonte = lbl.font()
        if idx in self._riscados:
            self._riscados.discard(idx)
            fonte.setStrikeOut(False)
            btn.setText("×")
            btn.setToolTip("Remover desta edição")
        else:
            self._riscados.add(idx)
            fonte.setStrikeOut(True)
            btn.setText("desfazer")
            btn.setToolTip("Manter na edição")
        lbl.setFont(fonte)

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

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("LoteScreen")
        self._edicoes: list[Edicao] = []
        self._cards: list[_EdicaoCard] = []
        self._biblioteca: list[tuple[str, str]] | None = None
        self._frequentes: list[str] | None = None
        self._config_nome: str = "sem configuração"
        self._expandido_idx: int | None = None  # cartão com acordeão aberto

        lay = QHBoxLayout(self)
        lay.setContentsMargins(16, 16, 16, 16)
        lay.setSpacing(16)

        # Coluna esquerda — Programas
        self.program_list = ProgramListV4()
        self.program_list.abrir_arquivo.connect(self.abrir_arquivo.emit)
        self.program_list.selecao_alterada.connect(self._on_selecao_alterada)
        self.program_list.programas_alterados.connect(self._on_selecao_alterada)
        # Programas é praticamente estático (só seleção): fica um pouco menor. O
        # painel direito (edição/conferência/ações) recebe a prioridade de largura.
        # Expanding nos dois é o que faz o `stretch` valer — sem isso o sizeHint
        # da tabela de programas dominaria e os painéis ficariam quase iguais.
        self.program_list.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        lay.addWidget(self.program_list, stretch=2)

        # Coluna direita — Editar Lote (área de interação principal, ganha ~60%)
        painel_dir = self._build_right()
        painel_dir.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        lay.addWidget(painel_dir, stretch=3)
        self._render_lote()

    # ============ construção (painel direito) ============
    def _build_right(self) -> QWidget:
        painel = QFrame()
        painel.setObjectName("LotePanelRight")
        painel.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        rlay = QVBoxLayout(painel)
        rlay.setContentsMargins(16, 16, 16, 16)
        rlay.setSpacing(12)

        # Cabeçalho: título + chip de estado
        phead = QHBoxLayout()
        phead.setSpacing(12)
        titulo = QLabel("Editar Lote")
        titulo.setObjectName("PTitle")
        phead.addWidget(titulo)
        self._chip = QLabel("vazio")
        self._chip.setObjectName("LoteChip")
        self._chip.setProperty("estado", "mut")
        phead.addWidget(self._chip)
        phead.addStretch(1)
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

        # Compositor com abas
        self.compositor = CompositorV4()
        self.compositor.adicionar.connect(self._on_adicionar)
        rlay.addWidget(self.compositor)

        # Lista de edições (cartões) + estado vazio
        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        host = QWidget()
        self._lista_lay = QVBoxLayout(host)
        self._lista_lay.setContentsMargins(0, 0, 0, 0)
        self._lista_lay.setSpacing(8)
        self._lista_lay.addStretch(1)
        self._scroll.setWidget(host)
        rlay.addWidget(self._scroll, stretch=1)

        self._empty = self._build_empty()
        rlay.addWidget(self._empty, stretch=1)

        # Rodapé: "Aplicar aos marcados" + facts + CTA
        self._btn_aplicar = QPushButton("Aplicar aos marcados")
        self._btn_aplicar.setObjectName("GhostBtnV4")
        self._btn_aplicar.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_aplicar.clicked.connect(self._on_aplicar_marcados)
        rlay.addWidget(self._btn_aplicar)

        self._facts = QLabel()
        self._facts.setObjectName("LoteFacts")
        rlay.addWidget(self._facts)

        self._cta = _CtaButton(
            "CONFERIR LOTE →",
            "varre os programas e mostra os números reais — nada é gravado")
        self._cta.clicado.connect(self.conferir_solicitado.emit)
        rlay.addWidget(self._cta)
        return painel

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
                "Preencha “Código de origem” e “Trocar por” antes de salvar.")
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

    # ============ aplicar aos marcados ============
    def _on_aplicar_marcados(self) -> None:
        marcados = tuple(str(p) for p in self.program_list.get_marcados())
        if not marcados:
            return
        mudou = False
        for i, ed in enumerate(self._edicoes):
            if not ed.programas:
                self._edicoes[i] = replace(ed, programas=marcados)
                mudou = True
        if mudou:
            self._render_lote()

    def _refresh_aplicar(self) -> None:
        sem_prog = any(not ed.programas for ed in self._edicoes)
        marcados = len(self.program_list.get_marcados())
        self._btn_aplicar.setEnabled(sem_prog and marcados > 0)
        if not self._edicoes:
            dica = "Carregue ou monte edições primeiro"
        elif not sem_prog:
            dica = "Todas as edições já têm programas"
        elif marcados == 0:
            dica = "Marque ao menos 1 programa"
        else:
            dica = "Atribui os programas marcados às edições que estão sem programas"
        self._btn_aplicar.setToolTip(dica)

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

    def _on_adicionar(self, ed: Edicao) -> None:
        self._edicoes.append(ed)
        # Renomear é 1 por vez: limpa a seleção única para preparar a próxima.
        if ed.tipo == "rename":
            self.program_list.desmarcar_todos()
        self._render_lote(flash=True)

    def _on_excluir(self, i: int) -> None:
        del self._edicoes[i]
        self._render_lote()

    def _on_duplicar(self, i: int) -> None:
        self._edicoes.insert(i + 1, self._edicoes[i].duplicada())
        self._render_lote()

    def _on_editar(self, i: int) -> None:
        ed = self._edicoes.pop(i)
        self._render_lote()
        # Renomear: remarca o programa alvo ANTES de carregar o nome (o
        # set_marcados dispara _rn_sync, que sobrescreveria o campo de nome).
        if ed.tipo == "rename" and ed.programas:
            self.program_list.marcar_apenas(Path(ed.programas[0]))
        self.compositor.carregar_edicao(ed)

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
            card.editar.connect(lambda i=i: self._on_editar(i))
            card.duplicar.connect(lambda i=i: self._on_duplicar(i))
            card.excluir.connect(lambda i=i: self._on_excluir(i))
            card.origem_alterada.connect(lambda code, i=i: self._on_origem(i, code))
            card.destino_alterada.connect(
                lambda code, rem, i=i: self._on_destino(i, code, rem))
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

        self._update_chip()
        self._refresh_cta()
        self._refresh_aplicar()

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
        self._refresh_aplicar()

    def _refresh_cta(self) -> None:
        n = len(self._edicoes)
        total = sum(len(ed.programas) for ed in self._edicoes)
        ed_txt = "1 edição" if n == 1 else f"{n} edições"
        pr_txt = (
            "1 programa no total" if total == 1
            else f"{total} programas no total")
        self._facts.setText(f"{ed_txt} · {pr_txt}")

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
