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
    assert "library" in state
    
    assert state["activeMachineId"] == "torno-nardini"
    assert len(state["machines"]) == 1
    assert state["machines"][0]["id"] == "torno-nardini"
    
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
    assert len(machines) == 1
    assert machines[0]["id"] == "torno-nardini"
    
    # Criar maquina
    res_json = bridge.createMachine("Centro Romi")
    res = json.loads(res_json)
    assert res["activeMachineId"] == "centro-romi"
    assert len(res["machines"]) == 2
    
    # Alternar maquina
    res_json = bridge.selectMachine("torno-nardini")
    res = json.loads(res_json)
    assert res["activeMachineId"] == "torno-nardini"


def test_select_machine_rejeita_com_lote_pendente():
    bridge = FlowNCBridge()
    
    # Forca ter programas no estado
    bridge._state["programs"] = [{"id": "O1000", "chips": []}]
    
    res_json = bridge.selectMachine("torno-nardini")
    res = json.loads(res_json)
    assert res["ok"] is False
    assert "Limpe as edições" in res["error"]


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
