"""Monitor de arquivos do FlowNC.

Vigia os programas que estao na **area de trabalho** (nao a pasta inteira):

- `QFileSystemWatcher` nas pastas-pai distintas dos arquivos vigiados, para
  pegar rapido remocao/renomeacao (evento do SO, sem custo de polling).
- `QTimer` que confere `mtime`/`size` SO dos arquivos vigiados (dezenas, nao
  milhares) a cada 5s com a janela em foco, 30s sem foco.

O poll e o fallback garantido: mudanca de **conteudo** de um arquivo nunca
dispara o `QFileSystemWatcher` (ele so avisa de criar/remover/renomear) —
so o poll detecta edicao externa de conteudo, local ou em pasta de rede.

Desenho anterior (pre 01/08/2026, `PLANO-DESEMPENHO-PASTA-GRANDE.md`) vigiava
1 pasta inteira via `iterdir()` a cada 2s, custando ~4000 syscalls/ciclo com
2000 arquivos mesmo com o app parado (causa 1 do plano). Esta versao so toca
disco pros arquivos que realmente estao na area — o resto da pasta, por maior
que seja, nunca e varrido.
"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from PySide6.QtCore import QFileSystemWatcher, QObject, Qt, QTimer, Signal
from PySide6.QtGui import QGuiApplication

_FOCUSED_INTERVAL_MS = 5_000
_UNFOCUSED_INTERVAL_MS = 30_000


def _current_app() -> QGuiApplication | None:
    """`QGuiApplication.instance()` com o tipo estreitado.

    Os stubs do PySide6 tipam `instance()` como `QCoreApplication | None`
    mesmo chamado em `QGuiApplication` — o `isinstance` restringe pro mypy.
    """
    app = QGuiApplication.instance()
    return app if isinstance(app, QGuiApplication) else None


class FolderMonitor(QObject):
    """Observa os arquivos da area de trabalho e emite quando algo muda.

    `changed` carrega a lista (`list[str]`) dos caminhos que mudaram de
    conteudo (`mtime`/`size` diferente) ou sumiram do disco desde a ultima
    checagem.
    """

    changed = Signal(list)

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._watcher = QFileSystemWatcher(self)
        self._watcher.directoryChanged.connect(self._on_directory_changed)

        self._poll = QTimer(self)
        self._poll.timeout.connect(self._poll_tick)

        # str(path) -> Path, o conjunto atualmente vigiado (a area de trabalho).
        self._watched: dict[str, Path] = {}
        # str(path) -> (mtime_ns, size), ultimo estado conhecido de cada um.
        self._snapshot: dict[str, tuple[int, int]] = {}

        app = _current_app()
        if app is not None:
            app.applicationStateChanged.connect(self._on_app_state_changed)
        self._apply_interval(app is None or app.applicationState() == Qt.ApplicationState.ApplicationActive)

    def _apply_interval(self, focado: bool) -> None:
        self._poll.setInterval(_FOCUSED_INTERVAL_MS if focado else _UNFOCUSED_INTERVAL_MS)

    def _on_app_state_changed(self, state: Qt.ApplicationState) -> None:
        self._apply_interval(state == Qt.ApplicationState.ApplicationActive)

    def set_files(self, paths: Iterable[Path]) -> None:
        """Troca o conjunto de arquivos vigiados pela area de trabalho atual.

        Reinstala watchers so se o conjunto de fato mudou (evita reiniciar o
        poll a cada clique irrelevante).
        """
        novos = {str(p): p for p in paths}
        if novos.keys() == self._watched.keys():
            return
        # So faz stat() dos arquivos realmente novos — preserva o snapshot de
        # quem ja estava vigiado, senao cada import incremental re-stataria
        # a area inteira de novo (o mesmo desperdicio que a etapa 5 elimina
        # no poll, so que na hora de importar).
        self._snapshot = {k: v for k, v in self._snapshot.items() if k in novos}
        for key, path in novos.items():
            if key in self._snapshot:
                continue
            try:
                stat = path.stat()
            except OSError:
                continue
            self._snapshot[key] = (stat.st_mtime_ns, stat.st_size)
        self._watched = novos

        pastas = sorted({str(p.parent) for p in self._watched.values()})
        atuais = set(self._watcher.directories())
        remover = [d for d in atuais if d not in pastas]
        adicionar = [d for d in pastas if d not in atuais]
        if remover:
            self._watcher.removePaths(remover)
        if adicionar:
            self._watcher.addPaths(adicionar)

        if self._watched:
            self._poll.start()
        else:
            self._poll.stop()

    def stop(self) -> None:
        """Interrompe o monitor e limpa o estado atual."""
        self._poll.stop()
        atuais = self._watcher.directories() + self._watcher.files()
        if atuais:
            self._watcher.removePaths(atuais)
        self._watched = {}
        self._snapshot = {}

    def _on_directory_changed(self, _path: str) -> None:
        # Estrutura mudou numa pasta vigiada (arquivo criado/removido/
        # renomeado) — confere na hora em vez de esperar o proximo ciclo.
        self._poll_tick()

    def _poll_tick(self) -> None:
        # 1 `stat()` por arquivo (nao `exists()` + `stat()` separados).
        # `FileNotFoundError` (arquivo sumiu de verdade) e tratado a parte de
        # `OSError` generico (falha transitoria de disco/rede): so o primeiro
        # mexe no snapshot — um erro passageiro nao pode fingir que o arquivo
        # sumiu, nem travar o poll (5.3).
        mudou: list[str] = []
        for key, path in list(self._watched.items()):
            try:
                stat = path.stat()
            except FileNotFoundError:
                if key in self._snapshot:
                    del self._snapshot[key]
                    mudou.append(key)
                continue
            except OSError:
                continue
            atual = (stat.st_mtime_ns, stat.st_size)
            if self._snapshot.get(key) != atual:
                self._snapshot[key] = atual
                mudou.append(key)
        if mudou:
            self.changed.emit(mudou)
