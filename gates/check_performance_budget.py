#!/usr/bin/env python3
"""Compare measured performance metrics against budget and baseline.

Config: performance-budget.json in project root.
Metrics: performance-metrics.json in project root.
Example: templates/performance-budget-config.md

This gate does not measure. Project tools measure: Lighthouse CI,
axe run, bundle tool, or a small project script. This gate decides
pass or fail from measured values. Missing route or missing budgeted
metric fails, because a silent blind spot is not a pass.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def evaluate(config: dict, metrics: dict):
    """Return (failures, warnings). Each item is a dict with a stable key."""
    failures = []
    warnings = []
    budget_routes = config.get("routes", {})
    tolerance = config.get("tolerance", {})
    baseline = config.get("baseline", {})
    metric_routes = metrics.get("routes", {})

    for route in sorted(metric_routes):
        if route not in budget_routes:
            warnings.append(
                {
                    "key": f"unbudgeted-route:{route}",
                    "kind": "unbudgeted-route",
                    "route": route,
                    "metric": "",
                    "value": None,
                    "limit": None,
                }
            )

    for route in sorted(budget_routes):
        budget = budget_routes[route]
        measured = metric_routes.get(route)
        if measured is None:
            failures.append(
                {
                    "key": f"missing-route:{route}",
                    "kind": "missing-route",
                    "route": route,
                    "metric": "",
                    "value": None,
                    "limit": None,
                }
            )
            continue
        baseline_route = baseline.get(route, {})
        for metric in sorted(budget):
            limit = budget[metric]
            if metric not in measured:
                failures.append(
                    {
                        "key": f"missing-metric:{route}:{metric}",
                        "kind": "missing-metric",
                        "route": route,
                        "metric": metric,
                        "value": None,
                        "limit": limit,
                    }
                )
                continue
            value = measured[metric]
            if not is_number(value) or not is_number(limit):
                failures.append(
                    {
                        "key": f"invalid-value:{route}:{metric}",
                        "kind": "invalid-value",
                        "route": route,
                        "metric": metric,
                        "value": value,
                        "limit": limit,
                    }
                )
                continue
            if value > limit:
                failures.append(
                    {
                        "key": f"over-budget:{route}:{metric}",
                        "kind": "over-budget",
                        "route": route,
                        "metric": metric,
                        "value": value,
                        "limit": limit,
                    }
                )
            baseline_value = baseline_route.get(metric)
            if is_number(baseline_value):
                allowed = baseline_value + tolerance.get(metric, 0)
                if value > allowed:
                    failures.append(
                        {
                            "key": f"regression:{route}:{metric}",
                            "kind": "regression",
                            "route": route,
                            "metric": metric,
                            "value": value,
                            "limit": allowed,
                        }
                    )
    return failures, warnings


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check performance and accessibility budget.")
    parser.add_argument("--project", default=".", help="Project root")
    parser.add_argument("--config", default=None, help="Budget config path")
    parser.add_argument("--metrics", default=None, help="Metrics file path")
    parser.add_argument("--require-config", action="store_true")
    parser.add_argument("--write-baseline", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    root = Path(args.project).resolve()
    config_path = Path(args.config).resolve() if args.config else root / "performance-budget.json"
    metrics_path = Path(args.metrics).resolve() if args.metrics else root / "performance-metrics.json"

    if not config_path.exists():
        message = f"Performance budget gate SKIPPED: no config at {config_path}"
        if args.require_config:
            print(message.replace("SKIPPED", "FAILED"))
            return 1
        print(message)
        return 0

    try:
        config = load_json(config_path)
    except Exception as exc:
        print(f"Performance budget gate FAILED: invalid config: {exc}")
        return 1

    if not metrics_path.exists():
        print(f"Performance budget gate FAILED: no metrics at {metrics_path}")
        print("Measure first with project tools, then run this gate.")
        return 1

    try:
        metrics = load_json(metrics_path)
    except Exception as exc:
        print(f"Performance budget gate FAILED: invalid metrics: {exc}")
        return 1

    if args.write_baseline:
        config["baseline"] = metrics.get("routes", {})
        config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        print(f"Performance baseline written: {len(config['baseline'])} route(s)")
        return 0

    failures, warnings = evaluate(config, metrics)

    if args.json:
        print(json.dumps({"failures": failures, "warnings": warnings}, indent=2))
    else:
        print("Performance budget gate report")
        print(f"- Budget routes: {len(config.get('routes', {}))}")
        print(f"- Failures: {len(failures)}")
        print(f"- Warnings: {len(warnings)}")
        for item in failures:
            print(f"- {item['key']} value={item['value']} limit={item['limit']}")
        for item in warnings:
            print(f"- warning {item['key']}")

    if failures:
        if not args.json:
            print("Performance budget gate FAILED")
        return 1
    if not args.json:
        print("Performance budget gate PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
