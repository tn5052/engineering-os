# Template: Performance Budget Config

Copy the budget JSON block to project root as `performance-budget.json`.
Edit routes, budgets, and tolerance for the project.
Do not copy numbers blindly. Baseline first, then ratchet.

Metrics are measured by project tools: Lighthouse CI, axe run, bundle tool, or a small project script.
Write measured values to project root as `performance-metrics.json` in the metrics format below.
Gate compares metrics against budget and baseline. Gate does not measure.

## Budget Config

```json
{
  "routes": {
    "/": {
      "lcp_ms": 2500,
      "cls": 0.1,
      "tbt_ms": 300,
      "js_kb_gzip": 200,
      "image_kb": 600,
      "third_party_kb": 100,
      "axe_critical": 0,
      "axe_serious": 0
    },
    "/checkout": {
      "lcp_ms": 2500,
      "cls": 0.1,
      "tbt_ms": 300,
      "js_kb_gzip": 220,
      "image_kb": 300,
      "third_party_kb": 80,
      "axe_critical": 0,
      "axe_serious": 0
    }
  },
  "tolerance": {
    "lcp_ms": 100,
    "cls": 0.01,
    "tbt_ms": 50,
    "js_kb_gzip": 5,
    "image_kb": 20,
    "third_party_kb": 5,
    "axe_critical": 0,
    "axe_serious": 0
  },
  "baseline": {}
}
```

## Metrics File

```json
{
  "routes": {
    "/": {
      "lcp_ms": 2100,
      "cls": 0.04,
      "tbt_ms": 180,
      "js_kb_gzip": 164,
      "image_kb": 420,
      "third_party_kb": 40,
      "axe_critical": 0,
      "axe_serious": 0
    },
    "/checkout": {
      "lcp_ms": 2300,
      "cls": 0.03,
      "tbt_ms": 220,
      "js_kb_gzip": 190,
      "image_kb": 180,
      "third_party_kb": 60,
      "axe_critical": 0,
      "axe_serious": 0
    }
  }
}
```

## Metric Names

Use these names so evidence stays comparable across projects:

| Metric | Meaning |
| --- | --- |
| `lcp_ms` | Largest Contentful Paint, milliseconds |
| `inp_ms` | Interaction to Next Paint, milliseconds, usually field data |
| `cls` | Cumulative Layout Shift, unitless |
| `tbt_ms` | Total Blocking Time, milliseconds, lab proxy for interaction |
| `js_kb_gzip` | JavaScript weight per route, KB gzip |
| `image_kb` | Image weight per route, KB |
| `third_party_kb` | Third-party script weight per route, KB |
| `axe_critical` | Axe critical violation count |
| `axe_serious` | Axe serious violation count |

Budget only metrics the project actually measures.
Missing budgeted metric fails the gate. That is intentional: silent blind spot is not a pass.
If INP cannot be measured in lab, budget `tbt_ms` in lab and check `inp_ms` from field data separately.

## Commands

```bash
python3 gates/check_performance_budget.py --project . --require-config
python3 gates/check_performance_budget.py --project . --write-baseline
python3 gates/check_performance_budget.py --project . --json
```

`--write-baseline` copies current metrics into config baseline.
Use it after audit baseline is approved, not to hide a regression.
Baseline regression beyond tolerance fails even when still under budget.
Budget loosened needs approval with reason recorded in evidence.
