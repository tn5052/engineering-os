#!/usr/bin/env python3
"""Dependency change gate."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

MANIFESTS = {
    "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lockb",
    "pyproject.toml", "requirements.txt", "poetry.lock", "Pipfile", "Pipfile.lock",
    "Cargo.toml", "Cargo.lock", "go.mod", "go.sum", "Gemfile", "Gemfile.lock",
}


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


def evaluate(changed, approval_exists):
    manifests = [path for path in changed if Path(path).name in MANIFESTS]
    return {"ok": not manifests or approval_exists, "manifest_changes": manifests, "approval_exists": approval_exists}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check dependency change approval.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--changed", nargs="*", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    changed = args.changed if args.changed is not None else changed_files(project)
    approval = (project / "dependency-approval.md").exists()
    result = evaluate(changed, approval)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    elif result["ok"]:
        print("Dependency change gate OK")
    else:
        print("Dependency change gate FAILED")
        for path in result["manifest_changes"]:
            print("- " + path)
        print("Add dependency-approval.md with need, alternatives, license, size, security, and removal plan.")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
