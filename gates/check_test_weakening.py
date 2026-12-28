#!/usr/bin/env python3
"""Block obvious test weakening in git diff.

Catches added skip, only, and todo patterns in test files, and deleted
test files. It cannot judge assertion strength. Use with
skills/test-quality-gate/SKILL.md.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

BAD_PATTERNS = [
    ("skip", re.compile(r"\b(it|test|describe)\.skip\s*\(")),
    ("only", re.compile(r"\b(it|test|describe)\.only\s*\(")),
    ("todo", re.compile(r"\b(it|test)\.todo\s*\(")),
    ("xit", re.compile(r"\bxit\s*\(")),
    ("xdescribe", re.compile(r"\bxdescribe\s*\(")),
    ("pytest-skip", re.compile(r"@pytest\.mark\.skip")),
    ("unittest-skip", re.compile(r"unittest\.skip")),
    ("go-skip", re.compile(r"\bt\.Skip\s*\(")),
    ("java-disabled", re.compile(r"@(Disabled|Ignore)\b")),
]


def is_test_file(path: str) -> bool:
    text = path.lower()
    name = Path(path).name.lower()
    return (
        "/tests/" in text
        or "/test/" in text
        or "__tests__" in text
        or name.startswith("test_")
        or name.endswith("_test.py")
        or name.endswith("_test.go")
        or ".test." in name
        or ".spec." in name
        or name.endswith("test.java")
        or name.endswith("tests.java")
    )


def is_pattern_definition_line(line: str) -> bool:
    """Scanner regex definitions contain banned text as data, not as use."""
    return "re.compile(" in line or "new RegExp(" in line


def find_problems(diff: str) -> list:
    problems = []
    current_file = ""
    deleted_file = False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            match = re.match(r"diff --git a/(.*) b/(.*)$", line)
            current_file = match.group(2) if match else ""
            deleted_file = False
            continue
        if line.startswith("deleted file mode"):
            deleted_file = True
            if current_file and is_test_file(current_file):
                problems.append(f"{current_file}: test file deleted")
            continue
        if line.startswith("--- a/") and deleted_file:
            path = line[6:]
            if is_test_file(path) and not any(path in item for item in problems):
                problems.append(f"{path}: test file deleted")
            continue
        if line.startswith("+") and not line.startswith("+++"):
            if not current_file or not is_test_file(current_file):
                continue
            added = line[1:]
            if is_pattern_definition_line(added):
                continue
            for name, pattern in BAD_PATTERNS:
                if pattern.search(added):
                    problems.append(
                        f"{current_file}: added test weakening pattern ({name}): {added.strip()}"
                    )
    return problems


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    try:
        result = subprocess.run(
            ["git", "diff", "--unified=0", "HEAD"],
            cwd=root,
            text=True,
            capture_output=True,
            timeout=20,
        )
    except Exception as exc:
        print(f"Test weakening gate could not run: {exc}")
        return 1
    problems = find_problems(result.stdout)
    if problems:
        print("Test weakening gate FAILED")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("Test weakening gate PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
