---
name: replacements
description: Use when planning, making or reviewing the replacement or renaming of an interface people, code or tools already use, such as a command, its output, a file format, API or name, or a rewrite, such as a port to another language.
---

# Replacements

Owns how an interface is replaced and how a rewrite is built: finding its users, updating them together, removing what it superseded and verifying the new one.

Find the people, code and tools that use the old interface. Replace it in one pull request into the default branch, as `personal:delivery` says. In that pull request, update what the repository holds: known callers, project configuration, installed command registrations, generated files and documentation, and remove superseded names, aliases, adapters and fallback paths as `personal:implementation` says. Coordinate with consumers released separately. Bring existing data to the new format, following `personal:migrations` for a database.

Verify through the entry point people use on each supported platform. For a renamed command, complete a representative task through the installed command in a fresh shell.

## Rewrites

For a rewrite, such as a move to another language, delete the old code in the PR's first commit. Then build the new code module by module in dependency order, running each module's targeted tests locally and the full suite at the end. A design's stages are commits in that PR, not PRs, unless the owner asks for a split. Review the PR once its head builds, within `personal:delivery`'s round limit. Contracts and data follow `personal:implementation`.

## Check

Check that every caller, configuration, registration, generated file and document of the old interface changed in the same pull request where the repository holds it, with outside consumers and installs coordinated, no name, alias, adapter or fallback for it remains, and the new one works through the entry point people use on each supported platform, unless the owner explicitly decided otherwise. For a rewrite, check that the old code was deleted in the first commit and the PR was reviewed once its head built, unless the owner asked for a split.
