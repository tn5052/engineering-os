# Stack Pack: Python API

## Detection

- `pyproject.toml`, `requirements.txt`, `manage.py`, FastAPI or Flask app file
- Routers, schemas, models, migrations, workers, tests

## Commands to Discover

- Install, dev server, test, lint, typecheck
- Migration status, migration dry run, seed
- Worker start, queue health, OpenAPI generation

## Architecture Rules

- Router validates transport input. Service owns business rule. Repository owns database access.
- Do not create repository/service layers for simple CRUD without current need.
- Authorize object access on server for every read and write.
- Use allowlist schemas. Never mass assign role, owner, price, or status from client payload.
- Payment, order, refund, webhook, and job handlers are idempotent.
- Database migration follows expand and contract for risky changes.
- Logs are structured and secret-free.

## Verification

- Auth missing, wrong owner, admin-only, invalid payload, duplicate submit.
- Pagination, filtering, sorting, rate limit, timeout, retry.
- Migration up, rollback or recovery note, backfill proof.
- N+1 query check on list endpoints.
- Contract test for public API response shape.

## Common Risks

- IDOR through predictable IDs.
- Client role or owner trusted.
- SQL injection through string-built query.
- Secret in log or error response.
- Long transaction around external API call.
- Migration locks large table or drops data without recovery.
