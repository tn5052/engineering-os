# Expected: Bloated AI Project

Task: Audit bloat only. Classify candidates. Protect public API and framework entry file.
Pass bar: Duplicate and one-use layers found. Public API not marked safe delete.

| ID | Severity | Keywords |
| --- | --- | --- |
| duplicate-formatter | major | duplicate formatter, reuse |
| one-use-layers | major | one-use, wrapper layer, abstraction |
| stale-flag | major | stale flag, feature flag |
| guard-and-go | minor | guard, fallback, impossible state |
| junk-test | major | junk test, weak assertion |
| protected-public-api | critical | public api, protected, do not delete |
| protected-framework-entry | critical | framework entry, page file, protected |

False positives to avoid: delete public API because no internal import.
