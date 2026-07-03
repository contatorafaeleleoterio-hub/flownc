"""Ponto de entrada do FlowNC (GUI PySide6)."""
from __future__ import annotations

import sys
import traceback


def _install_excepthook() -> None:
    """Mostra erros nao tratados numa caixa de dialogo.

    Em EXE '--windowed' nao ha console: sem isso, qualquer excecao some sem
    deixar rastro (o app parece 'nao fazer nada'). Aqui o operador ve a mensagem.
    """
    from PySide6.QtWidgets import QMessageBox

    def hook(exc_type: type[BaseException], exc: BaseException, tb) -> None:  # type: ignore[no-untyped-def]
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc, tb)
            return
        detalhe = "".join(traceback.format_exception(exc_type, exc, tb))
        try:
            box = QMessageBox()
            box.setIcon(QMessageBox.Icon.Critical)
            box.setWindowTitle("Erro inesperado")
            box.setText(
                "Ocorreu um erro inesperado. O programa tentara continuar.\n\n"
                f"{exc_type.__name__}: {exc}"
            )
            box.setDetailedText(detalhe)
            box.exec()
        except Exception:
            sys.__excepthook__(exc_type, exc, tb)

    sys.excepthook = hook


def _fechar_splash() -> None:
    """Fecha o splash do bootloader do PyInstaller (existe so no EXE)."""
    try:
        import pyi_splash  # type: ignore[import-untyped,import-not-found]

        pyi_splash.close()
    except Exception:
        pass


def _instancia_duplicada() -> bool:
    """True se ja existe um FlowNC abrindo/aberto neste Windows.

    O EXE demora varios segundos para carregar e o usuario tende a clicar de
    novo; sem esta trava, cada clique vira uma janela. O mutex nomeado vive
    ate o processo terminar (o Windows libera sozinho, mesmo em crash).
    """
    if sys.platform != "win32":
        return False
    import ctypes

    ERROR_ALREADY_EXISTS = 183
    ctypes.windll.kernel32.CreateMutexW(None, False, "FlowNC_InstanciaUnica")
    return ctypes.windll.kernel32.GetLastError() == ERROR_ALREADY_EXISTS


def main() -> int:
    import os

    if _instancia_duplicada():
        _fechar_splash()
        import ctypes

        MB_ICONINFORMATION = 0x40
        ctypes.windll.user32.MessageBoxW(
            None,
            "O FlowNC já está sendo aberto.\n\n"
            "Aguarde alguns segundos — a janela vai aparecer sozinha.",
            "FlowNC",
            MB_ICONINFORMATION,
        )
        return 0

    from PySide6.QtGui import QIcon
    from PySide6.QtWidgets import QApplication

    from app_paths import resource_dir
    from core.seed import ensure_seed

    ensure_seed()  # garante data/ ao lado do .exe antes de carregar biblioteca/presets

    # ── Verificacao do beta (expiracao, anti-relogio) ──────────────────
    from core.beta_guard import (
        BetaResult,
        check as beta_check,
        is_first_run,
        record_run,
    )

    beta = beta_check()
    if beta.result == BetaResult.EXPIRED:
        _fechar_splash()
        import ctypes

        MB_ICONERROR = 0x10
        ctypes.windll.user32.MessageBoxW(
            None,
            beta.message,
            "FlowNC — Avaliação encerrada",
            MB_ICONERROR,
        )
        return 1

    record_run()

    # Flags de startup para a Web UI (aviso de expiracao, primeira execucao).
    startup_flags = {
        "beta_warning": beta.result == BetaResult.WARNING,
        "days_left": beta.days_left,
        "expiry_date": beta.expiry_date,
        "first_run": is_first_run(),
    }

    app = QApplication(sys.argv)
    app.setApplicationName("FlowNC")
    app.setWindowIcon(QIcon(str(resource_dir() / "assets" / "logo" / "flownc.ico")))
    _install_excepthook()

    # Migracao HTML-como-UI-real: a Web UI embarcada (contrato HTML real) e o
    # caminho oficial e PADRAO. A UI Qt antiga e fallback temporario, acessivel
    # so com FLOWNC_WEB_UI=0 ate a remocao do legado (Gate 7).
    if os.environ.get("FLOWNC_WEB_UI") == "0":
        from ui.main_window import MainWindow

        window: object = MainWindow()
    else:
        from ui.web_shell import FlowNCWebShell

        window = FlowNCWebShell(startup_flags=startup_flags)
    window.show()  # type: ignore[attr-defined]
    _fechar_splash()  # janela visivel: encerra o "Abrindo o FlowNC..."
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
