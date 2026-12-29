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

VALID_ROLES = [
    "Lead",
    "Scout",
    "Architect",
    "Auditor",
    "Bloat Auditor",
    "Implementer",
    "Cleanup Implementer",
    "Tester",
    "Security Reviewer",
    "Performance Reviewer",
    "Independent Reviewer",
    "Release Agent",
]

IMPLEMENTER_ROLES = {"Implementer", "Cleanup Implementer"}

VALID_HANDOFF_STATUSES = ["handed-off", "accepted", "blocked", "completed"]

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
    "handoff.schema.json": {
        "title": "Engineering OS Handoff",
        "type": "object",
        "required": [
            "task_id",
            "phase",
            "from_role",
            "to_role",
            "actor_id",
            "scope_files",
            "artifacts",
            "decisions",
            "open_risks",
            "status",
            "created_at",
        ],
        "properties": {
            "task_id": {"type": "string"},
            "phase": {"type": "string"},
            "from_role": {"type": "string", "enum": VALID_ROLES},
            "to_role": {"type": "string", "enum": VALID_ROLES},
            "actor_id": {"type": "string", "minLength": 1},
            "scope_files": {"type": "array", "items": {"type": "string"}},
            "artifacts": {"type": "array", "items": {"type": "string"}},
            "decisions": {"type": "array", "items": {"type": "string"}},
            "open_risks": {"type": "array", "items": {"type": "string"}},
            "status": {"type": "string", "enum": VALID_HANDOFF_STATUSES},
            "created_at": {"type": "string"},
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


def _split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


def _slugify(text: str, max_len: int = 50) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:max_len] or "item"


def validate_handoffs(pack: Path) -> list[str]:
    errors: list[str] = []
    handoffs_dir = pack / "handoffs"
    if not handoffs_dir.exists():
        return errors
    files = sorted(handoffs_dir.glob("*.json"))
    if not files:
        return errors

    required_fields = [
        "task_id",
        "phase",
        "from_role",
        "to_role",
        "actor_id",
        "scope_files",
        "artifacts",
        "decisions",
        "open_risks",
        "status",
        "created_at",
    ]
    implementer_actors: set[str] = set()
    reviewer_actors: set[str] = set()

    for path in files:
        data = load_json(path)
        if not isinstance(data, dict):
            errors.append(f"Invalid handoff JSON: handoffs/{path.name}")
            continue
        for field in required_fields:
            if field not in data:
                errors.append(f"Handoff handoffs/{path.name} missing {field}")
        from_role = data.get("from_role")
        to_role = data.get("to_role")
        actor_id = str(data.get("actor_id", "")).strip()
        status = data.get("status")
        if from_role not in VALID_ROLES:
            errors.append(f"Handoff handoffs/{path.name} has invalid from_role: {from_role}")
        if to_role not in VALID_ROLES:
            errors.append(f"Handoff handoffs/{path.name} has invalid to_role: {to_role}")
        if not actor_id:
            errors.append(f"Handoff handoffs/{path.name} has empty actor_id")
        if status not in VALID_HANDOFF_STATUSES:
            errors.append(f"Handoff handoffs/{path.name} has invalid status: {status}")

        if from_role in IMPLEMENTER_ROLES and actor_id:
            implementer_actors.add(actor_id)
        if from_role == "Independent Reviewer" and actor_id:
            reviewer_actors.add(actor_id)
        elif to_role == "Independent Reviewer" and status == "completed" and actor_id:
            reviewer_actors.add(actor_id)

    overlap = implementer_actors & reviewer_actors
    if overlap:
        errors.append(
            "Separation of duties violated: Independent Reviewer actor_id matches Implementer actor_id "
            f"({', '.join(sorted(overlap))})"
        )
    return errors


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
    errors.extend(validate_handoffs(pack))
    return errors


def command_handoff(args) -> int:
    pack = Path(args.pack).expanduser()
    handoffs_dir = pack / "handoffs"
    handoffs_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(handoffs_dir.glob("*.json"))
    next_num = 1
    for item in existing:
        match = re.match(r"^(\d+)-", item.name)
        if match:
            next_num = max(next_num, int(match.group(1)) + 1)
    task = load_json(pack / "task.json")
    task_id = task.get("id", pack.name) if isinstance(task, dict) else pack.name
    from_slug = _slugify(args.from_role, 24)
    to_slug = _slugify(args.to_role, 24)
    filename = f"{next_num:03d}-{from_slug}-to-{to_slug}.json"
    record = {
        "task_id": task_id,
        "phase": args.phase,
        "from_role": args.from_role,
        "to_role": args.to_role,
        "actor_id": args.actor_id,
        "scope_files": _split_csv(args.scope),
        "artifacts": _split_csv(args.artifacts),
        "decisions": _split_csv(args.decisions),
        "open_risks": _split_csv(args.open_risks),
        "status": args.status,
        "created_at": now_iso(),
    }
    out_path = handoffs_dir / filename
    write_json(out_path, record)
    print(f"Handoff written to {out_path}")
    return 0


def command_new_adr(args) -> int:
    project = Path(args.project).expanduser().resolve()
    decisions_dir = project / ".engineering-os" / "decisions"
    decisions_dir.mkdir(parents=True, exist_ok=True)
    next_num = 1
    for item in sorted(decisions_dir.glob("ADR-*.md")):
        match = re.match(r"^ADR-(\d+)-", item.name)
        if match:
            next_num = max(next_num, int(match.group(1)) + 1)
    adr_id = f"ADR-{next_num:03d}"
    slug = _slugify(args.title, 50)
    filename = f"{adr_id}-{slug}.md"
    adr_path = decisions_dir / filename
    invariants = _split_csv(args.invariants)
    tags = _split_csv(args.tags)
    created_at = now_iso()

    lines = [
        f"# {adr_id}: {args.title}",
        "",
        f"Status: {args.status}",
        f"Created: {created_at}",
        f"Tags: {', '.join(tags) if tags else 'none'}",
        "",
        "## Context",
        "",
        args.context,
        "",
        "## Decision",
        "",
        args.decision,
        "",
        "## Rejected Alternatives",
        "",
        args.rejected or "None recorded.",
        "",
        "## Invariants",
        "",
    ]
    if invariants:
        for inv in invariants:
            lines.append(f"- {inv}")
    else:
        lines.append("- None specified.")
    lines.append("")
    write_text(adr_path, "\n".join(lines))

    lessons_path = project / ".engineering-os" / "lessons.jsonl"
    lessons_path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "id": adr_id,
        "title": args.title,
        "status": args.status,
        "decision": args.decision,
        "rejected": args.rejected,
        "invariants": invariants,
        "tags": tags,
        "file": str(adr_path.relative_to(project)),
        "created_at": created_at,
    }
    with lessons_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True) + "\n")
    print(f"ADR written to {adr_path}")
    return 0


def search_memory(project: Path, query: str, limit: int = 5) -> list[dict]:
    project = project.expanduser().resolve()
    keywords = [tok for tok in re.split(r"[\s,]+", query.lower()) if tok]
    if not keywords:
        return []
    eos_dir = project / ".engineering-os"
    lessons_path = eos_dir / "lessons.jsonl"
    decisions_dir = eos_dir / "decisions"

    candidates: list[dict] = []
    indexed_files: set[str] = set()
    if lessons_path.exists():
        for line in read_text(lessons_path).splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(item, dict):
                continue
            indexed_files.add(str(item.get("file", "")))
            haystack = " ".join(
                [
                    str(item.get("id", "")),
                    str(item.get("title", "")),
                    str(item.get("decision", "")),
                    str(item.get("rejected", "")),
                    " ".join(item.get("invariants", []) or []),
                    " ".join(item.get("tags", []) or []),
                ]
            ).lower()
            score = sum(haystack.count(kw) for kw in keywords)
            if score > 0:
                candidates.append({"score": score, **item})

    if decisions_dir.exists():
        for md in sorted(decisions_dir.glob("*.md")):
            rel_path = rel(md, project)
            if rel_path in indexed_files:
                continue
            text = read_text(md)
            haystack = (md.name + " " + text).lower()
            score = sum(haystack.count(kw) for kw in keywords)
            if score > 0:
                first_line = text.splitlines()[0].lstrip("# ").strip() if text else md.stem
                candidates.append(
                    {
                        "score": score,
                        "id": md.stem.split("-", 2)[0] + "-" + md.stem.split("-", 2)[1] if md.stem.startswith("ADR-") and len(md.stem.split("-")) >= 2 else md.stem,
                        "title": first_line,
                        "file": rel_path,
                        "decision": "",
                        "invariants": [],
                        "tags": [],
                    }
                )

    candidates.sort(key=lambda item: (-item["score"], item.get("id", "")))
    return candidates[: max(limit, 1)]


def command_search_memory(args) -> int:
    matches = search_memory(Path(args.project), args.query, limit=args.limit)
    if args.json:
        print(json.dumps({"query": args.query, "count": len(matches), "matches": matches}, indent=2, sort_keys=True))
        return 0
    if not matches:
        print(f"No memory matches for: {args.query}")
        return 0
    for item in matches:
        print(f"- [{item.get('id', 'ADR')}] {item.get('title', '')} (score={item['score']}) -> {item.get('file', '')}")
        if item.get("decision"):
            print(f"  Decision: {item['decision'][:140]}")
    return 0


def command_checkpoint(args) -> int:
    project = Path(args.project).expanduser().resolve()
    if not (project / ".git").exists():
        print(f"Error: {project} is not a git repository.", file=sys.stderr)
        return 1
    if args.action == "status":
        res = subprocess.run(
            ["git", "-C", str(project), "tag", "--list", "eos/*", "--sort=-creatordate"],
            capture_output=True,
            text=True,
            check=False,
        )
        tags = [line.strip() for line in res.stdout.splitlines() if line.strip()]
        if tags:
            print("Checkpoints:")
            for tag in tags:
                print(f"- {tag}")
        else:
            print("No eos/* checkpoints found.")
        return 0

    phase = args.phase or "phase-1"
    phase_slug = _slugify(phase, 30)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    tag = f"eos/{phase_slug}-{stamp}"
    branch_res = subprocess.run(
        ["git", "-C", str(project), "branch", "--show-current"],
        capture_output=True,
        text=True,
        check=False,
    )
    commit_res = subprocess.run(
        ["git", "-C", str(project), "rev-parse", "--short", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    if commit_res.returncode != 0 or not commit_res.stdout.strip():
        print("Error: repository has no HEAD commit to checkpoint.", file=sys.stderr)
        return 1
    branch = branch_res.stdout.strip() or "detached"
    commit = commit_res.stdout.strip()
    tag_res = subprocess.run(
        ["git", "-C", str(project), "tag", tag],
        capture_output=True,
        text=True,
        check=False,
    )
    if tag_res.returncode != 0:
        print(f"Error creating git tag {tag}: {tag_res.stderr.strip()}", file=sys.stderr)
        return 1

    plan_path = project / ".engineering-os" / "plan.md"
    plan_path.parent.mkdir(parents=True, exist_ok=True)
    entry = f"- {phase}: tag `{tag}`, branch `{branch}`, commit `{commit}` ({now_iso()})\n"
    if plan_path.exists():
        text = read_text(plan_path)
        if "## Checkpoints" in text:
            plan_path.write_text(text.rstrip() + "\n" + entry, encoding="utf-8")
        else:
            plan_path.write_text(text.rstrip() + "\n\n## Checkpoints\n\n" + entry, encoding="utf-8")
    else:
        plan_path.write_text(f"# Engineering OS Plan\n\nstatus: draft\n\n## Checkpoints\n\n{entry}", encoding="utf-8")

    print(f"Checkpoint created: {tag} (branch={branch}, commit={commit})")
    print(f"Recorded in: {plan_path}")
    print(f"Safe rollback: git checkout {tag}  OR  git revert {commit}..HEAD")
    return 0


def compute_stats(evidence_root: Path) -> dict:
    evidence_root = evidence_root.expanduser().resolve()
    by_risk: Counter = Counter()
    by_playbook: Counter = Counter()
    by_status: Counter = Counter()
    failing_gates: Counter = Counter()
    total_tasks = 0
    tests_passed_count = 0
    gates_passed_count = 0
    handoff_tasks_count = 0

    if evidence_root.exists():
        for entry in sorted(path for path in evidence_root.iterdir() if path.is_dir()):
            task_path = entry / "task.json"
            if not task_path.exists():
                continue
            total_tasks += 1
            task = load_json(task_path) or {}
            if isinstance(task, dict):
                by_risk[str(task.get("risk", "unknown"))] += 1
                by_playbook[str(task.get("playbook", "unknown"))] += 1
                by_status[str(task.get("status", "unknown"))] += 1

            test_results = load_json(entry / "test-results.json")
            if isinstance(test_results, dict) and test_results.get("tests_passed") is True:
                tests_passed_count += 1

            gate_report = load_json(entry / "gate-report.json")
            if isinstance(gate_report, dict):
                if gate_report.get("ok") is True:
                    gates_passed_count += 1
                for gate in gate_report.get("gates", []) or []:
                    if isinstance(gate, dict) and gate.get("status") == "failed":
                        failing_gates[str(gate.get("gate", "unknown"))] += 1

            handoffs_dir = entry / "handoffs"
            if handoffs_dir.exists() and any(handoffs_dir.glob("*.json")):
                handoff_tasks_count += 1

    return {
        "evidence_root": str(evidence_root),
        "total_tasks": total_tasks,
        "by_risk": dict(sorted(by_risk.items())),
        "by_playbook": dict(sorted(by_playbook.items())),
        "by_status": dict(sorted(by_status.items())),
        "tests_passed_count": tests_passed_count,
        "gates_passed_count": gates_passed_count,
        "handoff_tasks_count": handoff_tasks_count,
        "top_failing_gates": [
            {"gate": gate, "failures": count} for gate, count in failing_gates.most_common(10)
        ],
    }


def command_stats(args) -> int:
    stats = compute_stats(Path(args.evidence))
    if args.json:
        print(json.dumps(stats, indent=2, sort_keys=True))
        return 0
    print("# Engineering OS Telemetry")
    print("")
    print(f"- Evidence root: `{stats['evidence_root']}`")
    print(f"- Total tasks: {stats['total_tasks']}")
    print(f"- Tests passed: {stats['tests_passed_count']}/{stats['total_tasks']}")
    print(f"- Gate runs passed: {stats['gates_passed_count']}")
    print(f"- Tasks with role handoffs: {stats['handoff_tasks_count']}")
    print(f"- By risk: {stats['by_risk'] or 'none'}")
    print(f"- By playbook: {stats['by_playbook'] or 'none'}")
    print(f"- By status: {stats['by_status'] or 'none'}")
    if stats["top_failing_gates"]:
        print("- Top failing gates:")
        for row in stats["top_failing_gates"]:
            print(f"  - {row['gate']}: {row['failures']}")
    else:
        print("- Top failing gates: none")
    return 0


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


def command_run_gates(args) -> int:
    project = Path(args.project).expanduser().resolve()
    candidates = [
        Path(__file__).resolve().parent / "gates" / "run_gates.py",
        Path(__file__).resolve().parents[1] / "gates" / "run_gates.py",
        project / ".engineering-os" / "gates" / "run_gates.py",
    ]
    runner = next((path for path in candidates if path.exists()), None)
    if runner is None:
        print("Error: gates/run_gates.py not found in toolkit or project .engineering-os/gates/.", file=sys.stderr)
        return 1
    cmd = [sys.executable, str(runner), "--project", str(project), "--mode", args.mode]
    if args.changed is not None:
        cmd.append("--changed")
        cmd.extend(args.changed)
    if args.allow:
        cmd.append("--allow")
        cmd.extend(args.allow)
    if args.evidence:
        cmd.extend(["--evidence", args.evidence])
    if args.with_native:
        cmd.append("--with-native")
    if args.json:
        cmd.append("--json")
    result = subprocess.run(cmd, check=False)
    return result.returncode


def _find_installer() -> Path | None:
    candidate = Path(__file__).resolve().parent / "install_adapter.py"
    return candidate if candidate.exists() else None


def command_install(args) -> int:
    installer = _find_installer()
    if installer is None:
        print("Error: install_adapter.py is only available from the Engineering OS toolkit repo.", file=sys.stderr)
        return 1
    cmd = [sys.executable, str(installer), args.agent, "--project", args.project]
    if args.force:
        cmd.append("--force")
    return subprocess.run(cmd, check=False).returncode


def command_check_install(args) -> int:
    installer = _find_installer()
    if installer is None:
        print("Error: install_adapter.py is only available from the Engineering OS toolkit repo.", file=sys.stderr)
        return 1
    cmd = [sys.executable, str(installer), "check", "--project", args.project]
    return subprocess.run(cmd, check=False).returncode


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
    doctor.add_argument("--project", default=".")
    doctor.add_argument("--out")
    doctor.set_defaults(func=command_doctor)

    audit = sub.add_parser("audit", help="Create read-only audit inventory files")
    audit.add_argument("--project", default=".")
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

    run_gates = sub.add_parser("run-gates", aliases=["gates"], help="Auto-select and run matching gates")
    run_gates.add_argument("--project", default=".")
    run_gates.add_argument("--mode", choices=["warn", "block"], default="warn")
    run_gates.add_argument("--changed", nargs="*", default=None)
    run_gates.add_argument("--allow", nargs="*", default=None)
    run_gates.add_argument("--evidence", default=None)
    run_gates.add_argument("--with-native", action="store_true")
    run_gates.add_argument("--json", action="store_true")
    run_gates.set_defaults(func=command_run_gates)

    handoff = sub.add_parser("handoff", help="Record structured team role handoff in evidence pack")
    handoff.add_argument("--pack", required=True)
    handoff.add_argument("--phase", default="phase-1")
    handoff.add_argument("--from-role", required=True, choices=VALID_ROLES)
    handoff.add_argument("--to-role", required=True, choices=VALID_ROLES)
    handoff.add_argument("--actor-id", required=True)
    handoff.add_argument("--scope", default="")
    handoff.add_argument("--artifacts", default="")
    handoff.add_argument("--decisions", default="")
    handoff.add_argument("--open-risks", default="")
    handoff.add_argument("--status", choices=VALID_HANDOFF_STATUSES, default="handed-off")
    handoff.set_defaults(func=command_handoff)

    new_adr = sub.add_parser("new-adr", aliases=["adr"], help="Create numbered ADR and append to lessons.jsonl")
    new_adr.add_argument("--project", default=".")
    new_adr.add_argument("--title", required=True)
    new_adr.add_argument("--context", required=True)
    new_adr.add_argument("--decision", required=True)
    new_adr.add_argument("--rejected", default="")
    new_adr.add_argument("--invariants", default="")
    new_adr.add_argument("--tags", default="")
    new_adr.add_argument("--status", choices=["Proposed", "Accepted", "Superseded", "Deprecated"], default="Accepted")
    new_adr.set_defaults(func=command_new_adr)

    mem = sub.add_parser("search-memory", aliases=["memory"], help="Search ADRs and lessons.jsonl")
    mem.add_argument("--project", default=".")
    mem.add_argument("--query", required=True)
    mem.add_argument("--limit", type=int, default=5)
    mem.add_argument("--json", action="store_true")
    mem.set_defaults(func=command_search_memory)

    checkpoint = sub.add_parser("checkpoint", help="Create or list phase git checkpoints")
    checkpoint.add_argument("action", choices=["create", "status"])
    checkpoint.add_argument("--project", default=".")
    checkpoint.add_argument("--phase", default="phase-1")
    checkpoint.set_defaults(func=command_checkpoint)

    stats = sub.add_parser("stats", help="Summarize engineering telemetry from evidence packs")
    stats.add_argument("--evidence", default=".evidence")
    stats.add_argument("--json", action="store_true")
    stats.set_defaults(func=command_stats)

    install_cmd = sub.add_parser("install", help="Install Engineering OS into a project for an agent")
    install_cmd.add_argument("agent", nargs="?", default="codex")
    install_cmd.add_argument("--project", default=".")
    install_cmd.add_argument("--force", action="store_true")
    install_cmd.set_defaults(func=command_install)

    check_install_cmd = sub.add_parser("check-install", help="Check installed adapter for drift")
    check_install_cmd.add_argument("--project", default=".")
    check_install_cmd.set_defaults(func=command_check_install)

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
