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
