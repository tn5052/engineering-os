#!/usr/bin/env python3
"""Token budget gate. Estimates tokens as chars divided by four."""

import argparse
import json
import math
import sys
from pathlib import Path

EXCLUDE_DIRS = {".git", "node_modules", "__pycache__", ".next", "dist", "build", ".engineering-os"}
TEXT_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".md", ".json", ".yml", ".yaml", ".toml", ".txt", ".html", ".css"}


def estimate_tokens(text):
    return math.ceil(len(text) / 4)


def scan_files(paths):
    rows = []
    total = 0
    for path in paths:
        text = Path(path).read_text(encoding="utf-8", errors="ignore")
        tokens = estimate_tokens(text)
        total += tokens
        rows.append({"path": str(path), "tokens": tokens, "chars": len(text)})
    return {"total_tokens": total, "files": sorted(rows, key=lambda row: row["tokens"], reverse=True)}


def project_files(project):
    files = []
    for path in Path(project).rglob("*"):
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in TEXT_EXTENSIONS:
            files.append(path)
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check token budget.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--files", nargs="*", default=[])
    parser.add_argument("--max-tokens", type=int)
    parser.add_argument("--warn-tokens", type=int)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    config = {}
    config_path = project / "token-budget.json"
    if config_path.exists():
        config = json.loads(config_path.read_text(encoding="utf-8"))
    max_tokens = args.max_tokens or config.get("max_tokens")
    warn_tokens = args.warn_tokens or config.get("warn_tokens")
    paths = [Path(item) for item in args.files] or project_files(project)
    result = scan_files(paths)
    result["max_tokens"] = max_tokens
    result["warn_tokens"] = warn_tokens
    result["ok"] = max_tokens is None or result["total_tokens"] <= max_tokens
    result["warning"] = warn_tokens is not None and result["total_tokens"] > warn_tokens
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Estimated tokens: {result['total_tokens']}")
        if max_tokens:
            print(f"Max tokens: {max_tokens}")
        if result["warning"]:
            print("Warning: token budget warning level crossed.")
        print("Token budget " + ("OK" if result["ok"] else "FAILED"))
        for row in result["files"][:10]:
            print(f"- {row['path']}: {row['tokens']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
