---
name: cellwiki-query
description: >-
  Query a committed CellWiki knowledge base for grounded, multi-omics cell-identity
  evidence (positive/negative markers, Cell Ontology IDs, distinguishing logic, and
  line-anchored DOI citations) without modifying the knowledge base.
whenToUse: >-
  Use when annotating single-cell or multi-omics clusters, resolving ambiguous cell
  subtypes, verifying marker polarity across RNA/protein/chromatin/spatial modalities,
  or inspecting CellWiki evidence citations.
metadata:
  version: "1.0.0"
  author: "CellWiki"
invocation:
  modelInvocable: true
  userInvocable: true
---

# CellWiki Query (Read-Only Evidence Retrieval)

Retrieve deterministic, citation-grounded candidate cell identities from a running
CellWiki knowledge base. **CellWiki supplies grounded evidence; the calling agent
makes the final cell-type decision.**

## Core Rules

1. **Read-only boundary**: Never edit `wiki/` pages during an annotation lookup.
2. **Disjoint marker lists**: `top_markers` (1–50) and `low_or_absent_markers` (0–30) must not overlap (case-insensitive). Only pass markers **confirmed low or absent by expression** into `low_or_absent_markers`.
3. **Preserve uncertainty**: Respect `status` values returned by the API:
   - `matched`: report `recommendation` with its `ontology_id`, `supporting_markers`, and DOI/locator citations.
   - `ambiguous`: keep competing `alternative_candidates` visible; do not fabricate a single winner.
   - `no_match`: report insufficient evidence instead of guessing.
4. **Never leak tokens**: Read `CELLWIKI_ANNOTATION_API_TOKEN` from the environment; never print or hardcode secrets.

## Workflow

1. Run the bundled zero-dependency helper against a running CellWiki daemon or URL:

   ```bash
   python3 <skill-dir>/scripts/query_evidence.py \
     --url http://127.0.0.1:<PORT> \
     --kb CellWiki-wAB \
     --species "Homo sapiens" \
     --tissue "Bone marrow" \
     --markers "FCGR3A,NKG7,GNLY,PRF1" \
     --absent "CD3D,CD3E"
   ```

   - Use `--workspace /path/to/kb` instead of `--url` to auto-discover the loopback daemon port.
   - Pass `--kb <name>` to switch knowledge bases per request (`X-CellWiki-KB`) with zero restarts.
   - Pass `--modality rna|protein|chromatin|spatial|repertoire` to filter by modality; omit for cross-modal matching (includes built-in `CD25<->IL2RA`, `CD56<->NCAM1`, `PD-1<->PDCD1` synonym bridging).
   - Pass `--json` when downstream scripts need the full structured `AnnotationResponse`.

2. If the API returns `503 KNOWLEDGE_BUSY`, wait and retry after pending diffs are resolved. If `401 UNAUTHORIZED`, ask the user to configure `CELLWIKI_ANNOTATION_API_TOKEN`.
3. Cite `doi` (or `paper_id`) and `locator` (e.g., `wiki/cell_identities/nk_cell.md:L18`) together with `knowledge_version` (Git commit SHA) in your final answer.

## Offline Fallback (No Running Daemon)

If no daemon is running, read the KB workspace directly in read-only mode:
1. Check `feature_index.json` first (O(1) inverted index from feature to `{cell_id, modality, polarity, max_weight}`).
2. Open only the top matching `wiki/cell_identities/<id>.md` files and cite their `[rN]` references from `## References`.
