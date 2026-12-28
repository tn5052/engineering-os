# Playbook: Code Cleanup

## Trigger

User asks to reduce code, remove bloat, clean AI-generated code, delete dead code, remove duplication, simplify over-engineered code, audit code size, or decide whether a module should be rewritten.

Use `skills/code-bloat-control/SKILL.md`.

## Mode Choice

| User intent | Mode | Code writes |
| --- | --- | --- |
| How much waste is here | Audit | No |
| Clean this module or repo | Audit first, then Cleanup batches | After scope approval |
| Remove this known dead code | Cleanup | Yes, small batch |
| Rewrite this messy module | Rewrite decision first | Only after approval |
| Write feature with less code | Feature playbook plus Write mode | Yes, scoped |

Audit does not become cleanup without explicit scope change.

## Steps

### 1. Safe Entry

- Check git status, branch, and commit.
- Protect dirty files.
- Confirm scope: repo, module, feature, or diff.
- Confirm protected surface and red-risk areas.
- Classify green, yellow, or red risk.

### 2. Baseline

Record:

- Source files, lines, and tokens if measured
- Dependencies
- Duplication percent
- Unused files, exports, dependencies
- Complexity and churn hotspots
- Largest files and functions
- Build, lint, typecheck, test result
- Runtime evidence where available
- Blind spots

### 3. Candidate Ledger

Use `templates/code-bloat-ledger.md`.

Each candidate gets type, evidence, confidence, value, risk, proof needed, and decision.
Tool output alone is not proof.

### 4. Approval Gate

Approval is required when:

- Scope is whole repo cleanup
- Public API or contract may change
- Dependency removal affects build or runtime
- Flag or legacy path removal affects users
- Auth, payment, order, stock, permission, migration, or data is touched
- Rewrite is proposed
- Behavior will be dropped

### 5. Freeze Behavior

- Run existing tests.
- Add characterization tests for risky behavior.
- Golden master large stable output.
- List protected routes, exports, jobs, config, and contracts.
- Record rollback.

### 6. Cleanup Batches

One batch equals one bloat class and one rollback unit.

Order:

1. Unused imports, variables, comments, debug logs
2. Unused files and exports with graph proof
3. Duplicates with same reason to change
4. One-use abstraction inline
5. Wrapper collapse
6. Extra guards inside trusted boundary
7. Stale flags, config, and legacy paths with runtime proof
8. Dependency removal
9. Hotspot structural split
10. Rewrite decision

After each batch:

- Run targeted tests
- Run protected surface check
- Re-run finding tool
- Record before and after metrics
- Independent review for yellow or red risk
- Update ledger and debt baseline

### 7. Rewrite Decision

Rewrite only when module is isolated, behavior is frozen, old and new can be compared, and dropped behavior is approved.
Weak tests plus red-risk behavior means characterization first, not rewrite.

### 8. Ratchet

Lock the improved baseline:

- New unused file or export blocks without reason
- New duplication must stay under project threshold
- New abstraction needs admission test
- New flag or config needs owner and expiry
- Kept debt needs owner, reason, and expiry

## Stop Conditions

Stop and report when:

- Entry points cannot be identified
- Dynamic or external use cannot be ruled out
- Tests cannot prove protected behavior
- Cleanup scope keeps expanding
- Deletion would change public contract without approval
- Baseline tools disagree and evidence is low confidence
- Rollback is unclear for red-risk change

## Done Proof

- Baseline exists
- Candidate ledger exists
- Each cleanup batch has evidence
- Tests pass after each batch
- Protected surface check passes
- Metrics improved or exception is approved
- Debt ledger and ratchet updated
- Residual risks recorded
- Evidence pack validates
