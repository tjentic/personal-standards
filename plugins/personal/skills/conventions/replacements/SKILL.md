---
name: replacements
description: Use when a change replaces an interface such as a command, file format, API or name that people, code or tools already use.
---

# Replacements

Owns how an interface is replaced: finding its users, updating them together, removing what it superseded and verifying the new one.

Find the people, code and tools that use the old interface. Replace it in one cutover: the default branch switches in one merge, not necessarily one pull request. A large replacement may be built from reviewable pull requests on an integration branch, and only the cutover pull request targets the default branch. A pull request into the integration branch may leave broken a behaviour that a later step rebuilds. In the cutover, update known callers, project configuration, installed command registrations, generated files and documentation, and remove superseded names, aliases, adapters and fallback paths as `personal:implementation` says. Coordinate with consumers released separately. Bring existing data to the new format, following `personal:migrations` for a database.

Verify through the entry point people use on each supported platform. For a renamed command, complete a representative task through the installed command in a fresh shell.

## Check

Check that the default branch switched in one merge, with only the cutover pull request targeting it, and at the cutover every caller, configuration, registration, generated file and document of the old interface changed, no name, alias, adapter or fallback for it remains, and the new one works through the entry point people use on each supported platform, unless the owner explicitly decided otherwise.
