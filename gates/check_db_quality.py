#!/usr/bin/env python3
"""Static database schema and query quality gate.

Detects floating-point money columns, CREATE INDEX without CONCURRENTLY,
SELECT *, unbounded ORM findMany() calls, N+1 query smells inside loops,
and foreign-key columns missing indexes in SQL files. Stdlib-only.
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

DB_EXTENSIONS = {".sql", ".prisma", ".py", ".ts", ".js", ".tsx", ".jsx"}
MONEY_COLS = r"(?:price|amount|total|balance|subtotal|tax|fee|discount|salary|cost)"

FLOAT_MONEY_SQL_RE = re.compile(
    rf"\b[a-z_]*{MONEY_COLS}[a-z_]*\s+(?:FLOAT|DOUBLE(?:\s+PRECISION)?|REAL)\b", re.I
)
FLOAT_MONEY_PRISMA_RE = re.compile(
    rf"\b[a-z_]*{MONEY_COLS}[a-z_]*\s+Float\b"
)
CREATE_INDEX_RE = re.compile(r"\bCREATE\s+(?:UNIQUE\s+)?INDEX\b(?!\s+CONCURRENTLY\b)", re.I)
SELECT_STAR_RE = re.compile(r"\bSELECT\s+\*\s+FROM\b", re.I)
UNBOUNDED_FINDMANY_RE = re.compile(r"\.findMany\s*\(\s*\)")
LOOP_HEADER_RE = re.compile(r"(?:\bfor\s*\(|\bfor\s+\w+\s+in\b|\.map\s*\()")
AWAIT_DB_RE = re.compile(r"\bawait\b.*\.(?:findUnique|findFirst|findOne|query|execute)\s*\(")
FK_COL_RE = re.compile(r"^\s*([a-z_]+_id)\b.*\bREFERENCES\b", re.I)


def is_ignored_path(rel_parts: tuple[str, ...]) -> bool:
    if any(part in IGNORE_DIRS for part in rel_parts):
        return True
    if len(rel_parts) >= 2 and rel_parts[0] == "evals" and rel_parts[1] == "fixtures":
        return True
    return False


def is_scanner_line(line: str) -> bool:
    return "re.compile(" in line or "new RegExp(" in line


def iter_db_files(project: Path):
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
            if path.suffix.lower() in DB_EXTENSIONS:
                yield path, rel.as_posix()


def scan_project(project: Path, mode: str = "block") -> dict:
    project = project.expanduser().resolve()
    findings: list[dict] = []
    files_scanned = 0
    self_path = Path(__file__).resolve()

    for path, rel_str in iter_db_files(project):
        if path.resolve() == self_path:
            continue
        files_scanned += 1
        suffix = path.suffix.lower()
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        lines = text.splitlines()
        lower_text = text.lower()
        index_lines = [ln.lower() for ln in lines if "index" in ln.lower() and "create" in ln.lower()]

        for idx, line in enumerate(lines):
            lineno = idx + 1
            if is_scanner_line(line):
                continue
            stripped = line.strip()
            if stripped.startswith(("--", "//", "#", "/*", "*")):
                continue

            if FLOAT_MONEY_SQL_RE.search(line) or (suffix == ".prisma" and FLOAT_MONEY_PRISMA_RE.search(line)):
                findings.append(
                    {
                        "rule": "float-money-column",
                        "severity": "critical",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Money column uses floating-point type; use integer minor units or DECIMAL/NUMERIC.",
                    }
                )
            if suffix == ".sql" and CREATE_INDEX_RE.search(line):
                findings.append(
                    {
                        "rule": "index-without-concurrently",
                        "severity": "warn",
                        "file": rel_str,
                        "line": lineno,
                        "message": "CREATE INDEX without CONCURRENTLY may lock writes in production.",
                    }
                )
            if SELECT_STAR_RE.search(line):
                findings.append(
                    {
                        "rule": "select-star",
                        "severity": "warn",
                        "file": rel_str,
                        "line": lineno,
                        "message": "SELECT * fetches unnecessary columns; select explicit columns.",
                    }
                )
            if UNBOUNDED_FINDMANY_RE.search(line):
                findings.append(
                    {
                        "rule": "unbounded-orm-query",
                        "severity": "warn",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Unbounded findMany() without take/limit pagination cap.",
                    }
                )
            if suffix in {".ts", ".js", ".tsx", ".jsx", ".py"} and AWAIT_DB_RE.search(line):
                window_start = max(0, idx - 4)
                if any(LOOP_HEADER_RE.search(lines[j]) for j in range(window_start, idx)):
                    findings.append(
                        {
                            "rule": "n-plus-one-smell",
                            "severity": "warn",
                            "file": rel_str,
                            "line": lineno,
                            "message": "Awaited DB/ORM query inside loop may cause N+1 queries; batch or join.",
                        }
                    )
            if suffix == ".sql":
                fk_match = FK_COL_RE.match(line)
                if fk_match:
                    col = fk_match.group(1).lower()
                    if not any(col in idx_ln for idx_ln in index_lines) and f"({col})" not in lower_text:
                        findings.append(
                            {
                                "rule": "fk-missing-index",
                                "severity": "warn",
                                "file": rel_str,
                                "line": lineno,
                                "message": f"Foreign key column '{col}' has no index defined in this migration.",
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
    parser = argparse.ArgumentParser(description="Static database schema and query quality gate.")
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
            f"DB quality gate {status} (mode={result['mode']}, "
            f"files={result['files_scanned']}, critical={result['counts']['critical']}, warn={result['counts']['warn']})"
        )
        for item in result["findings"][:20]:
            print(f"- [{item['severity']}] {item['file']}:{item['line']} {item['rule']}: {item['message']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
