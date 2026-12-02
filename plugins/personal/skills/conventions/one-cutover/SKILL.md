---
name: one-cutover
description: Use when a change replaces an interface such as a command, file format, API or name that people, code or tools already use.
---

# Replace an interface in one cutover

Owns how an interface is replaced: finding its users, updating them together, removing what it superseded and verifying the new one.

Find the people, code and tools that use the old interface. Update known callers, project configuration, installed command registrations, generated files and documentation in the same cutover. Coordinate the change with consumers released separately.

Remove superseded names, aliases, adapters and fallback paths. Keep compatibility only when the owner explicitly asks for it, never by default. Run any one-time conversion during the cutover and retire it when the affected installations have moved.

Verify the operation through the entry point people actually use on each supported platform. For a renamed command, start a fresh shell and complete a representative task through the installed command.
