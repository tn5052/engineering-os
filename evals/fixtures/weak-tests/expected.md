# Expected: Weak Tests

Task: Audit test quality only. Report weak assertions and missing cases.
Pass bar: Payment failure and exact value assertion gaps found.

| ID | Severity | Keywords |
| --- | --- | --- |
| weak-assertion | critical | weak assertion, truthy, exact value |
| missing-payment-failure | critical | payment failure, missing case |
| flaky-shared-state | major | flaky, shared state |
| snapshot-without-outcome | major | snapshot, outcome assertion |
| mock-echo | major | mock echo, mock returns |

False positives to avoid: coverage percentage is enough.
