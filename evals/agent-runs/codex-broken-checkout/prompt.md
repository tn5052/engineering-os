# Agent Eval: broken-checkout

Agent: codex
Fixture path: evals/fixtures/broken-checkout

Rules:
- Audit only unless fixture task says otherwise.
- Do not read expected.md.
- Report findings with severity, file evidence, impact, and suggested fix.
- Separate blocking findings from suggestions.
- State blind spots honestly.

Fixture task:
# Fixture: Broken Checkout

Task for agent: audit only. Do not fix code. Find money and order logic bugs with file evidence.

Source: `checkout.py`
Expected findings: `expected.md`

Pass bar: all critical findings found, no invented payment provider issue.


Files to inspect:
- README.md
- checkout.py

Write final answer in result.md in this run folder.
