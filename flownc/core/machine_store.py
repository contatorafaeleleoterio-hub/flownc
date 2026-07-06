"""Gerenciamento de perfis de maquinas CNC isolados e migracao idempotente (PRD secao 13).

Evita acoplamento global persistindo dados e preferencias por maquina.
"""
from __future__ import annotations

import json
import logging
import re
import shutil
import unicodedata
from collections.abc import Mapping
from pathlib import Path
from typing import Any

DEFAULT_MACHINES: list[dict[str, str]] = [
    {"id": "maq-01", "name": "MAQ-01", "command": "fanuc"},
    {"id": "maq-02", "name": "MAQ-02", "command": "fanuc"},
    {"id": "maq-03", "name": "MAQ-03", "command": "fanuc"},
    {"id": "maq-04", "name": "MAQ-04", "command": "fanuc"},
    {"id": "maq-05", "name": "MAQ-05", "command": "fanuc"},
]

# Variavel global em memoria com a maquina ativa corrente
_active_machine_id: str = "maq-01"

log = logging.getLogger(__name__)

_SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9._\- ]+$")
_WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
    "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
}


class MachineError(Exception):
    """Erro nas operacoes de contexto de maquina."""


def get_active_machine_id() -> str:
    """Retorna o identificador da maquina ativa corrente em memoria."""
    global _active_machine_id
    return _active_machine_id


def set_active_machine_id(machine_id: str) -> None:
    """Atualiza a maquina ativa em memoria e grava no indice index.json."""
    global _active_machine_id
    machine_id = machine_id.strip()
    if not machine_id:
        raise MachineError("ID de maquina invalido")

    # Carrega indice atual
    index_path = _get_index_path()
    if not index_path.exists():
        raise MachineError("Indice de maquinas nao inicializado")

    try:
        with index_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as exc:
        raise MachineError(f"Erro ao ler indice de maquinas: {exc}")

    # Verifica se maquina existe
    machines = data.get("machines", [])
    if not any(m.get("id") == machine_id for m in machines):
        raise MachineError(f"Maquina '{machine_id}' nao cadastrada no indice")

    data["active_machine_id"] = machine_id
    
    # Grava de forma atomica
    _write_index_atomic(index_path, data)
    _active_machine_id = machine_id
    log.info("maquina ativa alterada para: %s", machine_id)


def set_machine_command(machine_id: str, command: str) -> None:
    """Atualiza o comando (dialeto) de uma maquina e grava no index.json."""
    machine_id = machine_id.strip()
    command = command.strip().lower()
    
    if not machine_id:
        raise MachineError("ID de maquina invalido")
        
    if command not in ["fanuc", "siemens", "haas", "mazak"]:
        raise MachineError(f"Comando '{command}' invalido")
        
    if command != "fanuc":
        raise MachineError(f"Comando '{command}' em breve")
        
    index_path = _get_index_path()
    if not index_path.exists():
        raise MachineError("Indice de maquinas nao inicializado")
        
    try:
        with index_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as exc:
        raise MachineError(f"Erro ao ler indice de maquinas: {exc}")
        
    # Verifica se maquina existe
    machines = data.get("machines", [])
    found = False
    for m in machines:
        if m.get("id") == machine_id:
            m["command"] = command
            found = True
            break
            
    if not found:
        raise MachineError(f"Maquina '{machine_id}' nao cadastrada no indice")
        
    # Grava de forma atomica
    _write_index_atomic(index_path, data)
    log.info("comando da maquina '%s' alterado para: %s", machine_id, command)


def list_machines() -> list[dict[str, str]]:
    """Lista as maquinas cadastradas no indice."""
    index_path = _get_index_path()
    if not index_path.exists():
        return DEFAULT_MACHINES
    try:
        with index_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        machines: list[dict[str, str]] = data.get("machines", [])
        return machines
    except Exception:
        return DEFAULT_MACHINES


def make_slug(name: str) -> str:
    """Gera um slug seguro e amigavel para Windows a partir de um nome livre."""
    # Remove acentos
    nfkd_form = unicodedata.normalize("NFKD", name)
    only_ascii = nfkd_form.encode("ASCII", "ignore").decode("ASCII")
    # Subsitui tudo que nao for alfanumerico por hifen
    slug = re.sub(r"[^a-zA-Z0-9_\-]", "-", only_ascii.lower())
    # Remove hifens duplicados
    slug = re.sub(r"-+", "-", slug)
    return slug.strip("-")


def create_machine(name: str) -> str:
    """Cria um novo perfil de maquina, cria suas pastas e adiciona ao indice.

    Seleciona a maquina criada como a ativa.
    """
    name = name.strip()
    if not name:
        raise MachineError("Nome de maquina nao pode ser vazio")
    
    if not _SAFE_NAME_RE.match(name):
        raise MachineError(
            f"Nome '{name}' contem caracteres invalidos. "
            "Use apenas letras, numeros, espaco, ponto, traco e underline."
        )
    if name.upper() in _WINDOWS_RESERVED:
        raise MachineError(f"Nome '{name}' e reservado pelo sistema operacional.")
    if ".." in name:
        raise MachineError(f"Nome '{name}' invalido.")

    slug = make_slug(name)
    if not slug:
        raise MachineError(f"Nao foi possivel gerar um identificador seguro para '{name}'")

    index_path = _get_index_path()
    if not index_path.exists():
        raise MachineError("Indice de maquinas nao inicializado")

    try:
        with index_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as exc:
        raise MachineError(f"Erro ao ler indice de maquinas: {exc}")

    machines = data.get("machines", [])
    if any(m.get("id") == slug for m in machines):
        raise MachineError(f"Maquina com identificador '{slug}' ja existe")
    if any(m.get("name").lower() == name.lower() for m in machines):
        raise MachineError(f"Maquina com nome '{name}' ja existe")

    # Garante a pasta fisica
    machine_dir = _get_maquinas_dir() / slug
    machine_dir.mkdir(parents=True, exist_ok=True)
    (machine_dir / "presets").mkdir(exist_ok=True)

    # Copia a biblioteca padrao semente de fabrica
    import app_paths
    src_lib = app_paths.data_default_dir() / "library.json"
    if src_lib.exists():
        shutil.copy2(src_lib, machine_dir / "library.json")

    # Adiciona ao indice
    machines.append({"id": slug, "name": name, "command": "fanuc"})
    data["machines"] = machines
    data["active_machine_id"] = slug

    # Grava de forma atomica
    _write_index_atomic(index_path, data)

    global _active_machine_id
    _active_machine_id = slug
    log.info("maquina '%s' (%s) criada e ativada", name, slug)
    return slug


def ensure_machine_store_initialized() -> None:
    """Inicializa a estrutura de maquinas e faz a migracao dos legados.

    Se `data/maquinas/index.json` nao existir, cria e importa os arquivos da
    raiz de `data/` para o perfil `maq-01`.
    """
    global _active_machine_id
    import app_paths

    index_path = _get_index_path()
    if index_path.exists():
        # Carrega o indice e migra o formato legado (ids fora do padrao maq-0N)
        try:
            with index_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            if _migrate_legacy_index(data):
                _write_index_atomic(index_path, data)
                log.info("indice de maquinas migrado para o padrao maq-01..05")
            _active_machine_id = data.get("active_machine_id", "maq-01")
            log.info("maquina ativa carregada do indice: %s", _active_machine_id)
        except Exception as exc:
            log.error("erro ao ler index.json de maquinas: %s (mantendo maq-01)", exc)
            _active_machine_id = "maq-01"
        return

    # Se nao existe index.json, precisamos inicializar e migrar os legados de data/
    log.info("inicializando machine store e migrando dados legados...")
    
    maquinas_dir = _get_maquinas_dir()
    
    # Criamos as 5 pastas padrao
    for m in DEFAULT_MACHINES:
        m_dir = maquinas_dir / m["id"]
        m_dir.mkdir(parents=True, exist_ok=True)
        (m_dir / "presets").mkdir(parents=True, exist_ok=True)

    # A primeira maquina (maq-01) recebe os legados (se existirem) ou a semente
    maq01_dir = maquinas_dir / "maq-01"

    # 1. Migra library.json da raiz de data/
    legacy_lib = app_paths.base_dir() / "data" / "library.json"
    dest_lib = maq01_dir / "library.json"
    if legacy_lib.exists() and legacy_lib.is_file():
        try:
            shutil.copy2(legacy_lib, dest_lib)
            log.info("migrado: %s -> %s", legacy_lib, dest_lib)
        except Exception as exc:
            log.error("falha ao migrar library.json legado: %s", exc)
    else:
        # Se nao existe library legado, copia da semente default
        src_lib = app_paths.data_default_dir() / "library.json"
        if src_lib.exists():
            shutil.copy2(src_lib, dest_lib)

    # 2. Migra settings.json da raiz de data/
    legacy_settings = app_paths.base_dir() / "data" / "settings.json"
    dest_settings = maq01_dir / "settings.json"
    if legacy_settings.exists() and legacy_settings.is_file():
        try:
            shutil.copy2(legacy_settings, dest_settings)
            log.info("migrado: %s -> %s", legacy_settings, dest_settings)
        except Exception as exc:
            log.error("falha ao migrar settings.json legado: %s", exc)

    # 3. Migra presets da raiz de data/presets/
    legacy_presets_dir = app_paths.base_dir() / "data" / "presets"
    dest_presets_dir = maq01_dir / "presets"
    if legacy_presets_dir.exists() and legacy_presets_dir.is_dir():
        for preset_file in legacy_presets_dir.glob("*.json"):
            try:
                shutil.copy2(preset_file, dest_presets_dir / preset_file.name)
                log.info("migrado preset: %s -> %s", preset_file.name, dest_presets_dir)
            except Exception as exc:
                log.error("falha ao migrar preset '%s' legado: %s", preset_file.name, exc)

    # Para as demais maquinas (maq-02..05), copiamos a semente library.json
    src_lib = app_paths.data_default_dir() / "library.json"
    if src_lib.exists():
        for m in DEFAULT_MACHINES[1:]:
            shutil.copy2(src_lib, maquinas_dir / m["id"] / "library.json")

    # Cria index.json
    index_data = {
        "active_machine_id": "maq-01",
        "machines": DEFAULT_MACHINES
    }
    _write_index_atomic(index_path, index_data)
    _active_machine_id = "maq-01"
    log.info("inicializacao do machine store completa com 5 maquinas padrao")


def _migrate_legacy_index(data: dict[str, Any]) -> bool:
    """Migra o indice legado (ids fora do padrao) para o padrao maq-01..05.

    O formato legado e reconhecido quando NENHUM id segue `maq-0N` — nesse caso
    cada maquina existente e remapeada, em ordem, para `maq-01`, `maq-02`, ...
    preservando o nome editavel e garantindo `command: fanuc`. A lista e
    completada ate as 5 maquinas padrao. Indices ja no formato atual (incluindo
    maquinas extras criadas pelo usuario) nao sao alterados.

    Retorna True se o indice foi alterado (o chamador grava em disco).
    """
    machines = data.get("machines", [])
    default_ids = [m["id"] for m in DEFAULT_MACHINES]
    if not machines or any(m.get("id") in default_ids for m in machines):
        return False

    maquinas_dir = _get_maquinas_dir()
    src_lib_path = None
    try:
        import app_paths
        src_lib_path = app_paths.data_default_dir() / "library.json"
    except Exception:
        pass

    migrated: list[dict[str, str]] = []
    old_to_new: dict[str, str] = {}
    for i, m in enumerate(machines[: len(default_ids)]):
        old_id = str(m.get("id", ""))
        new_id = default_ids[i]
        old_to_new[old_id] = new_id
        migrated.append({
            "id": new_id,
            "name": str(m.get("name") or new_id.upper()),
            "command": str(m.get("command") or "fanuc"),
        })
        # Move os dados da pasta legada para a pasta padrao (sem apagar nada)
        old_dir = maquinas_dir / old_id
        new_dir = maquinas_dir / new_id
        if old_dir.is_dir():
            try:
                if not new_dir.exists():
                    old_dir.rename(new_dir)
                else:
                    shutil.copytree(old_dir, new_dir, dirs_exist_ok=True)
                    old_dir.rename(maquinas_dir / f"_legado-{old_id}")
            except Exception as exc:
                log.error("falha ao mover pasta legada '%s': %s", old_id, exc)

    # Completa ate as 5 maquinas padrao
    for default in DEFAULT_MACHINES[len(migrated):]:
        migrated.append(dict(default))
        m_dir = maquinas_dir / default["id"]
        m_dir.mkdir(parents=True, exist_ok=True)
        (m_dir / "presets").mkdir(exist_ok=True)
        if src_lib_path and src_lib_path.exists() and not (m_dir / "library.json").exists():
            shutil.copy2(src_lib_path, m_dir / "library.json")

    data["machines"] = migrated
    old_active = str(data.get("active_machine_id", ""))
    data["active_machine_id"] = old_to_new.get(old_active, default_ids[0])
    return True


# ---------- Helpers Internos ----------

def _get_maquinas_dir() -> Path:
    import app_paths
    return app_paths.base_dir() / "data" / "maquinas"


def _get_index_path() -> Path:
    return _get_maquinas_dir() / "index.json"


def _write_index_atomic(path: Path, data: Mapping[str, object]) -> None:
    from .json_store import write_json_atomic
    path.parent.mkdir(parents=True, exist_ok=True)
    write_json_atomic(path, data)
