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
9. Bootstrap repo, commands, CI, templates, and verify recipe.
10. Build walking skeleton: smallest real end-to-end flow.
11. Build features in vertical slices.
12. Verify each slice with tests and real artifact checks.
13. Independent review.
14. Evidence pack.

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
- First walking skeleton

## Stop Conditions

- Business rule unclear for money, auth, or permissions
- Stack choice has major cost or lock-in
- Data model affects billing or legal records
- External service requires production credentials

## Done Proof

- App runs
- Build passes
- Tests pass
- Main flow works in browser or API
- Evidence pack validates
