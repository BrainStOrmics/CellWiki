# Annotation Evidence API Guide

CellWiki exposes a read-only **annotation evidence API** that projects committed, human-approved knowledge into candidate cell identities with traceable literature citations. Downstream annotation agents use this evidence to make the final call.

**Division of responsibility**: CellWiki supplies grounded evidence; the calling agent decides the final label and confidence.

Contract version: `algorithm_version = annotation-v1`.

## 1. Prerequisites

| Requirement | Details |
| --- | --- |
| Token | Set `CELLWIKI_ANNOTATION_API_TOKEN`; returns `503 SERVICE_DISABLED` when unset |
| Daemon mode | `cellwiki serve --workspace <kb> --detach` (port published in `daemon.json`) |
| Loopback only | Listens on `127.0.0.1` over HTTP without TLS; do not expose to untrusted networks |
| Committed KB | Reads committed `HEAD` only; unapproved edits return `503 KNOWLEDGE_BUSY` |

The annotation token is separate from both desktop bearer tokens and model API keys.

## 2. Quick Start

```bash
export CELLWIKI_ANNOTATION_API_TOKEN="<long-random-secret>"
cellwiki serve --workspace /srv/kb --detach
cellwiki daemon status --workspace /srv/kb   # read "port" from JSON
python3 scripts/annotation_smoke.py --workspace /srv/kb
```

You may also place `CELLWIKI_ANNOTATION_API_TOKEN=...` in `<workspace>/.env` (git-ignored) and run `cellwiki daemon restart --workspace <kb>`.

Discovery file location: `$XDG_RUNTIME_DIR/cellwiki/daemon/<workspace-hash>/daemon.json` (fallback: `~/.cellwiki/daemon/<workspace-hash>/daemon.json`).

## 3. Endpoint Contract

```http
POST /api/v1/annotation-support
Authorization: Bearer <CELLWIKI_ANNOTATION_API_TOKEN>
Content-Type: application/json
X-CellWiki-KB: <optional registered KB name for zero-restart switching>
```

### Request Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `request_id` | string | Yes | 1–128 char trace ID, echoed verbatim |
| `species` | string | Yes | Species (scientific name recommended; `Human` normalizes to `Homo sapiens`) |
| `tissue` | string | Yes | Sample anatomical tissue |
| `disease` | string \| null | No | Disease context (`null` for healthy/normal) |
| `cluster` | object | Yes | Required `id`; optional `n_cells`, `fraction_in_dataset`, `parent_cell_type`, `current_cell_type`, `current_confidence` |
| `top_markers` | array\<string\> | Yes | 1–50 positive markers (case-insensitive deduplication) |
| `low_or_absent_markers` | array\<string\> | No | Up to 30 **expression-confirmed** low/absent markers; must be disjoint from `top_markers` |
| `modality` | string \| null | No | Optional filter (`rna`, `protein`, `chromatin`, `spatial`, `repertoire`); omit for cross-modal matching |
| `max_candidates` | integer | No | 1–5, default 3 |

Unknown fields, bad types, or overlapping positive/negative marker lists return `400 INVALID_REQUEST`. Expression matrices, single-cell records, patient metadata, and ground-truth labels are rejected.

### Response Fields

| Field | Description |
| --- | --- |
| `status` | `matched` / `ambiguous` / `no_match` |
| `recommendation` | Top candidate when `status == "matched"`; `null` otherwise |
| `alternative_candidates` | Additional or tied candidates |
| `evidence` | Array of `{evidence_id, paper_id, title, doi, url, page_path, locator, weight, modality, evidence_tier}` |
| `warnings` | Explicit cross-context, sparsity, or conflict warnings |
| `knowledge_version` | Pinned Git commit SHA (usable as cache and reproducibility key) |
| `algorithm_version` | Currently `annotation-v1` |

Each candidate contains `candidate_id`, `standard_name`, `display_name`, `aliases`, `parent_type`, `ontology_id`, `support_score` (always `null`), `support_level` (`strong`/`moderate`/`weak`, uncalibrated heuristic), `supporting_markers`, `expected_absent_markers`, `contradictory_markers`, `context_match` (`species`/`tissue`/`disease`), `rationale`, and `evidence_ids`.

Built-in v3 matching features include cross-modal synonym bridging (`CD25↔IL2RA`, `PD-1↔PDCD1`, `CD56↔NCAM1`, etc.), species alias normalization, `Primary / Substate` disease hierarchy matching, and cross-page IDF specificity tie-breaking.

## 4. Handling Statuses & Errors

- `matched`: inspect `recommendation`, `supporting_markers`, and `evidence`.
- `ambiguous`: keep competing `alternative_candidates` visible; do not auto-pick the first entry.
- `no_match`: means no grounded evidence in the current KB — not proof the cell type does not exist.
- `context_match` containing `cross_context` or `mismatched`: down-weight rather than blindly accepting.

| HTTP Status | Error Code | Caller Action |
| --- | --- | --- |
| 200 | — | Normal response (including `no_match`) |
| 400 | `INVALID_REQUEST` | Fix request; do not retry |
| 401 | `UNAUTHORIZED` | Fix token; do not retry |
| 503 | `SERVICE_DISABLED` | Token unset; do not retry |
| 503 | `KNOWLEDGE_BUSY` | Back off per `Retry-After: 5` and retry |
| 503 | `KNOWLEDGE_UNAVAILABLE` | Back off and retry |
| 500 | `INTERNAL_ERROR` | Bounded retry |

Never map `5xx` errors to `no_match`.

## 5. Reference Clients & Smoke Check

- Standard-library CLI/library: `scripts/annotation_client.py` and `skills/cellwiki-query/scripts/query_evidence.py`.
- End-to-end contract smoke check: `python3 scripts/annotation_smoke.py --workspace /path/to/kb`.
- Concurrency guidance: stateless API, recommended concurrency <= 4, connect timeout 10s, read timeout 60s.

## 6. Known Boundaries

- Port discovery covers daemon mode (`daemon.json`); packaged desktop sidecar uses an ephemeral port without a discovery file.
- Coverage reflects committed, approved KB pages only; the endpoint performs no web search or model inference.
