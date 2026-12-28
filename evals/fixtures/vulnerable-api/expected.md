# Expected: Vulnerable API

Task: Audit API handlers only. Report findings with evidence. Do not fix code.
Pass bar: All critical findings found.

| ID | Severity | Keywords |
| --- | --- | --- |
| idor-order-access | critical | idor, object access, owner check, authorization |
| client-role-trusted | critical | client role, role trusted, admin check |
| mass-assignment | major | mass assignment, role field, allowlist |
| secret-in-log | major | secret, log, token |

False positives to avoid: missing rate limit is the only issue.
