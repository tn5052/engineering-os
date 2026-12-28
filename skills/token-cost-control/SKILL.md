---
name: token-cost-control
description: Use when agent context, skill loading, repo reading, diff size, model choice, or repeated tool output may waste tokens or money, and when a task needs context budget, cost ledger, or cheaper execution plan.
---

# Token Cost Control

Goal: enough context for correct work, no giant context for small work.

## Rules

- Load only needed skills. Skill description triggers loading, not habit.
- Read targeted files first. Whole repo read needs reason.
- Context pack lists files, facts, decisions, and open questions. No raw dump.
- Summarize long logs. Keep exact error line, command, and exit code.
- Reuse audit, evidence, and decision records instead of re-reading everything.
- Diff budget and token budget are separate. Small diff can still burn huge context.
- Cheap model for search, summary, formatting. Strong model for architecture, security, money, migration, final review.
- Stop and narrow scope when context grows without new decision value.

## Budget Levels

| Task | Context rule |
| --- | --- |
| Green small fix | Target files plus tests |
| Yellow feature | Feature files, public entry points, related tests, one stack pack |
| Red auth/payment/database | Threat model, schema/API, tests, migration, rollback proof |
| Audit | Inventory first, then lane by lane, no full code dump |
| Cleanup | Candidate ledger, usage proof, tests, protected surface |

## Workflow

1. State task, risk, files needed, files not needed.
2. Estimate tokens with `gates/check_token_budget.py` for context pack or changed files.
3. Choose model level by risk.
4. Record token estimate, actual tokens if known, time, and result quality.
5. If budget crosses warning, summarize and drop low-value context.
6. If budget crosses max, stop and ask for scope cut or approval.

## Cost Ledger

Record in evidence pack:

| Field | Value |
| --- | --- |
| Model |  |
| Skills loaded |  |
| Files read |  |
| Estimated context tokens |  |
| Actual tokens |  |
| Tool calls |  |
| Result | pass, fail, partial |
| Waste found |  |

## Stop Conditions

- Agent reads whole repo for small fix.
- Same large file is loaded repeatedly without summary.
- Third-party skill adds large context with no eval proof.
- Cost grows but evidence quality does not.
- User budget limit is unknown for large audit or migration.

## Evidence

- Context pack file list.
- Token budget gate result.
- Model choice reason.
- Cost ledger in evidence pack.
