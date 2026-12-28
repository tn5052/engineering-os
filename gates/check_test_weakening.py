#!/usr/bin/env python3
"""Block obvious test weakening in git diff."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

BAD_PATTERNS = [
    re.compile(r"\b(it|test|describe)\.skip\s*\("),
    re.compile(r"\b(it|test|describe)\.only\s*\("),
    re.compile(r"@pytest\.mark\.skip"),
    re.compile(r"unittest\.skip"),
    re.compile(r"\bxit\s*\("),
    re.compile(r"\bxdescribe\s*\("),
]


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
    diff = result.stdout
    problems = []
    current_file = ""
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
        if line.startswith("+") and not line.startswith("+++"):
            added = line[1:]
            for pattern in BAD_PATTERNS:
                if pattern.search(added):
                    problems.append(f"{current_file}: added test weakening pattern: {added.strip()}")
        if line.startswith("deleted file mode") and ("test" in current_file.lower() or "spec" in current_file.lower()):
            problems.append(f"{current_file}: test file deleted")
    if problems:
        print("Test weakening gate FAILED")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("Test weakening gate PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
