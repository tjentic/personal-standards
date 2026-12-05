# Brief: build a replacement as if the old code doesn't exist

| Fact | Value |
| --- | --- |
| Status | Built: accepted by Tommy on 4 Dec 2026 and shipped in this change, in [`personal:implementation`](../plugins/personal/skills/conventions/implementation/SKILL.md) and [`personal:replacements`](../plugins/personal/skills/conventions/replacements/SKILL.md) |
| Level | Brief: a convention change in a publisher that every session loading `personal` follows (B2, B4); `git revert` undoes it (B1) and it changes no data or permissions (B3, B5) |
| Source | Tommy, 4 Dec 2026: "if we refactor something or decide to work in another language there should never be this maintained backward compatibility", and "keep the rules generic so it covers all cases" |

## Requirements

- **Problem:** TJentic's Rust core was built to run beside the Python launcher it replaces, on Python's database and with flags only Python needed ([tjentic#330](https://github.com/tjentic/tjentic/issues/330)). About 7,000 lines of Rust were shaped around code that was always going to be deleted. No rule covered a rewrite, and the design kept both running as a detail, not a decision.
- **Who it's for:** Tommy, and every agent working in a project that selects `personal`.
- **Goal:** any replacement, from one function to a rewrite in another language, is built on its own terms and switches over in one cutover.
- **Keeps:** every contract people or other code rely on, such as documented commands, settings files, output and shared stores, unless the owner drops it. Data follows `personal:migrations`, and a one-time conversion at the switch may read the old data. Until the switch, the old code gets only fixes that keep it running and safe.
- **Non-goal:** forbidding a staged plan the owner chose.
- **Constraints:** it stays generic, naming no language, tool or project.
- **Done when:** the skill's description names rewrites, so an agent planning one loads the rule, and a review of a replacement can check each part of it.
- **Open questions:** none.

## Approach

One paragraph and a check clause in `personal:implementation`, which already owns removing the old path, and the skill's description, the README and both manifests name it. `personal:replacements` points there, and its check gains the same owner exception.

## Tests

A review of the change finds that the check covers each part of the rule, and no contradiction with `personal:migrations` or `personal:replacements`.
