# Playbook: Existing Project Audit

## Trigger

User has an existing project and asks for audit, review, health check, security check, quality check, or fixing plan.

## Default Mode

Read-only audit. Do not change app code.

## Steps

### B0 Safe Entry

- Check git status
- Record branch and commit
- Protect dirty files
- Confirm audit scope
- Confirm no production write access

### B1 Inventory

- Stack and versions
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

### B2 Baseline

Measure current state before fixes:

- Build result
- Test result
- Type errors
- Lint errors
- Dependency risks
- Secret risks
- Performance signals
- Duplicate and dead code signals

### B3 Architecture Recovery

- Entry points
- Data flow
- Module boundaries
- Circular dependencies
- Duplicate implementations
- Risk hotspots
- Docs drift

### B4 Audit Lanes

- Product logic
- Security
- Database
- Backend
- Frontend
- Code quality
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

### B7 Remediation Waves

- Wave 0: Stop bleeding
- Wave 1: Safety net
- Wave 2: Critical logic
- Wave 3: Reliability
- Wave 4: Debt reduction
- Wave 5: Modernization

## Done Proof

- Inventory report exists
- Baseline exists
- Coverage ledger exists
- Findings validate
- Debt ledger exists
- Remediation waves exist
- App code was not changed in audit mode
