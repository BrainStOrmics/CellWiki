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


def test_web_mode_injects_runtime_token_into_spa_shell_only(tmp_path: Path) -> None:
    dist = tmp_path / "dist"
    assets = dist / "assets"
    assets.mkdir(parents=True)
    (dist / "index.html").write_text(
        "<html><head><title>CellWiki</title></head><body>ok</body></html>",
        encoding="utf-8",
    )
    (assets / "app.js").write_text("console.log('ok')", encoding="utf-8")

    workspace = tmp_path / "kb"
    workspace.mkdir()
    app = create_app(
        project_root=workspace,
        env_root=workspace,
        local_token="web-launch-secret",
        static_dir=dist,
    )
    client = TestClient(app)

    for path in ("/", "/index.html", "/wiki/cell_identities/t_cell"):
        res = client.get(path)
        assert res.status_code == 200
        assert '<meta name="cellwiki-token" content="web-launch-secret">' in res.text
        assert res.headers.get("cache-control") == "no-store"

    asset = client.get("/assets/app.js")
    assert asset.status_code == 200
    assert "web-launch-secret" not in asset.text

    # Unauthenticated mutation stays blocked; token from same-origin HTML authenticates it.
    unauth = client.post("/api/settings", json={"scope": "global", "log_level": "INFO"})
    assert unauth.status_code == 401
    auth = client.post(
        "/api/settings",
        json={"scope": "global", "log_level": "INFO"},
        headers={"Authorization": "Bearer web-launch-secret"},
    )
    assert auth.status_code == 200


def test_wiki_reader_tree_and_search_are_single_pass(tmp_path: Path, monkeypatch) -> None:
    from cellwiki.api.reader import WikiReader

    pages_dir = tmp_path / "wiki" / "cell_identities"
    pages_dir.mkdir(parents=True)
    for idx in range(5):
        title_field = f"display_name: Cell {idx}" if idx % 2 == 0 else f"title: V3 Cell {idx}"
        (pages_dir / f"cell_{idx}.md").write_text(
            f"---\nid: cell_{idx}\n{title_field}\n---\n\nMarker FOXP3 in cell {idx}.\n",
            encoding="utf-8",
        )

    reader = WikiReader(tmp_path)
    scan_calls = 0
    orig_iter = reader._iter_pages

    def counted_iter():
        nonlocal scan_calls
        scan_calls += 1
        return orig_iter()

    monkeypatch.setattr(reader, "_iter_pages", counted_iter)

    tree = reader.tree()
    assert len(tree) == 5
    assert tree[0]["title"] == "Cell 0"
    assert tree[1]["title"] == "V3 Cell 1"
    assert scan_calls == 1

    assert reader.page_count() == 5
    assert scan_calls == 2

    hits = reader.search("FOXP3", limit=3)
    assert len(hits) == 3
    assert all("Cell " in hit["title"] for hit in hits)
    assert all(not hit["snippet"].startswith("---") for hit in hits)
    assert all("display_name:" not in hit["snippet"] for hit in hits)
    assert scan_calls == 3


def test_workspace_tree_classifies_json_as_text(tmp_path: Path) -> None:
    manifest = tmp_path / "raw" / "paper_a" / "manifest.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text('{"source_id": "paper_a"}\n', encoding="utf-8")

    app = create_app(project_root=tmp_path, env_root=tmp_path)
    client = TestClient(app)
    tree = client.get("/api/workspace/tree").json()
    entry = next(item for item in tree if item["path"] == "raw/paper_a/manifest.json")
    assert entry["type"] == "txt"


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
