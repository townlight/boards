from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError, OperationalError

from townlight_boards import main as boards_main


@pytest.mark.parametrize("blank", ["", "   ", "\t\n"])
def test_blank_roster_db_url_treated_as_unconfigured(
    monkeypatch: pytest.MonkeyPatch, blank: str
) -> None:
    monkeypatch.setenv("TOWNLIGHT_BOARDS_ROSTER_DB_URL", blank)
    assert boards_main._roster_database_url() is None


def test_roster_db_url_strips_whitespace(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TOWNLIGHT_BOARDS_ROSTER_DB_URL", "  sqlite:///./boards.db  ")
    assert boards_main._roster_database_url() == "sqlite:///./boards.db"


def test_integrity_and_sqlalchemy_errors_map_to_409_and_503(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("TOWNLIGHT_BOARDS_STAFF_API_KEY", "test-staff-key")
    monkeypatch.setenv("TOWNLIGHT_BOARDS_ROSTER_DB_URL", "sqlite:///:memory:")
    headers = {
        "X-Townlight-Boards-Role": "staff",
        "X-Townlight-Boards-Staff-Key": "test-staff-key",
    }

    class _ConflictRepo:
        def get_board(self, _board_id: str) -> None:
            raise IntegrityError("INSERT", {}, Exception("dup"))

    class _DownRepo:
        def get_board(self, _board_id: str) -> None:
            raise OperationalError("SELECT", {}, Exception("down"))

    client = TestClient(boards_main.app, raise_server_exceptions=False)
    monkeypatch.setattr(boards_main, "_get_roster_repository", lambda: _ConflictRepo())
    r409 = client.get("/api/v1/townlight_boards/registry/b-1", headers=headers)
    assert r409.status_code == 409

    monkeypatch.setattr(boards_main, "_get_roster_repository", lambda: _DownRepo())
    r503 = client.get("/api/v1/townlight_boards/registry/b-1", headers=headers)
    assert r503.status_code == 503
