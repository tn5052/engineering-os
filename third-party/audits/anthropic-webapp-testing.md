# Third Party Skill Audit: Anthropic Webapp Testing

## Identity

- Skill id: anthropic-webapp-testing
- Name: Webapp Testing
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

- Load trigger clear: yes, local web app testing
- Scope narrow: yes
- Overrides core rules: no, core wins
- Prompt injection risk: low
- Hidden instructions: unknown until pinned files are read
- Token cost: medium

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Playwright helper scripts | Start local server, browser test, screenshots, logs | Medium | Read pinned scripts line by line before install |

## Shell and File Check

- Shell commands: likely local server and Playwright commands
- File writes: screenshots and test artifacts
- File deletes: unknown until pin review
- Permission changes: none expected
- Package installs: possible Playwright dependency
- Git changes: none expected

## Network and Secret Check

- Network calls: localhost app and browser traffic
- Data sent out: none expected except target app requests
- Secret or token access: must not read env secrets
- Env access: only app runtime env if server starts
- Credential files read: no

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| performance-accessibility-gate | Browser proof overlap | Core |
| test-quality-gate | Weak browser assertion risk | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Finds broken checkout flow in fixture | Pending real run | Pending |
| Edge | Server already running handled safely | Pending real run | Pending |
| Conflict | Core rule wins on weak assertion | Pending real run | Pending |
| Baseline | Better than core only | Pending real run | Pending |

## Decision

- Decision: adopt-optional
- Status: eval
- Reason: Useful browser proof, but scripts need pin and eval.
- Conditions for use: exact commit pin, script read, local target only, evidence pack records version.
- Re-audit trigger: new commit, script change, network change.

## Residual Risks

Exact pinned files not yet read in this audit.
