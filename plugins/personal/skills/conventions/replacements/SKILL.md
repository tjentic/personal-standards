---
name: replacements
description: Use when a change replaces an interface such as a command, file format, API or name that people, code or tools already use.
---

# Replacements

Owns how an interface is replaced: finding its users, updating them together, removing what it superseded and verifying the new one.

Find the people, code and tools that use the old interface. Update known callers, project configuration, installed command registrations, generated files and documentation in the same change. Coordinate the change with consumers released separately.

Remove superseded names, aliases, adapters and fallback paths, as `personal:implementation` says. Reset existing data to the new format, as `personal:migrations` says, rather than converting it.

Verify the operation through the entry point people actually use on each supported platform. For a renamed command, start a fresh shell and complete a representative task through the installed command.
