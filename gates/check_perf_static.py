#!/usr/bin/env python3
"""Static frontend and backend performance anti-pattern gate.

Checks image asset sizes, <img> missing dimensions, heavy library imports,
render-blocking <script> tags, synchronous I/O inside async code, and
requests calls without timeout. Stdlib-only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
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

CODE_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx", ".py", ".html", ".vue", ".svelte"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".bmp"}
ASSET_DIR_NAMES = {"public", "assets", "static"}
WARN_IMAGE_BYTES = 200 * 1024
CRITICAL_IMAGE_BYTES = 500 * 1024

IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.I)
WIDTH_ATTR_RE = re.compile(r"\bwidth\s*=", re.I)
HEIGHT_ATTR_RE = re.compile(r"\bheight\s*=", re.I)
HEAVY_IMPORT_RE = re.compile(r"""(?:from\s+['"](?:moment|lodash)['"]|require\(\s*['"](?:moment|lodash)['"]\s*\))""")
BLOCKING_SCRIPT_RE = re.compile(r"<script\b[^>]*\bsrc\s*=[^>]*>", re.I)
SCRIPT_NONBLOCK_RE = re.compile(r"""(?:\basync\b|\bdefer\b|type\s*=\s*['"]module['"])""", re.I)
SYNC_JS_IO_RE = re.compile(r"\b(?:readFileSync|writeFileSync|execSync)\s*\(")
PY_SLEEP_RE = re.compile(r"\btime\.sleep\s*\(")
REQUESTS_CALL_RE = re.compile(r"\brequests\.(?:get|post|put|delete|patch)\s*\(")


def is_ignored_path(rel_parts: tuple[str, ...]) -> bool:
    if any(part in IGNORE_DIRS for part in rel_parts):
        return True
    if len(rel_parts) >= 2 and rel_parts[0] == "evals" and rel_parts[1] == "fixtures":
        return True
    return False


def is_scanner_line(line: str) -> bool:
    return "re.compile(" in line or "new RegExp(" in line


def scan_project(project: Path, mode: str = "block") -> dict:
    project = project.expanduser().resolve()
    findings: list[dict] = []
    files_scanned = 0
    self_path = Path(__file__).resolve()

    for current, dirs, files in os.walk(project):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for name in files:
            path = Path(current) / name
            if path.resolve() == self_path:
                continue
            try:
                rel = path.relative_to(project)
            except ValueError:
                continue
            if is_ignored_path(rel.parts):
                continue
            rel_str = rel.as_posix()
            suffix = path.suffix.lower()

            if suffix in IMAGE_EXTENSIONS and any(part in ASSET_DIR_NAMES for part in rel.parts):
                files_scanned += 1
                try:
                    size = path.stat().st_size
                except OSError:
                    continue
                if size > CRITICAL_IMAGE_BYTES:
                    findings.append(
                        {
                            "rule": "oversized-image-asset",
                            "severity": "critical",
                            "file": rel_str,
                            "line": 0,
                            "message": f"Image asset is {size // 1024}KB (> 500KB budget); compress or convert to WebP/AVIF.",
                        }
                    )
                elif size > WARN_IMAGE_BYTES:
                    findings.append(
                        {
                            "rule": "oversized-image-asset",
                            "severity": "warn",
                            "file": rel_str,
                            "line": 0,
                            "message": f"Image asset is {size // 1024}KB (> 200KB warning threshold).",
                        }
                    )
                continue

            if suffix not in CODE_EXTENSIONS:
                continue
            files_scanned += 1
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue

            has_js_async = suffix in {".js", ".jsx", ".ts", ".tsx"} and "async " in text
            has_py_async = suffix == ".py" and "async def " in text

            for lineno, line in enumerate(text.splitlines(), start=1):
                if is_scanner_line(line):
                    continue
                stripped = line.strip()
                if stripped.startswith(("//", "#", "/*", "*")):
                    continue

                if suffix in {".js", ".jsx", ".ts", ".tsx", ".html", ".vue", ".svelte"}:
                    for match in IMG_TAG_RE.finditer(line):
                        tag = match.group(0)
                        if not (WIDTH_ATTR_RE.search(tag) and HEIGHT_ATTR_RE.search(tag)):
                            findings.append(
                                {
                                    "rule": "img-missing-dimensions",
                                    "severity": "warn",
                                    "file": rel_str,
                                    "line": lineno,
                                    "message": "<img> missing width/height attributes; may cause CLS.",
                                }
                            )
                if suffix in {".js", ".jsx", ".ts", ".tsx"} and HEAVY_IMPORT_RE.search(line):
                    findings.append(
                        {
                            "rule": "heavy-library-import",
                            "severity": "warn",
                            "file": rel_str,
                            "line": lineno,
                            "message": "Heavy import (moment or full lodash); use lightweight/tree-shakeable alternative.",
                        }
                    )
                if suffix in {".js", ".jsx", ".ts", ".tsx", ".html", ".vue", ".svelte"}:
                    for match in BLOCKING_SCRIPT_RE.finditer(line):
                        if not SCRIPT_NONBLOCK_RE.search(match.group(0)):
                            findings.append(
                                {
                                    "rule": "blocking-script-tag",
                                    "severity": "warn",
                                    "file": rel_str,
                                    "line": lineno,
                                    "message": "External <script> missing async/defer/type='module'.",
                                }
                            )
                if has_js_async and SYNC_JS_IO_RE.search(line):
                    findings.append(
                        {
                            "rule": "sync-io-in-async",
                            "severity": "critical",
                            "file": rel_str,
                            "line": lineno,
                            "message": "Synchronous Node I/O inside async file blocks the event loop.",
                        }
                    )
                if has_py_async and PY_SLEEP_RE.search(line):
                    findings.append(
                        {
                            "rule": "sync-io-in-async",
                            "severity": "critical",
                            "file": rel_str,
                            "line": lineno,
                            "message": "time.sleep() inside async Python file blocks the event loop; use asyncio.sleep().",
                        }
                    )
                if suffix == ".py" and REQUESTS_CALL_RE.search(line) and "timeout=" not in line:
                    findings.append(
                        {
                            "rule": "http-call-without-timeout",
                            "severity": "warn",
                            "file": rel_str,
                            "line": lineno,
                            "message": "requests call missing timeout=; hanging calls can exhaust workers.",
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
    parser = argparse.ArgumentParser(description="Static frontend and backend performance gate.")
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
            f"Performance static gate {status} (mode={result['mode']}, "
            f"files={result['files_scanned']}, critical={result['counts']['critical']}, warn={result['counts']['warn']})"
        )
        for item in result["findings"][:20]:
            loc = f"{item['file']}:{item['line']}" if item["line"] else item["file"]
            print(f"- [{item['severity']}] {loc} {item['rule']}: {item['message']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
