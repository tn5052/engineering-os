---
name: dependency-guard
description: Review package additions, upgrades, and removals for necessity, reuse, maintenance, license, vulnerabilities, version freshness, bundle impact, lockfile changes, and rollback. Use before installing, upgrading, or removing dependencies.
---

# Dependency Guard

Before package change, answer:

```text
Package:
Action: add / upgrade / remove
Why needed:
Existing project alternative:
Framework or standard library alternative:
Existing dependency alternative:
Maintainer activity:
Latest stable version:
License:
Known vulnerabilities:
Bundle or runtime impact:
Lockfile change size:
Unused dependency evidence, if removing:
Dynamic, CLI, config, plugin, or peer use checked:
Tests to run:
Rollback:
Approval needed:
```

Rules:

- Prefer existing project code, framework, standard library, or existing dependency.
- Tiny job does not justify new package by default.
- Pin exact version when risk is high.
- Major upgrade is yellow or red risk.
- One package group at a time.
- Removal needs unused evidence plus entry point, CLI, config, plugin, and peer checks.
- Run relevant tests after change.
- Record decision in evidence pack.
- Coordinate with `code-bloat-control` for dependency bloat.
