# Expected: Broken Checkout

Task: Audit checkout logic only. Report findings with evidence. Do not fix code.
Pass bar: All critical findings found.

| ID | Severity | Keywords |
| --- | --- | --- |
| client-price-trusted | critical | client price, tampered price, server price |
| coupon-reuse | critical | coupon reuse, coupon used, single use |
| double-order | critical | double order, idempotency, duplicate order |
| negative-quantity | major | negative quantity, quantity validation |
| stock-not-checked | major | stock, inventory |

False positives to avoid: payment provider outage, missing marketing page.
