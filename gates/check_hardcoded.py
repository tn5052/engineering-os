#!/usr/bin/env python3
"""Static no-hardcoding gate.

Detects machine-specific local paths, hardcoded localhost/API URLs, and quoted
IPv4 literals outside config/constants/env/token files. Stdlib-only.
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

CODE_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".go",
    ".rb",
    ".php",
    ".java",
    ".kt",
    ".rs",
    ".swift",
    ".dart",
}

CONFIG_FILE_RE = re.compile(r"(?:config|constants?|settings?|env|defaults?|tokens?|theme)\.", re.I)
ENV_REF_RE = re.compile(r"(?:process\.env|os\.environ|os\.getenv|import\.meta\.env)")

LOCAL_PATH_RE = re.compile(
    r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/|C:\\\\Users\\\\[A-Za-z0-9._-]+\\\\|C:\\Users\\[A-Za-z0-9._-]+\\)"
)
LOCALHOST_URL_RE = re.compile(r"https?://(?:localhost|127\.0\.0\.1|0\.0\.0\.0)(?::\d+)?", re.I)
API_URL_RE = re.compile(r"https?://(?:api|auth|payments?|checkout|hooks|internal)\.[a-z0-9.-]+", re.I)
QUOTED_IPV4_RE = re.compile(r"""['"](\d{1,3}(?:\.\d{1,3}){3})['"]""")
ALLOWED_IPS = {"0.0.0.0", "127.0.0.1", "255.255.255.255"}


def is_ignored_path(rel_parts: tuple[str, ...]) -> bool:
    if any(part in IGNORE_DIRS for part in rel_parts):
        return True
    if len(rel_parts) >= 2 and rel_parts[0] == "evals" and rel_parts[1] == "fixtures":
        return True
    return False


def is_scanner_line(line: str) -> bool:
    return "re.compile(" in line or "new RegExp(" in line


def iter_code_files(project: Path):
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
            if path.suffix.lower() in CODE_EXTENSIONS:
                yield path, rel.as_posix()


def scan_project(project: Path, mode: str = "block") -> dict:
    project = project.expanduser().resolve()
    findings: list[dict] = []
    files_scanned = 0
    self_path = Path(__file__).resolve()

    for path, rel_str in iter_code_files(project):
        if path.resolve() == self_path:
            continue
        if CONFIG_FILE_RE.search(path.name):
            continue
        files_scanned += 1
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        for lineno, line in enumerate(text.splitlines(), start=1):
            if is_scanner_line(line):
                continue
            stripped = line.strip()
            if stripped.startswith(("#", "//", "/*", "*")):
                continue

            if LOCAL_PATH_RE.search(line):
                findings.append(
                    {
                        "rule": "hardcoded-local-path",
                        "severity": "critical",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Hardcoded machine-specific local path; use config, env var, or relative path.",
                    }
                )

            has_env_ref = bool(ENV_REF_RE.search(line))
            if not has_env_ref and LOCALHOST_URL_RE.search(line):
                findings.append(
                    {
                        "rule": "hardcoded-localhost-url",
                        "severity": "warn",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Hardcoded localhost URL; move to env/config with a fallback.",
                    }
                )
            elif not has_env_ref and API_URL_RE.search(line):
                findings.append(
                    {
                        "rule": "hardcoded-api-url",
                        "severity": "warn",
                        "file": rel_str,
                        "line": lineno,
                        "message": "Hardcoded service/API URL; move to env/config layer.",
                    }
                )

            for match in QUOTED_IPV4_RE.finditer(line):
                ip = match.group(1)
                if ip not in ALLOWED_IPS:
                    findings.append(
                        {
                            "rule": "hardcoded-ipv4",
                            "severity": "warn",
                            "file": rel_str,
                            "line": lineno,
                            "message": f"Hardcoded IPv4 literal '{ip}'; move to env/config.",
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
    parser = argparse.ArgumentParser(description="Static no-hardcoding gate.")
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
            f"Hardcoded values gate {status} (mode={result['mode']}, "
            f"files={result['files_scanned']}, critical={result['counts']['critical']}, warn={result['counts']['warn']})"
        )
        for item in result["findings"][:20]:
            print(f"- [{item['severity']}] {item['file']}:{item['line']} {item['rule']}: {item['message']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
