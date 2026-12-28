---
name: architecture-boundaries
description: Enforce software architecture boundaries with executable dependency rules. Use when adding features, moving code, creating shared modules, changing imports across features or layers, reviewing coupling, or setting up architecture checks in new and existing projects.
---

# Architecture Boundaries

Architecture that lives only in a prompt will drift. Architecture that lives in a gate survives.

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

## Core Rules

- Detect intended architecture before inventing rules.
- Boundary rules must be executable in CI, not only written in docs.
- Features talk through public entry points, not internals.
- Dependencies point one way. Cycles are debt.
- Shared code must have a clear owner and a reason to be shared.
- Existing project: baseline old violations, block new violations.
- Boundary change needs a decision record when it affects future work.

## Workflow

### 1. Detect Architecture

Read repo structure, README, ADRs, AGENTS.md, package boundaries, and existing lint or dependency rules.

Record:

```text
Architecture style:
Layers or features:
Public entry points:
Allowed dependency direction:
Forbidden dependencies:
Existing architecture tool:
Missing rules:
```

Common styles: feature-based, layered, hexagonal, modular monolith, package-based monorepo, framework convention. Do not force a style the repo does not use.

### 2. Define Rules

Start with few high-value rules:

- No circular dependencies
- Feature A must not import feature B internals
- UI must not import database or server-only code
- Domain logic must not import framework or transport code
- Shared library must not import app features
- Production code must not import test code
- Generated code must not be edited or imported as source of truth
- Package public API only through entry point

Each rule needs: name, reason, severity, owner, exception process.

### 3. Baseline

Run the tool in report mode first.

```text
Tool:
Command:
Violation count by rule:
New violations in this change:
Old violations:
Baseline location:
Next cleanup wave:
```

### 4. Run Gate

Tool choices by stack:

| Stack | Tools |
| --- | --- |
| JavaScript / TypeScript | dependency-cruiser, ESLint import or boundaries rules, Nx boundaries in Nx repos |
| Python | import-linter, Ruff import rules |
| Java / Kotlin | ArchUnit |
| Go | package layout, depguard or custom import checks |
| Rust | crate boundaries, cargo modules, dependency rules in workspace |
| .NET | NetArchTest |

Use the tool already present before adding another.

### 5. Triage

| Class | Action |
| --- | --- |
| New cycle | Blocker. Break before done |
| New cross-feature internal import | Blocker. Use public entry point or move shared code with owner |
| Layer violation in changed code | Fix now |
| Old violation untouched by change | Baseline debt, do not mix into feature diff |
| Rule is wrong for repo | Update rule with decision record, not silent exception |
| False positive | Narrow exception with reason and expiry |

### 6. Fix Patterns

- Extract shared contract to a lower layer both sides can import.
- Invert dependency: depend on interface or port, not implementation.
- Move code to the feature that owns the behavior.
- Split a hub module that everything imports.
- Delete unused code that creates the cycle.
- Replace deep import with public entry point.
- Use events or callbacks only when direct dependency is truly wrong. Do not add event soup to hide coupling.

### 7. Ratchet

- New cycles: zero
- New boundary violations: zero
- Baseline violations: must not increase
- Exceptions: reason, owner, expiry or issue
- Public entry points: documented for each feature or package

## Evidence

```text
Architecture style detected:
Rules added or changed:
Commands run:
Baseline violations:
After violations:
New violations fixed:
Exceptions added:
Decision record needed:
Residual coupling risks:
```

## Skill Eval Cases

The skill works if the agent:

- Refuses a deep import and uses the public entry point
- Detects a new cycle before calling the task done
- Baselines old violations instead of refactoring the whole repo in a feature branch
- Asks for a decision record when changing a boundary on purpose
- Does not create shared utils without owner and reason

## Anti-Patterns

- Architecture diagram with no executable rule
- Fifty rules on day one in a legacy repo
- Exception list that becomes the real architecture
- Shared folder where unrelated code goes to hide
- Microservices or packages created only to look senior
- Moving files for cleanliness without behavior or ownership gain
