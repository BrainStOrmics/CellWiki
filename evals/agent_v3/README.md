# CellWiki Schema v3 Governance Evaluation (`evals/agent_v3`)

English Schema v3 benchmark suite complementing the legacy `evals/agent_v2` CI suite.
Covers 6 agent-operation scenarios and 10 negative mutations:

- `suites/v3_gate.json`: 6 Schema v3 scenarios (`wiki/cell_identities/`) with English prompts.
- `fixtures/v3_governance/workspace/`: clean English Schema v3 workspace (`L0=0`).
- `verify_gates.py`: offline, zero-API mutation-kill harness calling production
  `inspect_projection`, `audit_reference_preservation`, and Git boundary checks.

Run offline gate verification:

```bash
.venv/bin/python evals/agent_v3/verify_gates.py
```
