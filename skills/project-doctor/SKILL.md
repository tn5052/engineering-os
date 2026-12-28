---
name: project-doctor
description: Inspect a project to detect stack, manifests, real commands, test setup, CI, environments, risk areas, and documentation drift. Use before audit, feature work, bug fixing, or remediation in an existing project.
---

# Project Doctor

Run:

```bash
python3 tools/os.py doctor --project /path/to/project
```

Then verify manually:

- Real install command
- Real dev command
- Real test command
- Real lint and type commands
- Real build command
- CI commands
- Environment template
- Risk areas: auth, payment, permissions, uploads, database, jobs

Report docs drift when documentation commands do not match reality.
