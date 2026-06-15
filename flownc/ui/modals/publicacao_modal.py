"""Modal de Publicação — barra de progresso + gravação real (mockup v4).

`QDialog` que NÃO pode ser fechado durante a publicação. Mostra a barra de
progresso (Gravação → Conferência SHA-256), grava de verdade cada programa
marcado e, ao concluir, exibe a tela de resultado ("Publicado ✓",
"Ver no Histórico" / "OK — novo lote").

Gravação segura (sem backup, por decisão de produto): grava in-place via
`core.inplace_save` de forma atômica (arquivo temporário + troca) com conferência
dupla SHA-256 — nenhum arquivo fica parcial/corrompido. Em caso de falha, o erro é
exibido — nunca silenciado.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QCloseEvent, QKeyEvent
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from core.file_handler import read_file
from core.inplace_save import salvar_no_lugar
from core.rename_file import renomear_em_duas_fases
from ui.lote_scan import ScanLote, aplicar_edicoes_no_programa
from ui.components.compositor_v4 import Edicao


@dataclass(frozen=True)
class PublicacaoEntrada:
    """Entrada para o Histórico, devolvida ao concluir a publicação."""

    quando: str
    config: str
    edicoes: int
    programas: int
    trocas: int
    blocos: int
    renomeados: int = 0


class PublicacaoModal(QDialog):
    """Publicação com progresso e gravação real; emite `ver_historico`/`novo_lote`."""

    ver_historico = Signal(object)  # PublicacaoEntrada
    novo_lote = Signal(object)      # PublicacaoEntrada

    def __init__(
        self,
        scan: ScanLote,
        edicoes: list[Edicao],
        paths: list[Path],
        config: str,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("PublicacaoModal")
        self.setWindowTitle("Publicando…")
        self.setModal(True)
        self.setMinimumSize(560, 360)
        self._scan = scan
        self._edicoes = edicoes
        self._paths = paths
        self._config = config
        self._entrada: PublicacaoEntrada | None = None
        self._publicando = True
        self._build()
        QTimer.singleShot(150, self._animar)

    # ============ construção ============
    def _build(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        self._head = QLabel("Publicando…")
        self._head.setObjectName("ModalHead")
        root.addWidget(self._head)

        self._body = QWidget()
        self._blay = QVBoxLayout(self._body)
        self._blay.setContentsMargins(24, 24, 24, 24)
        self._blay.setSpacing(16)
        self._blay.setAlignment(Qt.AlignmentFlag.AlignTop)
        root.addWidget(self._body, stretch=1)

        self._etapa = QLabel(
            "Gravando na pasta original → conferência SHA-256…")
        self._etapa.setObjectName("PubStep")
        self._etapa.setWordWrap(True)
        self._blay.addWidget(self._etapa)

        self._bar = QProgressBar()
        self._bar.setObjectName("PubProgress")
        self._bar.setRange(0, 100)
        self._bar.setValue(0)
        self._blay.addWidget(self._bar)

    # ============ progresso ============
    def _animar(self) -> None:
        valor = self._bar.value()
        valor += max(6, int((100 - valor) * 0.16))
        if valor >= 100:
            self._bar.setValue(100)
            QTimer.singleShot(250, self._finalizar)
            return
        self._bar.setValue(valor)
        QTimer.singleShot(160, self._animar)

    def _finalizar(self) -> None:
        try:
            entrada, erros = self._publicar()
        except Exception as exc:  # noqa: BLE001 — falha nunca silenciada
            self._mostrar_erro(str(exc))
            return
        self._publicando = False
        if erros or entrada is None:
            self._mostrar_erro("\n".join(erros) or "Falha desconhecida")
            return
        self._entrada = entrada
        self._mostrar_sucesso(entrada)

    def _publicar(self) -> tuple[PublicacaoEntrada | None, list[str]]:
        """Grava de verdade: gravação in-place atômica + conferência SHA-256."""
        erros: list[str] = []
        tot_swap = 0
        tot_ins = 0
        gravados = 0

        for path in self._paths:
            try:
                texto, info = read_file(path)
            except Exception as exc:  # noqa: BLE001
                erros.append(f"{path.name}: não foi possível ler ({exc})")
                continue
            editor_text = texto.replace("\r\n", "\n").replace("\r", "\n")
            final, n_swap, n_ins = aplicar_edicoes_no_programa(
                editor_text, self._edicoes, path.name)
            tot_swap += n_swap
            tot_ins += n_ins
            if final == editor_text:
                continue  # nada mudou neste programa
            # gravação in-place (atômica + SHA-256; nunca deixa arquivo parcial)
            out = final if info.eol == "\n" else final.replace("\n", info.eol)
            res = salvar_no_lugar(path, out, info)
            if res.ok:
                gravados += 1
            else:
                erros.append(f"{path.name}: {res.mensagem}")

        # Passo de renomeação (após gravar o conteúdo): duas fases para suportar
        # trocas circulares. O conteúdo já foi gravado na origem acima.
        renomeados = self._renomear(erros)

        quando = datetime.now().strftime("%d/%m %H:%M")
        entrada = PublicacaoEntrada(
            quando=quando,
            config=self._config,
            edicoes=len(self._edicoes),
            programas=gravados,
            trocas=tot_swap,
            blocos=self._scan.programas_com_bloco,
            renomeados=renomeados,
        )
        return entrada, erros

    def _renomear(self, erros: list[str]) -> int:
        """Renomeia no disco em duas fases; conta os efetivamente renomeados."""
        rens = [
            (Path(ed.programas[0]), ed.novo_nome)
            for ed in self._edicoes
            if ed.tipo == "rename" and ed.programas
        ]
        if not rens:
            return 0
        renomeados = 0
        for (origem, _), res in zip(rens, renomear_em_duas_fases(rens)):
            if not res.ok:
                erros.append(f"{origem.name}: {res.mensagem}")
            elif res.novo_path is not None and res.novo_path.name != origem.name:
                renomeados += 1
        return renomeados

    # ============ telas de resultado ============
    def _limpar_corpo(self) -> None:
        while self._blay.count():
            item = self._blay.takeAt(0)
            if item is None:
                continue
            w = item.widget()
            if w is not None:
                w.deleteLater()

    def _facts(self, trocas: int, blocos: int) -> str:
        partes: list[str] = []
        if trocas:
            partes.append(f"{trocas} troca" + ("" if trocas == 1 else "s"))
        if blocos:
            partes.append(f"bloco em {blocos} programa" + ("" if blocos == 1 else "s"))
        return " · ".join(partes) if partes else "nada a alterar"

    def _mostrar_sucesso(self, entrada: PublicacaoEntrada) -> None:
        self._head.setText("Publicado ✓")
        self._limpar_corpo()
        ic = QLabel("✓")
        ic.setObjectName("SavedIcon")
        ic.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._blay.addWidget(ic)
        extra_ren = (
            f" · {entrada.renomeados} renomeado{'s' if entrada.renomeados != 1 else ''}"
            if entrada.renomeados else ""
        )
        resumo = QLabel(
            f"{self._facts(entrada.trocas, entrada.blocos)} — gravado em "
            f"{entrada.programas} programa{'s' if entrada.programas != 1 else ''}"
            f"{extra_ren} · conferência dupla OK")
        resumo.setObjectName("PubStep")
        resumo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        resumo.setWordWrap(True)
        self._blay.addWidget(resumo)

        acoes = QHBoxLayout()
        acoes.addStretch(1)
        btn_hist = QPushButton("Ver no Histórico")
        btn_hist.clicked.connect(self._on_ver_historico)
        acoes.addWidget(btn_hist)
        btn_ok = QPushButton("OK — novo lote")
        btn_ok.setObjectName("PubBtn")
        btn_ok.setProperty("estado", "orange")
        btn_ok.clicked.connect(self._on_novo_lote)
        acoes.addWidget(btn_ok)
        acoes.addStretch(1)
        cont = QWidget()
        cont.setLayout(acoes)
        self._blay.addWidget(cont)

    def _mostrar_erro(self, mensagem: str) -> None:
        self._publicando = False
        self._head.setText("Falha na publicação")
        self._limpar_corpo()
        ic = QLabel("!")
        ic.setObjectName("ErrIcon")
        ic.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._blay.addWidget(ic)
        msg = QLabel(mensagem)
        msg.setObjectName("PubStep")
        msg.setWordWrap(True)
        self._blay.addWidget(msg)
        acoes = QHBoxLayout()
        acoes.addStretch(1)
        btn = QPushButton("Fechar")
        btn.clicked.connect(self.reject)
        acoes.addWidget(btn)
        cont = QWidget()
        cont.setLayout(acoes)
        self._blay.addWidget(cont)

    def _on_ver_historico(self) -> None:
        if self._entrada is not None:
            self.ver_historico.emit(self._entrada)
        self.accept()

    def _on_novo_lote(self) -> None:
        if self._entrada is not None:
            self.novo_lote.emit(self._entrada)
        self.accept()

    # ============ bloqueio de fechamento durante publicação ============
    def reject(self) -> None:
        if self._publicando:
            return  # ✕/Esc desabilitados enquanto publica
        if self._entrada is not None:
            # Publicou com sucesso e fechou pelo ✕/Esc: o lote FOI gravado —
            # registra no Histórico e limpa o lote do mesmo jeito que "OK".
            self._on_novo_lote()
            return
        super().reject()

    def keyPressEvent(self, event: QKeyEvent) -> None:  # noqa: N802
        if self._publicando and event.key() == Qt.Key.Key_Escape:
            event.ignore()
            return
        super().keyPressEvent(event)

    def closeEvent(self, event: QCloseEvent) -> None:  # noqa: N802
        if self._publicando:
            event.ignore()
            return
        if self._entrada is not None:
            self.novo_lote.emit(self._entrada)
            self._entrada = None  # evita emitir duas vezes (reject + close)
        super().closeEvent(event)
