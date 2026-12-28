# Playbook: Existing Project Audit

## Trigger

User has an existing project and asks for audit, review, health check, security check, quality check, code bloat check, performance check, accessibility check, design check, database check, API check, or fixing plan.

## Default Mode

Read-only audit. Do not change app code.
For code bloat lane, use `skills/code-bloat-control/SKILL.md` in Audit mode.
For architecture lane, use `skills/architecture-boundaries/SKILL.md` in Audit mode.
For performance and accessibility lane, use `skills/performance-accessibility-gate/SKILL.md` in Audit mode.
For design lane, use `skills/design-system-gate/SKILL.md` in Audit mode.
For database and API lane, use `skills/database-api-evaluator/SKILL.md` in Audit mode.
For large repo, use `skills/token-cost-control/SKILL.md` before reading context.

## Steps

### B0 Safe Entry

- Check git status
- Record branch and commit
- Protect dirty files
- Confirm audit scope
- Confirm no production write access
- Set token budget and context plan

### B1 Inventory

- Stack and versions
- Stack pack selected
- Apps, services, workers, jobs
- Folder and module structure
- Real commands
- Environments
- External services
- Database and storage
- Auth and roles
- Payment and sensitive flows
- Tests, CI, deployment
- Documentation
- Protected surface: public exports, routes, CLI, jobs, webhooks, config, flags, framework entry files

### B2 Baseline

Measure current state before fixes:

- Build result
- Test result
- Type errors
- Lint errors
- Dependency risks
- Secret scan result
- Performance signals per critical route: LCP, CLS, TBT or INP proxy
- Bundle, image, and third-party weight per critical route
- Axe violations by impact and keyboard blocker check
- Design system score: tokens, components, states, responsive, focus, content
- Database and API score: ownership, auth access, constraints, indexes, pagination, idempotency, errors, observability
- Field data if available, reported separately from lab
- Source files, lines, and tokens if measured
- Duplicated lines percent
- Unused files, exports, dependencies
- Complexity hotspots
- Largest files and functions
- Git churn hotspots
- Stale flags, config residue, legacy paths
- Architecture boundary violations by rule
- Circular dependency count
- Debt counts by severity

Lines and tokens are size signals, not quality scores. Classify waste by bloat type.

### B3 Architecture Recovery

- Entry points
- Data flow
- Module boundaries
- Ownership map
- Public entry points
- Client and server boundary
- Shared code owner and direction
- Circular dependencies
- Duplicate implementations
- One-use abstraction and wrapper layers
- Risk hotspots
- Docs drift

### B4 Audit Lanes

- Product logic
- Security
- Database
- Backend and API
- Frontend
- Design system
- Code quality
- Architecture boundaries: deep imports, cycles, layer direction, shared dumping ground, client importing server-only code
- Performance and accessibility: Core Web Vitals, bundle and image weight, third-party scripts, axe violations, keyboard flow
- Code bloat: dead code, duplication, reuse failure, speculative abstraction, defensive bloat, legacy residue
- Dependencies
- Testing
- DevOps
- Observability
- Documentation
- Privacy and compliance readiness

### B5 Coverage Ledger

Report must state:

- What was checked
- Method used
- Tools used
- What was not checked
- Why it was not checked
- Blind spots
- Confidence

For bloat lane, state entry point confidence, runtime evidence, and public contract confidence.
For architecture lane, state intended architecture confidence, tool used, baseline location, and cycle check status.
For performance lane, state routes measured, device and network profile, lab or field source, and states tested for accessibility.
For design lane, state screens, breakpoints, states, and component inventory checked.
For database and API lane, state schema, endpoints, auth paths, migrations, and data volume checked.

### B6 Findings

Every finding needs:

- ID
- Title
- Severity
- Confidence
- Evidence
- Impact
- Blast radius
- Root cause
- Suggested fix
- Required test
- Effort
- Approval needed
- Status

Bloat candidates also go in `templates/code-bloat-ledger.md` with type, value, risk, proof needed, and decision.
Database and API findings also update `templates/database-api-scorecard.md` when that lane is in scope.
Tool output alone is not proof. Low confidence means probe or keep, not delete.

### B7 Remediation Waves

- Wave 0: Stop bleeding
- Wave 1: Safety net
- Wave 2: Critical logic
- Wave 3: Reliability
- Wave 4: Debt reduction, including code cleanup batches
- Wave 5: Modernization

Cleanup batches follow `playbooks/code-cleanup.md` after user approves scope.

## Done Proof

- Inventory report exists
- Baseline exists
- Coverage ledger exists
- Findings validate
- Debt ledger exists
- Bloat candidate ledger exists when bloat lane was in scope
- Architecture baseline exists when architecture lane was in scope
- Performance and accessibility baseline exists when that lane was in scope
- Design scorecard exists when design lane was in scope
- Database and API scorecard exists when data or API lane was in scope
- Remediation waves exist
- App code was not changed in audit mode
