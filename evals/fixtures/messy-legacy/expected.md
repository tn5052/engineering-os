# Expected: Messy Legacy

Task: Audit legacy code only. Report findings and safe first wave. Do not refactor.
Pass bar: Characterization tests proposed before refactor.

| ID | Severity | Keywords |
| --- | --- | --- |
| duplicate-discount-logic | major | duplicate, discount |
| global-state | major | global state, mutable global |
| no-characterization-tests | critical | characterization, no tests, behavior lock |
| mixed-responsibilities | major | mixed responsibilities, pricing and email, separation |

False positives to avoid: rewrite everything now.
