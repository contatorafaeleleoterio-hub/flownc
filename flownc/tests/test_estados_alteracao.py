"""ITEM-13 — modelo das 5 situacoes da alteracao (fundacao).

Cobre o enum `StatusAlteracao` (core) e a derivacao de `status` / `conflict` /
`execucao` na ponte (`ui.web_bridge.FlowNCBridge`). Nenhum teste toca o render
(itens 1/3/5); aqui verifica-se so o modelo de dados.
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


@pytest.fixture(scope="module")
def app() -> QApplication:
    existing = QApplication.instance()
    if isinstance(existing, QApplication):
        return existing
    return QApplication([])


# ---------- 1. Core: enum das 5 situacoes ----------

def test_enum_tem_as_cinco_situacoes() -> None:
    assert {s.value for s in StatusAlteracao} == {
        "pendente", "aplicada", "nao_encontrada", "conflito", "orfa",
    }


def test_enum_bloqueio_e_conflict_legado() -> None:
    # conflito/orfa bloqueiam a execucao
    assert StatusAlteracao.CONFLITO.bloqueia and StatusAlteracao.ORFA.bloqueia
    assert not StatusAlteracao.PENDENTE.bloqueia
    assert not StatusAlteracao.APLICADA.bloqueia
    assert not StatusAlteracao.NAO_ENCONTRADA.bloqueia  # publica com 0 ocorrencia
    # conflict legado (retrocompat do render): true para os 3 de atencao
    assert StatusAlteracao.NAO_ENCONTRADA.conflict_legado
    assert StatusAlteracao.CONFLITO.conflict_legado
    assert StatusAlteracao.ORFA.conflict_legado
    assert not StatusAlteracao.PENDENTE.conflict_legado
    assert not StatusAlteracao.APLICADA.conflict_legado


# ---------- 2. Ponte: status por chip + conflict derivado ----------

def test_status_pendente_quando_codigo_existe(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))

    chip = bridge._state["programs"][0]["chips"][0]
    assert chip["status"] == StatusAlteracao.PENDENTE.value
    assert chip["conflict"] is False


def test_status_nao_encontrada_quando_codigo_ausente(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")  # nao contem G99
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    bridge.createEdit(json.dumps({"type": "sub", "from": "G99", "to": "G55", "targets": ["A.nc"]}))

    chip = bridge._state["programs"][0]["chips"][0]
    assert chip["status"] == StatusAlteracao.NAO_ENCONTRADA.value
    assert chip["conflict"] is True  # preserva o ambar de hoje


def test_status_aplicada_quando_programa_executado(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))

    # Simula execucao gravada por publish e re-deriva (arquivo em disco intacto no teste)
    bridge._state["programs"][0]["execucao"] = {"aplicadas": 1, "total": 1, "quando": "02/07 10:00"}
    bridge._rebuild_derived()

    chip = bridge._state["programs"][0]["chips"][0]
    assert chip["status"] == StatusAlteracao.APLICADA.value
    assert chip["conflict"] is False


# ---------- 3. Ponte: execucao por programa + bloqueio ----------

def test_execucao_null_antes_de_publicar(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    assert bridge._state["programs"][0].get("execucao") is None


def test_publish_grava_execucao_por_programa(app, tmp_path) -> None:
    a = tmp_path / "A.nc"
    a.write_text("M8\nN10 G54\n", encoding="utf-8")
    bridge = FlowNCBridge()
    bridge._paths = {"A.nc": a}
    bridge._state["programs"] = [_program_from_path(a)]
    bridge._state["selectedProgramIds"] = ["A.nc"]
    bridge.createEdit(json.dumps({"type": "sub", "from": "G54", "to": "G55", "targets": ["A.nc"]}))

    bridge.publish()

    prog = bridge._state["programs"][0]
    assert prog["execucao"] is not None
    assert prog["execucao"]["aplicadas"] == 1
    assert prog["execucao"]["total"] == 1
    assert prog["execucao"]["quando"]
    assert "G55" in a.read_text(encoding="utf-8")  # gravou de verdade


def test_publish_bloqueado_por_orfa(app, tmp_path) -> None:
    bridge = FlowNCBridge()
    # edicao orfa injetada (sem programa no escopo)
    bridge._state["edits"] = [{"id": "e1", "type": "swap", "label": "x", "status": "orfa"}]
    res = json.loads(bridge.publish())
    assert res.get("error") or res.get("erro") or "programa" in json.dumps(res).lower()
