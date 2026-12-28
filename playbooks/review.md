# Playbook: Review

## Review Order

1. Design
2. Functionality
3. Scope and bloat
4. Complexity
5. Tests
6. Naming
7. Comments
8. Style and consistency
9. Documentation
10. Security
11. Blast radius
12. Evidence

Use `skills/code-bloat-control/SKILL.md` for scope and bloat checks.

## Rules

- Reviewer is independent from implementer when possible.
- Findings need file evidence.
- Separate blocking issues from suggestions.
- Check test weakening.
- Check scope creep and unrequested refactor, docs, or cleanup.
- Check reuse failure and semantic duplication.
- Check one-use abstraction, wrapper layers, and speculative config or flags.
- Check defensive guards and silent fallbacks.
- Check dead code added and old code left behind.
- Check dependency changes.
- Check migration safety.
- Check permission and money logic on server.
- Check diff budget. Oversized diff needs split or file-by-file justification.

## Bloat Review Questions

- What can be deleted with same behavior?
- What existing code should have been reused?
- Which abstraction has one use?
- Which guard protects impossible state?
- Which file changed without need?
- Did old code get wrapped instead of deleted?
- Did new export, flag, config, or dependency appear without owner?

## Output

```text
Verdict: approve / request changes / blocked
Blocking findings:
Bloat findings:
Suggestions:
Tests checked:
Evidence checked:
Residual risks:
```
