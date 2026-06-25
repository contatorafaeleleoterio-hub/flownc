"""Persistência do histórico de publicações (Sessao A, Change C6).

Carrega silenciosamente quando corrompido ou ausente.
Grava de forma atômica via json_store.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .json_store import read_json, write_json_atomic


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


def load_history(path: Path) -> list[PublicacaoEntrada]:
    """Carrega o histórico a partir do arquivo JSON.

    Retorna uma lista vazia se o arquivo estiver ausente, vazio ou corrompido.
    """
    try:
        data = read_json(path)
        if not isinstance(data, list):
            return []
        entries = []
        for item in data:
            if isinstance(item, dict):
                entries.append(
                    PublicacaoEntrada(
                        quando=str(item.get("quando", "")),
                        config=str(item.get("config", "")),
                        edicoes=int(item.get("edicoes", 0)),
                        programas=int(item.get("programas", 0)),
                        trocas=int(item.get("trocas", 0)),
                        blocos=int(item.get("blocos", 0)),
                        renomeados=int(item.get("renomeados", 0)),
                    )
                )
        return entries
    except Exception:
        # Qualquer falha de leitura degrada silenciosamente para histórico vazio
        return []


def save_history(path: Path, entries: list[PublicacaoEntrada]) -> None:
    """Salva a lista de entradas de histórico no arquivo JSON de forma atômica."""
    data = []
    for entry in entries:
        data.append({
            "quando": entry.quando,
            "config": entry.config,
            "edicoes": entry.edicoes,
            "programas": entry.programas,
            "trocas": entry.trocas,
            "blocos": entry.blocos,
            "renomeados": entry.renomeados,
        })
    write_json_atomic(path, data)
