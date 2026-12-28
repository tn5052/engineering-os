#!/usr/bin/env python3
"""Debt ledger ratchet gate."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

OPEN_STATUSES = {"open", "planned", "in-progress", "blocked"}
SEVERITIES = ["critical", "major", "minor"]


def load_items(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return data.get("items", [])
    return data


def count_debt(items):
    counts = Counter()
    for item in items:
        status = str(item.get("status", "open")).lower()
        if status in OPEN_STATUSES:
            counts[str(item.get("severity", "minor")).lower()] += 1
    return {severity: counts.get(severity, 0) for severity in SEVERITIES}


def evaluate(counts, baseline):
    increases = {}
    for severity in SEVERITIES:
        if counts.get(severity, 0) > baseline.get(severity, 0):
            increases[severity] = {"baseline": baseline.get(severity, 0), "current": counts.get(severity, 0)}
    return {"ok": not increases, "counts": counts, "baseline": baseline, "increases": increases}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check debt ratchet.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--ledger", default="debt-ledger.json")
    parser.add_argument("--write-baseline", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    ledger_path = project / args.ledger
    if not ledger_path.exists():
        print(f"Missing debt ledger: {ledger_path}")
        return 1
    counts = count_debt(load_items(ledger_path))
    baseline_path = project / "debt-baseline.json"
    if args.write_baseline:
        baseline_path.write_text(json.dumps(counts, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    baseline = counts
    if baseline_path.exists():
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    result = evaluate(counts, baseline)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print("Debt counts: " + ", ".join(f"{key}={value}" for key, value in counts.items()))
        print("Debt ratchet " + ("OK" if result["ok"] else "FAILED"))
        for severity, item in result["increases"].items():
            print(f"- {severity}: {item['baseline']} -> {item['current']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
