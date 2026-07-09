"""Report de bugs — fila local offline-first (store-and-forward).

Contrato fechado em `docs/_canonico/02-CONTEXTO-FLOWNC.md` §16 (bloco I):
o modal grava o reporte na fila local e fecha na hora; o envio ao backend
(mesmo pipeline Cloudflare Worker/D1 dos leads) acontece em segundo plano,
sem nunca travar o app offline nem perder o reporte aceito.
"""
from __future__ import annotations

import json
import urllib.error
import urllib.request
import uuid
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from .json_store import read_json, write_json_atomic

ENDPOINT = "https://flownc-site.pages.dev/api/bug-report"
_TIMEOUT_SECONDS = 8


@dataclass
class BugReportItem:
    id: str
    criado_em: str
    descricao: str
    versao: str
    maquina_ativa: str
    tela: str
    tentativas: int = 0
    status: str = "pending"


def _load(path: Path) -> list[BugReportItem]:
    try:
        data = read_json(path)
    except Exception:  # noqa: BLE001 — arquivo ausente/corrompido = fila vazia
        return []
    if not isinstance(data, list):
        return []
    itens = []
    for raw in data:
        if not isinstance(raw, dict):
            continue
        try:
            itens.append(BugReportItem(
                id=str(raw["id"]),
                criado_em=str(raw["criado_em"]),
                descricao=str(raw["descricao"]),
                versao=str(raw.get("versao", "")),
                maquina_ativa=str(raw.get("maquina_ativa", "")),
                tela=str(raw.get("tela", "")),
                tentativas=int(raw.get("tentativas", 0)),
                status=str(raw.get("status", "pending")),
            ))
        except (KeyError, ValueError, TypeError):
            continue
    return itens


def _save(path: Path, itens: list[BugReportItem]) -> None:
    write_json_atomic(path, [asdict(i) for i in itens])


def add_report(
    path: Path, *, descricao: str, versao: str, maquina_ativa: str, tela: str,
) -> BugReportItem:
    """Grava um novo reporte como `pending` — nunca espera a rede."""
    item = BugReportItem(
        id=str(uuid.uuid4()),
        criado_em=datetime.now(timezone.utc).isoformat(),
        descricao=descricao,
        versao=versao,
        maquina_ativa=maquina_ativa,
        tela=tela,
    )
    itens = _load(path)
    itens.append(item)
    _save(path, itens)
    return item


def _send(item: BugReportItem) -> bool:
    payload = json.dumps({
        "descricao": item.descricao,
        "versao": item.versao,
        "maquina_ativa": item.maquina_ativa,
        "tela": item.tela,
        "criado_em": item.criado_em,
        "origem": "desktop",
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=payload, method="POST",
        headers={
            "Content-Type": "application/json",
            "User-Agent": f"FlowNC-Desktop/{item.versao or '4.0'}",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=_TIMEOUT_SECONDS) as resp:
            status = int(resp.status)
            return 200 <= status < 300
    except (urllib.error.URLError, OSError, TimeoutError):
        return False


def flush_queue(path: Path) -> int:
    """Tenta enviar os itens `pending`. Retorna quantos saíram da fila.

    Silencioso: falha de rede so incrementa `tentativas` e mantem o item —
    nunca perde o reporte, nunca levanta excecao para o chamador.
    """
    itens = _load(path)
    if not itens:
        return 0
    enviados = 0
    restantes: list[BugReportItem] = []
    for item in itens:
        if item.status == "sent":
            continue
        if _send(item):
            enviados += 1
            continue
        item.tentativas += 1
        restantes.append(item)
    _save(path, restantes)
    return enviados
