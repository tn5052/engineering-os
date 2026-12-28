#!/usr/bin/env python3
"""Report diff bloat signals and optionally block oversized changes.

This gate measures size and risky added patterns. It does not prove code
quality. Use it with skills/code-bloat-control/SKILL.md.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

CODE_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".rb", ".php", ".go", ".rs",
    ".java", ".kt", ".swift", ".dart", ".sql", ".html", ".css", ".scss",
    ".sh", ".vue", ".svelte",
}

MANIFEST_NAMES = {
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "Cargo.toml",
    "go.mod",
    "composer.json",
    "Gemfile",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "pubspec.yaml",
}

BLOCK_PATTERNS = [
    ("debugger", re.compile(r"\bdebugger\s*;")),
    ("ts-ignore", re.compile(r"@ts-ignore\b")),
    ("eslint-disable", re.compile(r"eslint-disable\b")),
]

WARN_PATTERNS = [
    ("console-log", re.compile(r"\bconsole\.log\s*\(")),
    ("todo-marker", re.compile(r"\b(TODO|FIXME|HACK|XXX)\b")),
    ("any-type", re.compile(r"(:\s*any\b|as any\b|<any>)")),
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
        or ".test." in name
        or ".spec." in name
    )


def classify_file(path: str) -> str:
    name = Path(path).name
    suffix = Path(path).suffix.lower()
    if is_test_file(path):
        return "test"
    if name in MANIFEST_NAMES:
        return "manifest"
    if suffix in {".md", ".mdx", ".txt", ".rst"}:
        return "docs"
    if suffix in CODE_EXTENSIONS:
        return "code"
    return "other"


def is_pattern_definition_line(line: str) -> bool:
    """Scanner regex definitions contain banned text as data, not as use."""
    return "re.compile(" in line or "new RegExp(" in line


def parse_diff(diff: str) -> dict:
    files = []
    current = None

    def start_file(path: str) -> dict:
        item = {
            "path": path,
            "kind": classify_file(path),
            "added": 0,
            "deleted": 0,
            "new_file": False,
            "deleted_file": False,
        }
        files.append(item)
        return item

    for line in diff.splitlines():
        if line.startswith("diff --git "):
            match = re.match(r"diff --git a/(.*) b/(.*)$", line)
            path = match.group(2) if match else "unknown"
            current = start_file(path)
            continue
        if current is None:
            continue
        if line.startswith("new file mode"):
            current["new_file"] = True
            continue
        if line.startswith("deleted file mode"):
            current["deleted_file"] = True
            continue
        if line.startswith("+++ b/"):
            current["path"] = line[6:]
            current["kind"] = classify_file(current["path"])
            continue
        if line.startswith("--- a/"):
            if current["deleted_file"]:
                current["path"] = line[6:]
                current["kind"] = classify_file(current["path"])
            continue
        if line.startswith("+") and not line.startswith("+++"):
            current["added"] += 1
            current.setdefault("added_lines", []).append(line[1:])
            continue
        if line.startswith("-") and not line.startswith("---"):
            current["deleted"] += 1
            continue

    added = sum(item["added"] for item in files)
    deleted = sum(item["deleted"] for item in files)
    by_kind = {}
    for item in files:
        bucket = by_kind.setdefault(item["kind"], {"files": 0, "added": 0, "deleted": 0})
        bucket["files"] += 1
        bucket["added"] += item["added"]
        bucket["deleted"] += item["deleted"]

    risky = []
    for item in files:
        if item["kind"] != "code":
            continue
        for added_line in item.get("added_lines", []):
            if is_pattern_definition_line(added_line):
                continue
            for name, pattern in BLOCK_PATTERNS:
                if pattern.search(added_line):
                    risky.append({
                        "level": "blocker",
                        "pattern": name,
                        "path": item["path"],
                        "line": added_line.strip()[:160],
                    })
            for name, pattern in WARN_PATTERNS:
                if pattern.search(added_line):
                    risky.append({
                        "level": "warning",
                        "pattern": name,
                        "path": item["path"],
                        "line": added_line.strip()[:160],
                    })

    public_files = []
    for item in files:
        public_files.append({
            "path": item["path"],
            "kind": item["kind"],
            "added": item["added"],
            "deleted": item["deleted"],
            "net": item["added"] - item["deleted"],
            "new_file": item["new_file"],
            "deleted_file": item["deleted_file"],
        })

    return {
        "files_changed": len(files),
        "new_files": sum(1 for item in files if item["new_file"]),
        "deleted_files": sum(1 for item in files if item["deleted_file"]),
        "added_lines": added,
        "deleted_lines": deleted,
        "net_lines": added - deleted,
        "by_kind": by_kind,
        "files": public_files,
        "risky_added_patterns": risky,
    }


def evaluate(report: dict, max_files: int, max_added: int, max_net: int) -> dict:
    warnings = []
    blockers = []

    if report["files_changed"] > max_files:
        blockers.append(
            f"Files changed {report['files_changed']} exceeds budget {max_files}. Split the change or justify file by file."
        )
    elif report["files_changed"] > max(1, max_files // 2):
        warnings.append(
            f"Files changed {report['files_changed']} is over half the budget {max_files}."
        )

    if report["added_lines"] > max_added:
        blockers.append(
            f"Added lines {report['added_lines']} exceeds budget {max_added}. Split the change or justify file by file."
        )
    elif report["added_lines"] > max(1, max_added // 2):
        warnings.append(
            f"Added lines {report['added_lines']} is over half the budget {max_added}."
        )

    if report["net_lines"] > max_net:
        blockers.append(
            f"Net lines {report['net_lines']} exceeds budget {max_net}. Run simplify pass and reuse search."
        )
    elif report["net_lines"] > max(1, max_net // 2):
        warnings.append(
            f"Net lines {report['net_lines']} is over half the budget {max_net}."
        )

    if report["new_files"] > 10:
        warnings.append(
            f"New files {report['new_files']}. Check speculative abstraction and file sprawl."
        )

    manifest_files = [item["path"] for item in report["files"] if item["kind"] == "manifest"]
    if manifest_files:
        warnings.append(
            "Manifest changed: " + ", ".join(manifest_files) + ". Dependency guard evidence required."
        )

    for item in report["risky_added_patterns"]:
        message = f"{item['path']}: added {item['pattern']}: {item['line']}"
        if item["level"] == "blocker":
            blockers.append(message)
        else:
            warnings.append(message)

    return {"warnings": warnings, "blockers": blockers}


def read_git_diff(project: Path, base: str) -> str:
    result = subprocess.run(
        ["git", "diff", "--unified=0", base],
        cwd=project,
        text=True,
        capture_output=True,
        timeout=30,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "git diff failed")
    return result.stdout


def print_report(report: dict, evaluation: dict, mode: str) -> None:
    print("Diff bloat gate report")
    print(f"- Files changed: {report['files_changed']}")
    print(f"- New files: {report['new_files']}")
    print(f"- Deleted files: {report['deleted_files']}")
    print(f"- Added lines: {report['added_lines']}")
    print(f"- Deleted lines: {report['deleted_lines']}")
    print(f"- Net lines: {report['net_lines']}")
    if report["by_kind"]:
        print("- By kind:")
        for kind, values in sorted(report["by_kind"].items()):
            print(
                f"  - {kind}: files={values['files']} added={values['added']} deleted={values['deleted']}"
            )
    if evaluation["warnings"]:
        print("Warnings:")
        for warning in evaluation["warnings"]:
            print(f"- {warning}")
    if evaluation["blockers"]:
        print("Blockers:")
        for blocker in evaluation["blockers"]:
            print(f"- {blocker}")
    if mode == "block" and evaluation["blockers"]:
        print("Diff bloat gate FAILED")
    elif evaluation["warnings"] or evaluation["blockers"]:
        print("Diff bloat gate PASSED WITH WARNINGS")
    else:
        print("Diff bloat gate PASSED")
    print("Note: untracked files are not in git diff. Stage or list them in evidence.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Check diff size and bloat signals")
    parser.add_argument("--project", default=".", help="Project root for git diff")
    parser.add_argument("--base", default="HEAD", help="Git base ref for diff")
    parser.add_argument("--diff-file", help="Read unified diff from file instead of git")
    parser.add_argument("--mode", choices=["warn", "block"], default="warn")
    parser.add_argument("--max-files", type=int, default=20)
    parser.add_argument("--max-added", type=int, default=1000)
    parser.add_argument("--max-net", type=int, default=800)
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.diff_file:
            diff = Path(args.diff_file).expanduser().read_text(encoding="utf-8", errors="ignore")
        else:
            diff = read_git_diff(Path(args.project).expanduser(), args.base)
    except Exception as exc:
        print(f"Diff bloat gate could not run: {exc}", file=sys.stderr)
        return 1

    report = parse_diff(diff)
    evaluation = evaluate(report, args.max_files, args.max_added, args.max_net)
    if args.json:
        print(json.dumps({"report": report, "evaluation": evaluation}, indent=2, sort_keys=True))
    else:
        print_report(report, evaluation, args.mode)
    if args.mode == "block" and evaluation["blockers"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
