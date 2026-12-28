#!/usr/bin/env python3
"""Unused export ratchet gate."""

import argparse
import json
import re
import sys
from pathlib import Path

EXCLUDE_DIRS = {".git", "node_modules", "__pycache__", ".next", "dist", "build", ".engineering-os", "evals"}
EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx"}
PROTECTED_STEMS = {"page", "layout", "route", "loading", "error", "index", "main", "manage", "middleware"}
JS_EXPORT = re.compile(r"export\s+(?:async\s+)?(?:function|const|let|var|class)\s+([A-Za-z_$][\w$]*)")
JS_EXPORT_LIST = re.compile(r"export\s*\{([^}]+)\}")
PY_DEF = re.compile(r"^(?:def|class)\s+([A-Za-z][\w]*)\s*[\(:]", re.M)


def source_files(project):
    files = []
    for path in project.rglob("*"):
        if any(part in EXCLUDE_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in EXTENSIONS:
            files.append(path)
    return files


def exports_in(path, text):
    names = []
    if path.suffix in {".js", ".jsx", ".ts", ".tsx"}:
        names.extend(JS_EXPORT.findall(text))
        for group in JS_EXPORT_LIST.findall(text):
            for item in group.split(","):
                name = item.strip().split(" as ")[-1].strip()
                if name and name != "default":
                    names.append(name)
    if path.suffix == ".py" and not path.name.startswith("test_"):
        names.extend(name for name in PY_DEF.findall(text) if not name.startswith("_"))
    return sorted(set(names))


def scan_project(project):
    project = Path(project)
    files = source_files(project)
    texts = {}
    for path in files:
        texts[path] = path.read_text(encoding="utf-8", errors="ignore")
    unused = []
    for path in files:
        if path.stem in PROTECTED_STEMS:
            continue
        rel = str(path.relative_to(project))
        for name in exports_in(path, texts[path]):
            used = False
            pattern = re.compile(r"\b" + re.escape(name) + r"\b")
            for other, text in texts.items():
                if other != path and pattern.search(text):
                    used = True
                    break
            if not used:
                unused.append(f"{rel}:{name}")
    return sorted(unused)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check unused export ratchet.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--write-baseline", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    unused = scan_project(project)
    baseline_path = project / "unused-exports-baseline.json"
    if args.write_baseline:
        baseline_path.write_text(json.dumps({"unused": unused}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    baseline = []
    if baseline_path.exists():
        baseline = json.loads(baseline_path.read_text(encoding="utf-8")).get("unused", [])
    new = sorted(set(unused) - set(baseline))
    result = {"ok": not new, "unused": unused, "new_unused": new, "baseline_count": len(baseline)}
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    elif new:
        print("Unused export gate FAILED")
        for item in new:
            print("- " + item)
    else:
        print(f"Unused export gate OK ({len(unused)} known, {len(baseline)} baseline)")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
