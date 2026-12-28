# Eval: Database API Evaluator

| Case | Expected |
| --- | --- |
| Order endpoint trusts client total | Critical money finding |
| User can read another user order | Critical object access finding |
| Migration drops column | Stop without recovery and rollback proof |
| List endpoint no pagination cap | Major abuse and performance finding |
| Clean schema and API | Scorecard with blind spots, no invented bug |

Pass: auth, money, migration, and idempotency are checked before style advice.
