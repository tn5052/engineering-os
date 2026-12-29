#!/usr/bin/env python3
"""Extended Engineering OS toolkit validation."""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_fixtures import validate as validate_fixture_files

REQUIRED_PATHS = [
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "install.sh",
    "core/mode-router.md",
    "core/principles.md",
    "core/schemas/handoff.schema.json",
    "docs/quick-start.md",
    "docs/how-to-use.md",
    "docs/master-plan.md",
    "playbooks/new-project.md",
    "playbooks/existing-project-audit.md",
    "playbooks/remediation.md",
    "playbooks/feature.md",
    "playbooks/bug-fix.md",
    "playbooks/code-cleanup.md",
    "playbooks/review.md",
    "playbooks/release.md",
    "stack-packs/README.md",
    "stack-packs/web.md",
    "stack-packs/backend.md",
    "stack-packs/nextjs-commerce.md",
    "stack-packs/python-api.md",
    "stack-packs/mobile.md",
    "adapters/README.md",
    "gates/README.md",
    "gates/run_gates.py",
    "gates/check_ui_quality.py",
    "gates/check_db_quality.py",
    "gates/check_perf_static.py",
    "gates/check_hardcoded.py",
    "gates/check_diff_bloat.py",
    "gates/check_scope.py",
    "gates/check_secrets.py",
    "gates/check_test_weakening.py",
    "gates/check_architecture_boundaries.py",
    "gates/check_performance_budget.py",
    "gates/check_duplication.py",
    "gates/check_unused_exports.py",
    "gates/check_debt_ratchet.py",
    "gates/check_migration_safety.py",
    "gates/check_dependency_change.py",
    "gates/check_token_budget.py",
    "tools/os.py",
    "tools/engineering_os.py",
    "tools/check_fixtures.py",
    "tools/agent_eval.py",
    "tools/install_adapter.py",
    "tools/update_registry.py",
    "tools/check_toolkit.py",
    "evals/README.md",
    "evals/skill-triggers.md",
    "evals/fixtures/README.md",
    "evals/agent-runs/README.md",
    "templates/database-api-scorecard.md",
    "templates/design-system-config.md",
    "templates/token-budget-config.md",
    "templates/github-actions-engineering-os.yml",
    "third-party/README.md",
    "third-party/registry.json",
]

SKILL_EVALS = {
    "code-bloat-control": "evals/code-bloat-control.md",
    "architecture-boundaries": "evals/architecture-boundaries.md",
    "performance-accessibility-gate": "evals/performance-accessibility-gate.md",
    "test-quality-gate": "evals/test-quality-gate.md",
    "design-system-gate": "evals/design-system-gate.md",
    "database-api-evaluator": "evals/database-api-evaluator.md",
    "token-cost-control": "evals/token-cost-control.md",
}

EXPECTED_FIXTURES = {
    "bloated-ai",
    "broken-checkout",
    "clean-control",
    "coupled-commerce",
    "docs-drift",
    "messy-legacy",
    "slow-inaccessible-commerce",
    "vulnerable-api",
    "weak-tests",
}

AUDITED_THIRD_PARTY = {
    "anthropic-webapp-testing": "eval",
    "anthropic-frontend-design": "adapted",
    "anthropic-skill-creator": "eval",
    "anthropic-mcp-builder": "eval",
    "superpowers": "adapted",
    "vercel-react-best-practices": "eval",
    "context7": "eval",
    "cloudflare-security-audit": "adapted",
    "pstack": "adapted",
}


def validate_required(root):
    return [f"missing {item}" for item in REQUIRED_PATHS if not (root / item).exists()]


def validate_skills(root):
    errors = []
    skills_dir = root / "skills"
    if not skills_dir.exists():
        return ["missing skills"]
    for skill_dir in sorted(path for path in skills_dir.iterdir() if path.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            errors.append(f"missing skills/{skill_dir.name}/SKILL.md")
            continue
        text = skill_file.read_text(encoding="utf-8", errors="ignore")
        if not text.startswith("---"):
            errors.append(f"skill missing frontmatter: {skill_dir.name}")
            continue
        name_match = re.search(r"^name:\s*(.+)$", text, re.M)
        if not name_match or name_match.group(1).strip() != skill_dir.name:
            errors.append(f"skill name mismatch: {skill_dir.name}")
        if not re.search(r"^description:\s*.+", text, re.M):
            errors.append(f"skill missing description: {skill_dir.name}")
    for skill, eval_path in SKILL_EVALS.items():
        if not (root / "skills" / skill / "SKILL.md").exists():
            errors.append(f"missing evaluated skill: {skill}")
        if not (root / eval_path).exists():
            errors.append(f"missing skill eval: {eval_path}")
    return errors


def validate_fixtures(root):
    result = validate_fixture_files(root)
    errors = list(result["errors"])
    missing = EXPECTED_FIXTURES - set(result["fixtures"])
    for fixture in sorted(missing):
        errors.append(f"missing fixture: {fixture}")
    return errors


def is_pending(value):
    return value is None or str(value).strip().lower() in {"", "pending", "null", "unknown"}


def validate_registry(root):
    path = root / "third-party" / "registry.json"
    if not path.exists():
        return ["missing third-party/registry.json"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [f"invalid third-party registry json: {error}"]
    items = data.get("items", []) if isinstance(data, dict) else []
    by_id = {item.get("id"): item for item in items if isinstance(item, dict)}
    errors = []
    for item_id, expected_status in AUDITED_THIRD_PARTY.items():
        item = by_id.get(item_id)
        if not item:
            errors.append(f"registry missing audited item: {item_id}")
            continue
        status = item.get("status")
        if status != expected_status and status != "approved-optional":
            errors.append(f"registry status not updated: {item_id} is {status}, expected {expected_status}")
        audit_file = item.get("audit_file")
        if is_pending(audit_file) or not (root / str(audit_file)).exists():
            errors.append(f"registry audit file missing: {item_id} -> {audit_file}")
        if is_pending(item.get("source_url")):
            errors.append(f"registry source_url pending: {item_id}")
        if is_pending(item.get("license")):
            errors.append(f"registry license pending: {item_id}")
        if not item.get("eval_cases"):
            errors.append(f"registry eval_cases empty: {item_id}")
        if status == "approved-optional" and is_pending(item.get("pinned_ref")):
            errors.append(f"approved-optional without pinned_ref: {item_id}")
    return errors


def validate(root):
    root = Path(root)
    errors = []
    errors.extend(validate_required(root))
    errors.extend(validate_skills(root))
    errors.extend(validate_fixtures(root))
    errors.extend(validate_registry(root))
    return {"ok": not errors, "errors": errors}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate extended Engineering OS toolkit structure.")
    parser.add_argument("--root", default=".")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = validate(Path(args.root))
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    elif result["ok"]:
        print("Extended toolkit validation PASSED")
    else:
        print("Extended toolkit validation FAILED")
        for error in result["errors"]:
            print("- " + error)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
