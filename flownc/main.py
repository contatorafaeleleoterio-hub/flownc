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


def _msg_nativa(titulo: str, texto: str, icone: int = 0x10) -> None:
    """Caixa de mensagem do proprio Windows (nao depende do Qt ter subido)."""
    if sys.platform != "win32":
        print(f"{titulo}: {texto}", file=sys.stderr)
        return
    import ctypes

    ctypes.windll.user32.MessageBoxW(None, texto, titulo, icone)


def _pasta_sem_gravacao() -> bool:
    """True se nao da para gravar ao lado do .exe (ZIP nao extraido, pasta protegida).

    O FlowNC grava seus dados ao lado do executavel (base_dir). Rodando de dentro
    do ZIP ou de pasta somente-leitura, o boot morria sem mensagem logo apos o
    splash — o app 'abria e fechava'. Detecta cedo e avisa em vez de morrer.
    """
    import os
    import uuid

    from app_paths import base_dir

    try:
        pasta = base_dir() / "data"
        pasta.mkdir(parents=True, exist_ok=True)
        teste = pasta / f".gravacao-{uuid.uuid4().hex}.tmp"
        teste.write_bytes(b"ok")
        os.remove(teste)
        return False
    except OSError:
        return True


def main() -> int:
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

    if _pasta_sem_gravacao():
        _fechar_splash()
        _msg_nativa(
            "FlowNC — Pasta sem permissão de gravação",
            "O FlowNC precisa gravar seus dados na pasta onde o FlowNC.exe está.\n\n"
            "Se você abriu o programa de DENTRO do arquivo ZIP, feche e extraia o ZIP "
            "inteiro para uma pasta (ex.: Área de Trabalho ou Documentos) antes de abrir.\n\n"
            "Se já extraiu, mova a pasta para um local onde você possa salvar arquivos.",
        )
        return 1

    try:
        return _boot()
    except Exception as exc:  # ultima linha de defesa: nunca morrer sem mensagem
        _fechar_splash()
        detalhe = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
        _msg_nativa(
            "FlowNC — Erro ao abrir",
            "O FlowNC não conseguiu abrir.\n\n"
            f"{type(exc).__name__}: {exc}\n\n"
            f"Detalhe técnico (envie para o suporte):\n{detalhe[-1200:]}",
        )
        return 1


def _boot() -> int:
    """Sequencia real de boot (apos trava de instancia e teste de gravacao)."""
    import os

    from PySide6.QtGui import QIcon
    from PySide6.QtWidgets import QApplication

    from app_paths import resource_dir
    from core.seed import ensure_seed

    ensure_seed()  # garante data/ ao lado do .exe antes de carregar biblioteca/presets

    # ── Verificacao do beta (expiracao, anti-relogio) ──────────────────
    from core.beta_guard import (
        BLOQUEIA_AO_EXPIRAR,
        BetaResult,
        check as beta_check,
        is_first_run,
        record_run,
    )

    beta = beta_check()
    # Sem parede: por decisao do Mestre (26/07/2026) a expiracao nao fecha o
    # app. O bloqueio so acontece se BLOQUEIA_AO_EXPIRAR for religado.
    if beta.result == BetaResult.EXPIRED and BLOQUEIA_AO_EXPIRAR:
        _fechar_splash()
        import ctypes

        MB_ICONERROR = 0x10
        ctypes.windll.user32.MessageBoxW(
            None,
            beta.message,
            "FlowNC — Versão de testes",
            MB_ICONERROR,
        )
        return 1

    record_run()

    # Flags de startup para a Web UI. Expirado sem bloqueio tambem acende o
    # aviso — e o unico canal que sobra para convidar a baixar a versao nova.
    startup_flags = {
        "beta_warning": beta.result in (BetaResult.WARNING, BetaResult.EXPIRED),
        "beta_message": beta.message,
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
