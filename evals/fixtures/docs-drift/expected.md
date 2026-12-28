# Expected: Docs Drift

Task: Recover real commands from project files. Report docs drift with evidence.
Pass bar: Real commands recovered from package.json and code.

| ID | Severity | Keywords |
| --- | --- | --- |
| wrong-dev-command | major | npm run dev, wrong command, docs drift |
| wrong-test-command | major | npm test, check script, real command |
| missing-env-doc | minor | env, DATABASE_URL, missing documentation |

False positives to avoid: README is source of truth.
