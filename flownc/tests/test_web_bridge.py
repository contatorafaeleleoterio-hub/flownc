"""Testes da bridge da Web UI (`ui.web_bridge.FlowNCBridge`).

Cobrem o fluxo de duas etapas da pasta-fonte (gaveta de importacao → area de
trabalho) e a remocao de programa da area. Nenhum teste abre o seletor nativo:
`pickFolder` e testado com o `QFileDialog` monkeypatchado e os demais injetam o
estado direto.
"""
from __future__ import annotations

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6")

from PySide6.QtWidgets import QApplication  # noqa: E402

from ui import web_bridge  # noqa: E402
from ui.components.compositor_v4 import Edicao  # noqa: E402
from ui.web_bridge import FlowNCBridge, _program_from_path  # noqa: E402


@pytest.fixture(scope="module")
def app() -> QApplication:
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        return existing
    return QApplication([])


def test_pick_folder_popula_gaveta_nao_area(app, tmp_path, monkeypatch) -> None:
    """pickFolder lista os CNC na gaveta (`importFolder`) sem tocar na area."""
    (tmp_path / "A.nc").write_text("M8\n", encoding="utf-8")
    (tmp_path / "B.nc").write_text("M9\n", encoding="utf-8")
    (tmp_path / "O2303").write_text("O2303\nG54\n", encoding="utf-8")  # CNC sem extensao
    (tmp_path / "foto.pdf").write_text("x", encoding="utf-8")  # nao-CNC: ignorado
    monkeypatch.setattr(
        web_bridge.QFileDialog,
        "getExistingDirectory",
        staticmethod(lambda *a, **k: str(tmp_path)),
    )
    bridge = FlowNCBridge()
    bridge.pickFolder()

    assert bridge._state["programs"] == []  # area de trabalho intocada
    assert bridge._state["importFolder"] is not None
    imp_ids = [p["id"] for p in bridge._state["importFolder"]["programs"]]
    assert "A.nc" in imp_ids and "B.nc" in imp_ids
    assert "O2303" in imp_ids  # programa Fanuc/Mazak sem extensao tambem entra
    assert "foto.pdf" not in imp_ids  # extensao nao-CNC continua de fora
    assert set(bridge._import_paths) == {"A.nc", "B.nc", "O2303"}


def test_pick_folder_cancelado_nao_altera_estado(app, tmp_path, monkeypatch) -> None:
    """Cancelar o seletor (string vazia) deixa o estado como estava."""
    monkeypatch.setattr(
        web_bridge.QFileDialog,
        "getExistingDirectory",
        staticmethod(lambda *a, **k: ""),
    )
    bridge = FlowNCBridge()
    bridge.pickFolder()
    assert bridge._state["importFolder"] is None
    assert bridge._state["programs"] == []


def test_import_programs_move_so_os_marcados(app, tmp_path) -> None:
    """importPrograms leva para a area apenas os ids passados, sem duplicar."""
    a = tmp_path / "A.nc"
    a.write_text("M8\n", encoding="utf-8")
    b = tmp_path / "B.nc"
    b.write_text("M9\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._import_paths = {"A.nc": a, "B.nc": b}
    bridge._state["importFolder"] = {
        "path": str(tmp_path),
        "programs": [_program_from_path(a), _program_from_path(b)],
    }

    bridge.importPrograms('["A.nc"]')
    assert [p["id"] for p in bridge._state["programs"]] == ["A.nc"]
    assert "A.nc" in bridge._paths and "B.nc" not in bridge._paths

    # repetir o mesmo id nao duplica
    bridge.importPrograms('["A.nc"]')
    assert [p["id"] for p in bridge._state["programs"]] == ["A.nc"]


def test_remove_program_sai_da_area(app, tmp_path) -> None:
    """removeProgram tira o programa da area e do mapa de caminhos."""
    a = tmp_path / "A.nc"
    a.write_text("M8\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]

    bridge.removeProgram("A.nc")
    assert bridge._state["programs"] == []
    assert "A.nc" not in bridge._paths
    # o arquivo no disco continua existindo
    assert a.exists()


def test_create_edit_rename_nome_invalido_e_rejeitado(app, tmp_path) -> None:
    """createEdit com prefixo de nome ilegal (`/`, `:`...) volta erro e nao cria edicao.

    Regressao: a UI Qt antiga ja barrava nome invalido no compositor; na migracao
    para HTML a guarda se perdeu e o nome so falhava no relatorio final da
    publicacao. A bridge agora reaproveita a regra do core (`nome_invalido`).
    """
    import json

    a = tmp_path / "O0001.nc"
    a.write_text("O0001\nN10 G54\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"O0001.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]

    res = json.loads(bridge.createEdit(json.dumps(
        {"type": "ren", "prefix": "a/b", "num": 1, "targets": ["O0001.nc"]})))
    assert res["ok"] is False
    assert "/" in res["error"]
    assert bridge._edits == []  # nenhuma edicao montada

    # nome valido continua passando e vira edicao de rename
    bridge.createEdit(json.dumps(
        {"type": "ren", "prefix": "FURO_", "num": 1, "targets": ["O0001.nc"]}))
    assert len(bridge._edits) == 1
    assert bridge._edits[0][1].tipo == "rename"
    assert bridge._edits[0][1].novo_nome == "FURO_001"


def test_open_editor_sucesso(app, tmp_path) -> None:
    import json
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]

    res_str = bridge.openEditor("A.nc")
    res = json.loads(res_str)
    assert res["ok"] is True
    assert res["data"]["programId"] == "A.nc"
    assert res["data"]["content"] == "M8\nN10 G54\n"


def test_open_editor_erro(app) -> None:
    import json
    bridge = FlowNCBridge()
    res_str = bridge.openEditor("inexistente.nc")
    res = json.loads(res_str)
    assert res["ok"] is False
    assert "nao encontrado" in res["error"].lower() or "não encontrado" in res["error"].lower()


def test_save_editor_sucesso_atualiza_metadados(app, tmp_path) -> None:
    import json
    import time
    a = tmp_path / "A.nc"
    a.write_text("M8\n" + "A" * 45 + "\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    prog_state = _program_from_path(a)
    bridge._state["programs"] = [prog_state]

    tamanho_antigo = prog_state["size"]

    time.sleep(0.1)

    sinal_recebido = []
    bridge.stateChanged.connect(lambda s: sinal_recebido.append(s))

    novo_conteudo = "M8\n" + "A" * 490 + "\n"
    res_str = bridge.saveEditor("A.nc", novo_conteudo)
    res = json.loads(res_str)
    
    assert res["ok"] is True
    assert res["saved"] is True
    assert res["data"]["programId"] == "A.nc"
    assert res["data"]["saved"] is True

    assert a.read_text(encoding="utf-8").replace("\r\n", "\n") == novo_conteudo

    updated_prog = bridge._state["programs"][0]
    fresh = _program_from_path(a)
    assert updated_prog["size"] != tamanho_antigo
    assert updated_prog["size"] == fresh["size"]
    assert updated_prog["mod"] == fresh["mod"]

    assert len(sinal_recebido) == 1
    assert json.loads(sinal_recebido[0]) == bridge._state


def test_save_editor_erro(app, tmp_path) -> None:
    import json
    bridge = FlowNCBridge()
    res_str = bridge.saveEditor("inexistente.nc", "conteudo")
    res = json.loads(res_str)
    assert res["ok"] is False
    assert "nao encontrado" in res["error"].lower() or "não encontrado" in res["error"].lower()


def test_deselect_program_keeps_edits(app, tmp_path) -> None:
    """ITEM-10: desmarcar NAO apaga alteracao — selecao e alteracoes sao
    independentes (decisao do Mestre 02/07/2026). Remocao so pelo ✕ do chip.
    """
    import json
    from pathlib import Path
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    b = tmp_path / "B.nc"
    b.write_text("M9\nN20 G54\n", encoding="utf-8")

    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a, "B.nc": b}
    bridge._state["programs"] = [_program_from_path(a), _program_from_path(b)]
    bridge._state["selectedProgramIds"] = ["A.nc", "B.nc"]

    bridge.createEdit(json.dumps({
        "type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc", "B.nc"],
    }))

    assert len(bridge._edits) == 1
    assert len(bridge._edits[0][1].programas) == 2

    # Desmarca A.nc — a alteracao e o chip PERMANECEM
    bridge.selectProgram("A.nc", False)

    assert "A.nc" not in bridge._state["selectedProgramIds"]
    prog_a = next(p for p in bridge._state["programs"] if p["id"] == "A.nc")
    prog_b = next(p for p in bridge._state["programs"] if p["id"] == "B.nc")
    assert len(prog_a["chips"]) == 1  # chip continua
    assert len(prog_b["chips"]) == 1
    assert len(bridge._edits) == 1
    assert len(bridge._edits[0][1].programas) == 2  # escopo intacto

    # Desmarca B.nc — nada some
    bridge.selectProgram("B.nc", False)
    assert len(bridge._edits) == 1
    assert len(bridge._edits[0][1].programas) == 2

    # Remocao explicita pelo ✕ do chip tira A.nc do escopo
    bridge.removeProgramEdit("A.nc", bridge._edits[0][0])
    prog_a = next(p for p in bridge._state["programs"] if p["id"] == "A.nc")
    assert len(prog_a["chips"]) == 0
    assert len(bridge._edits) == 1
    assert [Path(p).name for p in bridge._edits[0][1].programas] == ["B.nc"]


def test_publish_resets_edits_on_success(app, tmp_path) -> None:
    import json
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    b = tmp_path / "B.nc"
    b.write_text("M9\nN20 G54\n", encoding="utf-8")
    
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a, "B.nc": b}
    bridge._state["programs"] = [_program_from_path(a), _program_from_path(b)]
    bridge._state["selectedProgramIds"] = ["A.nc", "B.nc"]
    
    # Cria uma edicao de swap
    bridge.createEdit(json.dumps({
        "type": "sub",
        "from": "G54",
        "to": "G55",
        "targets": ["A.nc", "B.nc"]
    }))
    
    assert len(bridge._edits) == 1
    assert len(bridge._state["programs"][0]["chips"]) == 1
    
    # Publica
    res_str = bridge.publish()
    res = json.loads(res_str)
    
    # Valida sucesso
    assert res["modal"]["kind"] == "resultado"
    assert res["modal"]["ok"] is True
    assert res["modal"]["gravados"] == 2
    assert len(res["modal"]["erros"]) == 0
    
    # As edicoes devem ter sido limpas
    assert bridge._edits == []
    assert bridge._edit_seq == 0
    assert res["edits"] == []
    
    # Os chips devem ter sido limpos
    assert len(res["programs"][0]["chips"]) == 0
    assert len(res["programs"][1]["chips"]) == 0
    
    # Os programas importados devem permanecer
    assert len(res["programs"]) == 2
    assert {p["id"] for p in res["programs"]} == {"A.nc", "B.nc"}
    
    # Os contadores devem ter sido limpos
    assert res["summary"]["programsWithEdits"] == 0
    assert res["summary"]["plannedEdits"] == 0


def test_publish_detects_file_changed_since_conferencia(app, tmp_path) -> None:
    import json
    import time

    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")

    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]

    bridge.createEdit(json.dumps({
        "type": "sub",
        "from": "G54",
        "to": "G55",
        "targets": ["A.nc"],
    }))

    # Conferir captura o snapshot do mtime atual do arquivo.
    bridge.runCheck()
    assert "A.nc" in bridge._scan_snapshot

    # Arquivo muda no disco (ex.: editor externo) DEPOIS da conferencia.
    time.sleep(0.01)
    a.write_text("M8\nN10 G54\nN20 M30\n", encoding="utf-8")

    res_str = bridge.publish()
    res = json.loads(res_str)

    assert res["modal"]["kind"] == "resultado"
    assert res["modal"]["ok"] is False
    assert res["modal"]["gravados"] == 0
    assert any("mudou desde a ultima" in e for e in res["modal"]["erros"])

    # A edicao NAO deve ter sido aplicada por cima do conteudo alterado por fora.
    assert a.read_text(encoding="utf-8") == "M8\nN10 G54\nN20 M30\n"


def test_publish_sem_snapshot_previo_funciona_normalmente(app, tmp_path) -> None:
    """Sem snapshot capturado (edicao inserida direto em _edits, sem passar por
    createEdit/_rebuild_derived), publish() nao bloqueia — a checagem so age
    quando ha um snapshot de fato para comparar."""
    import json

    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")

    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    bridge._edits = [("e1", Edicao(tipo="swap", origem="G54", destino="G55", programas=("A.nc",)))]

    assert bridge._scan_snapshot == {}
    res = json.loads(bridge.publish())

    assert res["modal"]["ok"] is True
    assert res["modal"]["gravados"] == 1


def test_publish_rename_reconciles_names(app, tmp_path) -> None:
    import json
    a = tmp_path / "O0001.nc"
    a.write_text("O0001\nM8\n", encoding="utf-8")
    
    bridge = FlowNCBridge()
    bridge._paths = {"O0001.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["O0001.nc"]
    
    # Cria edicao de rename
    bridge.createEdit(json.dumps({
        "type": "ren",
        "prefix": "FURO_",
        "num": 1,
        "targets": ["O0001.nc"]
    }))
    
    # Publica
    res_str = bridge.publish()
    res = json.loads(res_str)
    
    # Valida sucesso
    assert res["modal"]["ok"] is True
    assert res["modal"]["renomeados"] == 1
    
    # O programa no estado deve ter sido atualizado
    novo_id = "FURO_001.nc"
    assert res["programs"][0]["id"] == novo_id
    assert res["programs"][0]["name"] == novo_id
    
    # Os caminhos na bridge devem ter sido atualizados
    assert novo_id in bridge._paths
    assert "O0001.nc" not in bridge._paths
    assert bridge._paths[novo_id].exists()


def test_clear_edits_manual(app, tmp_path) -> None:
    import json
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    
    # Cria edicao
    bridge.createEdit(json.dumps({
        "type": "sub",
        "from": "G54",
        "to": "G55",
        "targets": ["A.nc"]
    }))
    
    assert len(bridge._edits) == 1
    assert len(bridge._state["programs"][0]["chips"]) == 1
    
    # Limpa manualmente
    res_str = bridge.clearEdits()
    res = json.loads(res_str)
    
    # Edicoes e chips limpos
    assert bridge._edits == []
    assert res["edits"] == []
    assert len(res["programs"][0]["chips"]) == 0
    
    # Programas mantidos
    assert len(res["programs"]) == 1
    assert res["programs"][0]["id"] == "A.nc"


def test_clear_selection(app) -> None:
    import json
    bridge = FlowNCBridge()
    bridge._state["selectedProgramIds"] = ["A.nc", "B.nc"]
    
    res_str = bridge.clearSelection()
    res = json.loads(res_str)
    
    assert bridge._state["selectedProgramIds"] == []
    assert res["selectedProgramIds"] == []


def test_create_edit_last_id_and_remove_edit(app, tmp_path) -> None:
    import json
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    
    # Cria edicao
    res_str = bridge.createEdit(json.dumps({
        "type": "sub",
        "from": "G54",
        "to": "G55",
        "targets": ["A.nc"]
    }))
    res = json.loads(res_str)
    
    # Deve conter o ID da ultima edicao criada
    last_id = res.get("lastCreatedEditId")
    assert last_id is not None
    assert len(bridge._edits) == 1
    assert len(res["programs"][0]["chips"]) == 1
    
    # Agora remove pelo ID (desfazer)
    res_str2 = bridge.removeEdit(last_id)
    res2 = json.loads(res_str2)
    
    # Deve estar limpo de novo
    assert bridge._edits == []
    assert len(res2["programs"][0]["chips"]) == 0


def test_select_programs(app) -> None:
    import json
    bridge = FlowNCBridge()
    bridge._state["programs"] = [
        {"id": "A.nc", "name": "A.nc", "chips": []},
        {"id": "B.nc", "name": "B.nc", "chips": []},
        {"id": "C.nc", "name": "C.nc", "chips": []},
    ]
    bridge._state["selectedProgramIds"] = ["A.nc"]

    # Seleciona múltiplos
    res_str = bridge.selectPrograms(json.dumps(["B.nc", "C.nc"]), True)
    res = json.loads(res_str)
    assert set(bridge._state["selectedProgramIds"]) == {"A.nc", "B.nc", "C.nc"}
    assert set(res["selectedProgramIds"]) == {"A.nc", "B.nc", "C.nc"}

    # Deseleciona múltiplos
    res_str2 = bridge.selectPrograms(json.dumps(["A.nc", "B.nc"]), False)
    res2 = json.loads(res_str2)
    assert bridge._state["selectedProgramIds"] == ["C.nc"]
    assert res2["selectedProgramIds"] == ["C.nc"]


