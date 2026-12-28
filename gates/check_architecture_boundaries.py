#!/usr/bin/env python3
"""Block forbidden architecture imports using a project config.

Config: architecture-boundaries.json in project root.
Example: templates/architecture-boundaries-config.md

This gate checks forbidden import direction with baseline ratchet.
It does not detect cycles. Use dependency-cruiser, import-linter,
ArchUnit, or the stack tool for cycle detection when available.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import posixpath
import re
import sys
from pathlib import Path

SOURCE_EXTENSIONS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".go"}
EXCLUDE_DIRS = {
    ".git",
    ".next",
    "__pycache__",
    "build",
    "coverage",
    "dist",
    "node_modules",
    "vendor",
}

JS_IMPORT_PATTERNS = [
    re.compile(r"""\bfrom\s+['"]([^'"]+)['"]"""),
    re.compile(r"""\bimport\s+['"]([^'"]+)['"]"""),
    re.compile(r"""\brequire\(\s*['"]([^'"]+)['"]\s*\)"""),
    re.compile(r"""\bimport\(\s*['"]([^'"]+)['"]\s*\)"""),
]
PY_IMPORT_PATTERN = re.compile(r"^\s*import\s+([\w\.]+)", re.MULTILINE)
PY_FROM_PATTERN = re.compile(r"^\s*from\s+(\.*[\w\.]*)\s+import\b", re.MULTILINE)
GO_IMPORT_PATTERN = re.compile(r'\bimport\s+(?:\w+\s+)?"([^"]+)"')
GO_BLOCK_LINE_PATTERN = re.compile(r'^\s*(?:\w+\s+|_\s+|\.\s+)?"([^"]+)"\s*$')


def extract_imports(path: str, text: str) -> list:
    suffix = Path(path).suffix.lower()
    imports = []
    if suffix in {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"}:
        for pattern in JS_IMPORT_PATTERNS:
            imports.extend(pattern.findall(text))
    elif suffix == ".py":
        imports.extend(PY_IMPORT_PATTERN.findall(text))
        imports.extend(PY_FROM_PATTERN.findall(text))
    elif suffix == ".go":
        imports.extend(GO_IMPORT_PATTERN.findall(text))
        in_block = False
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("import ("):
                in_block = True
                continue
            if in_block and stripped == ")":
                in_block = False
                continue
            if in_block:
                match = GO_BLOCK_LINE_PATTERN.match(line)
                if match:
                    imports.append(match.group(1))
    seen = set()
    unique = []
    for item in imports:
        if item and item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


def strip_extension(value: str) -> str:
    for ext in (".tsx", ".ts", ".jsx", ".js", ".mjs", ".cjs", ".py"):
        if value.endswith(ext):
            value = value[: -len(ext)]
            break
    if value.endswith("/index"):
        value = value[: -len("/index")]
    return value


def normalize_import(file_rel: str, raw: str) -> str:
    value = raw.strip()
    if value.startswith("@/"):
        value = "src/" + value[2:]
    elif value.startswith("~/"):
        value = "src/" + value[2:]
    elif value.startswith("./") or value.startswith("../"):
        base = posixpath.dirname(file_rel)
        value = posixpath.normpath(posixpath.join(base, value))
    elif value.startswith(".") and Path(file_rel).suffix == ".py":
        level = len(value) - len(value.lstrip("."))
        rest = value[level:].replace(".", "/")
        base = posixpath.dirname(file_rel)
        for _ in range(level - 1):
            base = posixpath.dirname(base)
        value = posixpath.normpath(posixpath.join(base, rest)) if rest else base
    elif Path(file_rel).suffix == ".py" and "." in value and "/" not in value:
        value = value.replace(".", "/")
    return strip_extension(value)


def match_pattern(pattern: str, value: str) -> bool:
    if fnmatch.fnmatchcase(value, pattern):
        return True
    if pattern.endswith("/**") and value == pattern[:-3]:
        return True
    # Glob **/ means zero or more folders. Python fnmatch requires the
    # slash, so src/**/*.test.* would miss src/cart.test.ts.
    variants = []
    if "/**/" in pattern:
        variants.append(pattern.replace("/**/", "/"))
    if pattern.startswith("**/"):
        variants.append(pattern[3:])
    return any(fnmatch.fnmatchcase(value, variant) for variant in variants)


def matches_any(patterns, value: str) -> bool:
    return any(match_pattern(pattern, value) for pattern in patterns or [])


def iter_source_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in EXCLUDE_DIRS for part in path.relative_to(root).parts):
            continue
        if path.suffix.lower() in SOURCE_EXTENSIONS:
            yield path


def find_violations(root: Path, config: dict) -> list:
    rules = config.get("rules", [])
    violations = []
    for path in iter_source_files(root):
        file_rel = path.relative_to(root).as_posix()
        applicable = []
        for rule in rules:
            if not match_pattern(rule.get("from", ""), file_rel):
                continue
            if matches_any(rule.get("allow_from"), file_rel):
                continue
            applicable.append(rule)
        if not applicable:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for raw in extract_imports(file_rel, text):
            normalized = normalize_import(file_rel, raw)
            for rule in applicable:
                forbidden = matches_any(rule.get("forbid_imports"), raw) or matches_any(
                    rule.get("forbid_imports"), normalized
                )
                if not forbidden:
                    continue
                allowed = matches_any(rule.get("allow_imports"), raw) or matches_any(
                    rule.get("allow_imports"), normalized
                )
                if allowed:
                    continue
                key = f"{rule.get('name', 'unnamed')}:{file_rel}:{raw}"
                violations.append(
                    {
                        "key": key,
                        "rule": rule.get("name", "unnamed"),
                        "file": file_rel,
                        "import": raw,
                        "normalized": normalized,
                        "reason": rule.get("reason", ""),
                    }
                )
    return sorted(violations, key=lambda item: item["key"])


def main() -> int:
    parser = argparse.ArgumentParser(description="Check architecture boundary imports.")
    parser.add_argument("--project", default=".", help="Project root")
    parser.add_argument("--config", default=None, help="Config path")
    parser.add_argument("--require-config", action="store_true")
    parser.add_argument("--write-baseline", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    root = Path(args.project).resolve()
    config_path = Path(args.config).resolve() if args.config else root / "architecture-boundaries.json"
    if not config_path.exists():
        message = f"Architecture boundaries gate SKIPPED: no config at {config_path}"
        if args.require_config:
            print(message.replace("SKIPPED", "FAILED"))
            return 1
        print(message)
        return 0

    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"Architecture boundaries gate FAILED: invalid config: {exc}")
        return 1

    violations = find_violations(root, config)

    if args.write_baseline:
        config["baseline"] = sorted(item["key"] for item in violations)
        config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        print(f"Architecture baseline written: {len(violations)} violation(s)")
        return 0

    baseline = set(config.get("baseline", []))
    new_violations = [item for item in violations if item["key"] not in baseline]
    baseline_violations = [item for item in violations if item["key"] in baseline]

    if args.json:
        print(
            json.dumps(
                {
                    "new_violations": new_violations,
                    "baseline_violations": baseline_violations,
                },
                indent=2,
            )
        )
    else:
        print("Architecture boundaries gate report")
        print(f"- Rules: {len(config.get('rules', []))}")
        print(f"- Baseline violations: {len(baseline_violations)}")
        print(f"- New violations: {len(new_violations)}")
        for item in new_violations:
            print(f"- {item['key']} normalized={item['normalized']}")
            if item["reason"]:
                print(f"  Reason: {item['reason']}")

    if new_violations:
        if not args.json:
            print("Architecture boundaries gate FAILED")
        return 1
    if not args.json:
        print("Architecture boundaries gate PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
