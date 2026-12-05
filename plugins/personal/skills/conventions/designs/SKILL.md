---
name: designs
description: Use when choosing the level of a change in your own projects, or writing its requirements and design, to keep them short and set the floors that apply there.
---

# Designs in your own projects

Owns what changes about requirements and design in your own projects: floors, length, where pages live and who accepts them. It only tightens `design:levels`, `design:requirements`, `design:approach` and `design:write`, and limits design review rounds.

- Fit a brief on one screen. At a full level, fit the requirements on one page and keep the design as short as its checklist allows. Add a change log line only when the approach changes.
- Give at least a full level to a change to who or what may approve, merge or use credentials, such as merge authority, the review gate or credentials (which CI jobs a change runs is not one of these), and to a store schema that running installations depend on. Rewriting a development baseline, as `personal:migrations` allows, needs no full level.
- Review a design in at most two rounds, fixing CRITICAL and HIGH findings and filing the rest, as `personal:delivery` says. A design's delivery orders the work inside one pull request unless the owner asks for a split.
- Keep requirements and designs in the repository's `designs/` folder, for the user alone to accept.

```text
Brief: a facts table, five requirement bullets, the approach in 15 lines, tests.
```

## Check

Check that a brief fits on one screen, full requirements fit on one page, a change to who or what may approve, merge or use credentials, or to a live store schema, is at least full, the pages live in `designs/`, a design was reviewed in at most two rounds, and its delivery orders work inside one pull request.
