# Engineering OS

Engineering OS is an agent-agnostic toolkit for building new software and auditing or fixing existing software with senior-level process.

It supports two entry paths:

1. **New project**: discover, design, bootstrap, build small verified slices.
2. **Existing project**: safe entry, inventory, baseline, audit, triage, remediation, re-audit.

## Core Rule

**No evidence, no done.**

A task is not complete because code was written. A task is complete when the real artifact was checked and the evidence pack proves it.

## Quick Start

Run the doctor on any project:

```bash
python3 tools/os.py doctor --project /path/to/project
```

Create a read-only audit inventory:

```bash
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
```

Create a task evidence pack:

```bash
python3 tools/os.py new-task --id TASK-001 --title "Fix checkout price" --out .evidence
```

Validate an evidence pack:

```bash
python3 tools/os.py check-evidence --pack .evidence/TASK-001
```

Validate this toolkit:

```bash
python3 tools/os.py validate --root .
python3 -m unittest discover -s tests -v
```

## Repository Map

| Folder | Purpose |
| --- | --- |
| `core/` | Principles, mode router, schemas |
| `playbooks/` | End-to-end workflows |
| `skills/` | Reusable agent skills |
| `agents/` | Agent roles and permissions |
| `gates/` | Deterministic checks |
| `tools/` | CLI tools |
| `templates/` | Project and task templates |
| `adapters/` | Agent adapter notes |
| `stack-packs/` | Stack-specific guidance |
| `evals/` | Fixtures and eval plan |
| `provenance/` | External source tracking |
| `tests/` | Toolkit tests |

## Status

MVP implementation started. Core docs, schemas, playbooks, skills, CLI, gates, and tests are being built in this repo.
