# Playbook: New Project

## Trigger

User has an idea, empty repo, or wants a new website, app, API, or tool.

## Inputs

- Problem
- Users
- Business rules
- Constraints
- Integrations
- Data sensitivity
- Success metrics
- Non-goals

## Steps

1. Discover product and users.
2. Define domain model and business rules.
3. Design user flows.
4. Design API contracts.
5. Design database model.
6. Design auth and permission model.
7. Threat model sensitive flows.
8. Choose stack with decision record.
9. Bootstrap repo, commands, CI, templates, quality gates, and verify recipe.
10. Set bloat ratchet on day one: reuse rule, abstraction admission, diff budget, duplication and unused checks.
11. Build walking skeleton: smallest real end-to-end flow.
12. Build features in vertical slices.
13. Run simplify pass on every diff.
14. Verify each slice with tests and real artifact checks.
15. Independent review.
16. Evidence pack.

Use `skills/code-bloat-control/SKILL.md` in Write mode for every slice.

## Required Artifacts

- Product brief
- Domain model
- Architecture context diagram
- Container diagram
- API contracts
- Database model
- Threat model
- Decision records
- Verify recipe
- Quality gate config
- First walking skeleton

## Rules

- No generic layers before real need.
- No shared Utils dumping ground.
- No dependency without dependency guard.
- No flag or config key without owner and expiry.
- Reuse design system and project code before creating new component or helper.
- Generated files are regenerated, not hand copied.

## Stop Conditions

- Business rule unclear for money, auth, or permissions
- Stack choice has major cost or lock-in
- Data model affects billing or legal records
- External service requires production credentials
- Architecture adds layers with no current use

## Done Proof

- App runs
- Build passes
- Tests pass
- Main flow works in browser or API
- Quality gate and bloat ratchet configured
- Evidence pack validates
