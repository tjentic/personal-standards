# Brief: build a replacement as if the old code doesn't exist

| Fact | Value |
| --- | --- |
| Status | Proposed, 4 Dec 2026 |
| Level | Brief: every session that loads `personal` follows the rule once it merges |
| Source | Tommy, 4 Dec 2026: "if we refactor something or decide to work in another language there should never be this maintained backward compatibility", and "keep the rules generic so it covers all cases" |

## Requirements

- **Problem:** TJentic's Rust core was built to run beside the Python launcher it replaces, on Python's database and with flags only Python needed ([tjentic#330](https://github.com/tjentic/tjentic/issues/330)). About 7,000 lines of Rust were shaped around code that was always going to be deleted. No rule covered a rewrite, and the design kept both running as a detail, not a decision.
- **Goal:** any replacement, from one function to a rewrite in another language, is built on its own terms and switches over in one change.
- **Keeps:** contracts the outcome keeps, such as settings files and documented output, and records that must survive, carried over once as `personal:migrations` says.
- **Non-goal:** forbidding a staged plan the owner chose.
- **Done when:** the rule, its check, the skill's description, the README and both manifests say it.

## Approach

One paragraph and a check clause in `personal:implementation`, which already owns removing the old path. `personal:replacements` points there, so it needs no change.

## Tests

A review of the change against `personal:migrations` and `personal:replacements` finds no contradiction.
