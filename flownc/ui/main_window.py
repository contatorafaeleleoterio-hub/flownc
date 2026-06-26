"""Janela principal do FlowNC — maestro do layout v4 (rail + 4 telas).

MainWindow monta o **topo global** (`TopBar`) acima de uma linha com a **barra
lateral** (`RailWidget`) + um `QStackedWidget` com as 4 telas-lugar, na ordem fixa
0=Lote, 1=Editor, 2=Códigos, 3=Histórico. O rail troca a tela ativa por sinal.

FASE 2 (Bloco 2): as telas são stubs e exibem dados de exemplo; a ligação ao
núcleo (`core/`) entra na Fase 3. Cada tela ganha o seu conteúdo real nos Blocos 3+.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

import app_paths
from core.library_store import CodeEntry, LibraryError, load_library, save_library
from core.settings_store import AppSettings, load_settings
from core.history_store import PublicacaoEntrada, load_history, save_history
from ui import theme
from ui.components import RailWidget, TopBar
from ui.components.compositor_v4 import Edicao
from ui.lote_scan import ScanLote
from ui.modals.conferencia_modal import ConferenciaModal, programas_texto
from ui.modals.publicacao_modal import PublicacaoModal
from ui.screens import CodigosScreen, EditorScreen, HistoricoScreen, LoteScreen, VerificacaoScreen

# Índices-lugar (espelham a ordem dos botões do rail)
TELA_LOTE = 0
TELA_EDITOR = 1
TELA_CODIGOS = 2
TELA_HISTORICO = 3
TELA_VERIFICACAO = 4



class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self._register_fonts()
        self._apply_stylesheet()
        self.setWindowTitle("FlowNC — Substituicoes em programas CNC")
        self.resize(1180, 720)

        # Estado carregado do disco (usado pelas telas a partir dos Blocos 3+).
        self._library: list[CodeEntry] = []
        self._settings: AppSettings = AppSettings()
        self._historico_entries: list[PublicacaoEntrada] = []

        self._build_ui()
        self._connect_signals()
        self._load_state()

    # ============ tema visual ============
    def _register_fonts(self) -> None:
        fonts_dir = app_paths.fonts_dir()
        for ttf in fonts_dir.glob("*.ttf"):
            font_id = QFontDatabase.addApplicationFont(str(ttf))
            if font_id < 0:
                print(f"[FlowNC] fonte nao carregada: {ttf}", file=sys.stderr)

    def _apply_stylesheet(self) -> None:
        qss_file = app_paths.qss_path()
        try:
            template = qss_file.read_text(encoding="utf-8")
            qss = theme.render_qss(template)
            self.setStyleSheet(qss)
        except (OSError, KeyError, ValueError):
            pass  # sem QSS valido: app usa estilo padrao do Qt

    # ============ construcao (maestro) ============
    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # Topo global (visível em todas as telas)
        self._top = TopBar()
        root.addWidget(self._top)

        # Linha: rail (esquerda) + pilha de telas (centro)
        corpo = QWidget()
        corpo_lay = QHBoxLayout(corpo)
        corpo_lay.setContentsMargins(0, 0, 0, 0)
        corpo_lay.setSpacing(0)

        self._rail = RailWidget()
        corpo_lay.addWidget(self._rail)

        self._stack = QStackedWidget()
        self._lote = LoteScreen()
        self._editor_screen = EditorScreen()
        self._codigos = CodigosScreen()
        self._historico_screen = HistoricoScreen()
        self._verificacao = VerificacaoScreen()
        self._stack.addWidget(self._lote)            # índice 0 = Lote
        self._stack.addWidget(self._editor_screen)   # índice 1 = Editor
        self._stack.addWidget(self._codigos)         # índice 2 = Códigos
        self._stack.addWidget(self._historico_screen)  # índice 3 = Histórico
        self._stack.addWidget(self._verificacao)       # índice 4 = Verificação
        corpo_lay.addWidget(self._stack, stretch=1)


        root.addWidget(corpo, stretch=1)
        self._stack.setCurrentIndex(TELA_LOTE)

    # Nomes de tela exibidos no topo (espelham os índices-lugar).
    _SCREEN_NAMES = {
        TELA_LOTE: "Edições em Lote",
        TELA_EDITOR: "Editor 2D",
        TELA_CODIGOS: "Biblioteca de Códigos",
        TELA_HISTORICO: "Histórico",
        TELA_VERIFICACAO: "Verificador em Lote",
    }

    def _connect_signals(self) -> None:
        self._rail.tela_mudou.connect(self._ir_para_tela)
        self._top.menu_toggled.connect(self._rail.toggle)
        self._lote.conferir_solicitado.connect(self._on_conferir)
        self._lote.abrir_arquivo.connect(self._on_abrir_no_editor)
        self._lote.abrir_verificador.connect(self._on_abrir_no_verificador)
        self._lote.abrir_codigos.connect(lambda: self._ir_para_tela(TELA_CODIGOS))
        self._lote.abrir_historico.connect(lambda: self._ir_para_tela(TELA_HISTORICO))
        self._lote.program_list.programas_alterados.connect(self._sync_editor_programs)
        self._lote.program_list.programas_alterados.connect(self._sync_pasta)
        self._editor_screen.dirty_changed.connect(self._rail.set_editor_dirty)
        self._codigos.biblioteca_alterada.connect(self._on_biblioteca_alterada)
        self._lote.cadastrar_codigo.connect(self._on_cadastrar_codigo)
        self._verificacao.voltar_lote.connect(lambda: self._ir_para_tela(TELA_LOTE))


    # ============ navegacao ============
    def _ir_para_tela(self, idx: int) -> None:
        # Guarda de saída do Editor: se há alteração pendente, confirmar antes.
        if self._stack.currentIndex() == TELA_EDITOR and idx != TELA_EDITOR:
            if not self._editor_screen.pode_sair():
                self._rail.set_tela_ativa(TELA_EDITOR)
                return
        self._stack.setCurrentIndex(idx)
        self._rail.set_tela_ativa(idx)
        self._top.set_screen_name(self._SCREEN_NAMES.get(idx, "FlowNC"))
        if idx == TELA_VERIFICACAO:
            self._verificacao.set_programas(self._lote.program_list.get_marcados())


    def _sync_editor_programs(self) -> None:
        """Mantém a faixa de arquivos do Editor em dia com os programas do Lote."""
        self._editor_screen.set_programs(self._lote.program_list.get_paths())

    def _sync_pasta(self) -> None:
        """Atualiza o chip da pasta-fonte no topo (uma vez, a partir dos programas)."""
        paths = self._lote.program_list.get_paths()
        self._top.set_pasta(str(Path(paths[0]).parent) if paths else "")

    def _aplicar_biblioteca(self) -> None:
        """Propaga a biblioteca às telas; mantém os exemplos do v4 quando vazia."""
        self._codigos.set_library(self._library)
        self._editor_screen.set_library(self._library)
        if self._library:
            pares = [(e.find, e.label) for e in self._library]
            self._lote.set_biblioteca(pares)
        self._lote.compositor.set_modelos(self._codigos.get_modelos())

    def _on_biblioteca_alterada(self, entries: list[CodeEntry]) -> None:
        """Recadastro de códigos na tela Códigos: repropaga a todas as telas."""
        self._library = list(entries)
        self._aplicar_biblioteca()

    def _on_cadastrar_codigo(self, codigo: str) -> None:
        """Salva um código novo na biblioteca e atualiza as telas."""
        if any(e.find.upper() == codigo.upper() for e in self._library):
            return
        entry = CodeEntry(find=codigo, replace="", label="", tags=[])
        self._library.append(entry)
        try:
            save_library(app_paths.library_path(), self._library)
            self._aplicar_biblioteca()
        except LibraryError as exc:
            print(f"[FlowNC] Erro ao salvar biblioteca após cadastro rápido: {exc}", file=sys.stderr)

    # ============ Conferência → Publicação (Blocos 5 e 6) ============
    def _on_conferir(self) -> None:
        edicoes = self._lote.get_edicoes()
        if not edicoes:
            return
        # União dos programas de todas as edições (cada edição tem seu escopo).
        nome_para_path: dict[str, Path] = {}
        for ed in edicoes:
            for s in ed.programas:
                p = Path(s)
                nome_para_path[p.name] = p
        if not nome_para_path:
            return
        paths = list(nome_para_path.values())
        programas = programas_texto(paths)
        modal = ConferenciaModal(edicoes, programas, self)
        modal.publicar_confirmado.connect(
            lambda scan, m=modal: self._on_publicar(scan, m, edicoes, paths))
        modal.exec()

    def _on_publicar(self, scan: ScanLote, conf: ConferenciaModal,
                     edicoes: list[Edicao], marcados: list[Path]) -> None:
        conf.accept()
        pub = PublicacaoModal(
            scan, edicoes, marcados, self._lote.config_nome(), self)
        pub.ver_historico.connect(self._on_publicado_ver_historico)
        pub.novo_lote.connect(self._on_publicado_novo_lote)
        pub.exec()

    def _registrar_historico(self, entrada: PublicacaoEntrada) -> None:
        self._historico_entries.insert(0, entrada)
        self._historico_screen.set_historico(self._historico_entries)
        try:
            save_history(app_paths.history_path(), self._historico_entries)
        except Exception:
            pass

    def _pos_publicacao(self, entrada: PublicacaoEntrada) -> None:
        """Estado 'novo lote': registra no Histórico e zera a tela Lote."""
        self._registrar_historico(entrada)
        self._lote.limpar_edicoes()
        self._lote.program_list.desmarcar_todos()
        self._lote.program_list.atualizar_lista()  # data/tamanho mudaram ao gravar

    def _on_publicado_ver_historico(self, entrada: PublicacaoEntrada) -> None:
        self._pos_publicacao(entrada)
        self._ir_para_tela(TELA_HISTORICO)

    def _on_publicado_novo_lote(self, entrada: PublicacaoEntrada) -> None:
        self._pos_publicacao(entrada)
        self._ir_para_tela(TELA_LOTE)

    def _on_abrir_no_editor(self, caminho: str) -> None:
        """Abrir o arquivo na tela Editor (Bloco 7)."""
        self._ir_para_tela(TELA_EDITOR)
        if self._stack.currentIndex() == TELA_EDITOR:
            self._editor_screen.abrir(Path(caminho))

    def _on_abrir_no_verificador(self) -> None:
        """Abrir a tela de Verificação."""
        self._ir_para_tela(TELA_VERIFICACAO)


    def _load_state(self) -> None:
        try:
            self._library = load_library(app_paths.library_path())
        except LibraryError:
            self._library = []
        self._aplicar_biblioteca()

        try:
            self._settings = load_settings(app_paths.settings_path())
        except OSError:
            self._settings = AppSettings()

        try:
            self._historico_entries = load_history(app_paths.history_path())
        except Exception:
            self._historico_entries = []
        self._historico_screen.set_historico(self._historico_entries)
