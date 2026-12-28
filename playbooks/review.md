# Playbook: Review

## Review Order

1. Design
2. Functionality
3. Complexity
4. Tests
5. Naming
6. Comments
7. Style and consistency
8. Documentation
9. Security
10. Blast radius
11. Evidence

## Rules

- Reviewer is independent from implementer when possible.
- Findings need file evidence.
- Separate blocking issues from suggestions.
- Check test weakening.
- Check scope creep.
- Check dependency changes.
- Check migration safety.
- Check permission and money logic on server.

## Output

```text
Verdict: approve / request changes / blocked
Blocking findings:
Suggestions:
Tests checked:
Evidence checked:
Residual risks:
```
