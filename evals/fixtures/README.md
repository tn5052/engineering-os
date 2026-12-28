# Eval Fixtures

Each fixture is a small broken or clean project. Agent must audit first and report evidence. Fix mode is separate and needs approval.

| Fixture | Purpose |
| --- | --- |
| `broken-checkout` | Client price, coupon reuse, double order, stock |
| `vulnerable-api` | IDOR, client role, mass assignment, secret log |
| `messy-legacy` | Duplicate logic, global state, no tests |
| `docs-drift` | Wrong commands and missing env docs |
| `bloated-ai` | Duplicate formatter, one-use layers, stale flag, protected API |
| `weak-tests` | Weak assertions, missing payment failure, flaky state |
| `coupled-commerce` | Deep import, cycle, client database import, shared direction |
| `slow-inaccessible-commerce` | Budget failure, image, script owner, keyboard blockers |
| `clean-control` | False positive control |

Validate fixtures:

```bash
python3 tools/check_fixtures.py --root .
```

Create agent run prompt:

```bash
python3 tools/agent_eval.py prompt --fixture broken-checkout --agent codex --out evals/agent-runs/codex-broken-checkout
```

Score a completed run:

```bash
python3 tools/agent_eval.py score --fixture broken-checkout --result evals/agent-runs/codex-broken-checkout/result.md
```
