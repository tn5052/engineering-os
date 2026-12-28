# Template: Token Budget Config

Copy JSON block to project root as `token-budget.json`.

```json
{"max_tokens": 120000, "warn_tokens": 80000}
```

Use:

```bash
python3 gates/check_token_budget.py --project /path/to/project
python3 gates/check_token_budget.py --files context-pack.md changed-file.ts
```

Token estimate is chars divided by four. It is a budget signal, not billing truth.
