#!/usr/bin/env python3
"""Static UI/UX, design-token, and accessibility gate.

Checks component files for non-semantic clickable elements, removed focus
outlines, images missing alt text, hardcoded colors outside token/theme files,
and duplicate UI primitive filenames. Stdlib-only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import defaultdict
from pathlib import Path

IGNORE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "node_modules",
    ".next",
    "dist",
    "build",
    "coverage",
    "__pycache__",
    ".venv",
    "venv",
    ".engineering-os",
    ".evidence",
    "tests",
    "test",
    "__tests__",
}

UI_EXTENSIONS = {".tsx", ".jsx", ".html", ".vue", ".svelte", ".css", ".scss"}
TOKEN_FILE_RE = re.compile(r"(tokens?|theme|tailwind\.config|globals?\.css|variables?)", re.I)
PRIMITIVE_NAMES = {"button", "modal", "dialog", "input"}

DIV_CLICK_RE = re.compile(r"<(?:div|span)\b[^>]*\b(?:onClick|@click)\s*=", re.I)
ROLE_RE = re.compile(r"\brole\s*=", re.I)
OUTLINE_NONE_RE = re.compile(r"(?:outline\s*:\s*(?:none|0)\b|\boutline-none\b)", re.I)
FOCUS_SAFE_RE = re.compile(r"(?:focus-visible|ring-)", re.I)
IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.I)
ALT_ATTR_RE = re.compile(r"\balt\s*=", re.I)
HARDCODED_COLOR_RE = re.compile(r"(?:#[0-9a-fA-F]{3,8}\b|\brgba?\s*\()")


def is_ignored_path(rel_parts: tuple[str, ...]) -> bool:
    if any(part in IGNORE_DIRS for part in rel_parts):
        return True
    if len(rel_parts) >= 2 and rel_parts[0] == "evals" and rel_parts[1] == "fixtures":
        return True
    return False


def is_scanner_line(line: str) -> bool:
    return "re.compile(" in line or "new RegExp(" in line


def iter_ui_files(project: Path):
    for current, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for name in files:
            path = Path(current) / name
            try:
                rel = path.relative_to(project)
            except ValueError:
                continue
            if is_ignored_path(rel.parts):
                continue
            if path.suffix.lower() in UI_EXTENSIONS:
                yield path, rel.as_posix()


def scan_project(project: Path, mode: str = "block") -> dict:
    project = project.expanduser().resolve()
    findings: list[dict] = []
    primitive_locations: dict[str, set[str]] = defaultdict(set)
    files_scanned = 0
    self_path = Path(__file__).resolve()

    for path, rel_str in iter_ui_files(project):
        if path.resolve() == self_path:
            continue
        files_scanned += 1
        stem_lower = path.stem.lower()
        if stem_lower in PRIMITIVE_NAMES and path.suffix.lower() in {".tsx", ".jsx", ".vue", ".svelte"}:
            primitive_locations[stem_lower].add(str(path.parent.relative_to(project)))

        is_token_file = bool(TOKEN_FILE_RE.search(path.name))
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        for lineno, line in enumerate(text.splitlines(), start=1):
            if is_scanner_line(line):
                continue
            if DIV_CLICK_RE.search(line) and not ROLE_RE.search(line):
                findings.append(
                    {
                        "rule": "div-or-span-onclick",
                        "severity": "critical",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Non-semantic clickable div/span without role; use <button> or <a>.",
                    }
                )
            if OUTLINE_NONE_RE.search(line) and not FOCUS_SAFE_RE.search(line):
                findings.append(
                    {
                        "rule": "outline-removed-without-focus",
                        "severity": "critical",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Focus outline removed without focus-visible or ring replacement.",
                    }
                )
            for match in IMG_TAG_RE.finditer(line):
                if not ALT_ATTR_RE.search(match.group(0)):
                    findings.append(
                        {
                            "rule": "img-missing-alt",
                            "severity": "critical",
                            "file": rel_str,
                            "line": lineno,
                            "message": "<img> tag missing alt attribute.",
                        }
                    )
            if not is_token_file and "--" not in line and HARDCODED_COLOR_RE.search(line):
                stripped = line.strip()
                if not stripped.startswith(("//", "/*", "*")):
                    findings.append(
                        {
                            "rule": "hardcoded-color",
                            "severity": "warn",
                            "file": rel_str,
                            "line": lineno,
                            "message": "Hardcoded color outside token/theme file; use design tokens.",
                        }
                    )

    for name, dirs in sorted(primitive_locations.items()):
        if len(dirs) > 1:
            findings.append(
                {
                    "rule": "duplicate-ui-primitive",
                    "severity": "warn",
                    "file": ", ".join(sorted(dirs)),
                    "line": 0,
                    "message": f"Duplicate UI primitive '{name}' found in {len(dirs)} directories.",
                }
            )

    critical = sum(1 for item in findings if item["severity"] == "critical")
    warn = sum(1 for item in findings if item["severity"] == "warn")
    ok = critical == 0 if mode == "block" else True
    return {
        "ok": ok,
        "mode": mode,
        "files_scanned": files_scanned,
        "counts": {"critical": critical, "warn": warn},
        "findings": findings,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Static UI/UX and accessibility gate.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--mode", choices=["warn", "block"], default="block")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = scan_project(Path(args.project), mode=args.mode)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        status = "OK" if result["ok"] else "FAILED"
        print(
            f"UI quality gate {status} (mode={result['mode']}, "
            f"files={result['files_scanned']}, critical={result['counts']['critical']}, warn={result['counts']['warn']})"
        )
        for item in result["findings"][:20]:
            loc = f"{item['file']}:{item['line']}" if item["line"] else item["file"]
            print(f"- [{item['severity']}] {loc} {item['rule']}: {item['message']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
