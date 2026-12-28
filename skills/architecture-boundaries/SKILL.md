---
name: architecture-boundaries
description: Enforce software architecture boundaries with executable dependency rules, public entry points, cycle checks, and baseline ratchet. Use when adding features, moving code, creating shared modules, changing imports across features or layers, reviewing coupling, auditing architecture drift, or setting up architecture checks in new and existing projects.
---

# Architecture Boundaries

Architecture that lives only in a prompt will drift. Architecture that lives in a gate survives.

Related skills:

- Overall quality run: `skills/code-quality-gate/SKILL.md`
- Reuse, shared code, and deletion decisions: `skills/code-bloat-control/SKILL.md`
- Legacy behavior lock before moving code: `skills/characterization-testing/SKILL.md`

This skill decides dependency direction. Code quality gate runs the full gate.

## AI Failure Modes

Watch for these agent mistakes:

- Importing another feature's internals because it is fastest
- Creating circular imports while fixing a local error
- Putting business logic in UI, route handler, or database code
- Creating a shared utils dumping ground
- Copying a pattern from a different architecture style
- Adding a new abstraction that bypasses the existing boundary
- Treating folder names as decoration instead of rules
- Moving files without updating ownership or public entry points
- Client component importing database, secret, or server-only code
- Shared library importing app feature code, so reuse becomes coupling
- Exception added silently instead of fixing dependency direction
- Big folder reshuffle with no behavior or ownership gain

## Core Rules

- Detect intended architecture before inventing rules.
- Boundary rules must be executable in CI, not only written in docs.
- Features talk through public entry points, not internals.
- Dependencies point one way. Cycles are debt.
- Shared code must have a clear owner and a reason to be shared.
- Existing project: baseline old violations, block new violations.
- Boundary change needs a decision record when it affects future work.
- Server-only code, secrets, and database access never enter client code.
- No evidence, no done.

## Modes

| Mode | Use when | Output |
| --- | --- | --- |
| Setup | New project or no architecture tool | Few high-value rules, gate in CI, public entry points |
| Audit | Existing project review | Architecture map, violation baseline, coupling hotspots, waves |
| Change | Feature, bug fix, refactor, move | New violation check on diff, fix direction, evidence |

## Workflow

### 1. Detect Architecture

Read repo structure, README, ADRs, AGENTS.md, package boundaries, framework conventions, and existing lint or dependency rules.

Record:

```text
Stack:
Architecture style:
Layers or features:
Public entry points:
Allowed dependency direction:
Forbidden dependencies:
Server and client boundary:
Existing architecture tool:
Architecture command:
Missing rules:
```

Common styles: feature-based, layered, hexagonal, modular monolith, package-based monorepo, framework convention.
Do not force a style the repo does not use.
If docs and code disagree, record drift. Do not silently pick one.

### 2. Map Ownership

For each feature, layer, or package, record:

```text
Name:
Owns:
Public entry point:
May import:
Must not import:
Owner:
```

Code with no owner goes to debt ledger. Shared code with no owner is a dumping ground risk.

### 3. Define Rules

Start with few high-value rules:

- No circular dependencies
- Feature A must not import feature B internals
- UI and client code must not import database, secret, or server-only code
- Domain logic must not import framework or transport code
- Shared library must not import app features
- Production code must not import test code
- Generated code must not be edited or imported as source of truth
- Package public API only through entry point
- Route handler stays thin: validate, call use case, return response

Each rule needs: name, reason, severity, owner, exception process.
Fifty rules on day one in a legacy repo creates noise, not architecture.

### 4. Baseline

Run the tool in report mode first.

```text
Tool:
Command:
Violation count by rule:
Cycle count:
New violations in this change:
Old violations:
Baseline location:
Next cleanup wave:
```

Old violations are baseline debt. New violations block.
Baseline must shrink or stay equal. Baseline growth needs approval and reason.

### 5. Run Gate

Use the tool already present before adding another.

| Stack | Tools |
| --- | --- |
| JavaScript / TypeScript | dependency-cruiser, ESLint import or boundaries rules, Nx boundaries in Nx repos |
| Python | import-linter, Ruff import rules |
| Java / Kotlin | ArchUnit |
| Go | package layout, depguard or custom import checks |
| Rust | crate boundaries, cargo modules, dependency rules in workspace |
| .NET | NetArchTest |

Engineering OS fallback gate, config based forbidden imports with baseline ratchet:

```bash
python3 gates/check_architecture_boundaries.py --project . --require-config
python3 gates/check_architecture_boundaries.py --project . --write-baseline
```

Config example: `templates/architecture-boundaries-config.md`.
Copy the JSON block to project root as `architecture-boundaries.json` and edit rules for the repo.
Fallback gate checks forbidden imports. Use stack tool for cycle detection when available.

### 6. Triage

| Class | Action |
| --- | --- |
| New cycle | Blocker. Break before done |
| New cross-feature internal import | Blocker. Use public entry point or move shared code with owner |
| Client importing server-only code | Blocker. Move call to server boundary |
| Layer violation in changed code | Fix now |
| Old violation untouched by change | Baseline debt, do not mix into feature diff |
| Rule is wrong for repo | Update rule with decision record, not silent exception |
| False positive | Narrow exception with reason, owner, and expiry |

### 7. Fix Patterns

- Extract shared contract to a lower layer both sides can import.
- Invert dependency: depend on interface or port, not implementation.
- Move code to the feature that owns the behavior.
- Split a hub module that everything imports.
- Delete unused code that creates the cycle.
- Replace deep import with public entry point.
- Move business logic out of UI and route handler into domain or use case.
- Use events or callbacks only when direct dependency is truly wrong. Do not add event soup to hide coupling.

Moving code that touches shared, public, or red-risk behavior needs characterization tests first.

### 8. Shared Code Admission

Before creating or expanding shared code, answer:

```text
Who owns it:
Who uses it now:
Why it is not feature code:
What changes it:
Public entry point:
```

One user means keep it in the feature. Two users with different change reasons may still stay separate.
Shared code must not import feature code.

### 9. Decision Record

Boundary change needs a decision record when it affects future work.
Use `templates/decision-record.md` and record:

- Old boundary
- New boundary
- Reason
- Rules changed
- Migration wave
- Rollback or reversal cost

### 10. Ratchet

- New cycles: zero
- New boundary violations: zero
- Baseline violations: must not increase
- Exceptions: reason, owner, expiry or issue
- Public entry points: documented for each feature or package
- Shared modules without owner: count must not grow

## Setup Rules for New Projects

- Choose architecture style with decision record before folder structure hardens.
- Add few boundary rules on day one: cycles, feature internals, client and server, shared direction.
- Add architecture gate to CI before first release.
- Document public entry point for each feature or package.
- No generic layers before real need.

## Setup Rules for Existing Projects

- Audit first. Recover intended architecture from structure, ADRs, and import graph.
- Baseline violations before turning gate to block mode.
- Block new violations first. Clean old violations in waves.
- Start with money, auth, order, and data paths where coupling hurts most.
- Do not reshuffle folders inside a feature branch.

## Evidence

```text
Mode: setup / audit / change
Architecture style detected:
Ownership map changes:
Rules added or changed:
Commands run:
Baseline violations:
After violations:
New violations fixed:
Cycles found:
Exceptions added:
Decision record needed:
Residual coupling risks:
```

## Anti-Patterns

- Architecture diagram with no executable rule
- Fifty rules on day one in a legacy repo
- Exception list that becomes the real architecture
- Shared folder where unrelated code goes to hide
- Microservices or packages created only to look senior
- Moving files for cleanliness without behavior or ownership gain
- Event soup hiding direct coupling
- Barrel file exporting internals and calling it public API

## Done Criteria

- Architecture style and ownership recorded or unchanged with reason
- Boundary gate run or skipped check declared as blind spot
- New violations zero or approved with decision record
- Baseline did not increase
- Public entry points used for cross-feature imports
- Exceptions have reason, owner, and expiry
- Residual coupling risks named
