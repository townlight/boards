"""Configure explicit credentials for existing authorized workflow tests."""
from __future__ import annotations

import os
from collections.abc import Iterator

import pytest

os.environ.setdefault("TOWNLIGHT_BOARDS_TESTING", "1")


@pytest.fixture(autouse=True)
def configured_boards_staff_key(monkeypatch):
    monkeypatch.setenv("TOWNLIGHT_BOARDS_STAFF_API_KEY", "test-only-key")


@pytest.fixture(autouse=True)
def _reset_public_rate_limiter() -> Iterator[None]:
    from townlight_boards.main import app

    limiter = getattr(app.state, "public_rate_limiter", None)
    if limiter is not None:
        limiter.reset()
    yield
