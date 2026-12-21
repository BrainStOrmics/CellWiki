from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

from cellwiki import product_cli
from cellwiki.domain.annotation import AnnotationRequest
from cellwiki.services.annotation_support import AnnotationSupportService
from cellwiki.services.emd_ingest import (
    PaperSource,
    audit_reference_preservation,
    clean_emd_text,
    format_paper_reference,
    ingest_emd_paper,
    parse_and_validate_manifest,
)
from cellwiki.services.workspace import seed_workspace_knowledge


def test_stage0_clean_strips_vlm_errors_and_boilerplate():
    raw = """## Results
Macrophages express SPP1 and TREM2.

![Figure 1](fig1.png)
**Type:** error
Failed to parse panel.
---

## STAR METHODS
### Plasmid cloning
Irrelevant cloning detail.
### Single-cell RNA-seq clustering and annotation
Cells were clustered with Leiden.

## REFERENCES
1. Someone (2020)
"""
    cleaned, stats = clean_emd_text(raw, source_label="sample.md")
    assert stats["error_blocks_removed"] == 1
    assert "SPP1 and TREM2" in cleaned
    assert "Failed to parse panel" not in cleaned
    assert "Irrelevant cloning detail" not in cleaned
    assert "clustered with Leiden" in cleaned
    assert "1. Someone (2020)" not in cleaned
    assert "<!-- orig:L1 -->" in cleaned


def test_format_reference_and_manifest_validation(tmp_path: Path):
    ws = tmp_path / "kb"
    seed_workspace_knowledge(ws)
    paper = PaperSource(
        source_id="chen_2025_cc",
        emd_path=tmp_path / "p.md",
        authors="Chen, X., et al.",
        year=2025,
        title="PDAC neural invasion",
        journal="Cancer Cell",
        doi="10.1016/test",
    )
    apa = format_paper_reference(paper, reference_year=2026)
    assert "| year: 2025 | if: 48.8 | weight: 48.3" in apa

    dossier = """# Dossier
```json entity-manifest
[
  {"type": "context", "id": "pdac_pni", "action": "create", "title": "PDAC PNI"},
  {"type": "cell_identity", "id": "m10_macrophage_spp1", "action": "create", "title": "SPP1+ Macrophage", "cl_id": "CL:9999999", "parent": "pdac_pni"},
  {"type": "cell_identity", "id": "macrophage", "action": "create", "title": "Macrophage", "cl_id": "CL:0000235", "parent": "myeloid_cell"}
]
```
"""
    items = parse_and_validate_manifest(dossier, ws)
    by_id = {m.page_id: m for m in items}
    assert "macrophage_spp1" in by_id  # stripped m10_ prefix
    assert by_id["macrophage_spp1"].cl_id is None  # invalid CL rejected
    assert by_id["macrophage_spp1"].parent is None  # context parent rejected
    assert by_id["macrophage"].action == "update"  # already exists in seed wiki
    assert by_id["macrophage"].cl_id == "CL:0000235"


class _FakeTransport:
    """Deterministic scripted Anthropic transport testing Stage 1 + Stage 2 create/update."""

    def __init__(self, apa_line: str) -> None:
        self.apa_line = apa_line
        self.calls = 0

    def send(
        self,
        *,
        system: Any,
        messages: list[dict[str, Any]],
        tools: list[dict[str, Any]] | None = None,
        max_tokens: int = 16384,
    ) -> dict[str, Any]:
        self.calls += 1
        sys_text = system if isinstance(system, str) else system[0]["text"]
        if tools is None:
            if "Synthesizer" in sys_text:
                body = (
                    "# Paper Dossier\n\nPDAC PNI highlights SPP1+ TAMs and updates macrophage.\n\n"
                    "```json entity-manifest\n"
                    "[\n"
                    "  {\"type\": \"context\", \"id\": \"pdac_pni\", \"action\": \"create\", \"title\": \"Human Pancreas PDAC PNI\"},\n"
                    "  {\"type\": \"cell_identity\", \"id\": \"macrophage\", \"action\": \"update\", \"title\": \"Macrophage\", \"cl_id\": \"CL:0000235\", \"parent\": \"myeloid_cell\"},\n"
                    "  {\"type\": \"cell_identity\", \"id\": \"macrophage_spp1\", \"action\": \"create\", \"title\": \"SPP1+ TAM\", \"cl_id\": null, \"parent\": \"macrophage\"}\n"
                    "]\n"
                    "```"
                )
                return {"content": [{"type": "text", "text": body}], "usage": {"input_tokens": 100, "output_tokens": 80}}
            return {"content": [{"type": "text", "text": "- Macrophage SPP1+ TREM2+ in PDAC"}], "usage": {"input_tokens": 50, "output_tokens": 20}}

        # Stage 2 batch tool turns
        if len(messages) == 1:
            user_text = messages[0]["content"]
            tool_uses: list[dict[str, Any]] = []
            if "wiki/contexts/pdac_pni.md" in user_text and "YOUR ASSIGNED BATCH (meta)" in user_text:
                tool_uses.append(
                    {
                        "type": "tool_use",
                        "id": "tu_ctx",
                        "name": "write_file",
                        "input": {
                            "path": "wiki/contexts/pdac_pni.md",
                            "content": (
                                "---\nid: pdac_pni\ntype: context\ntitle: Human Pancreas PDAC PNI\n"
                                "species: Human\ntissue: Pancreas\n---\n\n# Human Pancreas PDAC PNI\n\n"
                                "## Cell Roster\n- [[macrophage]]\n- [[macrophage_spp1]]\n\n"
                                f"## References\n- [r1] {self.apa_line}\n"
                            ),
                        },
                    }
                )
            if "YOUR ASSIGNED BATCH (cells_1)" in user_text:
                # UPDATE existing macrophage.md preserving r1/r2/r3 and appending r4
                tool_uses.append(
                    {
                        "type": "tool_use",
                        "id": "tu_upd",
                        "name": "edit_file",
                        "input": {
                            "path": "wiki/cell_identities/macrophage.md",
                            "target": "## Distinguishing",
                            "replacement": (
                                "### Human · Pancreas (PDAC / high-NI)\n"
                                "- **RNA** (`10x 5' scRNA`): +CD68[r4], +SPP1[r4], +TREM2[r4]\n\n"
                                "## Distinguishing"
                            ),
                        },
                    }
                )
                tool_uses.append(
                    {
                        "type": "tool_use",
                        "id": "tu_upd_ref",
                        "name": "edit_file",
                        "input": {
                            "path": "wiki/cell_identities/macrophage.md",
                            "target": "## Notes",
                            "replacement": f"- [r4] {self.apa_line}\n\n## Notes",
                        },
                    }
                )
            if "YOUR ASSIGNED BATCH (cells_1)" in user_text:
                tool_uses.append(
                    {
                        "type": "tool_use",
                        "id": "tu_new",
                        "name": "write_file",
                        "input": {
                            "path": "wiki/cell_identities/macrophage_spp1.md",
                            "content": (
                                "---\nid: macrophage_spp1\ntype: cell_identity\ngranularity: cell_state\n"
                                "title: SPP1+ Tumor-Associated Macrophage\naliases: [SPP1+ TAM]\n"
                                "cl_id: null\nparent: macrophage\nconfused_with: [macrophage]\n"
                                "core_signature:\n  rna:\n    pos: [SPP1, TREM2, CD68]\n---\n\n"
                                "# SPP1+ Tumor-Associated Macrophage\n\n"
                                "## Contexts\n### Human · Pancreas (PDAC / high-NI)\n"
                                "- **RNA** (`10x 5' scRNA`): +SPP1[r1], +TREM2[r1], +CD68[r1]\n\n"
                                "## Distinguishing\n- vs baseline [[macrophage]]: high `SPP1` and `TREM2`[r1].\n\n"
                                f"## References\n- [r1] {self.apa_line}\n"
                            ),
                        },
                    }
                )
            if tool_uses:
                return {"content": tool_uses, "usage": {"input_tokens": 200, "output_tokens": 120}}
        return {"content": [{"type": "text", "text": "Batch complete."}], "usage": {"input_tokens": 50, "output_tokens": 10}}


def test_ingest_emd_paper_end_to_end_create_and_update(tmp_path: Path):
    ws = tmp_path / "kb"
    seed_workspace_knowledge(ws)
    emd = tmp_path / "chen2025.md"
    emd.write_text("## Results\nSPP1+ TREM2+ macrophages accumulate in PDAC high-NI.\n", encoding="utf-8")

    paper = PaperSource(
        source_id="chen_2025_test",
        emd_path=emd,
        authors="Chen, X., et al.",
        year=2025,
        title="PDAC neural invasion",
        journal="Cancer Cell",
        doi="10.1016/test",
    )
    apa = format_paper_reference(paper, reference_year=2026)
    report = ingest_emd_paper(
        ws,
        paper,
        _FakeTransport(apa),
        reference_year=2026,
        parallel_batches=False,
    )

    assert report.lint_report["error_count"] == 0, report.lint_report["issues"]
    assert len(report.ref_audits) == 1
    assert report.ref_audits[0].ok
    assert report.ref_audits[0].added_new == ("r4",)
    assert (ws / "raw/chen_2025_test/dossier.md").is_file()
    assert (ws / "raw/chen_2025_test/manifest.json").is_file()

    tree = (ws / "lineage_tree.md").read_text(encoding="utf-8")
    assert "`macrophage_spp1`" in tree

    subprocess.run(["git", "-C", str(ws), "add", "--all"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(ws), "commit", "-m", "ingest test"], check=True, capture_output=True)
    svc = AnnotationSupportService(ws)
    res = svc.query(
        AnnotationRequest(
            request_id="req-mp",
            cluster={"id": "c1"},
            species="Human",
            tissue="Pancreas",
            disease="PDAC",
            top_markers=["SPP1", "TREM2", "CD68"],
        )
    )
    assert res.status == "matched"
    assert res.recommendation is not None
    assert res.recommendation.candidate_id == "macrophage_spp1"


def test_audit_reference_preservation_detects_dropped_ref():
    audit = audit_reference_preservation(
        "wiki/cell_identities/x.md",
        {"r1": "Paper 1 | year: 2021 | if: 40 | weight: 37.5"},
        "## References\n- [r2] Paper 2 | year: 2025 | if: 48 | weight: 47.5\n",
    )
    assert not audit.ok
    assert audit.missing_old == ("r1",)


def test_cli_kb_seed_and_stage0_only(tmp_path: Path, capsys):
    ws = tmp_path / "cli_kb"
    product_cli.main(["kb", "seed", "--workspace", str(ws), "--commit"])
    out = json.loads(capsys.readouterr().out)
    assert out["written_count"] >= 39
    assert out["committed"] is True

    emd = tmp_path / "paper.md"
    emd.write_text("## Results\nHello CD8A.\n## REFERENCES\n1. Ref\n", encoding="utf-8")
    product_cli.main(
        [
            "kb",
            "ingest-emd",
            str(emd),
            "--workspace",
            str(ws),
            "--source-id",
            "demo",
            "--authors",
            "A.",
            "--year",
            "2025",
            "--title",
            "T",
            "--journal",
            "Cell",
            "--stage0-only",
        ]
    )
    s0 = json.loads(capsys.readouterr().out)
    assert s0["kept_sections"] == 1


def test_extract_markdown_tables_and_cl_tool(tmp_path: Path):
    import json
    from cellwiki.services.emd_ingest import _exec_stage2_tool, _extract_markdown_tables

    md = """## Results
### Table 4
| Cell | Markers |
| --- | --- |
| Beta | INS, IAPP |
| Alpha | GCG, IRX2 |
"""
    tables = _extract_markdown_tables(md)
    assert "### Table under: ### Table 4" in tables
    assert "INS, IAPP" in tables and "GCG, IRX2" in tables

    out = json.loads(_exec_stage2_tool(tmp_path, "lookup_cell_ontology", {"query": "CD74+ sublining fibroblast", "limit": 3}, set(), set()))
    assert isinstance(out, list) and len(out) >= 1 and out[0]["cl_id"].startswith("CL:"), out


def test_dynamic_batches_and_write_files_guard(tmp_path: Path):
    import json
    from cellwiki.services.emd_ingest import ManifestItem, _exec_stage2_tool, partition_manifest_batches

    items = [
        ManifestItem("assay", "a1", "wiki/assays/a1.md", "create", "Assay 1"),
        *[
            ManifestItem("cell_identity", f"c{i}", f"wiki/cell_identities/c{i}.md", "create", f"Cell {i}")
            for i in range(12)
        ],
    ]
    batches = partition_manifest_batches(items)
    assert [name for name, _ in batches] == ["meta", "cells_1", "cells_2", "cells_3"]
    assert all(len(b) <= 5 for _, b in batches)

    allowed = {"wiki/cell_identities/c0.md"}
    touched: set[str] = set()
    res = json.loads(
        _exec_stage2_tool(
            tmp_path,
            "write_files",
            {
                "files": [
                    {"path": "wiki/cell_identities/c0.md", "content": "# c0\n"},
                    {"path": "wiki/cell_identities/forbidden.md", "content": "# nope\n"},
                ]
            },
            touched,
            allowed,
        )
    )
    assert res["results"][0]["ok"] is True
    assert "error" in res["results"][1]
    assert (tmp_path / "wiki/cell_identities/c0.md").is_file()
    assert not (tmp_path / "wiki/cell_identities/forbidden.md").exists()


def test_resolve_anthropic_config_uses_unified_settings_store(tmp_path: Path, monkeypatch):
    from cellwiki.domain.model_providers import ProviderModel
    from cellwiki.services.emd_ingest import resolve_anthropic_config
    from cellwiki.services.model_catalog import ModelCatalogService
    from cellwiki.services.settings_store import SettingsStore

    cfg_dir = tmp_path / "cellwiki_cfg"
    monkeypatch.setenv("CELLWIKI_CONFIG_DIR", str(cfg_dir))
    for var in ("ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(var, raising=False)

    store = SettingsStore(config_dir=cfg_dir, prefer_system_store=False)
    catalog = ModelCatalogService(settings_store=store)
    catalog.create_provider(
        provider_id="anth",
        name="Anthropic Gateway",
        base_url="https://gateway.example.test/apps/anthropic/v1",
        protocol="anthropic",
        models=[ProviderModel(id="claude-sonnet-4-5")],
        api_key="sk-from-settings-store",
    )

    url, key = resolve_anthropic_config(model="claude-sonnet-4-5")
    assert url == "https://gateway.example.test/apps/anthropic"
    assert key == "sk-from-settings-store"

    # Explicit env vars still take precedence over SettingsStore.
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "https://override.example.test")
    monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", "sk-from-env")
    env_url, env_key = resolve_anthropic_config(model="claude-sonnet-4-5")
    assert env_url == "https://override.example.test"
    assert env_key == "sk-from-env"
