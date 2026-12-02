---
name: designs
description: Use when choosing the level of a change in your own projects, or writing its requirements and design, to keep them short and set the floors that apply there.
---

# Designs in your own projects

Owns what changes about requirements and design in your own projects: floors, length, where pages live and who accepts them. The levels, contents and procedure are `design:levels`, `design:requirements`, `design:approach` and `design:write`; this convention only tightens them.

## Agreed

- Keep pages short. A brief fits on one screen. At a full level, the requirements fit on one page and the design is as short as its checklist allows. Add a change log line only when the approach changes. Why: you are the only reader who must accept the page, and a long page delays that read without catching more. Source: Tommy, 2026-12-02.
- These need at least a full level: a change to who or what may act, such as merge authority, gates or credentials; and a store schema that installations already running depend on. Rewriting a development baseline stays at the level `personal:migration-baselines` allows. Why: a gate or a live store can't be undone by a revert, while a development baseline can be rebuilt. Source: Tommy, 2026-12-02.
- Requirements and designs live in the repository's `designs/` folder, and the user alone accepts them. Why: in your own project there is no product owner or review board, and the repository is where the next session looks. Source: Tommy, 2026-12-02.

```text
Brief, one screen: a facts table, five requirement bullets, the approach in 15 lines, tests, done.
Full: a new merge gate. designs/merge-gate/requirements.md on one page, then design.md.
Not full: rewriting the development baseline of a schema nothing installed uses.
```

## Check

Check that a brief fits on one screen, that full requirements fit on one page, that a change to who may act or to a live store schema is at least full, and that the pages live in `designs/`.
