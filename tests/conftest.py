# =============================================================================
# 测试共享夹具 —— CellWiki 测试的共享测试夹具和模拟数据
# =============================================================================

"""Shared test fixtures and mock data for CellWiki tests."""

import os
from collections.abc import Iterator
from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def _isolate_cellwiki_config_dir(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[None]:
    """Ensure pytest never reads or mutates the host user's `~/.cellwiki/` or leaks `os.environ`."""
    snapshot = os.environ.copy()
    monkeypatch.setenv("CELLWIKI_CONFIG_DIR", str(tmp_path / "_cellwiki_config"))
    try:
        yield
    finally:
        for key in list(os.environ.keys()):
            if key not in snapshot:
                os.environ.pop(key, None)
        for key, value in snapshot.items():
            if os.environ.get(key) != value:
                os.environ[key] = value
