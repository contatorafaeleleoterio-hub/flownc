import datetime
import json
from pathlib import Path
from unittest.mock import patch

from core.beta_guard import (
    BETA_EXPIRY,
    BetaResult,
    check,
    dismiss_first_run,
    is_first_run,
)


class MockDate(datetime.date):
    _fake_today = datetime.date(2026, 7, 3)

    @classmethod
    def today(cls):
        return cls._fake_today


def _set_fake_today(d: datetime.date):
    MockDate._fake_today = d


def test_beta_guard_ok(tmp_path: Path):
    with patch("core.beta_guard._meta_path", return_value=tmp_path / "meta.json"), \
         patch("core.beta_guard.datetime") as mock_dt:
        mock_dt.date = MockDate
        _set_fake_today(datetime.date(2026, 7, 3))
        
        status = check()
        assert status.result == BetaResult.OK
        assert status.days_left == (BETA_EXPIRY - datetime.date(2026, 7, 3)).days


def test_beta_guard_warning(tmp_path: Path):
    with patch("core.beta_guard._meta_path", return_value=tmp_path / "meta.json"), \
         patch("core.beta_guard.datetime") as mock_dt:
        mock_dt.date = MockDate
        _set_fake_today(datetime.date(2026, 8, 27))
        
        status = check()
        assert status.result == BetaResult.WARNING
        assert status.days_left == 5


def test_beta_guard_expired(tmp_path: Path):
    with patch("core.beta_guard._meta_path", return_value=tmp_path / "meta.json"), \
         patch("core.beta_guard.datetime") as mock_dt:
        mock_dt.date = MockDate
        _set_fake_today(datetime.date(2026, 9, 2))
        
        status = check()
        assert status.result == BetaResult.EXPIRED
        assert status.days_left < 0


def test_beta_guard_anti_clock_rollback(tmp_path: Path):
    meta_file = tmp_path / "meta.json"
    meta_file.write_text(json.dumps({"last_run": "2026-07-15"}), encoding="utf-8")
    
    with patch("core.beta_guard._meta_path", return_value=meta_file), \
         patch("core.beta_guard.datetime") as mock_dt:
        mock_dt.date = MockDate
        _set_fake_today(datetime.date(2026, 7, 10))
        
        status = check()
        assert status.result == BetaResult.EXPIRED
        # days_left == 0 e a marca do caminho anti-relogio (o expirado normal
        # devolve negativo). A mensagem nao acusa o usuario de mexer no relogio
        # desde 26/07/2026: sem bloqueio, acusar so afasta — apenas convida a
        # baixar a versao nova. Nenhuma data pode aparecer no texto.
        assert status.days_left == 0
        assert "versão de testes" in status.message
        assert "2026" not in status.message


def test_beta_guard_first_run(tmp_path: Path):
    meta_file = tmp_path / "meta.json"
    with patch("core.beta_guard._meta_path", return_value=meta_file):
        assert is_first_run() is True
        dismiss_first_run()
        assert is_first_run() is False
        
        data = json.loads(meta_file.read_text(encoding="utf-8"))
        assert data["first_run_done"] is True
