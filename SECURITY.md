# Security Policy

## Supported Versions

Security fixes land on `main` and subsequent releases. Long-term support branches are not currently promised.

## Reporting Vulnerabilities

Do **not** disclose exploitable details, API keys, raw copyrighted papers, patient data, tokens, or private paths in public issues. Report privately to the maintainers with:

- Affected scope and minimal reproduction steps.
- CellWiki version, OS, and runtime mode (`--web`, daemon, TUI, or desktop).
- Redacted logs only.

## Security Assumptions

- Packaged sidecar and local daemon (`cellwiki serve`) bind to `127.0.0.1` by default.
- Tauri generates a per-launch bearer token for mutating requests.
- `POST /api/v1/annotation-support` is disabled unless an independent `CELLWIKI_ANNOTATION_API_TOKEN` is configured; it reads committed snapshots only, performs no LLM calls or writes, and rejects desktop/model tokens.
- Daemon discovery files and control tokens live in the user state directory (`$XDG_RUNTIME_DIR` or `~/.cellwiki`) with mode `0600` and rotate per launch.
- API keys are stored in the OS credential store where available; log formatters redact common `Authorization` and API key patterns.
- Agents and `lint_knowledge_base` cannot bypass `Run -> PendingDiff -> human accept/reject` to mutate committed knowledge.

## Data & Privacy

- When invoking a configured LLM or VLM provider, source chunks, extracted paper figures, relevant Wiki context, and user prompts are sent to that provider under its own privacy/retention terms.
- Source copies, Wiki pages, runtime DBs, and logs stay local in user-selected directories and are never auto-published; optional managed `pdf2md` venv and model caches stay under `~/.cellwiki/venvs/pdf2md` and `~/.cellwiki/models/pdf2md`.
- Optional open-access literature search/download (`enableExternalResearch=true`, off by default) enforces HTTPS, blocks private/loopback/reserved IPs on DNS and redirects, checks PDF magic bytes (`<100 MB`), and refuses paywalls/CAPTCHAs.
- Uninstalling does not delete workspace data or OS credential entries.

## Known Risks

- External PDF/Markdown inputs may contain prompt-injection text or unreliable claims (mitigated by read-only system file boundaries and human diff review).
- Windows NSIS installers are currently unsigned and may trigger SmartScreen warnings.
- The annotation API serves HTTP without TLS; do not bind it to public interfaces without a reverse proxy.
- SBOM, auto-update, and clean-VM installer verification are not yet gated in CI.
