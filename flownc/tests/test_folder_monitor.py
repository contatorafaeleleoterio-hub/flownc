"""Testes do `core.folder_monitor.FolderMonitor` (etapa 5 do plano de
desempenho pasta grande).

Cobrem o poll por arquivo vigiado (nao mais a pasta inteira), a robustez a
`OSError` (5.3) e o ajuste de intervalo por foco (5.2). Os testes chamam
`_poll_tick()`/`_apply_interval()` diretamente (metodos privados) em vez de
esperar o `QTimer` de verdade — mais rapido e determinístico.
"""
from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6")

from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from core.folder_monitor import FolderMonitor, _FOCUSED_INTERVAL_MS, _UNFOCUSED_INTERVAL_MS  # noqa: E402


@pytest.fixture(scope="module")
def app() -> QApplication:
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        return existing
    return QApplication([])


def test_set_files_nao_gera_syscall_fora_do_conjunto_vigiado(app, tmp_path) -> None:
    """Uma pasta com 200 arquivos NAO vigiados nunca e listada (`iterdir`)."""
    pasta_grande = tmp_path / "nao_importada"
    pasta_grande.mkdir()
    for i in range(200):
        (pasta_grande / f"O{i}.nc").write_text("G54\n", encoding="utf-8")

    pasta_area = tmp_path / "area"
    pasta_area.mkdir()
    vigiado = pasta_area / "A.nc"
    vigiado.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([vigiado])
    try:
        assert str(pasta_grande) not in monitor._watcher.directories()
        assert str(pasta_area) in monitor._watcher.directories()
        assert set(monitor._watched) == {str(vigiado)}
    finally:
        monitor.stop()


def test_poll_detecta_arquivo_editado_por_fora(app, tmp_path) -> None:
    """Editar o conteudo de um arquivo vigiado aparece no proximo poll."""
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    try:
        emitidos: list[list[str]] = []
        monitor.changed.connect(emitidos.append)

        a.write_text("G54\nM08\n", encoding="utf-8")  # muda mtime/size
        monitor._poll_tick()

        assert emitidos == [[str(a)]]
    finally:
        monitor.stop()


def test_poll_detecta_arquivo_apagado_por_fora(app, tmp_path) -> None:
    """Apagar um arquivo vigiado por fora tambem dispara `changed`."""
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    try:
        emitidos: list[list[str]] = []
        monitor.changed.connect(emitidos.append)

        a.unlink()
        monitor._poll_tick()

        assert emitidos == [[str(a)]]
    finally:
        monitor.stop()


def test_poll_ignora_arquivo_sem_mudanca(app, tmp_path) -> None:
    """Sem alteracao nenhuma, o poll nao emite `changed`."""
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    try:
        emitidos: list[list[str]] = []
        monitor.changed.connect(emitidos.append)

        monitor._poll_tick()

        assert emitidos == []
    finally:
        monitor.stop()


def test_poll_sobrevive_a_oserror_e_continua_checando_os_outros(
    app, tmp_path, monkeypatch
) -> None:
    """`OSError` num arquivo (5.3) nao derruba o poll nem trava os demais."""
    a = tmp_path / "A.nc"
    b = tmp_path / "B.nc"
    a.write_text("G54\n", encoding="utf-8")
    b.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a, b])
    try:
        emitidos: list[list[str]] = []
        monitor.changed.connect(emitidos.append)

        b.write_text("G54\nM08\n", encoding="utf-8")  # B mudou de verdade

        original_stat = type(a).stat

        def stat_com_falha(self, *a_, **k_):  # noqa: ANN001
            if self == a:
                raise OSError("disco indisponivel (simulado)")
            return original_stat(self, *a_, **k_)

        monkeypatch.setattr(type(a), "stat", stat_com_falha)

        monitor._poll_tick()  # nao pode lancar excecao

        assert emitidos == [[str(b)]]  # A falhou silenciosamente, B foi detectado
    finally:
        monitor.stop()


def test_directory_changed_dispara_poll_na_hora(app, tmp_path) -> None:
    """`directoryChanged` (evento do SO) confere na hora, sem esperar o timer."""
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    try:
        emitidos: list[list[str]] = []
        monitor.changed.connect(emitidos.append)

        a.write_text("G54\nM08\n", encoding="utf-8")
        monitor._on_directory_changed(str(tmp_path))

        assert emitidos == [[str(a)]]
    finally:
        monitor.stop()


def test_set_files_incremental_so_stata_o_arquivo_novo(app, tmp_path, monkeypatch) -> None:
    """Adicionar um arquivo a mais NAO re-stata quem ja estava vigiado."""
    a = tmp_path / "A.nc"
    b = tmp_path / "B.nc"
    a.write_text("G54\n", encoding="utf-8")
    b.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    try:
        snapshot_a_antes = monitor._snapshot[str(a)]

        chamadas = []
        original_stat = type(a).stat

        def stat_contado(self, *a_, **k_):  # noqa: ANN001
            chamadas.append(self)
            return original_stat(self, *a_, **k_)

        monkeypatch.setattr(type(a), "stat", stat_contado)
        monitor.set_files([a, b])  # incremental: A ja vigiado, B e novo

        assert a not in chamadas  # A nao foi re-stat'ado
        assert b in chamadas  # so B, o novo, foi
        assert monitor._snapshot[str(a)] == snapshot_a_antes
        assert str(b) in monitor._snapshot
    finally:
        monitor.stop()


def test_stop_limpa_watchers_e_para_poll(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    monitor.stop()

    assert monitor._watched == {}
    assert monitor._watcher.directories() == []
    assert not monitor._poll.isActive()


def test_set_files_mesmo_conjunto_nao_reinstala(app, tmp_path) -> None:
    """Chamar `set_files` com o mesmo conjunto nao reinicia o snapshot."""
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    monitor.set_files([a])
    try:
        snapshot_antes = dict(monitor._snapshot)
        monitor.set_files([a])  # mesmo conjunto
        assert monitor._snapshot == snapshot_antes
    finally:
        monitor.stop()


def test_intervalo_ajusta_por_foco(app, tmp_path) -> None:
    """5s com app ativo, 30s sem foco (5.2) — testado direto, sem depender do
    window manager real (ambiente offscreen nao reporta foco de verdade)."""
    a = tmp_path / "A.nc"
    a.write_text("G54\n", encoding="utf-8")

    monitor = FolderMonitor()
    try:
        monitor._on_app_state_changed(Qt.ApplicationState.ApplicationActive)
        assert monitor._poll.interval() == _FOCUSED_INTERVAL_MS

        monitor._on_app_state_changed(Qt.ApplicationState.ApplicationInactive)
        assert monitor._poll.interval() == _UNFOCUSED_INTERVAL_MS
    finally:
        monitor.stop()
