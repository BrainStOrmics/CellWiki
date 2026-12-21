"""Checks for cross-platform Web mode, English default, and KB frontmatter hygiene."""

from __future__ import annotations

import re
from pathlib import Path

import yaml
from fastapi.testclient import TestClient

from cellwiki.api.app import create_app
from cellwiki.product_cli import build_parser
from cellwiki.services.environment import _DEFAULTS


def test_default_language_is_english() -> None:
    from cellwiki.config import Settings
    from cellwiki.domain.settings import UiSettings

    assert _DEFAULTS["APP_LANGUAGE"] == "en"
    assert UiSettings().language == "en"
    assert Settings().app_language == "en"


def test_serve_cli_accepts_web_host_and_port() -> None:
    parser = build_parser()
    args = parser.parse_args(
        ["serve", "--workspace", "kb", "--web", "--host", "0.0.0.0", "--port", "8080"]
    )
    assert args.web is True
    assert args.host == "0.0.0.0"
    assert args.port == 8080


def test_spa_static_serving_and_traversal_guard(tmp_path: Path) -> None:
    dist = tmp_path / "dist"
    assets = dist / "assets"
    assets.mkdir(parents=True)
    (dist / "index.html").write_text("<html>cellwiki-spa</html>", encoding="utf-8")
    (assets / "app.js").write_text("console.log('ok')", encoding="utf-8")
    secret = tmp_path / "secret.txt"
    secret.write_text("nope", encoding="utf-8")

    workspace = tmp_path / "kb"
    workspace.mkdir()
    app = create_app(project_root=workspace, env_root=workspace, static_dir=dist)
    client = TestClient(app)

    assert client.get("/health").status_code == 200
    assert client.get("/api/health").status_code == 200
    assert "cellwiki-spa" in client.get("/").text
    assert "cellwiki-spa" in client.get("/wiki/cell_identities/t_cell").text
    assert client.get("/assets/app.js").status_code == 200
    assert client.get("/api/does-not-exist").status_code == 404
    assert "nope" not in client.get("/../secret.txt").text


def test_snapshots_have_no_top_level_neg_or_pos_keys() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    for kb in ("CellWiki-woAB", "CellWiki-wAB"):
        ci_dir = repo_root / "data" / kb / "wiki" / "cell_identities"
        if not ci_dir.is_dir():
            continue
        offenders: list[str] = []
        for path in sorted(ci_dir.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            match = re.match(r"^---\n(.*?)\n---", text, re.S)
            if not match:
                continue
            meta = yaml.safe_load(match.group(1)) or {}
            cs = meta.get("core_signature") or {}
            if isinstance(cs, dict) and ("neg" in cs or "pos" in cs):
                offenders.append(path.name)
        assert offenders == [], f"{kb} has top-level neg/pos keys: {offenders}"
