"""Static and runtime checks for product Module dependency direction."""

from __future__ import annotations

import ast
import tomllib
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = PROJECT_ROOT / "src" / "cellwiki"


def _imports(path: Path) -> set[str]:
    """Return absolute import names without importing the inspected Module."""

    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
        elif isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
    return names


def test_product_packages_do_not_import_retired_legacy_workflows() -> None:
    forbidden = {
        "cellwiki.legacy",
        "cellwiki.ingest_graph",
        "cellwiki.lint_graph",
        "cellwiki.query_graph",
        "cellwiki.research_graph",
        "cellwiki.orchestrator",
        "cellwiki.knowledge",
        "cellwiki.llm_extract",
        "cellwiki.wiki",
        "cellwiki.models",
        "cellwiki.domain.extraction",
        "cellwiki.services.operations",
        "cellwiki.services.naming",
        "cellwiki.services.rendering",
        "cellwiki.adapters.openai_structured_output",
        "cellwiki.adapters.markdown_renderer",
        "cellwiki.adapters.wiki_knowledge",
        "cellwiki.adapters.wiki_renderer",
        "cellwiki.adapters.legacy_wiki_projection",
        "graphs",
    }
    product_roots = ["api", "agent", "domain", "services", "adapters"]
    offenders: list[str] = []

    for product_root in product_roots:
        for path in (PACKAGE_ROOT / product_root).rglob("*.py"):
            if _imports(path) & forbidden:
                offenders.append(path.relative_to(PACKAGE_ROOT).as_posix())

    assert offenders == []


def test_retired_legacy_modules_are_absent() -> None:
    retired_modules = {
        "audit",
        "cli",
        "extract",
        "graph_analysis",
        "ingest_graph",
        "knowledge",
        "lint_graph",
        "llm_extract",
        "models",
        "ontology",
        "orchestrator",
        "query_graph",
        "visualization",
        "wiki",
        "domain/extraction",
        "services/operations",
        "services/naming",
        "services/rendering",
        "adapters/openai_structured_output",
        "adapters/markdown_renderer",
        "adapters/wiki_knowledge",
        "adapters/wiki_renderer",
        "adapters/legacy_wiki_projection",
    }

    assert not (PACKAGE_ROOT / "legacy").exists()
    assert not (PACKAGE_ROOT / "research_graph.py").exists()
    for module in retired_modules:
        assert not (PACKAGE_ROOT / f"{module}.py").exists(), module


def test_packaging_contains_only_the_cellwiki_package_tree() -> None:
    configuration = tomllib.loads(
        (PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    )

    assert configuration["tool"]["setuptools"]["packages"]["find"]["include"] == [
        "cellwiki*"
    ]


def test_product_packages_do_not_import_heavy_pdf2md_deps() -> None:
    forbidden = {
        "docling",
        "torch",
        "figpanel",
        "cv2",
        "fitz",
        "ultralytics",
    }
    product_roots = ["api", "agent", "domain", "services", "adapters"]
    offenders: list[str] = []

    for product_root in product_roots:
        for path in (PACKAGE_ROOT / product_root).rglob("*.py"):
            imported = _imports(path)
            if any(
                mod == target or mod.startswith(f"{target}.")
                for mod in imported
                for target in forbidden
            ):
                offenders.append(path.relative_to(PACKAGE_ROOT).as_posix())

    assert offenders == []