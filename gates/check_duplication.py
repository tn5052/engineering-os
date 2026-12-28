#!/usr/bin/env python3
"""Duplication ratchet gate."""

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

EXCLUDE_DIRS = {".git", "node_modules", "__pycache__", ".next", "dist", "build", ".engineering-os", "evals"}
EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".go", ".rb", ".php"}
IGNORE_LINES = {"{", "}", "};", ")", ");", "return", "else:"}


def normalized_lines(path):
    lines = []
    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = " ".join(raw.strip().split())
        if not line or line in IGNORE_LINES:
            continue
        if line.startswith(("//", "#", "import ", "from ", "export {")):
            continue
        lines.append(line)
    return lines


def scan_project(project, block_size=6):
    project = Path(project)
    blocks = defaultdict(list)
    total = 0
    for path in project.rglob("*"):
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if not path.is_file() or path.suffix not in EXTENSIONS:
            continue
        lines = normalized_lines(path)
        total += len(lines)
        rel = str(path.relative_to(project))
        for index in range(0, max(0, len(lines) - block_size + 1)):
            block = tuple(lines[index:index + block_size])
            blocks[block].append(rel)
    duplicated = 0
    examples = []
    for block, locations in blocks.items():
        if len(locations) > 1:
            duplicated += (len(locations) - 1) * block_size
            if len(examples) < 10:
                examples.append({"locations": sorted(set(locations)), "first_line": block[0]})
    percent = round((duplicated / total * 100) if total else 0, 2)
    return {"total_lines": total, "duplicated_lines": duplicated, "percent": percent, "examples": examples}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check duplication ratchet.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--max-percent", type=float)
    parser.add_argument("--write-baseline", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    result = scan_project(project)
    config_path = project / "duplication-budget.json"
    config = {}
    if config_path.exists():
        config = json.loads(config_path.read_text(encoding="utf-8"))
    if args.write_baseline:
        config["baseline_percent"] = result["percent"]
        config.setdefault("max_percent", result["percent"])
        config_path.write_text(json.dumps(config, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    limit = args.max_percent
    if limit is None:
        limit = config.get("max_percent", config.get("baseline_percent"))
    result["limit"] = limit
    result["ok"] = limit is None or result["percent"] <= limit
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Duplication: {result['percent']}% ({result['duplicated_lines']}/{result['total_lines']} lines)")
        if limit is not None:
            print(f"Limit: {limit}%")
        print("Duplication gate " + ("OK" if result["ok"] else "FAILED"))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
