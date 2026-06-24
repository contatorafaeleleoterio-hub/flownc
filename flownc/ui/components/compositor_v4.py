"""CompositorV4: compositor de edições da tela Lote (mockup v4).

`QTabWidget` com duas abas — "Trocar código" e "+ Inserir bloco" — e um único
botão "+ Adicionar ao lote" abaixo, compartilhado pelas duas. O botão só habilita
com os campos obrigatórios da aba ativa preenchidos; remover é escolha explícita
("✕ Remover (sem código)" no dropdown de destino, estado vermelho).

Inclui o `LibDropdown` (dropdown pesquisável da biblioteca: busca + "★ Frequentes",
só o código visível, descrição no tooltip) e a dataclass `Edicao`, o item que o
compositor emite para o lote da `LoteScreen`.

FASE 2: a biblioteca exibida é a amostra fixa do mockup (`LIB_EXEMPLO`); a Fase 3
liga `set_biblioteca()` aos dados reais de `core/library_store.py`.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, replace
from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLayout,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QRadioButton,
    QScrollArea,
    QSizePolicy,
    QSpinBox,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from core.file_handler import read_file
from core.matcher import find_spans
from core.rename_file import nome_invalido
from ui.icons import icon_pixmap
from core.models import Mode

# Amostra da biblioteca (FASE 2) — espelha LIB/FREQ de mockups/painel-final.v4.html.
LIB_EXEMPLO: list[tuple[str, str]] = [
    ("M3", "Liga eixo-árvore (horário)"), ("M5", "Para eixo-árvore"),
    ("M6", "Troca de ferramenta"), ("M8", "Liga refrigeração"),
    ("M08", "Refrigeração (normalizado)"), ("M9", "Desliga refrigeração"),
    ("M30", "Fim de programa"), ("G54", "Origem de peça 1"),
    ("G55", "Origem de peça 2"), ("G43", "Compensação de altura"),
    ("T1", "Ferramenta 1"), ("T01", "Ferramenta 1 (normalizado)"),
    ("T1.0", "Ferramenta 1 (decimal)"), ("S1200", "Rotação 1200 rpm"),
    ("F150", "Avanço 150 mm/min"),
]
FREQ_EXEMPLO: list[str] = ["M8", "M08", "G54", "G55", "M6", "T1", "T01"]

_TXT_REMOVER = "× Remover (sem código)"


@dataclass(frozen=True)
class Edicao:
    """Uma edição do lote: troca (`swap`), bloco (`ins`) ou renomear (`rename`)."""

    tipo: str  # "swap" | "ins" | "rename"
    # swap
    origem: str = ""
    destino: str = ""
    remover: bool = False
    # ins
    texto: str = ""
    modo: str = "code"  # "code" | "line"
    codigo: str = ""
    linha: int = 1
    # rename: novo nome-base do arquivo (sem extensão; a extensão vem de `programas`)
    novo_nome: str = ""
    # escopo: programas que recebem esta edição (caminhos, snapshot ao adicionar).
    # Tupla (não lista) para manter o dataclass frozen/hashável; vazio = compat
    # com o comportamento antigo (aplica a todos os programas da varredura).
    programas: tuple[str, ...] = ()

    def duplicada(self) -> "Edicao":
        """Cópia completa (⧉) — preserva o tipo, o escopo e todos os campos."""
        return replace(self)


def _repolish(w: QWidget) -> None:
    style = w.style()
    style.unpolish(w)
    style.polish(w)


def _clear_layout(layout: QLayout) -> None:
    """Remove e descarta todos os widgets de um layout (guard p/ mypy)."""
    while layout.count():
        item = layout.takeAt(0)
        if item is None:
            continue
        w = item.widget()
        if w is not None:
            w.deleteLater()


class LibDropdown(QWidget):
    """Dropdown pesquisável da biblioteca (libdrop do v4).

    Botão com só o código (descrição no tooltip) que abre um popup com campo de
    busca, seção "★ Frequentes" e a lista completa. Com `com_remover=True`, o
    primeiro item é "✕ Remover (sem código)" e selecioná-lo deixa o botão
    vermelho com o texto "✕ remover".
    """

    alterado = Signal()

    def __init__(
        self,
        placeholder: str = "Selecione o código",
        com_remover: bool = False,
        big: bool = True,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._placeholder = placeholder
        self._com_remover = com_remover
        self._lib: list[tuple[str, str]] = list(LIB_EXEMPLO)
        self._freq: list[str] = list(FREQ_EXEMPLO)
        self._value = ""
        self._is_remove = False

        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        self.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        self._btn = QPushButton()
        self._btn.setObjectName("LibDropBtn")
        self._btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn.setFixedHeight(44 if big else 32)
        blay = QHBoxLayout(self._btn)
        blay.setContentsMargins(12, 0, 12, 0)
        self._code = QLabel()
        self._code.setObjectName("LibDropCode")
        self._caret = QLabel()
        self._caret.setObjectName("LibDropCaret")
        self._caret.setPixmap(icon_pixmap("caret-down", 14, "#4E6278"))
        for lbl in (self._code, self._caret):
            lbl.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        blay.addWidget(self._code)
        blay.addStretch(1)
        blay.addWidget(self._caret)
        self._btn.clicked.connect(self._abrir_popup)
        lay.addWidget(self._btn)

        self._pop: QFrame | None = None
        self._sync_btn()

    # ============ API pública ============
    def value(self) -> str:
        return self._value

    def is_remove(self) -> bool:
        return self._is_remove

    def set_biblioteca(
        self, biblioteca: list[tuple[str, str]], frequentes: list[str] | None = None
    ) -> None:
        self._lib = list(biblioteca)
        if frequentes is not None:
            self._freq = list(frequentes)

    def set_value(self, code: str, desc: str = "", remover: bool = False) -> None:
        self._value = code
        self._is_remove = bool(remover) and code == ""
        if code and not desc:
            desc = self._desc(code)
        self._btn.setToolTip(
            "Remove o código nos programas marcados" if self._is_remove else desc
        )
        self._sync_btn()
        self.alterado.emit()

    def clear(self) -> None:
        self.set_value("", "", remover=False)

    # ============ interno ============
    def _desc(self, code: str) -> str:
        return next((d for c, d in self._lib if c == code), "")

    def _sync_btn(self) -> None:
        empty = self._value == "" and not self._is_remove
        self._btn.setProperty("empty", empty)
        self._btn.setProperty("remove", self._is_remove)
        if self._is_remove:
            self._code.setText("× remover")
        else:
            self._code.setText(self._value or self._placeholder)
        for w in (self._btn, self._code):
            w.setProperty("empty", empty)
            w.setProperty("remove", self._is_remove)
            _repolish(w)

    def _abrir_popup(self) -> None:
        pop = QFrame(self, Qt.WindowType.Popup)
        pop.setObjectName("LibPop")
        pop.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        play = QVBoxLayout(pop)
        play.setContentsMargins(8, 8, 8, 8)
        play.setSpacing(8)

        busca = QLineEdit()
        busca.setObjectName("LibSearch")
        busca.setPlaceholderText("Procurar código…")
        busca.setClearButtonEnabled(True)
        play.addWidget(busca)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        host = QWidget()
        self._list_lay = QVBoxLayout(host)
        self._list_lay.setContentsMargins(0, 0, 0, 0)
        self._list_lay.setSpacing(2)
        scroll.setWidget(host)
        play.addWidget(scroll)

        busca.textChanged.connect(self._render_lista)
        self._pop = pop
        self._render_lista("")

        pop.setFixedWidth(max(240, self._btn.width()))
        pop.setMaximumHeight(280)
        abaixo = self._btn.mapToGlobal(self._btn.rect().bottomLeft())
        pop.move(abaixo.x(), abaixo.y() + 4)
        pop.show()
        busca.setFocus()

    def _render_lista(self, q: str) -> None:
        _clear_layout(self._list_lay)
        q = (q or "").strip().lower()

        def add_item(code: str, desc: str, remover: bool = False) -> None:
            it = QPushButton(_TXT_REMOVER if remover else code)
            it.setObjectName("LibItem")
            it.setProperty("remove", remover)
            it.setToolTip("Destino vazio = remover o código" if remover else desc)
            it.setCursor(Qt.CursorShape.PointingHandCursor)
            it.clicked.connect(lambda _=False, c=code, d=desc, r=remover: self._pick(c, d, r))
            self._list_lay.addWidget(it)

        def add_hint(texto: str) -> None:
            h = QLabel(texto)
            h.setObjectName("LibHint")
            self._list_lay.addWidget(h)

        if self._com_remover and not q:
            add_item("", "", remover=True)
        if not q:
            freq = [(c, d) for c, d in self._lib if c in self._freq]
            if freq:
                add_hint("★ Frequentes")
                for c, d in freq:
                    add_item(c, d)
            add_hint(f"Todos · {len(self._lib)}")
            for c, d in self._lib:
                add_item(c, d)
        else:
            achados = [
                (c, d) for c, d in self._lib
                if q in c.lower() or q in d.lower()
            ]
            if achados:
                for c, d in achados:
                    add_item(c, d)
            else:
                vazio = QLabel("Nenhum código")
                vazio.setObjectName("LibHint")
                self._list_lay.addWidget(vazio)
        self._list_lay.addStretch(1)

    def _pick(self, code: str, desc: str, remover: bool) -> None:
        if self._pop is not None:
            self._pop.close()
            self._pop = None
        self.set_value(code, desc, remover=remover)


class CompositorV4(QWidget):
    """Compositor com abas: monta uma `Edicao` e emite `adicionar` para o lote."""

    adicionar = Signal(object)  # Edicao

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("CompositorV4")
        self._marcados: list[Path] = []
        self._modelos: list[tuple[str, str, str]] = []  # (nome, descrição, texto)
        self._rn_counter = 1  # próximo número sugerido para renomear
        self._rn_width = 0    # largura de zeros à esquerda a preservar (0 = nenhuma)
        self._build()
        self._refresh_add()

    def clear(self) -> None:
        """Limpa todos os campos das abas e restaura o estado padrão."""
        self.drop_origem.clear()
        self.drop_destino.clear()
        self.ins_texto.clear()
        self.rn_nome.clear()
        self.rn_prefixo.clear()
        self.btn_add.setText("+ Adicionar ao lote")
        self._refresh_add()

    # ============ construção ============
    def _build(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(12)

        self.tabs = QTabWidget()
        self.tabs.setObjectName("CompTabs")
        self.tabs.addTab(self._build_swap(), "Trocar código")
        self.tabs.addTab(self._build_ins(), "+ Inserir bloco")
        self.tabs.addTab(self._build_rename(), "✎ Renomear programa")
        self.tabs.currentChanged.connect(self._on_tab_changed)
        # Cada aba tem altura natural diferente; sem isto o QTabWidget assume a
        # altura da MAIOR (Inserir bloco) e a aba de troca fica com um vão enorme.
        for i in range(self.tabs.count()):
            w = self.tabs.widget(i)
            if w is not None:
                w.setSizePolicy(
                    QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Ignored)
        root.addWidget(self.tabs)
        self._ajustar_altura_aba()

        # Dica âmbar do estado "aguardando importação" (fila vazia).
        self._await_hint = QLabel("⚠  Importe programas para começar")
        self._await_hint.setObjectName("EditorHint")
        self._await_hint.setVisible(False)
        root.addWidget(self._await_hint, alignment=Qt.AlignmentFlag.AlignLeft)

        # Linha própria à esquerda: botão + dica dinâmica (WSD v2.0).
        rodape = QHBoxLayout()
        self.btn_add = QPushButton("+ Adicionar ao lote")
        self.btn_add.setObjectName("CompAddBtn")
        self.btn_add.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_add.clicked.connect(self._emit_add)
        rodape.addWidget(self.btn_add)
        self._add_hint = QLabel("")
        self._add_hint.setObjectName("AddHint")
        rodape.addWidget(self._add_hint)
        rodape.addStretch(1)
        root.addLayout(rodape)

    @staticmethod
    def _label_caps(texto: str) -> QLabel:
        lbl = QLabel(texto)
        lbl.setObjectName("LabelCaps")
        return lbl

    def _build_swap(self) -> QWidget:
        page = QWidget()
        lay = QHBoxLayout(page)
        lay.setContentsMargins(16, 12, 16, 12)
        lay.setSpacing(12)
        lay.setAlignment(Qt.AlignmentFlag.AlignTop)

        campo_src = QVBoxLayout()
        campo_src.setSpacing(8)
        campo_src.addWidget(self._label_caps("CÓDIGO DE ORIGEM"))
        self.drop_origem = LibDropdown(placeholder="Selecione o código")
        self.drop_origem.alterado.connect(self._refresh_add)
        campo_src.addWidget(self.drop_origem)
        campo_src.addStretch(1)
        lay.addLayout(campo_src, stretch=1)

        campo_dst = QVBoxLayout()
        campo_dst.setSpacing(8)
        campo_dst.addWidget(self._label_caps("TROCAR POR"))
        self.drop_destino = LibDropdown(
            placeholder="Selecione o destino", com_remover=True)
        self.drop_destino.alterado.connect(self._refresh_add)
        campo_dst.addWidget(self.drop_destino)
        campo_dst.addStretch(1)
        lay.addLayout(campo_dst, stretch=1)
        return page

    def _build_ins(self) -> QWidget:
        page = QWidget()
        lay = QVBoxLayout(page)
        lay.setContentsMargins(16, 12, 16, 12)
        lay.setSpacing(10)

        linha = QHBoxLayout()
        linha.setSpacing(12)

        campo_txt = QVBoxLayout()
        campo_txt.setSpacing(8)
        campo_txt.addWidget(self._label_caps("BLOCO A INSERIR (UMA INSTRUÇÃO POR LINHA)"))
        self.ins_texto = QPlainTextEdit()
        self.ins_texto.setObjectName("InsText")
        self.ins_texto.setPlaceholderText("ex.:\nG68 R90.\nG54")
        self.ins_texto.setFixedHeight(82)
        self.ins_texto.textChanged.connect(self._on_ins_mudou)
        campo_txt.addWidget(self.ins_texto)
        campo_txt.addStretch(1)
        linha.addLayout(campo_txt, stretch=1)

        campo_pos = QVBoxLayout()
        campo_pos.setSpacing(6)
        campo_pos.addWidget(self._label_caps("POSIÇÃO EM CADA PROGRAMA"))
        self._grupo_pos = QButtonGroup(self)

        # Cada opção: o rádio numa linha; o controle indentado logo abaixo —
        # evita o estouro horizontal quando a coluna fica estreita no notebook.
        self.rad_code = QRadioButton("Abaixo da 1ª ocorrência de")
        self.rad_code.setChecked(True)
        self._grupo_pos.addButton(self.rad_code)
        campo_pos.addWidget(self.rad_code)
        l1 = QHBoxLayout()
        l1.setContentsMargins(22, 0, 0, 0)
        l1.setSpacing(8)
        self.drop_ancora = LibDropdown(big=False)
        self.drop_ancora.setFixedWidth(128)
        self.drop_ancora.set_value("G54")
        self.drop_ancora.alterado.connect(self._on_ins_mudou)
        l1.addWidget(self.drop_ancora)
        l1.addStretch(1)
        campo_pos.addLayout(l1)

        self.rad_line = QRadioButton("Abaixo da linha Nº")
        self._grupo_pos.addButton(self.rad_line)
        campo_pos.addWidget(self.rad_line)
        l2 = QHBoxLayout()
        l2.setContentsMargins(22, 0, 0, 0)
        l2.setSpacing(8)
        self.ins_linha = QSpinBox()
        self.ins_linha.setObjectName("InsLineNum")
        self.ins_linha.setRange(1, 999999)
        self.ins_linha.setFixedWidth(96)
        self.ins_linha.valueChanged.connect(self._on_ins_mudou)
        l2.addWidget(self.ins_linha)
        l2.addStretch(1)
        campo_pos.addLayout(l2)

        self.aviso_linha = QLabel(
            "O número da linha pode variar entre programas — prefira a opção por código.")
        self.aviso_linha.setObjectName("InsWarnLine")
        self.aviso_linha.setWordWrap(True)
        self.aviso_linha.setVisible(False)
        campo_pos.addWidget(self.aviso_linha)
        campo_pos.addStretch(1)
        linha.addLayout(campo_pos, stretch=1)
        lay.addLayout(linha)

        self.rad_code.toggled.connect(self._on_pos_mudou)
        self.rad_line.toggled.connect(self._on_pos_mudou)

        self._chips_host = QWidget()
        self._chips_lay = QHBoxLayout(self._chips_host)
        self._chips_lay.setContentsMargins(0, 0, 0, 0)
        self._chips_lay.setSpacing(8)
        lay.addWidget(self._chips_host)
        self._render_chips()

        previa_box = QFrame()
        previa_box.setObjectName("PreviewBox")
        pv_lay = QVBoxLayout(previa_box)
        pv_lay.setContentsMargins(0, 0, 0, 0)
        pv_lay.setSpacing(0)
        self.previa_head = QLabel("Prévia")
        self.previa_head.setObjectName("PvHead")
        pv_lay.addWidget(self.previa_head)
        self.previa = QLabel("—")
        self.previa.setObjectName("InsPreview")
        self.previa.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.previa.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        pv_lay.addWidget(self.previa)
        lay.addWidget(previa_box)
        return page

    def _build_rename(self) -> QWidget:
        page = QWidget()
        lay = QVBoxLayout(page)
        lay.setContentsMargins(16, 12, 16, 12)
        lay.setSpacing(10)

        linha = QHBoxLayout()
        linha.setSpacing(12)

        campo_pre = QVBoxLayout()
        campo_pre.setSpacing(8)
        campo_pre.addWidget(self._label_caps("PREFIXO (OPCIONAL)"))
        self.rn_prefixo = QLineEdit()
        self.rn_prefixo.setObjectName("RnPrefix")
        self.rn_prefixo.setPlaceholderText("(opcional)")
        self.rn_prefixo.textEdited.connect(self._rn_sync)
        campo_pre.addWidget(self.rn_prefixo)
        campo_pre.addStretch(1)
        linha.addLayout(campo_pre, stretch=1)

        campo_num = QVBoxLayout()
        campo_num.setSpacing(8)
        campo_num.addWidget(self._label_caps("COMEÇAR EM Nº"))
        self.rn_inicio = QSpinBox()
        self.rn_inicio.setObjectName("RnStart")
        self.rn_inicio.setRange(0, 999999)
        self.rn_inicio.setValue(1)
        self.rn_inicio.setFixedWidth(96)
        self.rn_inicio.valueChanged.connect(self._rn_reset)
        campo_num.addWidget(self.rn_inicio)
        campo_num.addStretch(1)
        linha.addLayout(campo_num, stretch=1)
        lay.addLayout(linha)

        campo_sel = QVBoxLayout()
        campo_sel.setSpacing(8)
        campo_sel.addWidget(self._label_caps("PROGRAMA SELECIONADO"))
        self.rn_sel = QLabel("Marque 1 programa à esquerda")
        self.rn_sel.setObjectName("RnSel")
        self.rn_sel.setProperty("warn", True)
        campo_sel.addWidget(self.rn_sel)
        lay.addLayout(campo_sel)

        campo_nome = QVBoxLayout()
        campo_nome.setSpacing(8)
        campo_nome.addWidget(self._label_caps("NOVO NOME DO ARQUIVO"))
        nome_wrap = QHBoxLayout()
        nome_wrap.setSpacing(6)
        self.rn_nome = QLineEdit()
        self.rn_nome.setObjectName("RnName")
        self.rn_nome.setPlaceholderText("novo nome")
        self.rn_nome.textEdited.connect(self._refresh_add)
        nome_wrap.addWidget(self.rn_nome, stretch=1)
        self.rn_ext = QLabel("")
        self.rn_ext.setObjectName("RnExt")
        nome_wrap.addWidget(self.rn_ext)
        campo_nome.addLayout(nome_wrap)
        lay.addLayout(campo_nome)
        lay.addStretch(1)
        return page

    # ============ API pública ============
    def set_biblioteca(
        self, biblioteca: list[tuple[str, str]], frequentes: list[str] | None = None
    ) -> None:
        """Atualiza os três dropdowns com a biblioteca real (código, descrição)."""
        for drop in (self.drop_origem, self.drop_destino, self.drop_ancora):
            drop.set_biblioteca(biblioteca, frequentes)

    def set_marcados(self, paths: list[Path]) -> None:
        """Programas marcados (a prévia usa o primeiro que recebe o bloco)."""
        self._marcados = list(paths)
        self._rn_sync()
        self._refresh_add()
        self._atualizar_previa()

    def set_modelos(self, modelos: list[tuple[str, str, str]]) -> None:
        """Modelos de bloco da biblioteca: lista de (nome, descrição, texto)."""
        self._modelos = list(modelos)
        self._render_chips()

    def troca_atual(self) -> Edicao | None:
        """A troca montada nos campos (origem→destino); None se incompleta.

        Usado por "Salvar configuração" — uma configuração é uma troca de código.
        """
        if not self._swap_ok():
            return None
        return Edicao(
            tipo="swap",
            origem=self.drop_origem.value(),
            destino=self.drop_destino.value(),
            remover=self.drop_destino.is_remove(),
        )

    def carregar_edicao(self, ed: Edicao, como_edicao: bool = True) -> None:
        """Recarrega a edição nos campos da aba certa.

        `como_edicao=True` (✎ de um cartão): o botão vira "Atualizar".
        `como_edicao=False` (abrir configuração): mantém "+ Adicionar ao lote",
        pois a troca foi só carregada nos campos — o operador ainda vai marcar
        programas e adicionar.
        """
        if ed.tipo == "rename":
            self.tabs.setCurrentIndex(2)
            # O programa será remarcado pela LoteScreen; aqui carregamos o nome
            # após o set_marcados (via _rn_sync) ser refeito — por isso só ao fim.
            self.rn_nome.setText(ed.novo_nome)
            self.btn_add.setText("Atualizar" if como_edicao else "+ Adicionar ao lote")
            self._refresh_add()
            return
        if ed.tipo == "ins":
            self.tabs.setCurrentIndex(1)
            self.ins_texto.setPlainText(ed.texto)
            if ed.modo == "line":
                self.rad_line.setChecked(True)
                self.ins_linha.setValue(max(1, ed.linha))
            else:
                self.rad_code.setChecked(True)
                if ed.codigo:
                    self.drop_ancora.set_value(ed.codigo)
        else:
            self.tabs.setCurrentIndex(0)
            self.drop_origem.set_value(ed.origem)
            self.drop_destino.set_value(ed.destino, remover=ed.remover)
        self.btn_add.setText("Atualizar" if como_edicao else "+ Adicionar ao lote")
        self._refresh_add()

    # ============ interno ============
    def _on_tab_changed(self, _idx: int) -> None:
        self._ajustar_altura_aba()
        self._rn_sync()
        self._refresh_add()
        self._atualizar_previa()

    # ============ renomear: contador e sincronização ============
    @staticmethod
    def _rn_ext_of(name: str) -> str:
        return Path(name).suffix

    @staticmethod
    def _rn_next_from(name: str) -> int | None:
        """Próximo número derivado do nome usado (ex.: "abc5" → 6); None se não."""
        m = re.match(r"^.*?(\d+)$", name)
        return int(m.group(1)) + 1 if m else None

    def _rn_reset(self) -> None:
        self._rn_counter = self.rn_inicio.value()
        self._rn_width = 0  # número vindo do spinbox não tem zeros à esquerda
        self._rn_sync()

    def _rn_sync(self) -> None:
        """Espelha rnSync do mockup: atualiza programa selecionado, extensão e
        nome sugerido (prefixo + contador). No-op fora da aba de renomear."""
        if self.tabs.currentIndex() != 2:
            return
        if len(self._marcados) == 1:
            nome = self._marcados[0].name
            self.rn_sel.setText(nome)
            self.rn_sel.setProperty("warn", False)
            self.rn_ext.setText(self._rn_ext_of(nome))
        else:
            self.rn_sel.setText(
                "Marque 1 programa à esquerda" if not self._marcados
                else "Marque apenas 1 programa"
            )
            self.rn_sel.setProperty("warn", True)
            self.rn_ext.setText("")
        _repolish(self.rn_sel)
        numero = str(self._rn_counter).zfill(self._rn_width)
        self.rn_nome.setText((self.rn_prefixo.text() or "") + numero)
        self._refresh_add()

    def _ajustar_altura_aba(self) -> None:
        """Fixa a altura do QTabWidget na da aba ativa (tab bar + conteúdo).

        Sem isto, o tab assume a altura da aba mais alta e a aba de troca de
        código fica com um vão vazio enorme abaixo dos dropdowns.
        """
        atual = self.tabs.currentIndex()
        for i in range(self.tabs.count()):
            w = self.tabs.widget(i)
            if w is None:
                continue
            vpol = (
                QSizePolicy.Policy.Preferred if i == atual
                else QSizePolicy.Policy.Ignored
            )
            w.setSizePolicy(QSizePolicy.Policy.Preferred, vpol)
        page = self.tabs.widget(atual)
        if page is None:
            return
        page.adjustSize()
        conteudo = page.sizeHint().height()
        barra = self.tabs.tabBar().sizeHint().height()
        # +4 cobre a borda/frame do QTabWidget; mantém a aba justa ao conteúdo.
        self.tabs.setMaximumHeight(conteudo + barra + 4)
        self.updateGeometry()

    def _on_pos_mudou(self, _checked: bool) -> None:
        self.aviso_linha.setVisible(self.rad_line.isChecked())
        self._on_ins_mudou()

    def _on_ins_mudou(self) -> None:
        self._refresh_add()
        self._atualizar_previa()

    def _swap_ok(self) -> bool:
        return bool(self.drop_origem.value()) and (
            bool(self.drop_destino.value()) or self.drop_destino.is_remove())

    def _ins_ok(self) -> bool:
        if not self.ins_texto.toPlainText().strip():
            return False
        return self.rad_line.isChecked() or bool(self.drop_ancora.value())

    def _rename_nome(self) -> str:
        return (self.rn_nome.text() or "").strip()

    def set_await_import(self, await_import: bool) -> None:
        """Estado 'aguardando importação': atenua o editor e mostra a dica âmbar."""
        self.tabs.setEnabled(not await_import)
        self._await_hint.setVisible(await_import)
        if await_import:
            self.btn_add.setEnabled(False)
        else:
            self._refresh_add()

    def _refresh_add(self) -> None:
        n = len(self._marcados)
        if hasattr(self, "_add_hint"):
            self._add_hint.setText(
                f"Será aplicada aos {n} programa(s) marcado(s)" if n
                else "Marque programas na área de trabalho")
        tem_prog = len(self._marcados) >= 1
        idx = self.tabs.currentIndex()
        if idx == 2:
            # Renomear: exige exatamente 1 programa marcado + nome válido.
            nome = self._rename_nome()
            erro_nome = nome_invalido(nome)
            ok = len(self._marcados) == 1 and erro_nome is None
            if len(self._marcados) != 1:
                dica = "Marque exatamente 1 programa para renomear"
            elif erro_nome is not None:
                dica = erro_nome
            else:
                dica = "Adicionar esta renomeação ao lote"
            self.btn_add.setEnabled(ok)
            self.btn_add.setToolTip(dica)
            return
        if idx == 0:
            campos = self._swap_ok()
            if not campos and not self.drop_origem.value():
                dica = "Escolha o código de origem"
            elif not campos:
                dica = "Escolha o destino — ou × Remover para apagar o código"
            else:
                dica = ""
        else:
            campos = self._ins_ok()
            if not campos and not self.ins_texto.toPlainText().strip():
                dica = "Digite o bloco a inserir"
            elif not campos:
                dica = "Escolha o código de referência"
            else:
                dica = ""
        ok = campos and tem_prog
        if campos and not tem_prog:
            dica = "Marque ao menos 1 programa"
        elif ok:
            dica = "Adicionar esta edição ao lote"
        self.btn_add.setEnabled(ok)
        self.btn_add.setToolTip(dica)

    def _montar_edicao(self) -> Edicao | None:
        programas = tuple(str(p) for p in self._marcados)
        if self.tabs.currentIndex() == 2:
            nome = self._rename_nome()
            if len(self._marcados) != 1 or nome_invalido(nome) is not None:
                return None
            return Edicao(
                tipo="rename",
                novo_nome=nome,
                programas=(str(self._marcados[0]),),
            )
        if self.tabs.currentIndex() == 0:
            if not self._swap_ok():
                return None
            return Edicao(
                tipo="swap",
                origem=self.drop_origem.value(),
                destino=self.drop_destino.value(),
                remover=self.drop_destino.is_remove(),
                programas=programas,
            )
        if not self._ins_ok():
            return None
        return Edicao(
            tipo="ins",
            texto=self.ins_texto.toPlainText().rstrip(),
            modo="line" if self.rad_line.isChecked() else "code",
            codigo=self.drop_ancora.value(),
            linha=self.ins_linha.value(),
            programas=programas,
        )

    def _emit_add(self) -> None:
        ed = self._montar_edicao()
        if ed is None:
            return
        if ed.tipo == "swap":
            self.drop_origem.clear()
            self.drop_destino.clear()
        elif ed.tipo == "rename":
            # Auto-incremento: se o nome usado terminar em dígitos, segue dele;
            # senão apenas soma 1. O programa é desmarcado pela LoteScreen, que
            # então chama set_marcados([]) → _rn_sync refaz o nome sugerido.
            prox = self._rn_next_from(ed.novo_nome)
            if prox is not None:
                m = re.match(r"^(.*?)(\d+)$", ed.novo_nome)
                if m is not None:
                    self.rn_prefixo.setText(m.group(1))
                    # Preserva os zeros à esquerda do nome usado (ex.: 010 → 011).
                    self._rn_width = len(m.group(2))
                self._rn_counter = prox
            else:
                self._rn_counter += 1
        else:
            self.ins_texto.clear()
            self._atualizar_previa()
        self.btn_add.setText("+ Adicionar ao lote")
        self._refresh_add()
        self.adicionar.emit(ed)

    # ============ chips de modelos ============
    def _render_chips(self) -> None:
        _clear_layout(self._chips_lay)
        if not self._modelos:
            vazio = QLabel("Nenhum modelo salvo — crie um em “+ Adicionar código” (tela Códigos).")
            vazio.setObjectName("InsChipEmpty")
            self._chips_lay.addWidget(vazio)
        else:
            for nome, desc, texto in self._modelos:
                chip = QPushButton(nome)
                chip.setObjectName("InsChip")
                chip.setToolTip(desc)
                chip.setCursor(Qt.CursorShape.PointingHandCursor)
                chip.clicked.connect(
                    lambda _=False, t=texto: self.ins_texto.setPlainText(t))
                self._chips_lay.addWidget(chip)
        self._chips_lay.addStretch(1)

    # ============ prévia real ============
    def _ponto_insercao(self, texto: str, ed: Edicao) -> int:
        """Índice da linha onde o bloco entraria; -1 se a âncora não aparece."""
        linhas = texto.split("\n")
        if ed.modo == "code":
            for i, ln in enumerate(linhas):
                if find_spans(ln, ed.codigo, Mode.AUTO):
                    return i + 1
            return -1
        return min(max(1, ed.linha), len(linhas))

    def _atualizar_previa(self) -> None:
        if self.tabs.currentIndex() != 1:
            return
        self.previa_head.setText("Prévia")
        ed = Edicao(
            tipo="ins",
            texto=self.ins_texto.toPlainText().rstrip(),
            modo="line" if self.rad_line.isChecked() else "code",
            codigo=self.drop_ancora.value(),
            linha=self.ins_linha.value(),
        )
        if not ed.texto:
            self.previa.setText("(digite o bloco para ver a prévia)")
            return
        if not self._marcados:
            self.previa.setText("(marque programas à esquerda para ver a prévia)")
            return
        def _ler(p: Path) -> str | None:
            # Lê detectando encoding/BOM (igual à gravação), não chuta utf-8.
            try:
                return read_file(p)[0].replace("\r\n", "\n").replace("\r", "\n")
            except Exception:  # noqa: BLE001 — prévia não deve quebrar a UI
                return None

        alvo: Path | None = None
        alvo_txt = ""
        at = -1
        for path in self._marcados:
            conteudo = _ler(path)
            if conteudo is None:
                continue
            ponto = self._ponto_insercao(conteudo, ed)
            if ponto >= 0:
                alvo, alvo_txt, at = path, conteudo, ponto
                break
        if alvo is None:
            self.previa.setText(
                f"Nenhum programa marcado tem {ed.codigo} — nada seria inserido.")
            return
        self.previa_head.setText(f"Prévia real — {alvo.name}")
        linhas = alvo_txt.split("\n")
        saida: list[str] = []
        for i in range(max(0, at - 2), at):
            saida.append(f"   {i + 1}  {linhas[i]}")
        for ln in ed.texto.split("\n"):
            saida.append(f" + ▶  {ln}")
        for i in range(at, min(len(linhas), at + 2)):
            saida.append(f"   {i + 1}  {linhas[i]}")
        self.previa.setText("\n".join(saida))
