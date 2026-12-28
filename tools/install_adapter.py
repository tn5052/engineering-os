#!/usr/bin/env python3
"""Install Engineering OS skills into an agent-specific project layout."""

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
    "generic": {"skills": ".engineering-os/skills", "pointer": "ENGINEERING_OS.md"},
    "opencode": {"skills": ".opencode/skills", "pointer": "AGENTS.md"},
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pointer_text(agent, skill_dir):
    prefix = ""
    if agent == "cursor":
        prefix = "---\nalwaysApply: true\n---\n\n"
    return prefix + "\n".join([
        MARKER,
        "# Engineering OS",
        "",
        "Before editing, classify: new or existing project, green/yellow/red risk, playbook, evidence required.",
        "Existing project means audit before change. Audit mode is read-only unless fixes are requested.",
        "Do not claim done without evidence. Do not weaken tests. Search reuse before creating new code.",
        f"Load only needed skills from `{skill_dir}`.",
        "Core rule: AI proposes, tools measure, gates decide, evidence proves, human approves risk.",
        END_MARKER,
        "",
    ])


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


def install(toolkit, project, agent, force=False):
    skills_src = toolkit / "skills"
    if not skills_src.exists():
        raise SystemExit(f"Missing skills folder: {skills_src}")
    skill_dir = AGENTS[agent]["skills"]
    files = []
    errors = []
    for skill in sorted(path for path in skills_src.iterdir() if path.is_dir()):
        src = skill / "SKILL.md"
        if not src.exists():
            continue
        dest = project / skill_dir / skill.name / "SKILL.md"
        rel = str(dest.relative_to(project))
        if dest.exists() and sha256(dest) != sha256(src) and not force:
            errors.append(f"Refusing to overwrite changed file: {rel}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        files.append({"path": rel, "sha256": sha256(dest), "source": f"skills/{skill.name}/SKILL.md"})
    if errors:
        raise SystemExit("\n".join(errors) + "\nUse --force only after reviewing drift.")
    pointer = write_pointer(project, agent, skill_dir, force=force)
    files.append({"path": pointer, "sha256": sha256(project / pointer), "source": "generated-pointer"})
    manifest = {"agent": agent, "skill_dir": skill_dir, "files": files}
    manifest_path = project / ".engineering-os" / "adapter-manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def check(project):
    manifest_path = project / ".engineering-os" / "adapter-manifest.json"
    if not manifest_path.exists():
        return {"ok": False, "errors": ["missing .engineering-os/adapter-manifest.json"]}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors = []
    for item in manifest.get("files", []):
        path = project / item["path"]
        if not path.exists():
            errors.append(f"missing {item['path']}")
        elif item.get("source") != "generated-pointer" and sha256(path) != item.get("sha256"):
            errors.append(f"drift {item['path']}")
        elif item.get("source") == "generated-pointer" and MARKER not in path.read_text(encoding="utf-8"):
            errors.append(f"pointer marker missing {item['path']}")
    return {"ok": not errors, "agent": manifest.get("agent"), "files": len(manifest.get("files", [])), "errors": errors}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install or check Engineering OS adapter.")
    parser.add_argument("--toolkit", default=".")
    parser.add_argument("--project", required=True)
    parser.add_argument("--agent", choices=sorted(AGENTS), default="generic")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    project = Path(args.project)
    if args.check:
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
    manifest = install(Path(args.toolkit), project, args.agent, force=args.force)
    if args.json:
        print(json.dumps(manifest, indent=2, sort_keys=True))
    else:
        print(f"Installed Engineering OS for {args.agent}: {len(manifest['files'])} files")
        print(f"Skills: {manifest['skill_dir']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
