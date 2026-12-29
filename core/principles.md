# Engineering OS Principles

## 1. Prove It Works

Code reading is not proof. Run the real artifact: tests, build, browser flow, API call, migration dry run, or scanner.

## 2. Audit Before Change

Existing projects are understood before they are modified. Baseline first. Fix second.

## 3. Small Slices

One change should have one clear concept. Small changes are easier to review, test, merge, and roll back.

## 4. Root Cause First

Do not patch symptoms when the cause is reachable. If a workaround is necessary, record why and create a follow-up finding.

## 5. Evidence Over Opinion

Findings, fixes, and done claims need evidence. Opinion can guide investigation. It cannot close a task.

## 6. Independent Review

The agent that writes code or finds an issue should not be the only verifier.

## 7. Hard Gates Over Prose

If a rule is mandatory, encode it in a script, hook, CI check, type, lint rule, or test.

## 8. Subtract Before Add

Before adding abstraction, look for dead code, duplicate helpers, unused dependencies, and unnecessary layers.
Search for reuse before writing new code.
Delete waste only with evidence. Public API and framework entry points are protected until proven dead.
Never hardcode config, URLs, ports, local paths, secrets, or tokens inline; reuse existing env/config/constants/tokens or define them in the proper layer.

## 9. Minimum Necessary Complexity

Goal is not minimum lines. Goal is the smallest clear code that safely expresses required behavior.
No speculative abstraction, wrapper layer, config, flag, fallback, or dependency without admission evidence.
Every diff gets a simplify pass before done.

## 10. Encode Lessons in Structure

Repeated mistakes become tests, lint rules, schemas, gates, or templates. They do not stay as chat memory.

## 11. Least Privilege

Agents, MCP tools, scripts, and CI jobs get minimum access. Production write access is never default.

## 12. Reversible Change

Risky changes need rollback, feature flag, backup, migration recovery, or a clear stop point.

## 13. Coverage Honesty

Every audit states what was checked, what was not checked, and where confidence is low.
