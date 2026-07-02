"""ITEM-11 — as 4 dimensoes ortogonais de estado do Lote (fundacao).

Prova, por estado (JSON), que selecao / alteracoes / execucao / validacao sao
independentes e que "possui avisos" e "parcial" sao derivados, nunca armazenados.
Nenhum teste toca o render (itens 1/3/5/12).
"""
from __future__ import annotations

import json
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

from core.models import StatusAlteracao

pytest.importorskip("PySide6")

from PySide6.QtWidgets import QApplication  # noqa: E402

from ui.web_bridge import FlowNCBridge, _program_from_path  # noqa: E402

_ATENCAO = {
    StatusAlteracao.NAO_ENCONTRADA.value,
    StatusAlteracao.CONFLITO.value,
    StatusAlteracao.ORFA.value,
}


@pytest.fixture(scope="module")
def app() -> QApplication:
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        return existing
    return QApplication([])


def _bridge_com(a) -> FlowNCBridge:
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    return bridge


# ---------- 1. Selecao NAO cria alteracao nem execucao ----------

def test_marcar_programa_nao_cria_chip_nem_execucao(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = _bridge_com(a)

    bridge.selectProgram("A.nc", True)

    prog = bridge._state["programs"][0]
    assert bridge._state["selectedProgramIds"] == ["A.nc"]
    assert prog["chips"] == []           # dimensao alteracoes intacta
    assert prog.get("execucao") is None  # dimensao execucao intacta


# ---------- 2. Criar alteracao NAO altera a selecao ----------

def test_criar_alteracao_nao_altera_selecao(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = _bridge_com(a)

    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))

    # createEdit usa 'targets' e nao marca o programa
    assert bridge._state["selectedProgramIds"] == []
    assert len(bridge._state["programs"][0]["chips"]) == 1


# ---------- 3. Executar NAO muda a selecao (dimensao independente) ----------

def test_publicar_nao_muda_selecao(app, tmp_path) -> None:
    """Publicar preenche `execucao` sem mexer na dimensao selecao.

    Obs.: no sucesso o backend consome as alteracoes (`_reset_edits`) — decisao
    de produto (alteracao aplicada some do lote), nao mistura de dimensoes. Aqui
    provamos so que a selecao e independente da execucao.
    """
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = _bridge_com(a)
    bridge.selectProgram("A.nc", True)
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))

    sel_antes = list(bridge._state["selectedProgramIds"])

    bridge.publish()

    prog = bridge._state["programs"][0]
    assert bridge._state["selectedProgramIds"] == sel_antes  # selecao intacta
    assert prog["execucao"] is not None                      # execucao preenchida
    assert prog["execucao"]["aplicadas"] == 1


# ---------- 4. "Possui avisos" e derivado, sem campo proprio ----------

def test_avisos_sao_derivados_e_batem_com_summary(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")  # nao contem G99
    bridge = _bridge_com(a)
    bridge.selectProgram("A.nc", True)
    # uma aplicavel (G54) + uma sem ocorrencia (G99 -> nao_encontrada)
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))
    bridge.createEdit(json.dumps({"type": "sub", "from": "G99", "to": "G55", "targets": ["A.nc"]}))

    prog = bridge._state["programs"][0]
    avisos_derivados = sum(1 for c in prog["chips"] if c["status"] in _ATENCAO)

    assert avisos_derivados == 1
    assert bridge._state["summary"]["warnings"] == avisos_derivados
    assert "temAvisos" not in prog          # nenhum agregado armazenado
    assert "hasWarnings" not in prog


# ---------- 5. "Parcial" e derivavel de aplicadas < total ----------

def test_parcial_e_derivavel_de_aplicadas_menor_que_total(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")  # nao contem G99
    bridge = _bridge_com(a)
    bridge.selectProgram("A.nc", True)
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))
    bridge.createEdit(json.dumps({"type": "sub", "from": "G99", "to": "G55", "targets": ["A.nc"]}))

    bridge.publish()

    execucao = bridge._state["programs"][0]["execucao"]
    assert execucao["total"] == 2
    assert execucao["aplicadas"] == 1
    assert execucao["aplicadas"] < execucao["total"]  # "parcial" derivado, sem campo dedicado


# ---------- 6. ITEM-10: acumulo de alteracoes independe da selecao ----------

def test_trocar_selecao_nao_altera_edits_nem_chips(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = _bridge_com(a)
    bridge.selectProgram("A.nc", True)
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))

    edits_antes = len(bridge._edits)
    chips_antes = len(bridge._state["programs"][0]["chips"])

    # marca/desmarca repetidas vezes
    bridge.selectProgram("A.nc", False)
    bridge.selectProgram("A.nc", True)
    bridge.selectProgram("A.nc", False)

    assert len(bridge._edits) == edits_antes
    assert len(bridge._state["programs"][0]["chips"]) == chips_antes


def test_segunda_leva_preserva_a_primeira_na_ordem(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("N10 G54\nN20 M8\n", encoding="utf-8")
    bridge = _bridge_com(a)
    bridge.selectProgram("A.nc", True)

    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))
    id1 = bridge._edits[0][0]
    bridge.createEdit(json.dumps({"type": "sub", "from": "M8", "to": "M9", "targets": ["A.nc"]}))

    # 1a leva continua na 1a posicao; 2a apenas acrescentada ao fim
    assert [e[0] for e in bridge._edits] == [id1, bridge._edits[1][0]]
    assert bridge._edits[0][1].origem == "G54"
    assert bridge._edits[1][1].origem == "M8"


def test_execucao_respeita_ordem_de_cadastro(app, tmp_path) -> None:
    # duas alteracoes em cadeia: G54->G55 e depois G55->G56 no mesmo programa
    a = tmp_path / "A.nc"
    a.write_text("N10 G54\n", encoding="utf-8")
    bridge = _bridge_com(a)
    bridge.selectProgram("A.nc", True)
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))
    bridge.createEdit(json.dumps({"type": "sub", "from": "G55", "to": "G56", "targets": ["A.nc"]}))

    bridge.publish()

    # aplicado em cadeia na ordem de cadastro: G54->G55->G56
    assert "G56" in a.read_text(encoding="utf-8")
    assert "G54" not in a.read_text(encoding="utf-8")
