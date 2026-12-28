#!/usr/bin/env python3
"""Engineering OS CLI.

Stdlib-only tools for project doctor, read-only audit inventory,
evidence packs, findings, schemas, and toolkit validation.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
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
}

MANIFESTS = [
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
    "Podfile",
]

RISK_KEYWORDS = {
    "auth": ["auth", "login", "session", "password", "token"],
    "payment": ["payment", "payments", "checkout", "billing", "invoice", "refund", "stripe", "【entity-paypal¦canonical_name=paypal】"],
    "orders": ["order", "orders", "cart", "coupon", "stock", "inventory"],
    "permissions": ["permission", "permissions", "role", "roles", "admin", "acl", "policy"],
    "uploads": ["upload", "uploads", "media", "storage"],
    "webhooks": ["webhook", "webhooks", "callback"],
    "database": ["migration", "migrations", "prisma", "drizzle", "sequelize", "typeorm", "database"],
    "jobs": ["queue", "worker", "cron", "job", "jobs", "scheduler"],
}

TEXT_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".rb", ".php", ".go", ".rs", ".java",
    ".kt", ".swift", ".dart", ".md", ".json", ".yml", ".yaml", ".toml", ".sql",
    ".html", ".css", ".scss", ".sh",
}

CODE_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".py", ".rb", ".php", ".go", ".rs", ".java",
    ".kt", ".swift", ".dart", ".sql", ".html", ".css", ".scss", ".sh",
}

SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{12,}['\"]"),
]

SCHEMAS = {
    "finding.schema.json": {
        "title": "Engineering OS Finding",
        "type": "object",
        "required": ["id", "title", "severity", "confidence", "area", "evidence", "impact", "blast_radius", "root_cause", "suggested_fix", "required_test", "effort", "approval_required", "status"],
        "properties": {
            "id": {"type": "string", "pattern": "^[A-Z]+-[0-9]+$"},
            "title": {"type": "string", "minLength": 5},
            "severity": {"type": "string", "enum": ["P0", "P1", "P2", "P3"]},
            "confidence": {"type": "string", "enum": ["low", "medium", "high"]},
            "area": {"type": "string"},
            "evidence": {"type": "string", "minLength": 10},
            "impact": {"type": "string"},
            "blast_radius": {"type": "array", "items": {"type": "string"}},
            "root_cause": {"type": "string"},
            "suggested_fix": {"type": "string"},
            "required_test": {"type": "string"},
            "effort": {"type": "string", "enum": ["small", "medium", "large"]},
            "approval_required": {"type": "boolean"},
            "status": {"type": "string", "enum": ["lead", "confirmed", "planned", "fixing", "fixed", "verified", "accepted-risk", "false-positive"]},
        },
        "additionalProperties": True,
    },
    "task.schema.json": {
        "title": "Engineering OS Task",
        "type": "object",
        "required": ["id", "title", "project_type", "playbook", "risk", "scope", "acceptance_criteria", "approval_required", "status"],
        "properties": {
            "id": {"type": "string"},
            "title": {"type": "string"},
            "project_type": {"type": "string", "enum": ["new", "existing"]},
            "playbook": {"type": "string"},
            "risk": {"type": "string", "enum": ["green", "yellow", "red"]},
            "scope": {"type": "array", "items": {"type": "string"}},
            "acceptance_criteria": {"type": "array", "items": {"type": "string"}},
            "approval_required": {"type": "boolean"},
            "status": {"type": "string", "enum": ["planned", "approved", "building", "verifying", "review", "done", "blocked"]},
        },
        "additionalProperties": True,
    },
    "project-profile.schema.json": {
        "title": "Engineering OS Project Profile",
        "type": "object",
        "required": ["name", "path", "stack", "commands", "risk_areas", "generated_at"],
        "properties": {
            "name": {"type": "string"},
            "path": {"type": "string"},
            "stack": {"type": "array", "items": {"type": "string"}},
            "commands": {"type": "object"},
            "risk_areas": {"type": "array", "items": {"type": "string"}},
            "generated_at": {"type": "string"},
        },
        "additionalProperties": True,
    },
    "debt-item.schema.json": {
        "title": "Engineering OS Debt Item",
        "type": "object",
        "required": ["id", "metric", "baseline", "current", "target", "direction", "owner", "status"],
        "properties": {
            "id": {"type": "string"},
            "metric": {"type": "string"},
            "baseline": {"type": "number"},
            "current": {"type": "number"},
            "target": {"type": "number"},
            "direction": {"type": "string", "enum": ["lower-is-better", "higher-is-better"]},
            "owner": {"type": "string"},
            "status": {"type": "string", "enum": ["baseline", "improving", "blocked", "done", "accepted-risk"]},
        },
        "additionalProperties": True,
    },
    "evidence-pack.schema.json": {
        "title": "Engineering OS Evidence Pack",
        "type": "object",
        "required": ["task_id", "required_files", "commands_run", "tests_passed", "reviewer", "residual_risks"],
        "properties": {
            "task_id": {"type": "string"},
            "required_files": {"type": "array", "items": {"type": "string"}},
            "commands_run": {"type": "array", "items": {"type": "string"}},
            "tests_passed": {"type": "boolean"},
            "reviewer": {"type": "string"},
            "residual_risks": {"type": "array", "items": {"type": "string"}},
        },
        "additionalProperties": True,
    },
}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def iter_files(root: Path):
    for current, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for name in files:
            yield Path(current) / name


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def read_text(path: Path, limit: int = 1_000_000) -> str:
    try:
        if path.stat().st_size > limit:
            return ""
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def git_info(root: Path) -> dict:
    info = {"is_git": (root / ".git").exists(), "branch": "", "commit": "", "dirty_files": []}
    if not info["is_git"]:
        return info
    commands = {
        "branch": ["git", "branch", "--show-current"],
        "commit": ["git", "rev-parse", "--short", "HEAD"],
        "status": ["git", "status", "--porcelain"],
    }
    for key, command in commands.items():
        try:
            result = subprocess.run(command, cwd=root, text=True, capture_output=True, timeout=10)
            output = result.stdout.strip()
            if key == "status":
                info["dirty_files"] = [line for line in output.splitlines() if line.strip()]
            else:
                info[key] = output
        except Exception:
            pass
    return info


def detect_commands(root: Path) -> dict:
    commands = {}
    package_json = root / "package.json"
    if package_json.exists():
        data = load_json(package_json) or {}
        scripts = data.get("scripts", {}) if isinstance(data, dict) else {}
        for name in ["dev", "build", "test", "lint", "typecheck", "start", "preview"]:
            if name in scripts:
                commands[name] = f"npm run {name}"
        commands.setdefault("install", "npm install")
    if (root / "pyproject.toml").exists() or (root / "requirements.txt").exists():
        commands.setdefault("test", "python3 -m unittest discover -s tests -v")
    if (root / "tools" / "os.py").exists() and (root / "tools" / "engineering_os.py").exists():
        commands.setdefault("validate", "python3 tools/os.py validate --root .")
        commands.setdefault("doctor", "python3 tools/os.py doctor --project .")
    if (root / "Cargo.toml").exists():
        commands.update({"build": "cargo build", "test": "cargo test"})
    if (root / "go.mod").exists():
        commands.update({"build": "go build ./...", "test": "go test ./..."})
    if (root / "composer.json").exists():
        commands.setdefault("install", "composer install")
    makefile = root / "Makefile"
    if makefile.exists():
        text = read_text(makefile)
        for target in ["dev", "build", "test", "lint", "typecheck"]:
            if re.search(rf"^{target}\s*:", text, re.MULTILINE):
                commands[target] = f"make {target}"
    return commands


def detect_stack(root: Path, files: list[Path]) -> list[str]:
    stack = []
    names = {path.name for path in files}
    relative = {rel(path, root) for path in files}
    if "package.json" in names:
        stack.append("node")
        data = load_json(root / "package.json") or {}
        deps = {}
        if isinstance(data, dict):
            deps.update(data.get("dependencies", {}) or {})
            deps.update(data.get("devDependencies", {}) or {})
        for package, label in [
            ("next", "nextjs"),
            ("react", "react"),
            ("vue", "vue"),
            ("@angular/core", "angular"),
            ("svelte", "svelte"),
            ("express", "express"),
            ("@nestjs/core", "nestjs"),
            ("prisma", "prisma"),
            ("drizzle-orm", "drizzle"),
            ("playwright", "playwright"),
            ("@playwright/test", "playwright"),
        ]:
            if package in deps:
                stack.append(label)
    checks = [
        ("pyproject.toml", "python"),
        ("requirements.txt", "python"),
        ("Cargo.toml", "rust"),
        ("go.mod", "go"),
        ("composer.json", "php"),
        ("Gemfile", "ruby"),
        ("pom.xml", "java"),
        ("build.gradle", "java"),
        ("pubspec.yaml", "flutter"),
        ("Dockerfile", "docker"),
    ]
    for filename, label in checks:
        if filename in names and label not in stack:
            stack.append(label)
    if any(path.startswith(".github/workflows/") for path in relative):
        stack.append("github-actions")
    return sorted(set(stack))


def detect_risk_areas(files: list[Path], root: Path) -> list[str]:
    found = []
    token_sets = []
    for path in files:
        tokens = set(re.split(r"[^a-z0-9]+", rel(path, root).lower()))
        tokens.discard("")
        token_sets.append(tokens)
    for area, keywords in RISK_KEYWORDS.items():
        keyword_set = set(keywords)
        if any(tokens & keyword_set for tokens in token_sets):
            found.append(area)
    return sorted(found)

def is_test_file(path: Path) -> bool:
    text = str(path).lower()
    name = path.name.lower()
    return (
        "/tests/" in text
        or "/test/" in text
        or "__tests__" in text
        or name.startswith("test_")
        or name.endswith("_test.py")
        or ".test." in name
        or ".spec." in name
    )


def scan_signals(root: Path, files: list[Path]) -> dict:
    signals = Counter()
    secret_files = []
    scanner_file = Path(__file__).resolve()
    for path in files:
        suffix = path.suffix.lower()
        if suffix not in TEXT_EXTENSIONS:
            continue
        text = read_text(path)
        if not text:
            continue
        if suffix in CODE_EXTENSIONS and not is_test_file(path) and path.resolve() != scanner_file:
            signals["todo_fixme"] += len(re.findall(r"\b(TODO|FIXME|HACK|XXX)\b", text))
            signals["console_log"] += text.count("console.log")
            signals["any_type"] += len(re.findall(r"(:\s*any\b|as any\b|<any>)", text))
            signals["ts_ignore"] += text.count("@ts-ignore") + text.count("@ts-expect-error")
            signals["eslint_disable"] += text.count("eslint-disable")
        if any(pattern.search(text) for pattern in SECRET_PATTERNS):
            secret_files.append(rel(path, root))
    signals["possible_secret_files"] = len(secret_files)
    return {"counts": dict(signals), "possible_secret_files": secret_files[:50]}

def detect_project(project: Path) -> dict:
    project = project.expanduser().resolve()
    files = list(iter_files(project)) if project.exists() else []
    manifests = [name for name in MANIFESTS if (project / name).exists()]
    extensions = Counter(path.suffix.lower() or "[no extension]" for path in files)
    profile = {
        "name": project.name,
        "path": str(project),
        "stack": detect_stack(project, files),
        "commands": detect_commands(project),
        "manifests": manifests,
        "risk_areas": detect_risk_areas(files, project),
        "file_count": len(files),
        "test_files": sum(1 for path in files if is_test_file(path)),
        "extensions": dict(extensions.most_common(20)),
        "git": git_info(project),
        "signals": scan_signals(project, files),
        "generated_at": now_iso(),
    }
    return profile


def profile_markdown(profile: dict) -> str:
    lines = [
        f"# Project Doctor: {profile['name']}",
        "",
        f"- Path: `{profile['path']}`",
        f"- Stack: {', '.join(profile['stack']) or 'unknown'}",
        f"- Files scanned: {profile['file_count']}",
        f"- Test files: {profile['test_files']}",
        f"- Manifests: {', '.join(profile['manifests']) or 'none'}",
        f"- Risk areas: {', '.join(profile['risk_areas']) or 'none detected'}",
        "",
        "## Commands",
        "",
    ]
    if profile["commands"]:
        for name, command in sorted(profile["commands"].items()):
            lines.append(f"- {name}: `{command}`")
    else:
        lines.append("- No commands detected. Record this as docs drift or missing verify recipe.")
    lines.extend(["", "## Git", ""])
    git = profile["git"]
    lines.append(f"- Is git repo: {git['is_git']}")
    lines.append(f"- Branch: {git['branch'] or 'unknown'}")
    lines.append(f"- Commit: {git['commit'] or 'unknown'}")
    lines.append(f"- Dirty files: {len(git['dirty_files'])}")
    lines.extend(["", "## Signals", ""])
    counts = profile["signals"]["counts"]
    if counts:
        for name, count in sorted(counts.items()):
            lines.append(f"- {name}: {count}")
    else:
        lines.append("- No signals counted.")
    if profile["signals"]["possible_secret_files"]:
        lines.extend(["", "Possible secret files, values redacted:", ""])
        for path in profile["signals"]["possible_secret_files"]:
            lines.append(f"- `{path}`")
    lines.append("")
    return "\n".join(lines)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def write_json(path: Path, data) -> None:
    write_text(path, json.dumps(data, indent=2, sort_keys=True) + "\n")


def command_doctor(args) -> int:
    profile = detect_project(Path(args.project))
    markdown = profile_markdown(profile)
    if args.out:
        out = Path(args.out).expanduser()
        write_text(out, markdown)
        write_json(out.with_suffix(".json"), profile)
        print(f"Wrote {out}")
    else:
        print(markdown)
    return 0


def command_audit(args) -> int:
    project = Path(args.project).expanduser().resolve()
    out = Path(args.out).expanduser().resolve() if args.out else project / ".engineering-os" / "audit"
    profile = detect_project(project)
    out.mkdir(parents=True, exist_ok=True)
    write_json(out / "project-profile.json", profile)
    write_text(out / "inventory.md", profile_markdown(profile))
    counts = profile["signals"]["counts"]
    baseline = [
        "# Baseline",
        "",
        f"- Generated: {profile['generated_at']}",
        f"- Commit: {profile['git']['commit'] or 'unknown'}",
        f"- Dirty files: {len(profile['git']['dirty_files'])}",
        f"- Files scanned: {profile['file_count']}",
        f"- Test files: {profile['test_files']}",
        f"- TODO/FIXME/HACK/XXX: {counts.get('todo_fixme', 0)}",
        f"- console.log: {counts.get('console_log', 0)}",
        f"- any type signals: {counts.get('any_type', 0)}",
        f"- TypeScript ignore signals: {counts.get('ts_ignore', 0)}",
        f"- ESLint disable signals: {counts.get('eslint_disable', 0)}",
        f"- Possible secret files: {counts.get('possible_secret_files', 0)}",
        "",
        "Build, test, lint, typecheck, dependency, and performance baselines must be filled by running real project commands.",
        "",
    ]
    write_text(out / "baseline.md", "\n".join(baseline))
    coverage = [
        "# Coverage Ledger",
        "",
        "| Area | Checked | Method | Confidence | Notes |",
        "| --- | --- | --- | --- | --- |",
        "| Inventory | Yes | File and manifest scan | Medium | Commands detected, not executed |",
        "| Baseline signals | Yes | Text signal scan | Low | Leads only, confirm manually |",
        "| Business logic | No | Not executed by inventory tool | Low | Needs logic test pack |",
        "| Security | Partial | Risk area and secret pattern scan | Low | Needs threat model and abuse tests |",
        "| Database | Partial | Risk area detection | Low | Needs schema and migration review |",
        "| Frontend | Partial | Stack detection | Low | Needs browser verification |",
        "| Dependencies | Partial | Manifest detection | Low | Needs scanner and lockfile review |",
        "| DevOps | Partial | CI detection | Low | Needs pipeline review |",
        "",
        "## Blind Spots",
        "",
        "- Runtime behavior was not executed by this inventory step.",
        "- Production data, logs, and cloud config were not inspected.",
        "- Business rules were not confirmed with product owner.",
        "",
    ]
    write_text(out / "coverage-ledger.md", "\n".join(coverage))
    findings = [
        "# Findings",
        "",
        "Findings from inventory are leads until confirmed with evidence.",
        "",
        "| ID | Severity | Confidence | Title | Evidence | Fix | Test |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    if counts.get("possible_secret_files", 0):
        findings.append("| SEC-001 | P0 | Medium | Possible secrets in repo | Secret pattern matched, values redacted in inventory | Rotate secrets and remove from history | Secret scan passes |")
    if profile["test_files"] == 0:
        findings.append("| TEST-001 | P1 | High | No test files detected | Inventory found 0 test files | Add characterization tests for critical flows | Critical flow tests pass |")
    if not profile["commands"]:
        findings.append("| DOCS-001 | P1 | High | No real commands detected | No manifest scripts or Makefile targets found | Create verify recipe | Clean checkout commands pass |")
    if counts.get("todo_fixme", 0) > 50:
        findings.append("| DEBT-001 | P2 | Medium | High TODO/FIXME count | Baseline signal count is high | Triage into findings or delete stale notes | Debt count ratchets down |")
    findings.append("")
    write_text(out / "findings.md", "\n".join(findings))
    debt = [
        "# Debt Ledger",
        "",
        "| ID | Metric | Baseline | Current | Target | Owner | Status |",
        "| --- | --- | ---: | ---: | ---: | --- | --- |",
        f"| DEBT-TODO | TODO/FIXME count | {counts.get('todo_fixme', 0)} | {counts.get('todo_fixme', 0)} | 0 | Unassigned | baseline |",
        f"| DEBT-ANY | any type signals | {counts.get('any_type', 0)} | {counts.get('any_type', 0)} | 0 | Unassigned | baseline |",
        f"| DEBT-TESTS | test files | {profile['test_files']} | {profile['test_files']} | 10 | Unassigned | baseline |",
        "",
    ]
    write_text(out / "debt-ledger.md", "\n".join(debt))
    waves = [
        "# Remediation Waves",
        "",
        "- Wave 0: Stop bleeding. Secrets, critical access, data loss.",
        "- Wave 1: Safety net. Build, critical tests, CI, backups, rollback.",
        "- Wave 2: Critical logic. Payment, auth, order, permissions.",
        "- Wave 3: Reliability. Errors, jobs, retries, performance, observability.",
        "- Wave 4: Debt reduction. Duplication, dead code, types, boundaries.",
        "- Wave 5: Modernization. Framework or architecture migration.",
        "",
    ]
    write_text(out / "remediation-waves.md", "\n".join(waves))
    print(f"Audit inventory written to {out}")
    return 0


def command_new_task(args) -> int:
    out_root = Path(args.out).expanduser()
    pack = out_root / args.id
    pack.mkdir(parents=True, exist_ok=True)
    task = {
        "id": args.id,
        "title": args.title,
        "project_type": args.project_type,
        "playbook": args.playbook,
        "risk": args.risk,
        "scope": [],
        "acceptance_criteria": [],
        "approval_required": args.risk == "red",
        "status": "planned",
        "created_at": now_iso(),
    }
    write_json(pack / "task.json", task)
    write_text(pack / "plan.md", f"# Plan: {args.title}\n\n## Goal\n\n## Scope\n\n## Out of Scope\n\n## Tests\n\n## Blast Radius\n\n## Rollback\n")
    write_text(pack / "commands.log", "# Add real commands and results here. Placeholder does not pass evidence check.\n")
    write_text(pack / "diff-summary.md", "# Diff Summary\n\n")
    write_json(pack / "test-results.json", {"task_id": args.id, "tests_passed": False, "commands_run": []})
    write_text(pack / "review.md", "# Review\n\nVerdict: pending\n")
    write_text(pack / "residual-risks.md", "# Residual Risks\n\n- Not assessed yet.\n")
    print(f"Evidence pack created at {pack}")
    return 0


def check_evidence(pack: Path) -> list[str]:
    errors = []
    required = ["task.json", "plan.md", "commands.log", "diff-summary.md", "test-results.json", "review.md", "residual-risks.md"]
    for name in required:
        path = pack / name
        if not path.exists():
            errors.append(f"Missing {name}")
        elif path.stat().st_size == 0:
            errors.append(f"Empty {name}")
    if errors:
        return errors
    task = load_json(pack / "task.json")
    if not isinstance(task, dict):
        errors.append("task.json is not valid JSON object")
    else:
        for field in ["id", "title", "project_type", "playbook", "risk", "scope", "acceptance_criteria", "status"]:
            if field not in task:
                errors.append(f"task.json missing {field}")
        if not task.get("acceptance_criteria"):
            errors.append("task.json acceptance_criteria is empty")
    commands = read_text(pack / "commands.log")
    if "Placeholder does not pass" in commands or len(commands.strip()) < 20:
        errors.append("commands.log does not contain real command evidence")
    results = load_json(pack / "test-results.json")
    if not isinstance(results, dict):
        errors.append("test-results.json is not valid JSON object")
    else:
        if results.get("tests_passed") is not True:
            errors.append("test-results.json tests_passed is not true")
        if not results.get("commands_run"):
            errors.append("test-results.json commands_run is empty")
    review = read_text(pack / "review.md")
    if "Verdict:" not in review or "pending" in review.lower():
        errors.append("review.md verdict is missing or pending")
    risks = read_text(pack / "residual-risks.md")
    if "Not assessed yet" in risks:
        errors.append("residual-risks.md is not assessed")
    return errors


def command_check_evidence(args) -> int:
    errors = check_evidence(Path(args.pack).expanduser())
    if errors:
        print("Evidence pack FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Evidence pack PASSED")
    return 0


def command_new_finding(args) -> int:
    finding = {
        "id": args.id,
        "title": args.title,
        "severity": args.severity,
        "confidence": args.confidence,
        "area": args.area,
        "evidence": args.evidence,
        "impact": args.impact,
        "blast_radius": [item.strip() for item in args.blast_radius.split(",") if item.strip()],
        "root_cause": args.root_cause,
        "suggested_fix": args.suggested_fix,
        "required_test": args.required_test,
        "effort": args.effort,
        "approval_required": args.approval_required,
        "status": args.status,
        "created_at": now_iso(),
    }
    out = Path(args.out).expanduser()
    write_json(out, finding)
    print(f"Finding written to {out}")
    return 0


def command_init_schemas(args) -> int:
    root = Path(args.root).expanduser()
    schema_dir = root / "core" / "schemas"
    schema_dir.mkdir(parents=True, exist_ok=True)
    for filename, schema in SCHEMAS.items():
        data = {"$schema": "https://json-schema.org/draft/2020-12/schema"}
        data.update(schema)
        write_json(schema_dir / filename, data)
    print(f"Schemas written to {schema_dir}")
    return 0


def validate_toolkit(root: Path) -> list[str]:
    errors = []
    required = [
        "README.md",
        "AGENTS.md",
        "CLAUDE.md",
        "docs/master-plan.md",
        "core/principles.md",
        "core/mode-router.md",
        "playbooks/new-project.md",
        "playbooks/existing-project-audit.md",
        "playbooks/remediation.md",
        "playbooks/feature.md",
        "playbooks/bug-fix.md",
        "playbooks/review.md",
        "playbooks/release.md",
        "agents/README.md",
        "templates/audit-report.md",
        "stack-packs/web.md",
        "stack-packs/backend.md",
        "adapters/README.md",
        "evals/README.md",
        "provenance/sources.md",
        "tools/os.py",
        "tools/engineering_os.py",
    ]
    for item in required:
        if not (root / item).exists():
            errors.append(f"Missing {item}")
    skills_dir = root / "skills"
    if skills_dir.exists():
        for skill_file in sorted(skills_dir.glob("*/SKILL.md")):
            text = read_text(skill_file)
            if not text.startswith("---"):
                errors.append(f"Skill missing frontmatter: {rel(skill_file, root)}")
            if "name:" not in text or "description:" not in text:
                errors.append(f"Skill missing name or description: {rel(skill_file, root)}")
    schema_dir = root / "core" / "schemas"
    if schema_dir.exists():
        for schema_file in sorted(schema_dir.glob("*.json")):
            if load_json(schema_file) is None:
                errors.append(f"Invalid JSON schema: {rel(schema_file, root)}")
    return errors


def command_validate(args) -> int:
    errors = validate_toolkit(Path(args.root).expanduser())
    if errors:
        print("Toolkit validation FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Toolkit validation PASSED")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="engineering-os")
    sub = parser.add_subparsers(dest="command", required=True)

    doctor = sub.add_parser("doctor", help="Detect project stack, commands, and risk areas")
    doctor.add_argument("--project", required=True)
    doctor.add_argument("--out")
    doctor.set_defaults(func=command_doctor)

    audit = sub.add_parser("audit", help="Create read-only audit inventory files")
    audit.add_argument("--project", required=True)
    audit.add_argument("--out")
    audit.set_defaults(func=command_audit)

    new_task = sub.add_parser("new-task", help="Create task evidence pack")
    new_task.add_argument("--id", required=True)
    new_task.add_argument("--title", required=True)
    new_task.add_argument("--out", default=".evidence")
    new_task.add_argument("--playbook", default="feature")
    new_task.add_argument("--risk", choices=["green", "yellow", "red"], default="yellow")
    new_task.add_argument("--project-type", choices=["new", "existing"], default="existing")
    new_task.set_defaults(func=command_new_task)

    check = sub.add_parser("check-evidence", help="Validate evidence pack")
    check.add_argument("--pack", required=True)
    check.set_defaults(func=command_check_evidence)

    finding = sub.add_parser("new-finding", help="Create finding JSON")
    finding.add_argument("--id", required=True)
    finding.add_argument("--title", required=True)
    finding.add_argument("--severity", choices=["P0", "P1", "P2", "P3"], default="P1")
    finding.add_argument("--confidence", choices=["low", "medium", "high"], default="medium")
    finding.add_argument("--area", required=True)
    finding.add_argument("--evidence", required=True)
    finding.add_argument("--impact", required=True)
    finding.add_argument("--blast-radius", default="")
    finding.add_argument("--root-cause", required=True)
    finding.add_argument("--suggested-fix", required=True)
    finding.add_argument("--required-test", required=True)
    finding.add_argument("--effort", choices=["small", "medium", "large"], default="medium")
    finding.add_argument("--approval-required", action="store_true")
    finding.add_argument("--status", default="confirmed")
    finding.add_argument("--out", required=True)
    finding.set_defaults(func=command_new_finding)

    schemas = sub.add_parser("init-schemas", help="Generate JSON schemas")
    schemas.add_argument("--root", default=".")
    schemas.set_defaults(func=command_init_schemas)

    validate = sub.add_parser("validate", help="Validate Engineering OS toolkit")
    validate.add_argument("--root", default=".")
    validate.set_defaults(func=command_validate)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
