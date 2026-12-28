# Third Party Skill Audit: Superpowers

## Identity

- Skill id: obra-superpowers
- Name: Superpowers
- Source: obra
- Source URL: https://github.com/obra/superpowers
- Version or commit pinned: not installed, pattern adapted
- License: MIT
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: medium

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license only
- Release or commit history checked: no

## License Check

- License allows use: yes
- License allows adaptation: yes with attribution
- Attribution required: yes if text or code copied
- Copied text or code present: no, core wording is original

## Instruction Check

- Load trigger clear: broad workflow bootstrap
- Scope narrow: no, many skills
- Overrides core rules: high conflict risk if always loaded
- Prompt injection risk: low
- Hidden instructions: bootstrap behavior must be reviewed at pin
- Token cost: high if full pack loads

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Shell helpers and skills | Workflow automation | Medium | Read pinned scripts before install |

## Shell and File Check

- Shell commands: helpers may run shell
- File writes: plans, specs, worktree or task files possible
- File deletes: unknown until pin review
- Permission changes: unknown
- Package installs: possible
- Git changes: possible workflow commands

## Network and Secret Check

- Network calls: none expected in core skills
- Data sent out: none expected
- Secret or token access: no
- Env access: possible in helpers
- Credential files read: must be checked at pin

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| mode-router | Always-load workflow vs load only needed | Core |
| think-before-code | Planning method overlap | Core |
| test-quality-gate | TDD method overlap | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Better planning and debugging | Patterns adapted in core | Pass pattern |
| Edge | Small fix stays small | Core green route added | Pass pattern |
| Conflict | Core router wins | Core rule added | Pass pattern |
| Baseline | Better than core only | Pending real run | Pending |

## Decision

- Decision: adapt-patterns
- Status: adapted
- Reason: Strong workflow ideas, full pack is too broad for core default.
- Conditions for use: external pack only after pin, script read, token budget, conflict eval.
- Re-audit trigger: install request, bootstrap change, script change.

## Residual Risks

External pack not installed or scored against core in real run yet.
