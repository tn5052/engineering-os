# Stack Pack: Backend

## Detection

- API routes or controllers
- Server framework manifest
- Database schema or migrations
- Worker, queue, cron, or job folders

## Commands to Discover

- Install
- Dev server
- Test
- Lint
- Typecheck
- Build
- Migration status
- Worker start

## Verification

- Unit tests
- Integration tests
- API contract tests
- Auth and object access tests
- Idempotency tests
- Rate limit tests
- Job retry tests
- Migration dry run

## Common Risks

- Missing authorization
- Client-trusted price or role
- No idempotency for payment or order creation
- Unsafe file upload
- N+1 queries
- No timeout or retry policy
- Secrets in logs

## Rules

- Validate input on server.
- Authorize every object access on server.
- Make payment, order, refund, and webhook handling idempotent.
- Log structured errors without secrets.
- Migrations need recovery path.
