# Code Bloat Implementation Map

Date: 2026-12-28
Status: Implemented in Engineering OS

## Decision

One umbrella skill controls code bloat.
Dead code and duplication are merged into it instead of separate skill.
Reason: same reuse search, protected surface, candidate ledger, cleanup batches, evidence, and ratchet.

## Implemented Files

| Area | File |
| --- | --- |
| Skill | `skills/code-bloat-control/SKILL.md` |
| Playbook | `playbooks/code-cleanup.md` |
| Ledger template | `templates/code-bloat-ledger.md` |
| Eval cases | `evals/code-bloat-control.md` |
| Diff gate | `gates/check_diff_bloat.py` |
| Gate tests | `tests/test_diff_bloat_gate.py` |
| Research | `docs/ai-code-bloat-deep-research.md` |

## System Wiring

| System part | Update |
| --- | --- |
| `AGENTS.md` | Reuse, minimum complexity, deletion evidence, cleanup batch, simplify pass rules |
| `core/principles.md` | Subtract before add expanded, minimum necessary complexity principle |
| `core/mode-router.md` | Code cleanup route, default skill loading for feature, bug, audit, cleanup, review |
| `playbooks/feature.md` | Reuse search, diff budget, simplify pass |
| `playbooks/bug-fix.md` | Minimal diff, no guard-and-go, simplify pass |
| `playbooks/review.md` | Scope and bloat review questions |
| `playbooks/remediation.md` | Wave 4 cleanup order and ratchet |
| `playbooks/existing-project-audit.md` | Bloat baseline, protected surface, candidate ledger |
| `playbooks/new-project.md` | Bloat ratchet on day one |
| `skills/think-before-code/SKILL.md` | Reuse candidates, diff budget, cleanup not doing |
| `skills/code-quality-gate/SKILL.md` | Dead code, duplication, diff bloat gate, ratchet |
| `skills/existing-project-audit/SKILL.md` | Bloat lane and ledger |
| `skills/characterization-testing/SKILL.md` | Cleanup and rewrite behavior freeze |
| `skills/dependency-guard/SKILL.md` | Tiny dependency and removal evidence |
| `templates/audit-report.md` | Bloat baseline and ledger section |
| `gates/README.md` | Diff bloat gate usage and limits |
| `evals/README.md` | Bloated AI fixture and skill eval link |
| `README.md` | Quick start and status |
| `docs/how-to-use.md` | Bloat audit, cleanup, rewrite prompts |
| `docs/master-plan.md` | Locked bloat rules and MVP scope |

## Modes

| Mode | Purpose |
| --- | --- |
| Write | Prevent bloat in feature, bug fix, and refactor slices |
| Audit | Measure existing code and build candidate ledger without changing code |
| Cleanup | Delete or simplify in safe batches by bloat class |
| Rewrite | Compare old and new only when behavior is frozen and module is isolated |

## Remaining Work

- Build bloated AI eval fixture project.
- Add duplication ratchet gate.
- Add unused export ratchet gate.
- Add debt ratchet gate.
- Add adapter installers so skill loads in each coding tool.
- Run eval cases against real agents and record scores.
