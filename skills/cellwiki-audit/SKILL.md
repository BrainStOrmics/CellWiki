---
name: cellwiki-audit
description: >-
  Audit a CellWiki v3 workspace for L0/L1 schema compliance, [rN] reference preservation,
  system-file integrity, non-destructive knowledge conflicts, and Git PendingDiff
  human approval/rollback governance.
whenToUse: >-
  Use after ingesting or editing Wiki pages, before committing or publishing a KB
  snapshot, when checking conflicting literature claims in contradictions.md, or when
  reviewing/accepting/rejecting a pending diff.
metadata:
  version: "1.0.0"
  author: "CellWiki"
invocation:
  modelInvocable: true
  userInvocable: true
---

# CellWiki Audit, Conflict Tracking & Git Governance

Keep a CellWiki v3 workspace trustworthy, internally consistent, and safely versioned.

## Protected File Boundaries

- **System-owned (never hand-edit)**: `overview.md`, `statistics.md`, `lineage_tree.md`, `feature_index.json` (deterministically rebuilt), `log.md`, `audit_report.md` (append-only).
- **User-owned (Agent read-only)**: `schema.md`.
- **Agent-writable via review**: `wiki/`, `raw/`, `index.md` body, `contradictions.md`.
- **Git history rule**: never run `git reset --hard`, `git clean`, `git rebase`, `git commit --amend`, or `git push`. Undo changes only through `git revert` or rejecting the `PendingDiff`.

## Audit Workflow

### 1. Run Deterministic L0 / L1 Lint (All Pages or Changed Pages)

Note: calling `inspect_projection(root)` **without** `changed_paths` skips page checks (`page_count=0`). Always pass explicit paths:

```bash
python3 - <<'PY'
from pathlib import Path
from cellwiki.services.quality import inspect_projection

root = Path("/path/to/kb")
pages = [str(p.relative_to(root)) for p in sorted((root / "wiki").rglob("*.md"))]
report = inspect_projection(root, changed_paths=pages)
print(f"pages={report.page_count} L0={report.l0_count} L1={report.l1_count}")
for issue in report.issues[:20]:
    if issue.get("severity") == "L0":
        print("L0:", issue)
PY
```

### 2. Verify Append-Only Reference Preservation on Updates

Before accepting edits to an existing page, confirm every prior `[rN]` citation still exists intact (via `audit_reference_preservation` in `cellwiki.services.emd_ingest`) and no fabricated `[r99]` appears in body text without a `## References` entry.

### 3. Record Conflicts Non-Destructively

When new evidence disagrees with existing evidence (marker polarity, enrichment direction, or assay bias such as `snRNA` vs `scRNA`):
1. Keep **both** statements with their own `[rN]` citations on the entity page.
2. Append an entry to root `contradictions.md` noting: entity page, conflicting `[rN]` IDs, axis of disagreement (species/tissue/assay/condition), and resolution status.

### 4. Human-Audited PendingDiff Review (Daemon API)

- List pending diffs: `GET /api/pending-diffs`
- Inspect patch: `GET /api/pending-diffs/{diff_id}/patch`
- Only after explicit user confirmation: `POST /api/pending-diffs/{diff_id}/accept` (triggers deterministic system maintenance commit) or `POST /api/pending-diffs/{diff_id}/reject` (reverts the unit cleanly).
