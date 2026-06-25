"""Armazenamento de configuracoes de lote (uma troca nomeada) em JSON atomico.

Uma configuracao guarda **uma troca de codigo** (`swap`: origem -> destino, com
o estado "remover") e **nunca os programas**: o conjunto de programas varia a
cada execucao e entra depois, quando o operador marca os programas e clica
"+ Adicionar ao lote". As configuracoes ficam em `app_paths.configs_dir()`,
compartilhadas entre operadores da mesma instalacao.

Compat: arquivos no formato antigo (lista de edicoes) sao lidos sem erro —
`load_config` devolve a primeira troca de codigo encontrada.

Falhas de leitura/JSON malformado viram sempre `ConfigError` (campo + motivo) —
nunca `KeyError`/`ValueError` cru que derrubaria a GUI. IO atomico via
`core.json_store` (mesmo padrao do `preset_store`).
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import TYPE_CHECKING

import app_paths

from .json_store import read_json, write_json_atomic

if TYPE_CHECKING:
    from ui.components.compositor_v4 import Edicao

SUPPORTED_SCHEMA = 1

_SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9._\- ]+$")
_WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
    "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
}


class ConfigError(Exception):
    """Configuracao invalida, nome inseguro ou JSON malformado."""


def _validate_name(nome: str) -> None:
    if not nome or not nome.strip():
        raise ConfigError("Nome da configuracao nao pode ser vazio.")
    if not _SAFE_NAME_RE.match(nome):
        raise ConfigError(
            f"Nome '{nome}' contem caracteres invalidos. "
            "Use apenas letras, numeros, espaco, ponto, traco e underline."
        )
    if nome.upper() in _WINDOWS_RESERVED:
        raise ConfigError(f"Nome '{nome}' e reservado pelo sistema operacional.")
    if ".." in nome:
        raise ConfigError(f"Nome '{nome}' invalido.")


def _path(nome: str) -> Path:
    return app_paths.configs_dir() / f"{nome}.json"


def _edicao_to_dict(ed: Edicao) -> dict[str, object]:
    """Serializa a regra da edicao — sem o campo `programas` (proposital)."""
    return {
        "tipo": ed.tipo,
        "origem": ed.origem,
        "destino": ed.destino,
        "remover": ed.remover,
        "texto": ed.texto,
        "modo": ed.modo,
        "codigo": ed.codigo,
        "linha": ed.linha,
        "novo_nome": ed.novo_nome,
    }


def _as_str(value: object, where: str, default: str = "") -> str:
    if value is None:
        return default
    if isinstance(value, (dict, list)):
        raise ConfigError(f"Campo '{where}': esperado texto, veio {type(value).__name__}.")
    return str(value)


def _as_int(value: object, where: str, default: int) -> int:
    if value is None:
        return default
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ConfigError(f"Campo '{where}': esperado inteiro, veio {value!r}.")
    try:
        return int(value)
    except (TypeError, ValueError) as exc:
        raise ConfigError(f"Campo '{where}': esperado inteiro, veio {value!r}.") from exc


def _edicao_from_dict(d: object, where: str) -> Edicao:
    from ui.components.compositor_v4 import Edicao

    if not isinstance(d, dict):
        raise ConfigError(f"{where}: esperado objeto JSON, veio {type(d).__name__}.")
    tipo = _as_str(d.get("tipo"), f"{where}.tipo")
    if tipo not in ("swap", "ins", "rename"):
        raise ConfigError(f"{where}.tipo: valor '{tipo}' invalido (esperado swap|ins|rename).")
    return Edicao(
        tipo=tipo,
        origem=_as_str(d.get("origem"), f"{where}.origem"),
        destino=_as_str(d.get("destino"), f"{where}.destino"),
        remover=bool(d.get("remover", False)),
        texto=_as_str(d.get("texto"), f"{where}.texto"),
        modo=_as_str(d.get("modo"), f"{where}.modo", default="code"),
        codigo=_as_str(d.get("codigo"), f"{where}.codigo"),
        linha=_as_int(d.get("linha", 1), f"{where}.linha", 1),
        novo_nome=_as_str(d.get("novo_nome"), f"{where}.novo_nome"),
        programas=(),  # configuracao nunca guarda programas
    )


def save_config(nome: str, edicao: Edicao) -> Path:
    """Grava a configuracao (sem programas) de forma atomica."""
    _validate_name(nome)
    data = {
        "schema_version": SUPPORTED_SCHEMA,
        "nome": nome,
        "edicoes": [_edicao_to_dict(edicao)],
    }
    caminho = _path(nome)
    write_json_atomic(caminho, data)
    return caminho


def config_exists(nome: str) -> bool:
    return _path(nome).exists()


def list_configs() -> list[str]:
    """Nomes das configuracoes salvas (ordem alfabetica)."""
    pasta = app_paths.configs_dir()
    if not pasta.is_dir():
        return []
    return sorted(p.stem for p in pasta.glob("*.json"))


def load_config(nome: str) -> Edicao:
    """Le a configuracao e reconstroi a edicao (sem programas).

    Aceita o formato antigo (lista de edicoes), devolvendo a primeira edicao
    encontrada.
    """
    try:
        data = read_json(_path(nome))
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigError(f"Falha ao ler a configuracao '{nome}': {exc}") from exc

    # Se for uma lista direta (formato legado)
    if isinstance(data, list):
        for i, e in enumerate(data):
            try:
                ed = _edicao_from_dict(e, f"list[{i}]")
                return ed
            except ConfigError:
                continue
        raise ConfigError(f"Configuracao '{nome}' (lista) nao contem edicoes validas.")

    if not isinstance(data, dict):
        raise ConfigError("Configuracao (topo): esperado objeto ou lista JSON.")

    schema = data.get("schema_version")
    if schema is not None and schema != SUPPORTED_SCHEMA:
        raise ConfigError(
            f"schema_version {schema} incompativel (suportado: {SUPPORTED_SCHEMA}).")

    edicoes_raw = data.get("edicoes", [])
    if not isinstance(edicoes_raw, list):
        raise ConfigError("Campo 'edicoes': esperado lista.")

    for i, e in enumerate(edicoes_raw):
        ed = _edicao_from_dict(e, f"edicoes[{i}]")
        return ed

    raise ConfigError(f"Configuracao '{nome}' nao contem edicoes validas.")
