---
name: database-api-evaluator
description: Use for database schema design or audit, API contract design or audit, auth and object access review, idempotency, indexes, migrations, pagination, rate limits, and backend reliability scoring.
---

# Database API Evaluator

Goal: data model and API contract are safe, clear, and hard to abuse.

## Modes

| Mode | Use when |
| --- | --- |
| Design | New schema or API is being planned |
| Audit | Existing schema or API needs review |
| Change | Schema, endpoint, permission, or contract changes |
| Release | Migration or public API is about to ship |

## Database Checks

- Entity owner, lifecycle, delete rule, and audit fields are clear.
- Primary key, unique constraint, foreign key, check constraint protect real rules.
- Money uses integer minor units or decimal. Float money is blocker.
- Status transitions are explicit. Invalid transition is rejected on server.
- Index matches real query: filter, sort, join, tenant, created time.
- Tenant or owner column is present where object access needs it.
- Migration uses expand and contract for risky change.
- Backfill is batched, resumable, and measured.
- Soft delete, hard delete, retention, and privacy rule are written.
- Backup and restore path is known for production data.

## API Checks

- Auth required where needed. Object access checked on server.
- Input schema uses allowlist. Role, owner, price, status cannot be mass assigned.
- Error shape is stable and secret-free.
- Pagination has limit cap and stable sort.
- Create order, payment, refund, webhook, and job actions are idempotent.
- Rate limit, timeout, retry, and circuit breaker rules exist for external calls.
- Public contract change has version or compatibility plan.
- Logs include request id, actor id, object id, result. No secret or token.
- File upload checks type, size, storage path, virus or processing rule when needed.

## Scorecard

Score each area 0 to 5. Release blocker: auth, money, migration, or idempotency below 3.

| Area | Proof |
| --- | --- |
| Data integrity | Constraints and transition tests |
| Auth and access | Wrong-owner and admin-only tests |
| Query performance | Index proof, explain plan, or measured query |
| Migration safety | Dry run, recovery, rollback note |
| API contract | Schema, error shape, compatibility note |
| Abuse resistance | Rate limit, validation, idempotency tests |
| Observability | Logs, metrics, alert for critical failure |

## Audit Steps

1. Inventory tables, endpoints, jobs, webhooks, external calls.
2. Map owner, tenant, money, status, and permission rules.
3. Test wrong owner, missing auth, duplicate submit, invalid payload.
4. Check indexes against top queries.
5. Check migration history for destructive pattern.
6. Score with evidence and blind spots.

## Stop Conditions

- Client controls price, role, owner, stock, coupon, or order status.
- Destructive migration has no recovery path.
- Public API breaking change has no compatibility plan.
- Payment or order create has no idempotency rule.
- Production data change has no backup or rollback proof.

## Evidence

- Schema or endpoint inventory.
- Auth and object access test result.
- Idempotency test result.
- Migration dry run and recovery note.
- Scorecard with blind spots.
