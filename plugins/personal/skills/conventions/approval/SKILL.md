---
name: approval
description: Use when asking the user for a yes or confirmation, marking work as waiting on them, merging, spending money, or moving, renaming, resetting, deleting or taking other hard-to-undo steps in their own projects.
metadata:
  always-on: true
---

# What waits for the owner's yes

Owns which steps in your own projects wait for the owner's yes. It relaxes any other rule that has an agent ask, confirm or wait for them. A rule that allows a step only on the owner's request or explicit decision still holds: without one, leave the step out instead of asking.

- Only these wait for the owner's yes:
  - accepting requirements or a design at the full level
  - merging a pull request that changes `VISION.md` or the project's principles
  - merging where the repository's merge setting, `merge` in `.tjentic/config.toml`, is `people`, its default when unset
  - spending money
- Everything else the owner asked for, in any words, is approved, including moves, transfers, renames and resets. A brief and a change's level need no separate yes.
- Back up before a hard-to-undo step the asked work needs, then do it without asking.
- Park nothing else as waiting on the owner. Record a blocked item in the tracker with its reason.

## Check

Check that the only yes asked or waited for was one of the four listed, each hard-to-undo step was one the asked work needed and was backed up first, and each blocked item is in the tracker with its reason.
