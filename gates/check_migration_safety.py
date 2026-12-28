#!/usr/bin/env python3
"""Migration safety gate."""

import argparse
import json
import re
import sys
from pathlib import Path

EXCLUDE_DIRS = {".git", "node_modules", "__pycache__", ".engineering-os", "evals"}
PATTERNS = [
    ("drop-table", "critical", re.compile(r"(?i)\bdrop\s+table\b")),
    ("drop-column", "critical", re.compile(r"(?i)\bdrop\s+column\b")),
    ("truncate", "critical", re.compile(r"(?i)\btruncate\b")),
    ("rename", "major", re.compile(r"(?i)\brename\s+(table|column|to)\b")),
    ("alter-type", "major", re.compile(r"(?i)\balter\s+column\b.*\btype\b")),
    ("not-null-no-default", "major", re.compile(r"(?i)add\s+column\b.*\bnot\s+null\b(?!.*\bdefault\b)")),
]


def is_migration(path):
    text = str(path).lower()
    return "migration" in text or path.suffix == ".sql"


def scan_project(project):
    project = Path(project)
    findings = []
    for path in project.rglob("*"):
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if not path.is_file() or not is_migration(path):
            continue
        rel = str(path.relative_to(project))
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        for number, line in enumerate(lines, 1):
            for kind, severity, pattern in PATTERNS:
                if pattern.search(line):
                    findings.append({"path": rel, "line": number, "type": kind, "severity": severity})
            if re.search(r"(?i)\bdelete\s+from\b", line) and not re.search(r"(?i)\bwhere\b", line):
                findings.append({"path": rel, "line": number, "type": "delete-without-where", "severity": "critical"})
    return findings


def approved(project):
    path = Path(project) / "migration-approval.md"
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8").lower()
    return "approved" in text and "recovery" in text and "rollback" in text


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check migration safety.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    findings = scan_project(project)
    is_approved = approved(project)
    result = {"ok": not findings or is_approved, "approved": is_approved, "findings": findings}
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    elif findings and not is_approved:
        print("Migration safety FAILED")
        for item in findings:
            print(f"- {item['path']}:{item['line']} {item['type']} ({item['severity']})")
        print("Add migration-approval.md with approved, recovery, and rollback proof, or use expand and contract.")
    else:
        print("Migration safety OK")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
