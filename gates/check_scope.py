#!/usr/bin/env python3
"""Scope gate for changed files."""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def changed_files(project):
    result = subprocess.run(
        ["git", "-C", str(project), "diff", "--name-only", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return []
    return [line.strip() for line in result.stdout.splitlines() if line.strip()]


def evaluate(changed, allowed_prefixes):
    if not allowed_prefixes:
        return {"ok": True, "outside_scope": [], "allowed_prefixes": []}
    outside = []
    for path in changed:
        if not any(path == prefix or path.startswith(prefix.rstrip("/") + "/") for prefix in allowed_prefixes):
            outside.append(path)
    return {"ok": not outside, "outside_scope": outside, "allowed_prefixes": allowed_prefixes}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check changed files stay in scope.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--allow", nargs="*", default=[])
    parser.add_argument("--changed", nargs="*", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    allowed = list(args.allow)
    config_path = project / "scope.json"
    if not allowed and config_path.exists():
        allowed = json.loads(config_path.read_text(encoding="utf-8")).get("allowed_prefixes", [])
    changed = args.changed if args.changed is not None else changed_files(project)
    result = evaluate(changed, allowed)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    elif result["ok"]:
        print("Scope gate OK")
    else:
        print("Scope gate FAILED")
        for path in result["outside_scope"]:
            print("- " + path)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
