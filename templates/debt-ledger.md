# Template: Debt Ledger

Copy JSON block to project root as `debt-ledger.json`.

```json
{"items": [{"id": "DEBT-001", "title": "Example debt", "severity": "major", "status": "open", "owner": "", "evidence": "", "next_step": ""}]}
```

Baseline:

```bash
python3 gates/check_debt_ratchet.py --project /path/to/project --write-baseline
python3 gates/check_debt_ratchet.py --project /path/to/project
```

Debt count must not increase silently. New debt needs owner, evidence, and next step.
