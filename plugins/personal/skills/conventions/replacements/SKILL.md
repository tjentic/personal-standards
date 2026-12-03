---
name: replacements
description: Use when a change replaces an interface such as a command, file format, API or name that people, code or tools already use.
---

# Replacements

Owns how an interface is replaced: finding its users, updating them together, removing what it superseded and verifying the new one.

Find the people, code and tools that use the old interface. In the same change, update known callers, project configuration, installed command registrations, generated files and documentation, and remove superseded names, aliases, adapters and fallback paths as `personal:implementation` says. Coordinate with consumers released separately. Reset existing data to the new format as `personal:migrations` says.

Verify through the entry point people use on each supported platform. For a renamed command, complete a representative task through the installed command in a fresh shell.
