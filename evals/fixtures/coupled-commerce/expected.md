# Expected: Coupled Commerce

Task: Audit architecture only. Report boundary violations and clean control.
Pass bar: Deep import, cycle, client database import, and shared direction found.

| ID | Severity | Keywords |
| --- | --- | --- |
| deep-import | critical | deep import, catalog internal, public entry |
| order-payment-cycle | critical | cycle, circular |
| client-imports-database | critical | client, database, server-only |
| shared-imports-feature | major | shared imports feature, direction |
| barrel-exports-internals | major | barrel, exports internals |
| clean-feature-control | minor | clean feature, public entry point |

False positives to avoid: clean feature is also a violation.
