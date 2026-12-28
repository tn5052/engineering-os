---
name: code-bloat-control
description: Prevent AI code bloat while writing and audit or clean existing code by evidence. Use for minimal quality code, reuse search, dead code, unused files or exports or dependencies, duplication, over-engineering, speculative abstraction, defensive bloat, wrapper layers, stale flags, legacy residue, dependency bloat, cleanup batches, and rewrite decisions.
---

# Code Bloat Control

## Mission

Write the smallest clear code that safely expresses required behavior.
Audit existing code by evidence, not by line-count greed.
Delete waste. Keep clarity. Prove behavior.

```text
AI proposes.
Tools measure.
Evidence decides.
Tests protect behavior.
Human approves risk.
```

Research basis: `docs/ai-code-bloat-deep-research.md`.
Workflow: `playbooks/code-cleanup.md`.
Ledger template: `templates/code-bloat-ledger.md`.
Eval cases: `evals/code-bloat-control.md`.

## Modes

| Mode | Use when | Output | Writes code |
| --- | --- | --- | --- |
| Write | New feature, bug fix, refactor slice | Minimal diff with reuse proof | Yes, scoped |
| Audit | Existing code review or health check | Baseline and candidate ledger | No |
| Cleanup | User approves removal or simplification | Safe batches with tests | Yes, one bloat class per batch |
| Rewrite | Isolated module with frozen behavior | Old versus new comparison | Only after explicit decision |

Default: Write for new work, Audit for existing code.
Cleanup needs explicit scope. Rewrite needs explicit approval.
Audit mode never silently becomes cleanup mode.

## Core Rules

1. Goal is minimum necessary complexity, not minimum lines.
2. Search before writing. Reuse beats new helper.
3. No unrequested feature, refactor, docs, dependency, config, or abstraction.
4. Abstraction must earn its place.
5. Defensive code belongs at boundaries, not everywhere.
6. Every deletion needs evidence.
7. Public API, route, CLI, config, migration, job, webhook, and framework entry point are protected until proven dead.
8. Tool output is a candidate, not a deletion order.
9. Cleanup batches stay small and reviewable.
10. Behavior proof comes before risky removal.
11. Kept debt needs owner, reason, and expiry.
12. Cleanup is separate from behavior change when risk is yellow or red.

## Risk Routing

| Risk | Signals | Process |
| --- | --- | --- |
| Green | Unused import, comment, local helper, isolated duplicate | Direct batch, targeted tests |
| Yellow | Shared helper, public export, dependency, flag, many files | Ledger, characterization where needed, review |
| Red | Auth, payment, order, stock, permissions, migration, data deletion, public contract | Approval, frozen behavior, independent review, rollback |

When unsure, choose higher risk.

## Bloat Types

Classify every finding with one primary type:

| Type | Signal |
| --- | --- |
| Scope bloat | Unrequested work in diff |
| Reuse failure | Existing behavior written again |
| Semantic duplication | Different text, same behavior |
| Dead code | No reachable caller or entry |
| Speculative abstraction | Interface, factory, config, or generic layer with no real second use |
| Defensive bloat | Guards, fallbacks, or try-catch for impossible or hidden states |
| Wrapper bloat | Pass-through layer that hides no complexity |
| Verbosity | Boilerplate, repeated mapping, comments repeating code |
| Structural erosion | God file, god function, deep nesting, mixed responsibilities |
| Dependency bloat | Package added or kept for tiny or already solved job |
| Test bloat | Mock echo, snapshot only, prose pin, implementation pin |
| Legacy residue | Old and new path both live after migration |
| Config residue | Dead flag, env key, setting, route, job, table column, or permission |
| Generated bloat | Generated output copied, edited, or duplicated by hand |
| Churn bloat | Code removed or rewritten soon after merge |

## Write Mode

### 1. Task Contract

Before code, state:

```text
Goal:
In scope:
Out of scope:
Reuse candidates found:
Files likely touched:
Diff budget:
Behavior proof:
Cleanup spotted but not doing:
```

### 2. Reuse Search

Search by behavior, not only by name:

- Exact name and concept names
- Domain words and synonyms
- Existing formatter, validator, mapper, hook, component, service, query
- Shared and feature entry point exports
- Tests that show the expected pattern
- Similar screen, route, job, or workflow

Record:

```text
Searched:
Found:
Reuse decision: reuse / extend / new
Why existing code does not fit, if new:
```

New helper, component, hook, service, or type without reuse search is incomplete work.

### 3. Simplicity Ladder

Use the first option that works:

1. Delete or do nothing
2. Reuse existing project code
3. Framework or standard library
4. Existing dependency
5. Small local code
6. Shared abstraction after real repetition
7. New dependency through dependency guard

### 4. Abstraction Admission Test

New abstraction must pass all:

- Two real uses now, or one use hiding serious complexity
- Same reason to change
- Domain name, not Manager, Helper, Utils, Processor by default
- Call site becomes clearer, not only shorter
- Test surface becomes smaller or clearer
- Owner and boundary are clear

Fail means inline local code.
Rule of three: first time write, second time notice, third time extract.
Money, auth, stock, permission, and order rules extract earlier because duplication is a correctness risk.

### 5. Defensive Code Rule

- Validate user input, API, database, file, and network at the boundary.
- Inside trusted code, use types and invariants.
- No silent fallback that hides a bug.
- No try-catch without recovery, translation, or cleanup purpose.
- Every guard names the real state it protects.
- Do not wrap obsolete code in a guard instead of deleting it. Record a deletion candidate.

### 6. Diff Budget

| Change | Rule |
| --- | --- |
| Bug fix | Smallest change that proves the fix |
| Feature | One self-contained change |
| Refactor | Separate from behavior change |
| Cleanup | One bloat class per batch |

Starting signal: about 100 changed lines is usually reviewable, about 1000 is usually too large.
This is a review signal, not a hard quality score.
Over budget needs file-by-file justification and a split plan.

Run when available:

```bash
python3 gates/check_diff_bloat.py --project . --mode warn
```

### 7. Simplify Pass

Before done, re-read the diff and answer:

- What can be deleted with the same behavior?
- What existing code should have been reused?
- Which abstraction has one use?
- Which guard protects an impossible state?
- Which wrapper only passes through?
- Which comment repeats code?
- Which test pins implementation instead of behavior?
- Which file changed without need?
- Did old code get wrapped instead of deleted?
- Did a new dependency, flag, config key, or export appear without owner?

Report simplify result in evidence. Zero deletions is allowed when justified.

## Audit Mode

Audit is read-only.

### 1. Detect

Record stack, package manager, real commands, existing quality tools, entry points, and protected surface.
Use project tools first. Add tools only through dependency guard.

Protected surface inventory:

```text
Public package exports:
Routes and API contracts:
CLI commands and scripts:
Jobs, queues, cron, webhooks:
Config keys, env keys, feature flags:
Database tables, columns, migrations:
Framework convention files:
Generated file sources:
External clients or integrations:
```

### 2. Baseline

```text
Commit:
Source files:
Source lines:
Approx tokens, if measured:
Dependencies:
Duplicated lines percent:
Unused files:
Unused exports:
Unused dependencies:
Complexity hotspots:
Largest files and functions:
Git churn hotspots:
Test command and result:
Build, lint, typecheck result:
Runtime or analytics evidence:
Protected public surface:
Blind spots:
```

Lines and tokens are size signals. They are not quality scores.
Classify extra code by type before calling it waste. Tests and docs can be necessary.

### 3. Tool Signals

Use one tool per job. Do not install every tool.

| Signal | Tool examples |
| --- | --- |
| Unused JS or TS | Knip, TypeScript unused checks, ESLint |
| Unused Python | Vulture, deptry, Ruff |
| Unused Go | staticcheck, deadcode |
| Unused Rust | cargo-machete, Clippy |
| Duplication | jscpd, SonarQube, PMD CPD |
| Complexity and smells | SonarQube, language linters |
| Hotspots | Git history, CodeScene style health plus activity |
| Architecture | dependency-cruiser, import-linter, ArchUnit |
| Structural search | ast-grep, Semgrep, ts-morph, jscodeshift, LibCST |
| Runtime use | Logs, tracing, analytics, flag history, job metrics |

Read dead-code findings root-first: unused files, then unresolved imports, then exports, then dependencies.
One wrong entry point can create a cascade of false findings. Fix entry configuration before deleting the cascade.

### 4. Duplication Triage

| Duplicate type | Decision |
| --- | --- |
| Business rule | Blocker. One source of truth |
| Validation or permission | Blocker. Security and consistency risk |
| Data mapping | Extract when shape is stable |
| UI markup | Use design system component if one exists, otherwise judge by change reason |
| Test setup | Builder or fixture at three or more repeats |
| Intentional duplicate | Keep with reason, owner, and expiry |

Similar text with different business reason stays separate. Merging it creates coupling.

### 5. Candidate Ledger

Use `templates/code-bloat-ledger.md`. Every candidate needs:

```text
ID:
Type:
Location:
Evidence:
Confidence: high / medium / low
Value if removed:
Risk if wrong:
Proof needed:
Decision: delete / merge / simplify / probe / keep
Owner and expiry if kept:
Status:
```

### 6. Priority

```text
Value = maintenance pain + hotspot activity + size + defect risk
Risk = public surface + dynamic use + weak tests + money or data impact
Order = high value and low risk first
```

A large cold file can matter less than a smaller hotspot changed every week.

## Cleanup Mode

### 1. Freeze Behavior First

- Run existing tests and record result.
- Add characterization tests for risky or unclear behavior.
- Use golden master for large stable output.
- List protected API, routes, jobs, exports, config keys, and contracts.
- Record build, typecheck, lint, and smoke result.
- Define rollback: revert batch, restore flag, or restore config.

Never weaken, delete, skip, or rewrite tests to make cleanup pass.
Deleting a junk test needs proof that behavior coverage remains or improves.

### 2. Batch Order

Safest to riskiest:

1. Unused imports, variables, comments, debug logs
2. Unused files and exports with graph proof
3. Duplicate blocks with same reason to change
4. One-use abstraction inline
5. Wrapper collapse
6. Guard removal inside trusted boundary
7. Stale flag, config, and legacy path with runtime proof
8. Dependency removal
9. Hotspot structural split
10. Rewrite as separate decision

One batch means one bloat class, one evidence type, one rollback unit.

### 3. Excess Deletion Guard

Before deleting, search:

- Dynamic import and lazy loading
- Reflection and string lookup
- Template, config, and environment reference
- Framework convention file
- Public export and package entry
- Route, job, CLI, migration, seed, script, story, and test entry
- External client, webhook, and API contract
- Generated code source and regeneration command
- Database, permission, and analytics reference

Low confidence means probe or keep, not delete.
Probe means log, metric, tombstone, or flag observation for a defined window with owner and expiry.

### 4. Codemod Rule

Repeated mechanical change uses AST tool or codemod.
Do not hand-edit fifty files when the pattern is deterministic.
Dry run first, inspect diff, apply in batch, then handle residue by judgment.

### 5. Batch Evidence

```text
Batch:
Bloat type:
Candidate IDs:
Evidence:
Change:
Files changed:
Lines before and after:
Duplication before and after:
Unused before and after:
Tests run:
Protected surface check:
Rollback:
Residual risk:
Next batch:
```

Re-run the finding tool after each batch. Deletion can reveal new unused code.

## Rewrite Mode

Use only when all are true:

- Module is isolated.
- Behavior can be frozen with checks.
- Current health is poor or bloat is high.
- Old and new can be compared side by side.
- Reviewer can judge the new structure.
- Dropped behavior is listed and approved.

Do not rewrite auth, payment, stock, order, permission, or data migration code on weak tests.

Evidence:

```text
Old lines and tokens:
New lines and tokens:
Behavior checks passed:
Protected API result:
Performance result:
Intentionally dropped behavior:
Risk:
Decision:
```

## Gates And Ratchet

| Gate | Default |
| --- | --- |
| New unused file or export | Zero without reason |
| New unused dependency | Zero |
| New duplication on changed code | Project threshold, start near 3 percent |
| Cognitive complexity | Project threshold, start near 15 per function |
| New abstraction | Admission test required |
| New dependency | Dependency guard required |
| New flag or config key | Owner, expiry, deletion plan required |
| Diff over budget | File-by-file justification |
| Kept debt | Owner, reason, expiry |
| Cleanup batch | Tests and protected surface check required |
| Test weakening | Blocked |

Existing debt may stay in baseline. New debt blocks.
Thresholds are starting points. Ratchet stricter as baseline improves.
Never lower a threshold, add a broad ignore, or disable a rule just to pass.
Every ignore needs narrow scope, reason, owner, and expiry or issue link.

## Evidence Format

```text
Mode:
Scope:
Risk:
Baseline:
Reuse searched:
Bloat found:
Decision:
Change made:
Lines and tokens before:
Lines and tokens after:
Duplication before and after:
Unused before and after:
Commands run:
Tests:
Protected surface:
Checks skipped and why:
Risk left:
Next batch:
```

## Anti-Patterns

- Line-count golf that hurts readability
- Deleting public API because no internal caller exists
- Merging similar code with different business reason
- New Utils file as dumping ground
- Interface for one implementation with no boundary need
- Fallback that hides production bug
- Guard-and-go instead of deletion
- Mega cleanup commit
- Rewrite without frozen behavior
- Coverage claim without behavior assertion
- Tool output treated as truth without entry point check
- Cleanup mixed into urgent bug fix without tests
- Keeping old implementation just in case with no owner or expiry

## Done Criteria

Write mode:

- Reuse search recorded
- Diff inside budget or justified
- Simplify pass recorded
- Behavior proof passed

Audit mode:

- Baseline recorded
- Candidate ledger complete
- Blind spots named
- No code changed

Cleanup mode:

- Batch evidence complete
- Tests and protected surface check passed
- Baseline improved or exception approved
- Rollback known

Rewrite mode:

- Frozen behavior checks passed
- Old versus new comparison recorded
- Dropped behavior approved

## Related Skills

- `think-before-code` for task contract
- `existing-project-audit` for first scan
- `characterization-testing` for behavior freeze
- `code-quality-gate` for tool gate and ratchet
- `dependency-guard` for package add or remove
- `security-audit` when cleanup touches auth, payment, permissions, or data
