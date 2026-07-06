"""Testes da fila offline-first de report de bugs (contrato §16 bloco I)."""
from pathlib import Path

import core.bug_report as bug_report


def test_add_report_grava_pending(tmp_path: Path) -> None:
    path = tmp_path / "bug_reports_queue.json"
    item = bug_report.add_report(
        path, descricao="Trava ao publicar", versao="4.0.1-beta",
        maquina_ativa="Fanuc 01", tela="lote",
    )
    itens = bug_report._load(path)
    assert len(itens) == 1
    assert itens[0].id == item.id
    assert itens[0].status == "pending"
    assert itens[0].descricao == "Trava ao publicar"


def test_flush_queue_sucesso_remove_item(tmp_path: Path, monkeypatch) -> None:
    path = tmp_path / "bug_reports_queue.json"
    bug_report.add_report(
        path, descricao="Bug A", versao="4.0.1-beta",
        maquina_ativa="Fanuc 01", tela="lote",
    )
    monkeypatch.setattr(bug_report, "_send", lambda item: True)
    enviados = bug_report.flush_queue(path)
    assert enviados == 1
    assert bug_report._load(path) == []


def test_flush_queue_falha_mantem_pending_e_incrementa_tentativas(
    tmp_path: Path, monkeypatch,
) -> None:
    path = tmp_path / "bug_reports_queue.json"
    bug_report.add_report(
        path, descricao="Bug B", versao="4.0.1-beta",
        maquina_ativa="Fanuc 01", tela="verify",
    )
    monkeypatch.setattr(bug_report, "_send", lambda item: False)
    enviados = bug_report.flush_queue(path)
    assert enviados == 0
    itens = bug_report._load(path)
    assert len(itens) == 1
    assert itens[0].status == "pending"
    assert itens[0].tentativas == 1


def test_flush_queue_vazia_nao_cria_arquivo(tmp_path: Path) -> None:
    path = tmp_path / "bug_reports_queue.json"
    assert bug_report.flush_queue(path) == 0
    assert not path.exists()
