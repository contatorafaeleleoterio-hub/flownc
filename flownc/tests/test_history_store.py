"""Testes unitários para o carregamento e salvamento do histórico persistido (Sessao A, Change C6)."""
from pathlib import Path

from core.history_store import PublicacaoEntrada, load_history, save_history


def test_history_round_trip(tmp_path: Path) -> None:
    path = tmp_path / "history.json"
    entries = [
        PublicacaoEntrada("25/06 10:00", "fanuc", 2, 3, 2, 1, 0),
        PublicacaoEntrada("25/06 11:30", "siemens", 1, 1, 0, 1, 1),
    ]
    save_history(path, entries)
    loaded = load_history(path)
    assert len(loaded) == 2
    assert loaded[0].quando == "25/06 10:00"
    assert loaded[0].config == "fanuc"
    assert loaded[0].edicoes == 2
    assert loaded[0].programas == 3
    assert loaded[0].trocas == 2
    assert loaded[0].blocos == 1
    assert loaded[0].renomeados == 0

    assert loaded[1].quando == "25/06 11:30"
    assert loaded[1].config == "siemens"
    assert loaded[1].edicoes == 1
    assert loaded[1].programas == 1
    assert loaded[1].trocas == 0
    assert loaded[1].blocos == 1
    assert loaded[1].renomeados == 1


def test_history_missing_file_returns_empty() -> None:
    path = Path("non_existent_file_path_123.json")
    loaded = load_history(path)
    assert loaded == []


def test_history_corrupt_file_returns_empty(tmp_path: Path) -> None:
    path = tmp_path / "corrupt_history.json"
    path.write_text("invalid json content { [", encoding="utf-8")
    loaded = load_history(path)
    assert loaded == []


def test_history_invalid_schema_returns_empty(tmp_path: Path) -> None:
    path = tmp_path / "invalid_schema.json"
    # Salva algo que não é lista
    path.write_text('{"quando": "hoje"}', encoding="utf-8")
    loaded = load_history(path)
    assert loaded == []
