---
name: rules
description: Apply these engineering rules when planning, implementing or reviewing a change, especially one that replaces an interface, reworks a development migration baseline, or adds a dependency, abstraction or option.
---

# Engineering rules

## Replace an interface in one cutover

Find the people, code and tools that use the old interface. Update known callers, project configuration, installed command registrations, generated files and documentation in the same cutover. Coordinate the change with consumers released separately.

Remove superseded names, aliases, adapters and fallback paths. Keep compatibility only when explicitly required. Run any one-time conversion during the cutover and retire it when the affected installations have moved.

Verify the operation through the entry point people actually use on each supported platform. For a renamed command, start a fresh shell and complete a representative task through the installed command.

## Rework development migration baselines

Establish which databases depend on the migration history and which records must survive. When the schema is in development and its history can be replaced, prefer rewriting the baseline. Consider resetting a disposable database or rebuilding it from its source when that gives a simpler result. Verify that the application works against a fresh database built from the baseline.

Preserve migration history that live installations still need. Test upgrades on a representative copy when records must survive. Resetting or deleting live data requires a separate, explicit decision from its owner. Confirm that even development data is disposable before resetting it.

## Keep implementation proportionate

Choose the smallest change that delivers the requested outcome and preserves behavior existing callers rely on. Add a dependency, abstraction or configuration option when a concrete use justifies it. Exercise the normal entry point and meaningful failures. For an operation that can fail halfway, verify that a retry preserves the work already completed.
