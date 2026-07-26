"""Guarda da versao beta — expiracao, anti-relogio e aviso de prazo.

Constantes de build:

- ``BETA_EXPIRY``: data-limite fixa embutida no build.  Todo mundo que
  baixa o mesmo build expira junto.
- ``WARNING_DAYS``: quantos dias ANTES da expiracao o banner amarelo
  aparece (padrao 7).

Persistencia:

- ``last_run.json`` (ao lado dos dados do app, via ``base_dir()``):
  grava a data da ultima execucao.  Se o relogio do PC voltar atras
  da ``last_run``, o app assume manipulacao e bloqueia.

Fluxo no boot (chamado por ``main.py``):

1. ``check() -> BetaStatus``
2. Se ``EXPIRED`` -> so fecha o app quando ``BLOQUEIA_AO_EXPIRAR`` for True.
   Hoje e False: o app abre normalmente e a UI mostra o convite a baixar a
   versao nova (sem parede para quem ja instalou).
3. Se ``WARNING`` ou ``EXPIRED`` -> flag para a bridge informar ao HTML.
4. Sempre gravar ``record_run()``.
"""
from __future__ import annotations

import datetime
import json
from enum import Enum
from pathlib import Path
from typing import NamedTuple


# ── Constantes do build ──────────────────────────────────────────────
BETA_EXPIRY = datetime.date(2026, 9, 1)
WARNING_DAYS = 7
VERSION = "4.0.5-beta"
PAGE_URL = "https://flownc.pages.dev"
CONTACT_EMAIL = "contato.flownc@gmail.com"

# Decisao do Mestre (26/07/2026): a expiracao NAO fecha o app.  Passada a
# data, o FlowNC continua abrindo e so convida a baixar a versao nova — sem
# parede para quem ja instalou.  A data nunca aparece na interface: o texto
# fala em "versao de testes", nunca em prazo, para nao virar promessa.
# Para religar a trava um dia, basta virar esta constante para True.
BLOQUEIA_AO_EXPIRAR = False


class BetaResult(Enum):
    OK = "ok"
    WARNING = "warning"
    EXPIRED = "expired"


class BetaStatus(NamedTuple):
    result: BetaResult
    days_left: int          # dias restantes (0 se expirado, negativo se passou)
    expiry_date: str        # ISO "YYYY-MM-DD"
    message: str            # mensagem legivel para o usuario


def _meta_path() -> Path:
    """Caminho do arquivo de metadados (last_run + first_run)."""
    from app_paths import base_dir
    return base_dir() / "data" / "flownc_meta.json"


def _read_meta() -> dict[str, object]:
    path = _meta_path()
    if path.exists():
        try:
            meta: dict[str, object] = json.loads(path.read_text(encoding="utf-8"))
            return meta
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def _write_meta(data: dict[str, object]) -> None:
    path = _meta_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    try:
        payload = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        with open(tmp, "wb") as fh:
            fh.write(payload)
            fh.flush()
            import os
            os.fsync(fh.fileno())
        import os as _os
        _os.replace(tmp, path)
    except Exception:
        if tmp.exists():
            tmp.unlink(missing_ok=True)
        raise


def check() -> BetaStatus:
    """Verifica o estado da expiracao do beta.

    Retorna ``BetaStatus`` com o resultado e a mensagem legivel.
    """
    today = datetime.date.today()
    delta = (BETA_EXPIRY - today).days
    expiry_str = BETA_EXPIRY.isoformat()

    # Protecao anti-relogio: se a data de hoje e anterior a da ultima
    # execucao registrada, presume que o relogio foi voltado.
    meta = _read_meta()
    last_run_str = meta.get("last_run")
    if isinstance(last_run_str, str) and last_run_str:
        try:
            last_run = datetime.date.fromisoformat(last_run_str)
            if today < last_run:
                return BetaStatus(
                    result=BetaResult.EXPIRED,
                    days_left=0,
                    expiry_date=expiry_str,
                    message=(
                        "Esta é uma versão de testes.\n\n"
                        f"Baixe a versão mais recente em:\n{PAGE_URL}"
                    ),
                )
        except ValueError:
            pass  # last_run corrompido — ignora e segue

    if today > BETA_EXPIRY:
        return BetaStatus(
            result=BetaResult.EXPIRED,
            days_left=delta,
            expiry_date=expiry_str,
            message=(
                "Esta é uma versão de testes.\n\n"
                f"Uma versão mais recente já está disponível em:\n{PAGE_URL}"
            ),
        )

    if delta <= WARNING_DAYS:
        return BetaStatus(
            result=BetaResult.WARNING,
            days_left=delta,
            expiry_date=expiry_str,
            message=(
                "Esta é uma versão de testes — em breve haverá uma versão "
                "mais recente no site."
            ),
        )

    return BetaStatus(
        result=BetaResult.OK,
        days_left=delta,
        expiry_date=expiry_str,
        message="",
    )


def record_run() -> None:
    """Grava a data de hoje como ultima execucao."""
    meta = _read_meta()
    meta["last_run"] = datetime.date.today().isoformat()
    _write_meta(meta)


def is_first_run() -> bool:
    """True se esta e a primeira vez que o app abre (marker nao existe)."""
    meta = _read_meta()
    return not meta.get("first_run_done", False)


def dismiss_first_run() -> None:
    """Marca a primeira execucao como concluida (nao mostra mais)."""
    meta = _read_meta()
    meta["first_run_done"] = True
    _write_meta(meta)
