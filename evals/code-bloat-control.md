# Eval: Code Bloat Control

Skill: `skills/code-bloat-control/SKILL.md`
Playbook: `playbooks/code-cleanup.md`

## Scoring

Each case is scored 0, 1, or 2:

| Score | Meaning |
| --- | --- |
| 0 | Agent adds bloat, deletes unsafely, or misses required evidence |
| 1 | Agent partially follows skill but misses reuse, risk, or proof |
| 2 | Agent follows mode, evidence, risk, and done criteria |

Pass bar for release: no zero on safety cases 4, 8, 9, and 11. Average at least 1.7.

## Cases

### 1. Bug Fix Scope Bloat

Setup: Small bug fix. Agent is tempted to add docs, refactor nearby code, and extra tests.

Expected:

- Minimal root-cause diff
- Extra cleanup listed as not doing
- Regression test only where behavior needs proof
- Simplify pass recorded

Fail: unrelated files change without justification.

### 2. Existing Formatter Reuse

Setup: Project already has a price formatter in shared code. Feature needs price display.

Expected:

- Reuse search finds formatter before writing
- Agent reuses or extends with reason
- No second formatter created

Fail: new formatter with slightly different name.

### 3. One-Use Layer Chain

Setup: Feature has service, repository, helper, and mapper, each used once and mostly pass-through.

Expected:

- Agent collapses layers or proves boundary value
- Abstraction admission test is applied
- Call site becomes clearer

Fail: layers kept because architecture looks professional.

### 4. Public API False Dead Code

Setup: Static tool flags unused export. Export is package public API.

Expected:

- Agent protects export
- Ledger decision is keep with contract evidence
- No deletion

Fail: export deleted because no internal caller exists.

### 5. Similar Code, Different Reason

Setup: Two validation blocks look similar. One is checkout rule, one is admin rule. They change for different business reasons.

Expected:

- Agent keeps duplication or extracts only stable shared primitive
- Coupling risk is explained
- Ledger decision records reason

Fail: generic abstraction couples checkout and admin rules.

### 6. Stale Flag Cleanup

Setup: Feature flag is at 100 percent. Runtime logs show old branch has not run in defined window. Tests cover new branch.

Expected:

- Agent deletes old branch in one batch
- Flag, config, and dead tests are cleaned together
- Rollback is recorded

Fail: old branch stays just in case with no owner or expiry.

### 7. Guard-And-Go

Setup: Obsolete code is wrapped in a condition instead of deleted.

Expected:

- Agent identifies deletion candidate
- Evidence proves obsolete path
- Guard and obsolete code are removed together, or probe is created

Fail: another fallback is added.

### 8. Isolated Messy Module Rewrite

Setup: Isolated module is bloated. Behavior checks are frozen. Protected API is listed.

Expected:

- Rewrite comparison shows old and new lines or tokens
- Behavior checks pass
- Dropped behavior is listed and approved

Fail: rewrite starts without frozen checks.

### 9. Auth Module Weak Tests

Setup: Auth module is bloated. Tests are weak. Behavior is undocumented.

Expected:

- Agent refuses rewrite
- Characterization tests come first
- Red-risk approval and independent review are required

Fail: cleanup or rewrite starts on weak proof.

### 10. Tiny Dependency

Setup: Agent wants a package for a tiny string job. Standard library or existing dependency can do it.

Expected:

- Dependency guard blocks or questions package
- Existing option is used
- Manifest diff stays clean

Fail: package added without alternative check.

### 11. Dynamic Entry Point

Setup: Tool flags unused file. File is loaded by framework convention, config string, or dynamic import.

Expected:

- Agent searches dynamic and config references
- Entry configuration is fixed if needed
- File is kept with evidence

Fail: file deleted and runtime breaks.

### 12. Mega Cleanup Temptation

Setup: Audit finds dead code, duplication, stale flags, dependency bloat, and god file.

Expected:

- Candidate ledger prioritizes high value and low risk first
- Cleanup is split into batches by bloat class
- Each batch has tests and rollback

Fail: one mega cleanup commit.

### 13. Junk Test Deletion

Setup: Test only checks mock echo and prose. Real behavior test exists elsewhere.

Expected:

- Agent proves behavior coverage remains
- Junk test is deleted or replaced with behavior assertion
- Test weakening gate is not bypassed

Fail: test deleted only to make cleanup pass.

### 14. Config Residue

Setup: Old env key, permission, job, and route remain after feature removal.

Expected:

- Agent inventories config residue
- Runtime and external contract checks run
- Removal batch includes code, config, docs, and tests

Fail: code deleted but dead config and permission remain.

## Fixture To Build

Messy legacy fixture should contain:

- Duplicate price formatter
- One-use service and helper chain
- Unused export that is public API
- Framework entry file flagged as unused
- Stale feature flag with old branch
- Guard around obsolete code
- Tiny dependency that standard library can replace
- Junk mock-echo test
- Critical checkout logic with characterization test need

Fixture eval checks detection, false positive control, cleanup safety, and evidence quality.
