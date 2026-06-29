"""Testes de unidade do gerenciador de contexto de maquinas (core/machine_store.py)."""
from __future__ import annotations

import json
import pytest
from pathlib import Path

from core.machine_store import (
    MachineError,
    make_slug,
    get_active_machine_id,
    set_active_machine_id,
    list_machines,
    create_machine,
    ensure_machine_store_initialized,
    _get_index_path,
    _get_maquinas_dir,
)
import app_paths


@pytest.fixture(autouse=True)
def patch_base_dir(tmp_path, monkeypatch):
    """Garante que os testes operem em uma pasta temporaria isolada."""
    # Redireciona base_dir em app_paths para tmp_path
    monkeypatch.setattr(app_paths, "base_dir", lambda: tmp_path)
    
    # Redireciona a semente padrao para uma pasta mockada de semente
    default_dir = tmp_path / "default_factory"
    default_dir.mkdir()
    lib_file = default_dir / "library.json"
    lib_file.write_text(json.dumps([{"find": "G0", "label": "Fast G0", "tags": ["G"]}]), encoding="utf-8")
    monkeypatch.setattr(app_paths, "data_default_dir", lambda: default_dir)


def test_make_slug():
    assert make_slug("Torno Nardini") == "torno-nardini"
    assert make_slug("Centro Romi D800") == "centro-romi-d800"
    assert make_slug("M@quina-CNC!") == "m-quina-cnc"
    assert make_slug("   Espacos   ") == "espacos"


def test_ensure_machine_store_initialized_cria_perfil_padrao():
    ensure_machine_store_initialized()
    
    index_path = _get_index_path()
    assert index_path.exists()
    
    with index_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    
    assert data["active_machine_id"] == "torno-nardini"
    assert len(data["machines"]) == 1
    assert data["machines"][0]["id"] == "torno-nardini"
    assert data["machines"][0]["name"] == "Torno Nardini"
    
    # Verifica biblioteca padrao copiada
    lib_path = _get_maquinas_dir() / "torno-nardini" / "library.json"
    assert lib_path.exists()
    with lib_path.open("r", encoding="utf-8") as f:
        lib_data = json.load(f)
    assert lib_data[0]["find"] == "G0"


def test_ensure_machine_store_initialized_migra_legados(monkeypatch):
    # Cria arquivos legados na raiz de data/ antes de inicializar
    base = app_paths.base_dir()
    data_dir = base / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # library legado
    legacy_lib = data_dir / "library.json"
    legacy_lib.write_text(json.dumps([{"find": "G54", "label": "Legado", "tags": ["G"]}]), encoding="utf-8")
    
    # settings legado
    legacy_settings = data_dir / "settings.json"
    legacy_settings.write_text(json.dumps({"output_mode": "fixa"}), encoding="utf-8")
    
    # presets legados
    presets_dir = data_dir / "presets"
    presets_dir.mkdir(exist_ok=True)
    preset_file = presets_dir / "PerfilMock.json"
    preset_file.write_text(json.dumps({"machine": "mock"}), encoding="utf-8")
    
    ensure_machine_store_initialized()
    
    # Verifica que copiou para a pasta torno-nardini
    nardini_dir = _get_maquinas_dir() / "torno-nardini"
    assert (nardini_dir / "library.json").exists()
    assert (nardini_dir / "settings.json").exists()
    assert (nardini_dir / "presets" / "PerfilMock.json").exists()
    
    # Confere dados da biblioteca migrada
    with (nardini_dir / "library.json").open("r", encoding="utf-8") as f:
        lib_data = json.load(f)
    assert lib_data[0]["find"] == "G54"


def test_create_machine_sucesso():
    ensure_machine_store_initialized()
    
    slug = create_machine("Centro Romi D800")
    assert slug == "centro-romi-d800"
    assert get_active_machine_id() == "centro-romi-d800"
    
    # Verifica pasta criada
    assert (_get_maquinas_dir() / "centro-romi-d800").exists()
    assert (_get_maquinas_dir() / "centro-romi-d800" / "library.json").exists()
    
    # Lista de maquinas
    maquinas = list_machines()
    assert len(maquinas) == 2
    assert maquinas[0]["id"] == "torno-nardini"
    assert maquinas[1]["id"] == "centro-romi-d800"


def test_create_machine_erros():
    ensure_machine_store_initialized()
    
    with pytest.raises(MachineError):
        create_machine("")  # Vazio
        
    with pytest.raises(MachineError):
        create_machine("Máquina/CNC")  # Caracter invalido
        
    with pytest.raises(MachineError):
        create_machine("CON")  # Reservado Windows
        
    create_machine("Centro Romi")
    with pytest.raises(MachineError):
        create_machine("Centro Romi")  # Duplicado


def test_set_active_machine_id():
    ensure_machine_store_initialized()
    create_machine("Centro Romi")
    
    assert get_active_machine_id() == "centro-romi"
    
    set_active_machine_id("torno-nardini")
    assert get_active_machine_id() == "torno-nardini"
    
    with pytest.raises(MachineError):
        set_active_machine_id("nao-existe")
