"""Testes de unidade do gerenciador de contexto de maquinas (core/machine_store.py)."""
from __future__ import annotations

import json
import pytest

from core.machine_store import (
    MachineError,
    make_slug,
    get_active_machine_id,
    set_active_machine_id,
    set_machine_command,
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
    
    assert data["active_machine_id"] == "maq-01"
    assert len(data["machines"]) == 5
    assert data["machines"][0]["id"] == "maq-01"
    assert data["machines"][0]["name"] == "MAQ-01"
    assert data["machines"][0]["command"] == "fanuc"
    
    # Verifica biblioteca padrao copiada
    lib_path = _get_maquinas_dir() / "maq-01" / "library.json"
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
    
    # Verifica que copiou para a pasta maq-01
    maq01_dir = _get_maquinas_dir() / "maq-01"
    assert (maq01_dir / "library.json").exists()
    assert (maq01_dir / "settings.json").exists()
    assert (maq01_dir / "presets" / "PerfilMock.json").exists()
    
    # Confere dados da biblioteca migrada
    with (maq01_dir / "library.json").open("r", encoding="utf-8") as f:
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
    assert len(maquinas) == 6
    assert maquinas[0]["id"] == "maq-01"
    assert maquinas[-1]["id"] == "centro-romi-d800"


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
    
    set_active_machine_id("maq-01")
    assert get_active_machine_id() == "maq-01"
    
    with pytest.raises(MachineError):
        set_active_machine_id("nao-existe")


def test_set_machine_command():
    ensure_machine_store_initialized()
    
    # Valida comando inicial (fanuc)
    machines = list_machines()
    assert machines[0]["id"] == "maq-01"
    assert machines[0]["command"] == "fanuc"
    
    # Tenta setar fanuc (no-op de sucesso)
    set_machine_command("maq-01", "fanuc")
    machines = list_machines()
    assert machines[0]["command"] == "fanuc"
    
    # Tenta setar comando invalido
    with pytest.raises(MachineError) as exc:
        set_machine_command("maq-01", "invalido")
    assert "invalido" in str(exc.value)
    
    # Tenta setar comando "em breve" (siemens, haas, mazak)
    with pytest.raises(MachineError) as exc:
        set_machine_command("maq-01", "siemens")
    assert "em breve" in str(exc.value)
    
    # Tenta setar para maquina inexistente
    with pytest.raises(MachineError):
        set_machine_command("nao-existe", "fanuc")


def test_migra_indice_legado_para_maq_padrao():
    """Indice legado (ids fora do padrao maq-0N) e migrado preservando nomes."""
    maquinas_dir = _get_maquinas_dir()
    # Monta o cenario legado: 2 maquinas com ids proprios, uma sem command
    for old_id, content in [("torno-nardini", "NARDINI"), ("centro-romi", "ROMI")]:
        d = maquinas_dir / old_id
        (d / "presets").mkdir(parents=True)
        (d / "library.json").write_text(json.dumps([{"find": content}]), encoding="utf-8")
    index_path = _get_index_path()
    index_path.write_text(json.dumps({
        "active_machine_id": "centro-romi",
        "machines": [
            {"id": "torno-nardini", "name": "Torno Nardini"},
            {"id": "centro-romi", "name": "Centro Romi", "command": "fanuc"},
        ],
    }), encoding="utf-8")

    ensure_machine_store_initialized()

    with index_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    ids = [m["id"] for m in data["machines"]]
    assert ids == ["maq-01", "maq-02", "maq-03", "maq-04", "maq-05"]
    # Nomes editaveis preservados e command garantido
    assert data["machines"][0]["name"] == "Torno Nardini"
    assert data["machines"][1]["name"] == "Centro Romi"
    assert all(m["command"] == "fanuc" for m in data["machines"])
    # Maquina ativa remapeada para o novo id
    assert data["active_machine_id"] == "maq-02"
    assert get_active_machine_id() == "maq-02"
    # Dados das pastas legadas movidos para as pastas padrao
    with (maquinas_dir / "maq-01" / "library.json").open(encoding="utf-8") as f:
        assert json.load(f)[0]["find"] == "NARDINI"
    with (maquinas_dir / "maq-02" / "library.json").open(encoding="utf-8") as f:
        assert json.load(f)[0]["find"] == "ROMI"
    # Maquinas novas (03..05) ganham a semente padrao
    assert (maquinas_dir / "maq-03" / "library.json").exists()


def test_migracao_nao_mexe_em_indice_ja_no_padrao():
    """Indice atual (com maq-0N e maquinas extras do usuario) fica intacto."""
    ensure_machine_store_initialized()
    extra_id = create_machine("Fresadora Extra")
    index_path = _get_index_path()
    before = index_path.read_text(encoding="utf-8")

    ensure_machine_store_initialized()

    assert index_path.read_text(encoding="utf-8") == before
    assert any(m["id"] == extra_id for m in list_machines())
