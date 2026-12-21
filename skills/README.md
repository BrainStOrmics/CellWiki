# CellWiki Agent Skills

Modular, cross-harness Agent Skills for **CellWiki** compatible with:

- **Claude Code** (`claude`) — `~/.claude/skills/` or `<project>/.claude/skills/`
- **OpenAI Codex CLI** (`codex`) — `~/.agents/skills/` or `<project>/.agents/skills/`
- **DeepSeek Harness** (`dsh`) — `~/.dsh/skills/` (also discovers `~/.agents/skills/`)
- **Google Antigravity** — `~/.agents/skills/` (global) or `<project>/.agents/skills/`

## Skill Breakdown

| Skill | Purpose | Side Effects |
| --- | --- | --- |
| `cellwiki-query` | Read-only grounded cell-identity evidence lookup via `POST /api/v1/annotation-support` (multi-omics, positive/negative markers, `X-CellWiki-KB` hot switching, line-anchored DOI citations) | Read-only |
| `cellwiki-kb` | Register, list, switch, and seed v3 knowledge bases; manage the local daemon and cross-platform `--web` server | Registry / workspace init |
| `cellwiki-ingest` | Compile literature eMD files into Schema v3 pages via the 3-stage Manifest pipeline (`--stage0-only` dry-run or full ingest) | Writes drafts / optional git commit |
| `cellwiki-audit` | Run L0/L1 quality gates, verify `[rN]` reference preservation, track non-destructive conflicts in `contradictions.md`, and handle `PendingDiff` accept/reject review | Read-only checks / explicit approval |

All `SKILL.md` files use standard YAML frontmatter (`name`, `description`, `whenToUse`, `metadata`, `invocation`) and plain shell/HTTP instructions with no harness-specific tool names, so they load cleanly in every listed harness.

## Install

```bash
# Install all 4 skills to the shared ~/.agents/skills/ directory
# (discovered by Codex, Antigravity, and DeepSeek Harness)
python3 skills/install.py --target shared

# Install for all 4 harnesses explicitly (symlink by default; add --copy for Windows or standalone copies)
python3 skills/install.py --target all

# Install into a specific project directory
python3 skills/install.py --target all --project /path/to/your/project
```

Verify the bundled query helper offline:

```bash
python3 skills/cellwiki-query/scripts/query_evidence.py --self-test
```
