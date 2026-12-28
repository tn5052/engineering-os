#!/usr/bin/env python3
"""Scan project files for likely secrets."""

import argparse
import json
import re
import sys
from pathlib import Path

EXCLUDE_DIRS = {".git", "node_modules", "__pycache__", ".next", "dist", "build", ".engineering-os"}
TEXT_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".json", ".md", ".yml", ".yaml", ".toml", ".env", ".txt", ".sh"}
PATTERNS = [
    ("private-key", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{30,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("generic-secret", re.compile(r"(?i)\b(api[_-]?key|secret|token|password)\b\s*[:=]\s*['\"][^'\"\s]{12,}['\"]")),
]
PLACEHOLDERS = ("example", "placeholder", "changeme", "your_", "xxxx", "test", "fixture", "redacted")


def iter_files(project):
    for path in project.rglob("*"):
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if path.is_file() and (path.suffix in TEXT_EXTENSIONS or path.name.startswith(".env")):
            yield path


def load_allowlist(project):
    path = project / ".secrets-allowlist"
    if not path.exists():
        return set()
    return {line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")}


def scan_project(project):
    project = Path(project)
    allowlist = load_allowlist(project)
    findings = []
    for path in iter_files(project):
        rel = str(path.relative_to(project))
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        for number, line in enumerate(lines, 1):
            lower = line.lower()
            if any(word in lower for word in PLACEHOLDERS):
                continue
            for kind, pattern in PATTERNS:
                if pattern.search(line):
                    key = f"{rel}:{number}"
                    if key in allowlist or rel in allowlist:
                        continue
                    findings.append({"path": rel, "line": number, "type": kind})
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scan for likely secrets.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    findings = scan_project(Path(args.project))
    if args.json:
        print(json.dumps({"ok": not findings, "findings": findings}, indent=2, sort_keys=True))
    elif findings:
        print("Secret scan FAILED")
        for item in findings:
            print(f"- {item['path']}:{item['line']} {item['type']}")
    else:
        print("Secret scan OK")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
