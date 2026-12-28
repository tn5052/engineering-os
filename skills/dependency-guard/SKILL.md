---
name: dependency-guard
description: Review package additions and upgrades for necessity, maintenance, license, vulnerabilities, version freshness, bundle impact, lockfile changes, and rollback. Use before installing, upgrading, or removing dependencies.
---

# Dependency Guard

Before package change, answer:

```text
Package:
Why needed:
Existing alternative:
Maintainer activity:
Latest stable version:
License:
Known vulnerabilities:
Bundle or runtime impact:
Lockfile change size:
Tests to run:
Rollback:
Approval needed:
```

Rules:

- Prefer existing dependency or standard library.
- Pin exact version when risk is high.
- Major upgrade is yellow or red risk.
- One package group at a time.
- Run relevant tests after change.
- Record decision in evidence pack.
