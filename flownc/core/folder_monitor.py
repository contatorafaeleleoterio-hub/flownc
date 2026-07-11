"""Monitor de pasta do FlowNC.

Combina `QFileSystemWatcher` com polling para detectar:
- inclusao / remocao de arquivos;
- alteracao de conteudo em arquivos ja monitorados;
- perda temporaria do watcher (o polling revalida o estado).

O monitor e propositalmente generico: ele apenas observa a pasta atual e emite
um sinal com o snapshot dos programas CNC visiveis. A sincronizacao da UI fica
em camadas acima.
"""
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from PySide6.QtCore import QFileSystemWatcher, QObject, QTimer, Signal

_CNC_SUFFIXES = {
    ".nc", ".txt", ".iso", ".ptp", ".min", ".mpf", ".cnc", ".prg", ".eia",
    ".tap", ".gcode", ".ngc", ".spf", ".h", ".pgm", ".din", ".dnc",
}


def _is_cnc_file(path: Path) -> bool:
    """Decide se o arquivo entra no monitor da pasta do lote."""
    if not path.is_file():
        return False
    suffix = path.suffix.lower()
    return suffix == "" or suffix in _CNC_SUFFIXES


class FolderMonitor(QObject):
    """Observa a pasta ativa e emite um snapshot quando algo muda."""

    changed = Signal(str, object)

    def __init__(self, parent: QObject | None = None, poll_interval_ms: int = 2000) -> None:
        super().__init__(parent)
        self._watcher = QFileSystemWatcher(self)
        self._watcher.directoryChanged.connect(self._arm_refresh)

        self._poll = QTimer(self)
        self._poll.setInterval(poll_interval_ms)
        self._poll.timeout.connect(self.refresh)

        self._debounce = QTimer(self)
        self._debounce.setSingleShot(True)
        self._debounce.setInterval(150)
        self._debounce.timeout.connect(self.refresh)

        self._folder_root: Path | None = None
        self._active_folder: Path | None = None
        self._files: tuple[Path, ...] = ()
        self._snapshot: tuple[tuple[str, int, int], ...] = ()

    def folder(self) -> Path | None:
        """Retorna a pasta monitorada atualmente."""
        return self._folder_root

    def files(self) -> tuple[Path, ...]:
        """Snapshot dos programas CNC visiveis na ultima leitura."""
        return self._files

    def set_folder(self, folder: str | Path | None) -> None:
        """Troca a pasta monitorada e recalcula o snapshot inicial."""
        if folder is None:
            self._folder_root = None
            self._active_folder = None
            self._files = ()
            self._snapshot = ()
            self._clear_watchers()
            self._poll.stop()
            return

        raw = str(folder).strip()
        if not raw:
            self.set_folder(None)
            return

        root = Path(raw.rstrip("\\/"))
        if self._folder_root == root:
            self.refresh(force=True)
            return

        self._folder_root = root
        self._active_folder = None
        self._files = ()
        self._snapshot = ()
        self._clear_watchers()
        self._poll.start()
        self.refresh(force=True)

    def refresh(self, force: bool = False) -> bool:
        """Revarre a pasta e emite `changed` se o snapshot mudou."""
        root = self._folder_root
        if root is None:
            return False

        if not root.exists() or not root.is_dir():
            changed = self._active_folder is not None or bool(self._snapshot)
            self._active_folder = None
            self._files = ()
            self._snapshot = ()
            self._clear_watchers()
            if changed or force:
                self.changed.emit(str(root), self._files)
            return changed or force

        files = tuple(sorted((p for p in root.iterdir() if _is_cnc_file(p)), key=lambda p: p.name.casefold()))
        snapshot = tuple(self._build_snapshot(files))
        changed = force or snapshot != self._snapshot
        self._active_folder = root
        if changed:
            self._files = files
            self._snapshot = snapshot
            self._sync_watchers(files)
            self.changed.emit(str(root), files)
        else:
            self._sync_watchers(files)
        return changed

    def stop(self) -> None:
        """Interrompe o monitor e limpa o estado atual."""
        self._folder_root = None
        self._active_folder = None
        self._files = ()
        self._snapshot = ()
        self._clear_watchers()
        self._poll.stop()
        self._debounce.stop()

    def _arm_refresh(self, _path: str) -> None:
        if not self._debounce.isActive():
            self._debounce.start()

    def _clear_watchers(self) -> None:
        watched = self._watcher.files() + self._watcher.directories()
        if watched:
            self._watcher.removePaths(watched)

    def _sync_watchers(self, _files: Iterable[Path]) -> None:
        # Vigia SOMENTE a pasta: um watcher por arquivo custava um handle do
        # Windows por programa. Alteracao de conteudo de arquivo e coberta pelo
        # polling (snapshot de mtime/size a cada ciclo).
        root = self._folder_root
        if root is None or not root.exists():
            return

        desired = {str(root)}
        current = set(self._watcher.files()) | set(self._watcher.directories())
        remove = [path for path in current if path not in desired]
        add = [path for path in desired if path not in current]
        if remove:
            self._watcher.removePaths(remove)
        if add:
            self._watcher.addPaths(add)

    @staticmethod
    def _build_snapshot(files: Iterable[Path]) -> Iterable[tuple[str, int, int]]:
        for path in files:
            try:
                stat = path.stat()
            except OSError:
                yield (path.name, -1, -1)
            else:
                yield (path.name, stat.st_mtime_ns, stat.st_size)
