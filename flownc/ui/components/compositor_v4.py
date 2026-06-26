"""CompositorV4: compositor de edições da tela Lote (contrato 01).

Editor de lote com quatro abas (controle segmentado do contrato) —
"Substituir", "Inserir", "Renomear" e "Remover" — e um único botão
"+ Adicionar ao lote" abaixo, compartilhado por todas. O botão só habilita com os
campos obrigatórios da aba ativa preenchidos. "Remover" é a sua própria aba
(apaga o código dos programas marcados); internamente vira um `swap` com
`destino=""` e `remover=True`.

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
    QComboBox,
    QCompleter,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLayout,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QRadioButton,
    QSizePolicy,
    QSpinBox,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from core.file_handler import read_file
from core.matcher import find_spans
from core.rename_file import nome_invalido
from core.models import Mode
from ui.components.code_combo import CodeCombo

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


class _LibDropdownCombo(CodeCombo):
    """Combo editável de códigos e blocos da biblioteca (mockup v4/refinado)."""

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
        self._is_remove = False

        self.setInsertPolicy(QComboBox.InsertPolicy.NoInsert)

        line = self.lineEdit()
        if line is not None:
            line.setPlaceholderText(placeholder)
            line.textChanged.connect(self._on_text_changed)
            line.editingFinished.connect(self.alterado.emit)

        self.currentIndexChanged.connect(self._on_index_changed)
        self.setFixedHeight(44 if big else 32)
        self._update_items()
        self._sync_btn()

    def value(self) -> str:
        text = self.currentText().strip()
        if text == _TXT_REMOVER or text == "✕ remover":
            return ""
        return text

    def is_remove(self) -> bool:
        text = self.currentText().strip()
        return self._com_remover and (text == _TXT_REMOVER or text == "✕ remover")

    def set_biblioteca(
        self, biblioteca: list[tuple[str, str]], frequentes: list[str] | None = None
    ) -> None:
        self._lib = list(biblioteca)
        if frequentes is not None:
            self._freq = list(frequentes)
        self._update_items()

    def set_value(self, code: str, desc: str = "", remover: bool = False) -> None:
        if remover:
            self.setCurrentText(_TXT_REMOVER)
        else:
            self.setCurrentText(code)
        self._sync_btn()
        self.alterado.emit()

    def clear(self) -> None:
        self.set_value("", "", remover=False)

    def _desc(self, code: str) -> str:
        return next((d for c, d in self._lib if c == code), "")

    def _update_items(self) -> None:
        self.blockSignals(True)
        curr = self.currentText()

        while self.count() > 0:
            self.removeItem(0)

        sugestoes = []
        if self._com_remover:
            sugestoes.append(_TXT_REMOVER)

        for code, desc in self._lib:
            sugestoes.append(code)

        self.addItems(sugestoes)

        offset = 1 if self._com_remover else 0
        if self._com_remover:
            self.setItemData(0, "Destino vazio = remover o código", Qt.ItemDataRole.ToolTipRole)

        for i, (code, desc) in enumerate(self._lib):
            self.setItemData(i + offset, desc, Qt.ItemDataRole.ToolTipRole)

        completer = QCompleter(sugestoes, self)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)
        self.setCompleter(completer)

        self.setCurrentText(curr)
        self._sync_btn()
        self.blockSignals(False)

    def _sync_btn(self) -> None:
        remove = self.is_remove()
        empty = self.value() == "" and not remove

        self.setProperty("empty", empty)
        self.setProperty("remove", remove)

        line = self.lineEdit()
        if line is not None:
            line.setProperty("empty", empty)
            line.setProperty("remove", remove)
            _repolish(line)

        _repolish(self)

    def _on_text_changed(self, text: str) -> None:
        self._sync_btn()
        self.alterado.emit()

    def _on_index_changed(self, index: int) -> None:
        self._sync_btn()
        self.alterado.emit()


class LibDropdown(QWidget):
    """Wrapper que junta o combo editável de códigos com o botão 'Salvar na biblioteca'."""

    alterado = Signal()
    cadastrar_codigo = Signal(str)

    def __init__(
        self,
        placeholder: str = "Selecione o código",
        com_remover: bool = False,
        big: bool = True,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(2)

        self.drop = _LibDropdownCombo(placeholder, com_remover, big, self)
        self.drop.alterado.connect(self.alterado.emit)
        
        line = self.drop.lineEdit()
        if line is not None:
            line.textChanged.connect(self._on_text_changed)

        lay.addWidget(self.drop)

        self.btn_save = QPushButton()
        self.btn_save.setObjectName("SaveInlineBtn")
        self.btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save.setVisible(False)
        self.btn_save.clicked.connect(self._on_save_clicked)
        lay.addWidget(self.btn_save)

    def value(self) -> str:
        return self.drop.value()

    def is_remove(self) -> bool:
        return self.drop.is_remove()

    def currentText(self) -> str:
        return self.drop.currentText()

    def set_biblioteca(
        self, biblioteca: list[tuple[str, str]], frequentes: list[str] | None = None
    ) -> None:
        self.drop.set_biblioteca(biblioteca, frequentes)
        self._on_text_changed(self.drop.currentText())

    def set_value(self, code: str, desc: str = "", remover: bool = False) -> None:
        self.drop.set_value(code, desc, remover)
        self._on_text_changed(self.drop.currentText())

    def clear(self) -> None:
        self.drop.clear()
        self._on_text_changed("")

    def setFixedWidth(self, w: int) -> None:
        super().setFixedWidth(w)
        self.drop.setFixedWidth(w)

    def _on_text_changed(self, text: str) -> None:
        text = text.strip()
        if not text:
            self.btn_save.setVisible(False)
            return

        # Regex inegociável do plano: r"^[a-zA-Z][0-9]+(\.[0-9]+)?$"
        match = re.match(r"^[a-zA-Z][0-9]+(\.[0-9]+)?$", text)
        if not match:
            self.btn_save.setVisible(False)
            return

        # Verifica se já existe na biblioteca (case-insensitive)
        ja_existe = False
        for code, _ in self.drop._lib:
            if code.strip().upper() == text.upper():
                ja_existe = True
                break

        if ja_existe:
            self.btn_save.setVisible(False)
        else:
            self.btn_save.setText(f"Salvar '{text.upper()}' na biblioteca?")
            self.btn_save.setVisible(True)

    def _on_save_clicked(self) -> None:
        text = self.drop.currentText().strip().upper()
        if text:
            self.cadastrar_codigo.emit(text)
            self.btn_save.setVisible(False)


class CompositorV4(QWidget):
    """Compositor com abas: monta uma `Edicao` e emite `adicionar` para o lote."""

    adicionar = Signal(object)  # Edicao
    cadastrar_codigo = Signal(str)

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
        self.drop_remover.clear()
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

        # Abas do contrato (controle segmentado): índices fixos
        # 0=Substituir · 1=Inserir · 2=Renomear · 3=Remover.
        self.tabs = QTabWidget()
        self.tabs.setObjectName("CompTabs")
        self.tabs.addTab(self._build_swap(), "Substituir")
        self.tabs.addTab(self._build_ins(), "Inserir")
        self.tabs.addTab(self._build_rename(), "Renomear")
        self.tabs.addTab(self._build_remove(), "Remover")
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
        self.drop_origem.cadastrar_codigo.connect(self.cadastrar_codigo.emit)
        campo_src.addWidget(self.drop_origem)
        campo_src.addStretch(1)
        lay.addLayout(campo_src, stretch=1)

        campo_dst = QVBoxLayout()
        campo_dst.setSpacing(8)
        campo_dst.addWidget(self._label_caps("TROCAR POR"))
        self.drop_destino = LibDropdown(
            placeholder="Selecione o destino", com_remover=False)
        self.drop_destino.alterado.connect(self._refresh_add)
        self.drop_destino.cadastrar_codigo.connect(self.cadastrar_codigo.emit)
        campo_dst.addWidget(self.drop_destino)
        campo_dst.addStretch(1)
        lay.addLayout(campo_dst, stretch=1)
        return page

    def _build_remove(self) -> QWidget:
        page = QWidget()
        lay = QHBoxLayout(page)
        lay.setContentsMargins(16, 12, 16, 12)
        lay.setSpacing(12)
        lay.setAlignment(Qt.AlignmentFlag.AlignTop)

        campo = QVBoxLayout()
        campo.setSpacing(8)
        campo.addWidget(self._label_caps("CÓDIGO A REMOVER"))
        self.drop_remover = LibDropdown(placeholder="Selecione o código")
        self.drop_remover.alterado.connect(self._refresh_add)
        self.drop_remover.cadastrar_codigo.connect(self.cadastrar_codigo.emit)
        campo.addWidget(self.drop_remover)
        aviso = QLabel(
            "O código é apagado dos programas marcados; a linha some se ficar vazia.")
        aviso.setObjectName("AddHint")
        aviso.setWordWrap(True)
        campo.addWidget(aviso)
        campo.addStretch(1)
        lay.addLayout(campo, stretch=1)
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

        self.ins_pos = QComboBox()
        self.ins_pos.setObjectName("InsPos")
        self.ins_pos.addItems([
            "No início do programa",
            "No final do programa",
            "Após um código"
        ])
        self.ins_pos.currentIndexChanged.connect(self._on_ins_pos_changed)
        campo_pos.addWidget(self.ins_pos)

        # Container para a âncora (só visível se for "Após um código")
        self.ins_ancora_container = QWidget()
        anc_lay = QVBoxLayout(self.ins_ancora_container)
        anc_lay.setContentsMargins(0, 8, 0, 0)
        anc_lay.setSpacing(6)
        anc_lay.addWidget(self._label_caps("APÓS O CÓDIGO"))

        self.drop_ancora = LibDropdown(big=False)
        self.drop_ancora.setFixedWidth(128)
        self.drop_ancora.set_value("G54")
        self.drop_ancora.alterado.connect(self._on_ins_mudou)
        self.drop_ancora.cadastrar_codigo.connect(self.cadastrar_codigo.emit)

        anc_lay.addWidget(self.drop_ancora)
        campo_pos.addWidget(self.ins_ancora_container)
        self.ins_ancora_container.setVisible(False)  # Inicia oculto (início)

        campo_pos.addStretch(1)
        linha.addLayout(campo_pos, stretch=1)
        lay.addLayout(linha)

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
        for drop in (
            self.drop_origem, self.drop_destino, self.drop_ancora, self.drop_remover
        ):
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
        """A edicao (troca, bloco ou renomear) montada nos campos da aba ativa; None se incompleta."""
        idx = self.tabs.currentIndex()
        if idx == 0:
            if not self._swap_ok():
                return None
            return Edicao(
                tipo="swap",
                origem=self.drop_origem.value(),
                destino=self.drop_destino.value(),
                remover=False,
            )
        elif idx == 1:
            if not self._ins_ok():
                return None
            pos_idx = self.ins_pos.currentIndex()
            if pos_idx == 0:  # No início
                modo = "line"
                codigo = ""
                linha = 0
            elif pos_idx == 1:  # No final
                modo = "line"
                codigo = ""
                linha = 999999
            else:  # Após um código
                modo = "code"
                codigo = self.drop_ancora.value()
                linha = 1

            return Edicao(
                tipo="ins",
                texto=self.ins_texto.toPlainText().rstrip(),
                modo=modo,
                codigo=codigo,
                linha=linha,
            )
        elif idx == 2:
            nome = self._rename_nome()
            if not nome or nome_invalido(nome) is not None:
                return None
            return Edicao(
                tipo="rename",
                novo_nome=nome,
            )
        elif idx == 3:
            if not self._remove_ok():
                return None
            return Edicao(
                tipo="swap",
                origem=self.drop_remover.value(),
                destino="",
                remover=True,
            )
        return None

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
                if ed.linha == 0:
                    self.ins_pos.setCurrentIndex(0)  # início
                else:
                    self.ins_pos.setCurrentIndex(1)  # final
            else:
                self.ins_pos.setCurrentIndex(2)  # após código
                if ed.codigo:
                    self.drop_ancora.set_value(ed.codigo)
            self._on_ins_pos_changed()
        elif ed.remover:
            self.tabs.setCurrentIndex(3)
            self.drop_remover.set_value(ed.origem)
        else:
            self.tabs.setCurrentIndex(0)
            self.drop_origem.set_value(ed.origem)
            self.drop_destino.set_value(ed.destino)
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

    def _on_ins_pos_changed(self) -> None:
        idx = self.ins_pos.currentIndex()
        self.ins_ancora_container.setVisible(idx == 2)
        self._on_ins_mudou()
        self._ajustar_altura_aba()

    def _on_ins_mudou(self) -> None:
        self._refresh_add()
        self._atualizar_previa()

    def _swap_ok(self) -> bool:
        return bool(self.drop_origem.value()) and bool(self.drop_destino.value())

    def _remove_ok(self) -> bool:
        return bool(self.drop_remover.value())

    def _ins_ok(self) -> bool:
        if not self.ins_texto.toPlainText().strip():
            return False
        if self.ins_pos.currentIndex() == 2:
            return bool(self.drop_ancora.value())
        return True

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
                dica = "Escolha o código de destino"
            else:
                dica = ""
        elif idx == 3:
            campos = self._remove_ok()
            dica = "" if campos else "Escolha o código a remover"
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
                remover=False,
                programas=programas,
            )
        if self.tabs.currentIndex() == 3:
            if not self._remove_ok():
                return None
            return Edicao(
                tipo="swap",
                origem=self.drop_remover.value(),
                destino="",
                remover=True,
                programas=programas,
            )
        if not self._ins_ok():
            return None
        
        pos_idx = self.ins_pos.currentIndex()
        if pos_idx == 0:  # No início do programa
            modo = "line"
            codigo = ""
            linha = 0
        elif pos_idx == 1:  # No final do programa
            modo = "line"
            codigo = ""
            linha = 999999
        else:  # Após um código
            modo = "code"
            codigo = self.drop_ancora.value()
            linha = 1

        return Edicao(
            tipo="ins",
            texto=self.ins_texto.toPlainText().rstrip(),
            modo=modo,
            codigo=codigo,
            linha=linha,
            programas=programas,
        )

    def _emit_add(self) -> None:
        ed = self._montar_edicao()
        if ed is None:
            return
        if ed.tipo == "swap" and ed.remover:
            self.drop_remover.clear()
        elif ed.tipo == "swap":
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
        return min(max(0, ed.linha), len(linhas))

    def _atualizar_previa(self) -> None:
        if self.tabs.currentIndex() != 1:
            return
        self.previa_head.setText("Prévia")
        
        pos_idx = self.ins_pos.currentIndex()
        if pos_idx == 0:
            modo = "line"
            codigo = ""
            linha = 0
        elif pos_idx == 1:
            modo = "line"
            codigo = ""
            linha = 999999
        else:
            modo = "code"
            codigo = self.drop_ancora.value()
            linha = 1

        ed = Edicao(
            tipo="ins",
            texto=self.ins_texto.toPlainText().rstrip(),
            modo=modo,
            codigo=codigo,
            linha=linha,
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
