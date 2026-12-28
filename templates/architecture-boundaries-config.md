# Template: Architecture Boundaries Config

Copy the JSON block to project root as `architecture-boundaries.json`.
Edit rules for the repo. Do not copy rules blindly.

```json
{
  "rules": [
    {
      "name": "client-no-server",
      "from": "src/components/**",
      "forbid_imports": ["server-only", "src/lib/db/**", "src/server/**"],
      "reason": "Client and UI code must not import database, secret, or server-only code"
    },
    {
      "name": "domain-no-framework",
      "from": "src/domain/**",
      "forbid_imports": ["next/**", "react", "src/app/**", "src/components/**"],
      "reason": "Domain logic must not import framework or transport code"
    },
    {
      "name": "shared-no-features",
      "from": "src/shared/**",
      "forbid_imports": ["src/features/**", "src/app/**"],
      "reason": "Shared code must not import app features"
    },
    {
      "name": "prod-no-tests",
      "from": "src/**",
      "allow_from": ["src/**/*.test.*", "src/**/*.spec.*"],
      "forbid_imports": ["tests/**", "**/*.test.*", "**/*.spec.*"],
      "reason": "Production code must not import test code"
    }
  ],
  "baseline": []
}
```

Rule fields:

| Field | Meaning |
| --- | --- |
| `name` | Stable rule name used in violation key |
| `from` | File path glob the rule applies to |
| `allow_from` | File path globs exempt from this rule |
| `forbid_imports` | Import globs that must not be imported |
| `allow_imports` | Import globs exempt even if forbidden pattern matches |
| `reason` | Why the boundary exists |

Baseline entries are violation keys: `rule:file:import`.
Use `--write-baseline` only for old violations in existing projects.
New violations must be fixed, not baselined silently.
