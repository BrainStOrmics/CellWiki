# =============================================================================
# 测试共享夹具 —— CellWiki 测试的共享测试夹具和模拟数据
# =============================================================================

"""Shared test fixtures and mock data for CellWiki tests."""

from pathlib import Path

import pytest


@pytest.fixture(autouse=True)
def _isolate_cellwiki_config_dir(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Ensure pytest never reads or mutates the host user's `~/.cellwiki/`."""
    monkeypatch.setenv("CELLWIKI_CONFIG_DIR", str(tmp_path / "_cellwiki_config"))
