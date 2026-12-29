#!/usr/bin/env python3
"""Unified auto gate runner for Engineering OS.

Inspects changed files and project configuration, runs matching sibling gate
scripts from the same directory, records explicit reasons for skipped gates,
and optionally writes a unified report into an evidence pack.

Stdlib-only; resolves sibling gates via Path(__file__).resolve().parent so it
works both from the toolkit repo and when copied to .engineering-os/gates/.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

MANIFESTS = {
    "package.json",
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "bun.lockb",
    "pyproject.toml",
    "requirements.txt",
    "poetry.lock",
    "Pipfile",
    "Pipfile.lock",
    "Cargo.toml",
    "Cargo.lock",
    "go.mod",
    "go.sum",
    "Gemfile",
    "Gemfile.lock",
}

UI_EXTENSIONS = {".tsx", ".jsx", ".html", ".vue", ".svelte", ".css", ".scss"}
DB_EXTENSIONS = {".sql", ".prisma"}
DB_CODE_EXTENSIONS = {".py", ".ts", ".js", ".tsx", ".jsx"}
PERF_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx", ".py", ".html", ".vue", ".svelte", ".png", ".jpg", ".jpeg", ".gif", ".bmp"}
HARDCODE_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".go", ".rb", ".php", ".java", ".kt", ".rs", ".swift", ".dart"}

NATIVE_TOOLS = [
    ("gitleaks", ["gitleaks", "detect", "--no-git", "--source", "{project}", "--redact"]),
    ("knip", ["knip", "--no-progress"]),
    ("dependency-cruiser", ["depcruise", "--validate", "src"]),
    ("import-linter", ["lint-imports"]),
    ("vulture", ["vulture", "{project}", "--min-confidence", "80"]),
    ("semgrep", ["semgrep", "--config", "auto", "--quiet", "{project}"]),
]


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def detect_changed_files(project: Path) -> list[str]:
    """Return unique relative changed and untracked paths via git, or [] if unavailable."""
    if not (project / ".git").exists():
        return []
    found: set[str] = set()
    try:
        diff_res = subprocess.run(
            ["git", "-C", str(project), "diff", "--name-only", "HEAD"],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        if diff_res.returncode == 0:
            for line in diff_res.stdout.splitlines():
                stripped = line.strip()
                if stripped:
                    found.add(stripped)
    except Exception:
        pass
    try:
        status_res = subprocess.run(
            ["git", "-C", str(project), "status", "--porcelain", "-uall"],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        if status_res.returncode == 0:
            for line in status_res.stdout.splitlines():
                if len(line) < 4:
                    continue
                entry = line[3:].strip()
                if " -> " in entry:
                    entry = entry.split(" -> ", 1)[1].strip()
                if entry:
                    found.add(entry)
    except Exception:
        pass
    return sorted(found)


def has_migration_change(project: Path, changed: list[str]) -> bool:
    for path_str in changed:
        lower = path_str.lower()
        parts = Path(lower).parts
        if lower.endswith(".sql") or "migration" in parts or "migrations" in parts:
            return True
    if not changed and (project / "migrations").exists():
        return True
    return False


def has_manifest_change(changed: list[str]) -> bool:
    return any(Path(path_str).name in MANIFESTS for path_str in changed)


def has_ui_change(changed: list[str]) -> bool:
    return any(Path(path_str).suffix.lower() in UI_EXTENSIONS for path_str in changed)


def has_db_change(project: Path, changed: list[str]) -> bool:
    for path_str in changed:
        suffix = Path(path_str).suffix.lower()
        lower = path_str.lower()
        if suffix in DB_EXTENSIONS:
            return True
        if suffix in DB_CODE_EXTENSIONS and any(tok in lower for tok in ("db", "database", "model", "schema", "query", "repo", "migration", "prisma")):
            return True
    if any(Path(p).suffix.lower() in DB_EXTENSIONS for p in changed):
        return True
    if changed and any((project / name).exists() for name in ("schema.prisma", "prisma/schema.prisma", "migrations")):
        return any(Path(p).suffix.lower() in DB_CODE_EXTENSIONS for p in changed)
    return False


def has_perf_change(changed: list[str]) -> bool:
    return any(Path(path_str).suffix.lower() in PERF_EXTENSIONS for path_str in changed)


def has_code_change(changed: list[str]) -> bool:
    return any(Path(path_str).suffix.lower() in HARDCODE_EXTENSIONS for path_str in changed)


def run_native_tools(project: Path) -> list[dict]:
    results: list[dict] = []
    for name, template in NATIVE_TOOLS:
        binary = template[0]
        if shutil.which(binary) is None:
            results.append({"tool": name, "status": "not-installed"})
            continue
        cmd = [part.replace("{project}", str(project)) for part in template]
        try:
            proc = subprocess.run(cmd, cwd=project, capture_output=True, text=True, timeout=60, check=False)
            combined = (proc.stdout or proc.stderr or "").strip()
            summary = "\n".join(combined.splitlines()[:10]) if combined else ("passed" if proc.returncode == 0 else "failed")
            results.append(
                {
                    "tool": name,
                    "status": "passed" if proc.returncode == 0 else "failed",
                    "returncode": proc.returncode,
                    "summary": summary,
                }
            )
        except Exception as exc:
            results.append({"tool": name, "status": "failed", "returncode": 1, "summary": f"Error: {exc}"})
    return results


def find_config(project: Path, filename: str) -> Path | None:
    root_cfg = project / filename
    if root_cfg.exists():
        return root_cfg
    eos_cfg = project / ".engineering-os" / filename
    if eos_cfg.exists():
        return eos_cfg
    return None


def skip_gate(name: str, reason: str) -> dict:
    return {
        "gate": name,
        "status": "skipped",
        "reason": reason,
    }


def run_gate(name: str, cmd: list[str], cwd: Path) -> dict:
    display_cmd = " ".join(cmd)
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
    except Exception as exc:
        return {
            "gate": name,
            "status": "failed",
            "returncode": 1,
            "command": display_cmd,
            "summary": f"Could not execute gate: {exc}",
        }

    stdout = result.stdout.strip()
    stderr = result.stderr.strip()
    parsed = None
    if "--json" in cmd and stdout:
        try:
            parsed = json.loads(stdout)
        except json.JSONDecodeError:
            parsed = None

    summary: object
    if parsed is not None:
        summary = parsed
    else:
        combined = stdout or stderr
        lines = combined.splitlines()
        summary = "\n".join(lines[:10]) if lines else ("passed" if result.returncode == 0 else "failed")

    return {
        "gate": name,
        "status": "passed" if result.returncode == 0 else "failed",
        "returncode": result.returncode,
        "command": display_cmd,
        "summary": summary,
    }


def run_all_gates(
    project: Path,
    mode: str = "warn",
    changed: list[str] | None = None,
    allow: list[str] | None = None,
    gates_dir: Path | None = None,
    with_native: bool = False,
) -> dict:
    project = project.expanduser().resolve()
    gates_dir = (gates_dir or Path(__file__).resolve().parent).resolve()
    explicit_changed = changed is not None
    changed_files = list(changed) if explicit_changed else detect_changed_files(project)
    is_git = (project / ".git").exists()

    results: list[dict] = []

    # 1. Secrets scan always runs.
    results.append(
        run_gate(
            "check_secrets",
            [sys.executable, str(gates_dir / "check_secrets.py"), "--project", str(project), "--json"],
            project,
        )
    )

    # 2. Diff bloat runs for git repositories.
    if is_git:
        results.append(
            run_gate(
                "check_diff_bloat",
                [
                    sys.executable,
                    str(gates_dir / "check_diff_bloat.py"),
                    "--project",
                    str(project),
                    "--mode",
                    mode,
                    "--json",
                ],
                project,
            )
        )
    else:
        results.append(skip_gate("check_diff_bloat", "not a git repository"))

    # 3. Test weakening runs for git repositories (positional project arg only; no --json).
    if is_git:
        results.append(
            run_gate(
                "check_test_weakening",
                [sys.executable, str(gates_dir / "check_test_weakening.py"), str(project)],
                project,
            )
        )
    else:
        results.append(skip_gate("check_test_weakening", "not a git repository"))

    # 4. Scope gate runs when approved --allow prefixes are supplied.
    if allow:
        cmd = [
            sys.executable,
            str(gates_dir / "check_scope.py"),
            "--project",
            str(project),
            "--allow",
            *allow,
        ]
        if explicit_changed:
            cmd.extend(["--changed", *changed_files])
        cmd.append("--json")
        results.append(run_gate("check_scope", cmd, project))
    else:
        results.append(skip_gate("check_scope", "no --allow scope prefixes provided"))

    # 5. Migration safety runs when SQL/migration files changed (or migrations/ exists with no diff).
    if has_migration_change(project, changed_files):
        results.append(
            run_gate(
                "check_migration_safety",
                [sys.executable, str(gates_dir / "check_migration_safety.py"), "--project", str(project), "--json"],
                project,
            )
        )
    else:
        results.append(skip_gate("check_migration_safety", "no migration or SQL files changed"))

    # 6. Dependency change runs when manifest or lockfile changed.
    if has_manifest_change(changed_files):
        cmd = [
            sys.executable,
            str(gates_dir / "check_dependency_change.py"),
            "--project",
            str(project),
        ]
        if explicit_changed:
            cmd.extend(["--changed", *changed_files])
        cmd.append("--json")
        results.append(run_gate("check_dependency_change", cmd, project))
    else:
        results.append(skip_gate("check_dependency_change", "no manifest or lockfile changed"))

    # 7. Architecture boundaries runs when configured.
    arch_cfg = find_config(project, "architecture-boundaries.json")
    if arch_cfg is not None:
        results.append(
            run_gate(
                "check_architecture_boundaries",
                [
                    sys.executable,
                    str(gates_dir / "check_architecture_boundaries.py"),
                    "--project",
                    str(project),
                    "--config",
                    str(arch_cfg),
                    "--json",
                ],
                project,
            )
        )
    else:
        results.append(skip_gate("check_architecture_boundaries", "architecture-boundaries.json not configured"))

    # 8. Performance budget runs when configured.
    perf_cfg = find_config(project, "performance-budget.json")
    if perf_cfg is not None:
        results.append(
            run_gate(
                "check_performance_budget",
                [
                    sys.executable,
                    str(gates_dir / "check_performance_budget.py"),
                    "--project",
                    str(project),
                    "--config",
                    str(perf_cfg),
                    "--json",
                ],
                project,
            )
        )
    else:
        results.append(skip_gate("check_performance_budget", "performance-budget.json not configured"))

    # 9. Debt ratchet runs when debt-ledger.json exists.
    if (project / "debt-ledger.json").exists():
        results.append(
            run_gate(
                "check_debt_ratchet",
                [sys.executable, str(gates_dir / "check_debt_ratchet.py"), "--project", str(project), "--json"],
                project,
            )
        )
    else:
        results.append(skip_gate("check_debt_ratchet", "debt-ledger.json not configured"))

    # 10. Static UI/UX and accessibility gate runs when UI files changed.
    if has_ui_change(changed_files):
        results.append(
            run_gate(
                "check_ui_quality",
                [sys.executable, str(gates_dir / "check_ui_quality.py"), "--project", str(project), "--mode", mode, "--json"],
                project,
            )
        )
    else:
        results.append(skip_gate("check_ui_quality", "no UI files changed"))

    # 11. Static database schema and query quality gate runs when DB/query files changed.
    if has_db_change(project, changed_files):
        results.append(
            run_gate(
                "check_db_quality",
                [sys.executable, str(gates_dir / "check_db_quality.py"), "--project", str(project), "--mode", mode, "--json"],
                project,
            )
        )
    else:
        results.append(skip_gate("check_db_quality", "no database or query files changed"))

    # 12. Static frontend/backend performance gate runs when code or image assets changed.
    if has_perf_change(changed_files):
        results.append(
            run_gate(
                "check_perf_static",
                [sys.executable, str(gates_dir / "check_perf_static.py"), "--project", str(project), "--mode", mode, "--json"],
                project,
            )
        )
    else:
        results.append(skip_gate("check_perf_static", "no code or asset files changed"))

    # 13. Static no-hardcoding gate runs when application code files changed.
    if has_code_change(changed_files):
        results.append(
            run_gate(
                "check_hardcoded",
                [sys.executable, str(gates_dir / "check_hardcoded.py"), "--project", str(project), "--mode", mode, "--json"],
                project,
            )
        )
    else:
        results.append(skip_gate("check_hardcoded", "no application code files changed"))

    passed = sum(1 for item in results if item["status"] == "passed")
    failed = sum(1 for item in results if item["status"] == "failed")
    skipped = sum(1 for item in results if item["status"] == "skipped")

    report = {
        "ok": failed == 0,
        "generated_at": now_iso(),
        "project": str(project),
        "mode": mode,
        "changed_files": changed_files,
        "counts": {"passed": passed, "failed": failed, "skipped": skipped},
        "gates": results,
    }
    if with_native:
        report["native_tools"] = run_native_tools(project)
    return report


def write_evidence(report: dict, evidence_dir: Path) -> None:
    evidence_dir = evidence_dir.expanduser()
    evidence_dir.mkdir(parents=True, exist_ok=True)
    report_path = evidence_dir / "gate-report.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    counts = report["counts"]
    status_label = "PASSED" if report["ok"] else "FAILED"
    lines = [
        f"\n## run-gates ({report['generated_at']})",
        f"Command: run-gates --project {report['project']} --mode {report['mode']}",
        f"Result: {status_label} (passed={counts['passed']}, failed={counts['failed']}, skipped={counts['skipped']})",
    ]
    for item in report["gates"]:
        if item["status"] == "skipped":
            lines.append(f"- {item['gate']}: skipped ({item['reason']})")
        else:
            lines.append(f"- {item['gate']}: {item['status']} (rc={item['returncode']})")
    log_path = evidence_dir / "commands.log"
    existing_lines: list[str] = []
    if log_path.exists():
        existing_lines = [
            line
            for line in log_path.read_text(encoding="utf-8", errors="ignore").splitlines()
            if "Placeholder does not pass" not in line
        ]
    block = "\n".join(lines).lstrip("\n")
    if existing_lines:
        content = "\n".join(existing_lines).rstrip() + "\n\n" + block + "\n"
    else:
        content = block + "\n"
    log_path.write_text(content, encoding="utf-8")


def print_human_report(report: dict) -> None:
    counts = report["counts"]
    status_label = "PASSED" if report["ok"] else "FAILED"
    print(f"Gate runner {status_label} (mode={report['mode']})")
    print(f"Passed: {counts['passed']} | Failed: {counts['failed']} | Skipped: {counts['skipped']}")
    for item in report["gates"]:
        if item["status"] == "skipped":
            print(f"- [SKIP] {item['gate']}: {item['reason']}")
        elif item["status"] == "passed":
            print(f"- [PASS] {item['gate']}")
        else:
            print(f"- [FAIL] {item['gate']} (rc={item['returncode']})")
    if "native_tools" in report:
        print("Native tools:")
        for tool in report["native_tools"]:
            print(f"- [{tool['status'].upper()}] {tool['tool']}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Auto-select and run matching Engineering OS gates.")
    parser.add_argument("--project", default=".", help="Project root")
    parser.add_argument("--mode", choices=["warn", "block"], default="warn")
    parser.add_argument("--changed", nargs="*", default=None, help="Explicit changed relative file paths")
    parser.add_argument("--allow", nargs="*", default=None, help="Approved scope prefixes for check_scope")
    parser.add_argument("--evidence", default=None, help="Evidence pack directory for gate-report.json and commands.log")
    parser.add_argument("--with-native", action="store_true", help="Also run installed read-only native tools")
    parser.add_argument("--json", action="store_true", help="Print JSON report")
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    report = run_all_gates(
        project=Path(args.project),
        mode=args.mode,
        changed=args.changed,
        allow=args.allow,
        with_native=args.with_native,
    )
    if args.evidence:
        write_evidence(report, Path(args.evidence))
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print_human_report(report)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
