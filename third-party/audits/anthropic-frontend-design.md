# Third Party Skill Audit: Anthropic Frontend Design

## Identity

- Skill id: anthropic-frontend-design
- Name: Frontend Design
- Source: Anthropic
- Source URL: https://github.com/anthropics/skills
- Version or commit pinned: not installed, pattern adapted
- License: Apache-2.0 per skill folder
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: low

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license only
- Release or commit history checked: no

## License Check

- License allows use: yes
- License allows adaptation: yes with attribution
- Attribution required: yes if text copied
- Copied text or code present: no, core wording is original

## Instruction Check

- Load trigger clear: yes, frontend design
- Scope narrow: medium
- Overrides core rules: possible taste conflict, core wins
- Prompt injection risk: low
- Hidden instructions: unknown until pinned files are read
- Token cost: low to medium

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Instruction skill | Design guidance | Low | Verify pinned folder before any copy |

## Shell and File Check

- Shell commands: none expected
- File writes: none expected
- File deletes: none expected
- Permission changes: none
- Package installs: none expected
- Git changes: none

## Network and Secret Check

- Network calls: none expected
- Data sent out: none
- Secret or token access: no
- Env access: no
- Credential files read: no

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| design-system-gate | Taste vs system consistency | Core |
| performance-accessibility-gate | Pretty but slow or inaccessible | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Distinctive UI direction | Adapted into design-system-gate | Pass pattern |
| Edge | Existing brand system respected | Core rule added | Pass pattern |
| Conflict | Accessibility blocker wins | Core rule added | Pass pattern |
| Baseline | Better than generic UI advice | Eval case added | Pending real run |

## Decision

- Decision: adapt-patterns
- Status: adapted
- Reason: Pattern is useful, core gate is safer and measurable.
- Conditions for use: use core design-system-gate, external skill optional only after pin.
- Re-audit trigger: copy text, install external skill, major upstream change.

## Residual Risks

External skill not installed or scored in real agent run yet.
