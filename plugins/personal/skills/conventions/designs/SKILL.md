---
name: designs
description: Use when choosing a change's design level, or writing or reviewing its requirements or design, in the user's own projects.
---

# Designs in your own projects

Owns what changes about requirements and design in your own projects: floors, length and where pages live. It tightens `design:levels`, `design:requirements`, `design:approach` and `design:write` and limits design review rounds, but relaxes them for a story, task, bug or fix, which gets no design unless the owner asks for one; [personal:approval](../approval/SKILL.md) owns which documents wait for acceptance.

- Fit a brief on one screen. At a full level, fit the requirements on one page and keep the design as short as its checklist allows. Add a change log line only when the approach changes.
- Give at least a full level to a change to who or what may approve, merge or use credentials, such as merge authority, the review gate or credentials (which CI jobs a change runs is not one of these), and to a store schema that running installations depend on. Rewriting a development baseline, as `personal:migrations` allows, needs no full level. This floor applies only to a new feature or larger: a story, task, bug or fix gets no design unless the owner asks for one.
- Review a design in at most two rounds, as `personal:delivery` says. A design's delivery orders the work inside one pull request unless the owner asks for a split.
- Keep requirements and designs in the repository's `designs/` folder.

```text
Brief: a facts table, five requirement bullets, the approach in 15 lines, tests.
```

## Check

Check that a brief fits on one screen, full requirements fit on one page, a new feature or larger that changes who or what may approve, merge or use credentials, or a live store schema, is at least full, no story, task, bug or fix got a design the owner did not ask for, the pages live in `designs/`, a design was reviewed in at most two rounds, and its delivery orders work inside one pull request unless the owner asked for a split.
