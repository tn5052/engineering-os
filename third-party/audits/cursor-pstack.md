# Third Party Skill Audit: Cursor pstack

## Identity

- Skill id: cursor-pstack
- Name: pstack
- Source: Cursor plugins, Lauren Tan
- Source URL: https://github.com/cursor/plugins/tree/main/pstack
- Version or commit pinned: not installed, pattern adapted
- License: MIT in pstack folder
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

- Load trigger clear: broad engineering playbooks
- Scope narrow: no, many playbooks and principles
- Overrides core rules: high conflict risk if always loaded
- Prompt injection risk: low
- Hidden instructions: unknown until pinned files are read
- Token cost: high if full pack loads

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Playbooks and principles | Engineering workflow guidance | Medium | Read pinned files before install |

## Shell and File Check

- Shell commands: playbook dependent
- File writes: plans, reviews, investigation notes possible
- File deletes: unknown until pin review
- Permission changes: unknown
- Package installs: none expected
- Git changes: workflow dependent

## Network and Secret Check

- Network calls: none expected
- Data sent out: none expected
- Secret or token access: no
- Env access: possible in playbooks
- Credential files read: must be checked at pin

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| mode-router | Playbook choice | Core |
| think-before-code | Investigation depth | Core |
| token-cost-control | Full pack context cost | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Deeper investigation before code | Pattern adapted in core | Pass pattern |
| Edge | Small fix stays small | Core green route | Pass pattern |
| Conflict | Core router wins | Core rule added | Pass pattern |
| Baseline | Better than core only | Pending real run | Pending |

## Decision

- Decision: adapt-patterns
- Status: adapted
- Reason: Strong rigor patterns, full pack is too broad for default load.
- Conditions for use: external pack only after pin, file read, token budget, conflict eval.
- Re-audit trigger: install request, playbook change, license change.

## Residual Risks

External pack not installed or scored in real run yet.
