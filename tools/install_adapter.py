#!/usr/bin/env python3
"""Install Engineering OS into an agent-specific project layout.

Simple use, from inside your project folder:

    python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
    python3 ~/tools/engineering-os/tools/install_adapter.py check
    python3 ~/tools/engineering-os/tools/install_adapter.py list

Old flag style still works:

    python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent codex

Installed runtime pack:
- Skills go to the agent skill folder, for example .agents/skills/.
- Playbooks, core, agents, stack-packs, templates, and gates go to
  .engineering-os/ inside the project, so the agent can actually read them.
- .engineering-os/plan.md holds plan and approval state.
- Evals, third-party files, provenance, and toolkit tests are not copied.
  They are not runtime files for a user project.
"""

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

MARKER = "<!-- engineering-os:start -->"
END_MARKER = "<!-- engineering-os:end -->"

AGENTS = {
    "antigravity": {"skills": ".agents/skills", "pointer": ".agents/rules/engineering-os.md"},
    "claude": {"skills": ".claude/skills", "pointer": "CLAUDE.md"},
    "codex": {"skills": ".agents/skills", "pointer": "AGENTS.md"},
    "copilot": {"skills": ".github/skills", "pointer": ".github/muse-instructions.md"},
    "cursor": {"skills": ".cursor/skills", "pointer": ".cursor/rules/engineering-os.mdc"},
    "freebuff": {"skills": ".agents/skills", "pointer": "AGENTS.md"},
    "generic": {"skills": ".engineering-os/skills", "pointer": "ENGINEERING_OS.md"},
    "opencode": {"skills": ".opencode/skills", "pointer": "AGENTS.md"},
}

AGENT_NOTES = {
    "freebuff": "Freebuff: skills load as /skill:<name>, example /skill:mode-router.",
}

# Runtime folders copied into <project>/.engineering-os/<folder>/.
# Without these, skills and playbooks reference files the agent cannot read.
RUNTIME_DIRS = ("playbooks", "core", "agents", "stack-packs", "templates", "gates")
RUNTIME_FILES = ("docs/how-to-use.md",)
SKIP_DIRS = {"__pycache__"}

PLAN_TEXT = """# Engineering OS Plan

status: draft
approved_phase: none
max_files: 10
max_lines: 600

## Plan

Not written yet.

## Approval

Status changes to approved only after explicit user approval for a named phase.
Approval for one phase is not approval for the next phase or the full app.
"""


def default_toolkit():
    return Path(__file__).resolve().parents[1]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pointer_text(agent, skill_dir):
    prefix = ""
    if agent == "cursor":
        prefix = "---\nalwaysApply: true\n---\n\n"
    lines = [
        MARKER,
        "# Engineering OS",
        "",
        "Runtime files are installed in this project:",
        f"- Skills: `{skill_dir}/<name>/SKILL.md`. Load only needed skills.",
        "- Playbooks: `.engineering-os/playbooks/`",
        "- Core router and principles: `.engineering-os/core/`",
        "- Stack packs: `.engineering-os/stack-packs/`",
        "- Templates: `.engineering-os/templates/`",
        "- Gates: `.engineering-os/gates/`",
        "- Local CLI: `python3 .engineering-os/eos.py gates` (also `doctor`, `audit`, `adr`, `memory`, `checkpoint`, `stats`)",
        "- Agent roles: `.engineering-os/agents/`",
        "- How to use: `.engineering-os/docs/how-to-use.md`",
        "- Plan and approval state: `.engineering-os/plan.md`",
        "- Architect memory: `.engineering-os/decisions/` and `.engineering-os/lessons.jsonl`",
        "",
        "Reference mapping: when a skill or playbook mentions `core/`, `playbooks/`,",
        "`stack-packs/`, `templates/`, `gates/`, or `agents/`, read it under",
        f"`.engineering-os/`. When it mentions `skills/<name>/SKILL.md`, read `{skill_dir}/<name>/SKILL.md`.",
        "",
        "HARD APPROVAL GATE:",
        "- Before editing, classify: new or existing project, green/yellow/red risk, playbook, evidence required.",
        "- New project, remediation, red risk, or expected change over 5 files or 300 lines:",
        "  first reply is plan only. No Write, Edit, package install, migration, or code generation.",
        "  End the reply with: WAITING FOR APPROVAL",
        "- Build starts only after explicit user approval for a named phase, for example APPROVED PHASE 1.",
        "  Approval for one phase is not approval for the next phase or the full app.",
        "- If instructions conflict, the stricter instruction wins. Plan-only plus a build spec in",
        "  the same prompt means plan only, and the spec is context. Stop and ask if still unclear.",
        "- `.engineering-os/plan.md` status must be approved before a large build.",
        "  Change status only after explicit user approval.",
        "- Existing project audit is read-only unless fixes are requested and approved.",
        "- Stay inside the approved file and line budget. Budget cross means stop and ask.",
        "- Do not claim done without evidence. Do not weaken tests. Search reuse before creating new code.",
        "- Never hardcode URLs, ports, local paths, secrets, magic values, or tokens; reuse existing config/env/constants or add one.",
        "",
        "Core rule: AI proposes, tools measure, gates decide, evidence proves, human approves risk.",
    ]
    if agent in AGENT_NOTES:
        lines.append(AGENT_NOTES[agent])
    lines.extend([END_MARKER, ""])
    return prefix + "\n".join(lines)


def write_pointer(project, agent, skill_dir, force=False):
    rel = AGENTS[agent]["pointer"]
    path = project / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    block = pointer_text(agent, skill_dir)
    if not path.exists():
        path.write_text(block, encoding="utf-8")
        return rel
    text = path.read_text(encoding="utf-8")
    if MARKER in text and END_MARKER in text:
        start = text.index(MARKER)
        end = text.index(END_MARKER) + len(END_MARKER)
        # Preserve cursor frontmatter outside the marker block.
        new_text = text[:start] + block[block.index(MARKER):].rstrip() + text[end:]
        if not new_text.endswith("\n"):
            new_text += "\n"
        path.write_text(new_text, encoding="utf-8")
        return rel
    if agent == "cursor" and not force:
        raise SystemExit(f"Pointer exists without Engineering OS marker: {rel}. Use --force to append.")
    path.write_text(text.rstrip() + "\n\n" + block, encoding="utf-8")
    return rel


def planned_copies(toolkit, project, skill_dir):
    """Return list of (source_path, dest_rel, source_rel) for every copied file."""
    planned = []
    skills_src = toolkit / "skills"
    for skill in sorted(path for path in skills_src.iterdir() if path.is_dir()):
        src = skill / "SKILL.md"
        if not src.exists():
            continue
        planned.append((src, f"{skill_dir}/{skill.name}/SKILL.md", f"skills/{skill.name}/SKILL.md"))
    for folder in RUNTIME_DIRS:
        src_dir = toolkit / folder
        if not src_dir.exists():
            continue
        for src in sorted(path for path in src_dir.rglob("*") if path.is_file()):
            rel = src.relative_to(src_dir)
            if any(part in SKIP_DIRS or part.startswith(".") for part in rel.parts):
                continue
            if src.suffix == ".pyc":
                continue
            planned.append((src, f".engineering-os/{folder}/{rel.as_posix()}", f"{folder}/{rel.as_posix()}"))
    for rel in RUNTIME_FILES:
        src = toolkit / rel
        if src.exists():
            planned.append((src, f".engineering-os/{rel}", rel))
    eos_cli_src = toolkit / "tools" / "engineering_os.py"
    if eos_cli_src.exists():
        planned.append((eos_cli_src, ".engineering-os/eos.py", "tools/engineering_os.py"))
    return planned


def install(toolkit, project, agent, force=False):
    toolkit = Path(toolkit)
    project = Path(project)
    skills_src = toolkit / "skills"
    if not skills_src.exists():
        raise SystemExit(
            f"Missing skills folder: {skills_src}\n"
            "Run this script from the engineering-os repo, or pass --toolkit /path/to/engineering-os."
        )
    project.mkdir(parents=True, exist_ok=True)
    skill_dir = AGENTS[agent]["skills"]
    planned = planned_copies(toolkit, project, skill_dir)
    errors = []
    for src, dest_rel, _source_rel in planned:
        dest = project / dest_rel
        if dest.exists() and sha256(dest) != sha256(src) and not force:
            errors.append(f"Refusing to overwrite changed file: {dest_rel}")
    if errors:
        raise SystemExit("\n".join(errors) + "\nUse --force only after reviewing drift.")
    files = []
    for src, dest_rel, source_rel in planned:
        dest = project / dest_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        files.append({"path": dest_rel, "sha256": sha256(dest), "source": source_rel})
    # Plan file and architect memory are user/agent state. Never overwrite on reinstall.
    plan_path = project / ".engineering-os" / "plan.md"
    plan_path.parent.mkdir(parents=True, exist_ok=True)
    if not plan_path.exists():
        plan_path.write_text(PLAN_TEXT, encoding="utf-8")
    (project / ".engineering-os" / "decisions").mkdir(parents=True, exist_ok=True)
    lessons_path = project / ".engineering-os" / "lessons.jsonl"
    if not lessons_path.exists():
        lessons_path.write_text("", encoding="utf-8")
    files.append({"path": ".engineering-os/plan.md", "sha256": sha256(plan_path), "source": "generated-plan"})
    pointer = write_pointer(project, agent, skill_dir, force=force)
    files.append({"path": pointer, "sha256": sha256(project / pointer), "source": "generated-pointer"})
    manifest = {
        "agent": agent,
        "skill_dir": skill_dir,
        "pointer": pointer,
        "runtime_dir": ".engineering-os",
        "plan": ".engineering-os/plan.md",
        "files": files,
    }
    manifest_path = project / ".engineering-os" / "adapter-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def check(project):
    project = Path(project)
    manifest_path = project / ".engineering-os" / "adapter-manifest.json"
    if not manifest_path.exists():
        return {"ok": False, "errors": ["missing .engineering-os/adapter-manifest.json"]}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors = []
    for item in manifest.get("files", []):
        path = project / item["path"]
        if not path.exists():
            errors.append(f"missing {item['path']}")
        elif item.get("source") == "generated-pointer":
            if MARKER not in path.read_text(encoding="utf-8"):
                errors.append(f"pointer marker missing {item['path']}")
        elif item.get("source") == "generated-plan":
            if "status:" not in path.read_text(encoding="utf-8"):
                errors.append(f"plan status missing {item['path']}")
        elif sha256(path) != item.get("sha256"):
            errors.append(f"drift {item['path']}")
    return {"ok": not errors, "agent": manifest.get("agent"), "files": len(manifest.get("files", [])), "errors": errors}


def print_agents():
    print("Agents:")
    for name in sorted(AGENTS):
        print(f"- {name}: pointer {AGENTS[name]['pointer']}, skills {AGENTS[name]['skills']}")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Install or check Engineering OS adapter. Simple use: install_adapter.py freebuff"
    )
    parser.add_argument(
        "target",
        nargs="?",
        choices=sorted(AGENTS) + ["check", "list"],
        help="Agent name to install, or check, or list. Example: freebuff",
    )
    parser.add_argument("--toolkit", default=None, help="Engineering OS repo path. Default: auto from this script.")
    parser.add_argument("--project", default=".", help="Your project folder. Default: current folder.")
    parser.add_argument("--agent", choices=sorted(AGENTS), default=None, help="Old flag style. Same as target.")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--list-agents", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    if args.list_agents or args.target == "list":
        print_agents()
        return 0

    if args.agent and args.target in AGENTS and args.agent != args.target:
        parser.error(f"target {args.target} and --agent {args.agent} do not match")

    project = Path(args.project).expanduser()
    if args.check or args.target == "check":
        result = check(project)
        if args.json:
            print(json.dumps(result, indent=2, sort_keys=True))
        elif result["ok"]:
            print(f"Adapter OK: {result['agent']} ({result['files']} files)")
        else:
            print("Adapter drift FAILED")
            for error in result["errors"]:
                print("- " + error)
        return 0 if result["ok"] else 1

    agent = args.agent or (args.target if args.target in AGENTS else None) or "generic"
    toolkit = Path(args.toolkit).expanduser() if args.toolkit else default_toolkit()
    manifest = install(toolkit, project, agent, force=args.force)
    if args.json:
        print(json.dumps(manifest, indent=2, sort_keys=True))
    else:
        print(f"Installed Engineering OS for {agent}: {len(manifest['files'])} files")
        print(f"Pointer: {manifest['pointer']}")
        print(f"Skills: {manifest['skill_dir']}")
        print("Runtime: .engineering-os/ (playbooks, core, agents, stack-packs, templates, gates, eos.py)")
        print("Plan: .engineering-os/plan.md (status draft until you approve a phase)")
        print("Quick commands: python3 .engineering-os/eos.py doctor | gates | audit | adr | memory | stats")
        print("")
        print(f"Next: open {agent} in this project and paste:")
        print("Use Engineering OS. First route this task: new or existing, risk, playbook, skills, gates, evidence.")
        print("New project or large task: plan only, end with WAITING FOR APPROVAL.")
        print("Existing project audit: read-only first. Do not change code yet.")
        print("")
        print("Check drift later: run this same script with check instead of the agent name.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
