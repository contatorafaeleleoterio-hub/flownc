from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from core.file_handler import read_file, BinaryFileError
from core.scan import count_occurrences
from core.models import Mode
from ui import theme


def _repolish(w: QWidget) -> None:
    style = w.style()
    style.unpolish(w)
    style.polish(w)


class VerificacaoScreen(QWidget):
    """Tela de Verificação em Lote (mockup v4).

    Varre os programas marcados na tela Lote em busca de ocorrências dos códigos configurados.
    """

    voltar_lote = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("VerifyScreen")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._paths: list[Path] = []
        self._codes: list[str] = ["G54", "M08", "G41", "T01"]

        self._build_ui()
        self._render_chips()
        self._sync_verificar_btn()

    def set_programas(self, paths: list[Path]) -> None:
        """Define a lista de programas selecionados vindos da tela Lote."""
        self._paths = list(paths)
        self._sync_verificar_btn()
        # Se houver programas, roda a verificação automaticamente ao abrir a tela.
        if self._paths:
            self._on_verificar()
        else:
            self._table.setRowCount(0)
            self._table.setColumnCount(0)

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(20)

        # 1. Cabeçalho (Title + Subtitle + Botão Voltar)
        vhd = QHBoxLayout()
        vhd.setSpacing(16)

        vhd_text = QVBoxLayout()
        vhd_text.setSpacing(4)
        title = QLabel("Verificador em Lote")
        title.setObjectName("VerifyTitle")
        title.setStyleSheet(f"font: 700 19px {theme.FONT_SANS}; color: {theme.COLOR_TEXT_PRIMARY};")
        subtitle = QLabel("Relatório de presença de códigos por programa, antes de publicar. Use \"Abrir no Verificador\" na barra inferior do Lote para herdar a fila importada.")
        subtitle.setObjectName("VerifySubtitle")
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(f"font: 400 13px {theme.FONT_SANS}; color: {theme.COLOR_TEXT_SECONDARY}; max-width: 600px;")
        vhd_text.addWidget(title)
        vhd_text.addWidget(subtitle)

        btn_voltar = QPushButton("← Voltar ao Lote")
        btn_voltar.setObjectName("GhostBtnV4")
        btn_voltar.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_voltar.clicked.connect(self.voltar_lote.emit)
        btn_voltar.setStyleSheet(f"""
            QPushButton {{
                background-color: {theme.COLOR_INTERACTIVE_BG};
                color: {theme.COLOR_INTERACTIVE};
                border: 1px solid {theme.COLOR_BORDER_STRONG};
                border-radius: 4px;
                padding: 6px 12px;
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {theme.COLOR_INTERACTIVE};
                color: {theme.COLOR_WHITE};
            }}
        """)

        vhd.addLayout(vhd_text, stretch=1)
        vhd.addWidget(btn_voltar)
        root.addLayout(vhd)

        # 2. Área de Configuração de Códigos a Verificar
        config_box = QFrame()
        config_box.setObjectName("VerifyConfigBox")
        config_box.setFrameShape(QFrame.Shape.NoFrame)
        config_box.setStyleSheet(f"""
            QFrame#VerifyConfigBox {{
                background-color: {theme.COLOR_SURFACE_2};
                border: 1px solid {theme.COLOR_BORDER};
                border-radius: 6px;
                padding: 12px;
            }}
        """)
        config_lay = QVBoxLayout(config_box)
        config_lay.setContentsMargins(12, 12, 12, 12)
        config_lay.setSpacing(10)

        lbl_section = QLabel("Códigos a verificar:")
        lbl_section.setStyleSheet(f"font: 600 13px {theme.FONT_SANS}; color: {theme.COLOR_TEXT_PRIMARY};")
        config_lay.addWidget(lbl_section)

        # Entrada de novos códigos
        input_lay = QHBoxLayout()
        input_lay.setSpacing(8)

        self._input_code = QLineEdit()
        self._input_code.setPlaceholderText("Digitar código (ex: M09, G54)...")
        self._input_code.setStyleSheet(f"""
            QLineEdit {{
                border: 1px solid {theme.COLOR_BORDER_STRONG};
                border-radius: 4px;
                padding: 6px 10px;
                font-family: {theme.FONT_MONO};
                font-size: 13px;
                background-color: {theme.COLOR_WHITE};
            }}
            QLineEdit:focus {{
                border: 2px solid {theme.COLOR_ACCENT};
            }}
        """)
        self._input_code.returnPressed.connect(self._on_add_code)

        btn_add = QPushButton("Adicionar")
        btn_add.setObjectName("GhostBtnV4")
        btn_add.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_add.clicked.connect(self._on_add_code)
        btn_add.setStyleSheet(f"""
            QPushButton {{
                background-color: {theme.COLOR_INTERACTIVE_BG};
                color: {theme.COLOR_INTERACTIVE};
                border: 1px solid {theme.COLOR_BORDER_STRONG};
                border-radius: 4px;
                padding: 6px 12px;
                font-weight: 600;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: {theme.COLOR_INTERACTIVE};
                color: {theme.COLOR_WHITE};
            }}
        """)

        input_lay.addWidget(self._input_code, stretch=1)
        input_lay.addWidget(btn_add)
        config_lay.addLayout(input_lay)

        # Chips removíveis (lista horizontal)
        self._chips_container = QWidget()
        self._chips_lay = QHBoxLayout(self._chips_container)
        self._chips_lay.setContentsMargins(0, 4, 0, 4)
        self._chips_lay.setSpacing(8)
        self._chips_lay.setAlignment(Qt.AlignmentFlag.AlignLeft)
        config_lay.addWidget(self._chips_container)

        # Botão de Ação: Verificar
        self._btn_verificar = QPushButton("Verificar Lote")
        self._btn_verificar.setObjectName("AddProgBtn")
        self._btn_verificar.setCursor(Qt.CursorShape.PointingHandCursor)
        self._btn_verificar.clicked.connect(self._on_verificar)
        self._btn_verificar.setStyleSheet(f"""
            QPushButton {{
                background-color: {theme.COLOR_ACCENT};
                color: {theme.COLOR_ON_ACCENT};
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {theme.COLOR_ACCENT_HV};
            }}
            QPushButton:disabled {{
                background-color: {theme.COLOR_BORDER};
                color: {theme.COLOR_TEXT_TERTIARY};
            }}
        """)
        config_lay.addWidget(self._btn_verificar, alignment=Qt.AlignmentFlag.AlignRight)

        root.addWidget(config_box)

        # 3. Tabela de Relatório
        self._table = QTableWidget()
        self._table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self._table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self._table.setFrameShape(QFrame.Shape.NoFrame)
        self._table.setStyleSheet(f"""
            QTableWidget {{
                background-color: {theme.COLOR_WHITE};
                border: 1px solid {theme.COLOR_BORDER};
                border-radius: 6px;
                gridline-color: {theme.COLOR_BORDER};
            }}
            QHeaderView::section {{
                background-color: {theme.COLOR_SURFACE_2};
                border: none;
                border-bottom: 2px solid {theme.COLOR_BORDER_STRONG};
                padding: 8px;
                font-weight: bold;
                font-size: 12px;
                color: {theme.COLOR_TEXT_PRIMARY};
            }}
        """)
        self._table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self._table.verticalHeader().setVisible(False)

        root.addWidget(self._table, stretch=1)

    def _render_chips(self) -> None:
        """Limpa e renderiza novamente a lista de chips de códigos a verificar."""
        while self._chips_lay.count():
            item = self._chips_lay.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        for i, code in enumerate(self._codes):
            chip = QFrame()
            chip.setObjectName("VerifyChip")
            chip.setStyleSheet(f"""
                QFrame#VerifyChip {{
                    background-color: {theme.COLOR_INTERACTIVE_BG};
                    border: 1px solid {theme.COLOR_BORDER_STRONG};
                    border-radius: 12px;
                }}
            """)
            chip_lay = QHBoxLayout(chip)
            chip_lay.setContentsMargins(8, 2, 8, 2)
            chip_lay.setSpacing(6)

            lbl = QLabel(code)
            lbl.setStyleSheet(f"font-family: {theme.FONT_MONO}; font-size: 12px; font-weight: bold; color: {theme.COLOR_INTERACTIVE};")

            btn_del = QPushButton("×")
            btn_del.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_del.setStyleSheet(f"""
                QPushButton {{
                    background: transparent;
                    border: none;
                    font-size: 14px;
                    font-weight: bold;
                    color: {theme.COLOR_TEXT_TERTIARY};
                    padding: 0;
                    margin: 0;
                }}
                QPushButton:hover {{
                    color: {theme.COLOR_DANGER};
                }}
            """)
            btn_del.clicked.connect(lambda _=False, idx=i: self._on_remove_code(idx))

            chip_lay.addWidget(lbl)
            chip_lay.addWidget(btn_del)
            self._chips_lay.addWidget(chip)

    def _sync_verificar_btn(self) -> None:
        """Controla o estado habilitado/desabilitado do botão verificar."""
        tem_programas = len(self._paths) > 0
        self._btn_verificar.setEnabled(tem_programas)
        if tem_programas:
            self._btn_verificar.setToolTip("Executar varredura nos programas selecionados")
        else:
            self._btn_verificar.setToolTip("Selecione ao menos um programa na tela Lote para verificar.")

    def _on_add_code(self) -> None:
        code = self._input_code.text().strip().upper()
        if code and code not in self._codes:
            self._codes.append(code)
            self._render_chips()
            self._input_code.clear()
            if self._paths:
                self._on_verificar()

    def _on_remove_code(self, index: int) -> None:
        if 0 <= index < len(self._codes):
            self._codes.pop(index)
            self._render_chips()
            if self._paths:
                self._on_verificar()

    def _on_verificar(self) -> None:
        """Executa a verificação dos códigos e atualiza a tabela."""
        if not self._paths:
            return

        self._table.setColumnCount(len(self._codes) + 1)
        headers = ["Programa"] + self._codes
        self._table.setHorizontalHeaderLabels(headers)
        self._table.setRowCount(len(self._paths))

        # Conjunto de códigos mandatórios/críticos que exibem '✗' em vez de '—' se ausentes
        mandatory_codes = {"G54", "G55", "G56", "M08", "M09", "M03", "M04", "M30", "M02"}

        for row_idx, path in enumerate(self._paths):
            # Nome do programa na primeira coluna
            item_prog = QTableWidgetItem(path.name)
            item_prog.setFont(QFont(theme.FONT_MONO, 12, QFont.Weight.Bold))
            item_prog.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
            self._table.setItem(row_idx, 0, item_prog)

            # Ler conteúdo do arquivo de forma segura
            try:
                content, _ = read_file(path)
                file_ok = True
            except (BinaryFileError, OSError):
                content = ""
                file_ok = False

            for col_idx, code in enumerate(self._codes, start=1):
                if not file_ok:
                    item_res = QTableWidgetItem("Erro")
                    item_res.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    item_res.setForeground(Qt.GlobalColor.red)
                    self._table.setItem(row_idx, col_idx, item_res)
                    continue

                # Conta ocorrências usando a lógica do core
                scan_res = count_occurrences(
                    find=code,
                    mode=Mode.CNC_ADDRESS,
                    case_sensitive=True,
                    files=[path],
                    read_fn=lambda _: content
                )
                count = scan_res.counts.get(str(path), 0)

                # Monta a representação do resultado (✓ / ✗ / —)
                if count > 0:
                    text = f"✓ ({count})" if count > 1 else "✓"
                    item_res = QTableWidgetItem(text)
                    item_res.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    item_res.setFont(QFont(theme.FONT_SANS, 11, QFont.Weight.Bold))
                    item_res.setForeground(Qt.GlobalColor.darkGreen)
                else:
                    if code in mandatory_codes:
                        item_res = QTableWidgetItem("✗")
                        item_res.setForeground(Qt.GlobalColor.red)
                    else:
                        item_res = QTableWidgetItem("—")
                        item_res.setForeground(Qt.GlobalColor.gray)
                    item_res.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                    item_res.setFont(QFont(theme.FONT_SANS, 11, QFont.Weight.Bold))

                self._table.setItem(row_idx, col_idx, item_res)
