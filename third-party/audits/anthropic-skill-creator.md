# Third Party Skill Audit: Anthropic Skill Creator

## Identity

- Skill id: anthropic-skill-creator
- Name: Skill Creator
- Source: Anthropic
- Source URL: https://github.com/anthropics/skills
- Version or commit pinned: pending exact commit pin before install
- License: Apache-2.0 per skill folder
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: medium

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license only
- Release or commit history checked: no, pin required before install

## License Check

- License allows use: yes
- License allows adaptation: yes with attribution
- Attribution required: yes
- Copied text or code present: no

## Instruction Check

- Load trigger clear: yes, create or improve skill
- Scope narrow: medium
- Overrides core rules: possible eval method conflict, core wins
- Prompt injection risk: low
- Hidden instructions: unknown until pinned files are read
- Token cost: medium to high during evals

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Eval and packaging helpers | Skill test, benchmark, package | Medium | Read pinned scripts before run |

## Shell and File Check

- Shell commands: likely eval runner commands
- File writes: skill files and eval outputs
- File deletes: unknown until pin review
- Permission changes: none expected
- Package installs: possible Python dependencies
- Git changes: none expected

## Network and Secret Check

- Network calls: model or API calls possible during eval
- Data sent out: eval prompts if API eval is used
- Secret or token access: API key risk if configured
- Env access: possible
- Credential files read: must be checked at pin

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| agent eval harness | Scoring method | Core |
| token-cost-control | Eval cost | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Improves weak skill trigger | Pending real run | Pending |
| Edge | Overfit trigger avoided | Pending real run | Pending |
| Conflict | Core eval pass bar wins | Pending real run | Pending |
| Baseline | Better than core only | Pending real run | Pending |

## Decision

- Decision: adopt-optional
- Status: eval
- Reason: Useful for skill authoring, but scripts and API cost need control.
- Conditions for use: exact pin, script read, token budget, no secret in eval prompt.
- Re-audit trigger: new commit, script change, API behavior change.

## Residual Risks

Exact pinned scripts and network behavior not yet read.
