"""Testes de integracao da Web Bridge com o contexto de maquinas e snippets CRUD."""
from __future__ import annotations

import json
import pytest
from pathlib import Path

from ui.web_bridge import FlowNCBridge, initial_web_state
from ui.components.compositor_v4 import Edicao
import app_paths


@pytest.fixture(autouse=True)
def patch_base_dir(tmp_path, monkeypatch):
    """Isola os dados do teste em pasta temporaria."""
    monkeypatch.setattr(app_paths, "base_dir", lambda: tmp_path)
    
    # Semente default
    default_dir = tmp_path / "default_factory"
    default_dir.mkdir()
    lib_file = default_dir / "library.json"
    lib_file.write_text(json.dumps([
        {"find": "G54", "label": "Offset 1", "tags": ["G"]},
        {"find": "M08", "label": "Coolant On", "tags": ["M"]}
    ]), encoding="utf-8")
    monkeypatch.setattr(app_paths, "data_default_dir", lambda: default_dir)


def test_initial_state_contains_machine_and_library():
    state = initial_web_state()
    assert "machines" in state
    assert "activeMachineId" in state
    assert "activeMachineCommand" in state
    assert "library" in state
    
    assert state["activeMachineId"] == "maq-01"
    assert state["activeMachineCommand"] == "fanuc"
    assert len(state["machines"]) == 5
    assert state["machines"][0]["id"] == "maq-01"
    assert state["machines"][0]["command"] == "fanuc"
    
    # Verifica que carregou a biblioteca da maquina ativa padrao
    lib = state["library"]
    assert len(lib) == 2
    assert lib[0]["find"] == "G54"
    assert lib[1]["find"] == "M08"


def test_bridge_slots_machine():
    bridge = FlowNCBridge()
    
    # Listar
    machines_json = bridge.listMachines()
    machines = json.loads(machines_json)
    assert len(machines) == 5
    assert machines[0]["id"] == "maq-01"
    assert machines[0]["command"] == "fanuc"
    
    # Criar maquina
    res_json = bridge.createMachine("Centro Romi")
    res = json.loads(res_json)
    assert res["activeMachineId"] == "centro-romi"
    assert res["activeMachineCommand"] == "fanuc"
    assert len(res["machines"]) == 6
    assert res["machines"][-1]["command"] == "fanuc"
    
    # Alternar maquina
    res_json = bridge.selectMachine("maq-01")
    res = json.loads(res_json)
    assert res["activeMachineId"] == "maq-01"
    assert res["activeMachineCommand"] == "fanuc"


def test_select_machine_rejeita_com_lote_pendente():
    bridge = FlowNCBridge()
    
    # Forca ter programas no estado
    bridge._state["programs"] = [{"id": "O1000", "chips": []}]
    
    res_json = bridge.selectMachine("maq-01")
    res = json.loads(res_json)
    assert res["ok"] is False
    assert "Limpe as edições" in res["error"]


def test_bridge_set_machine_command():
    bridge = FlowNCBridge()
    
    # Setar Fanuc (disponível)
    res_json = bridge.setMachineCommand("maq-01", "fanuc")
    res = json.loads(res_json)
    assert res["activeMachineCommand"] == "fanuc"
    
    # Setar Siemens (em breve - deve retornar erro)
    res_json = bridge.setMachineCommand("maq-01", "siemens")
    res = json.loads(res_json)
    assert res["ok"] is False
    assert "em breve" in res["error"]


def test_crud_snippets():
    bridge = FlowNCBridge()
    
    # 1. Adicionar snippet
    payload = {
        "code": "G68 X0 Y0 R90",
        "desc": "Rotacao 90 graus",
        "family": "cf"
    }
    res_json = bridge.saveSnippet(json.dumps(payload))
    res = json.loads(res_json)
    assert "library" in res
    
    lib = res["library"]
    # Verifica que o item foi adicionado
    added = [e for e in lib if e["find"] == "G68 X0 Y0 R90"]
    assert len(added) == 1
    assert added[0]["label"] == "Rotacao 90 graus"
    assert added[0]["tags"] == ["CF"]
    
    # 2. Editar snippet
    edit_payload = {
        "code": "G68 X0 Y0 R90",
        "desc": "Rotacao XY 90 graus",
        "family": "cf",
        "originalCode": "G68 X0 Y0 R90"
    }
    res_json = bridge.saveSnippet(json.dumps(edit_payload))
    res = json.loads(res_json)
    lib = res["library"]
    added = [e for e in lib if e["find"] == "G68 X0 Y0 R90"]
    assert len(added) == 1
    assert added[0]["label"] == "Rotacao XY 90 graus"
    
    # 3. Excluir snippet
    res_json = bridge.deleteSnippet("G68 X0 Y0 R90", "Rotacao XY 90 graus")
    res = json.loads(res_json)
    lib = res["library"]
    assert not any(e["find"] == "G68 X0 Y0 R90" for e in lib)


def test_saved_models_persistence_per_machine():
    bridge = FlowNCBridge()
    
    # 1. Estado inicial sem modelos salvos
    state = initial_web_state()
    assert "savedModels" in state
    assert state["savedModels"] == []
    
    # 2. Salva modelos na maquina ativa atual (maq-01)
    modelos_payload = [
        {"name": "Setup Furos", "tab": "ren", "data": {"prefix": "FURO_", "num": 1}},
        {"name": "M08 start", "tab": "ins", "data": {"block": "M08", "pos": "start"}}
    ]
    res_json = bridge.saveModels(json.dumps(modelos_payload))
    res = json.loads(res_json)
    assert res["savedModels"] == modelos_payload
    
    # 3. Cria e muda para uma nova maquina (nova-maq)
    res_json = bridge.createMachine("Nova Maq")
    res = json.loads(res_json)
    assert res["activeMachineId"] == "nova-maq"
    
    # Nova maquina nao deve ter os modelos salvos da maq-01 (deve estar vazia)
    assert res["savedModels"] == []
    
    # 4. Salva um modelo diferente na nova-maq
    modelos_payload_nova = [
        {"name": "Setup Siemens", "tab": "sub", "data": {"from": "G54", "to": "G55"}}
    ]
    res_json = bridge.saveModels(json.dumps(modelos_payload_nova))
    res = json.loads(res_json)
    assert res["savedModels"] == modelos_payload_nova
    
    # 5. Volta para a maq-01
    res_json = bridge.selectMachine("maq-01")
    res = json.loads(res_json)
    assert res["activeMachineId"] == "maq-01"
    
    # Os modelos originais da maq-01 devem ter sido restaurados!
    assert res["savedModels"] == modelos_payload
