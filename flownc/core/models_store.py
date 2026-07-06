"""Armazenamento de modelos de setup salvos (Sessão C).

Persistido em JSON atômico via `json_store` por máquina ativa.
"""
from __future__ import annotations

from pathlib import Path
from .json_store import read_json, write_json_atomic


def load_models(path: Path) -> list[dict[str, object]]:
    """Carrega os setups de modelos salvos; retorna lista vazia se ausente."""
    if not Path(path).exists():
        return []
    try:
        data = read_json(path)
    except Exception:
        return []
    if not isinstance(data, list):
        return []
    return data


def save_models(path: Path, data: list[dict[str, object]]) -> None:
    """Salva a lista de setups de modelos de forma atômica."""
    if not isinstance(data, list):
        raise ValueError("Os dados de modelos devem ser uma lista")
    write_json_atomic(path, data)
