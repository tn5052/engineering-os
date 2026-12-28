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
11. Set architecture boundaries on day one: style decision, public entry points, cycle rule, feature internal rule, client and server rule, shared direction rule.
12. Set performance and accessibility budgets on day one: critical routes, device and network profile, bundle and image budget, axe and keyboard check.
13. Build walking skeleton: smallest real end-to-end flow.
14. Build features in vertical slices.
15. Run simplify pass on every diff.
16. Verify each slice with tests and real artifact checks.
17. Independent review.
18. Evidence pack.

Use `skills/code-bloat-control/SKILL.md` in Write mode for every slice.
Use `skills/architecture-boundaries/SKILL.md` in Setup mode before folder structure hardens.
Use `skills/performance-accessibility-gate/SKILL.md` in Setup mode before design system hardens.

## Required Artifacts

- Product brief
- Domain model
- Architecture context diagram
- Container diagram
- Architecture boundary config
- Performance budget config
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
- Cross-feature code goes through public entry point, not internals.
- Client code must not import database, secret, or server-only code.
- Semantic HTML and visible focus are design system rules from day one.
- No third-party script without owner, purpose, and weight budget.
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
- Quality gate, bloat ratchet, architecture boundary gate, and performance budget gate configured
- Evidence pack validates
