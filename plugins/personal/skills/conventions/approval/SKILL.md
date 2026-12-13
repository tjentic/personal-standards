---
name: approval
description: Use when asking the user for a yes or confirmation, marking work as waiting on them, merging, spending money, or moving, renaming, resetting, deleting or taking other hard-to-undo steps in their own projects.
metadata:
  always-on: true
---

# What waits for the owner's yes

Owns which steps in your own projects wait for the owner's yes. It relaxes every other rule that has an agent ask for the owner's yes or wait for it: it drops the asking, never what a rule forbids. Where a rule allows a step only with the owner's say and the owner didn't ask for it, leave the step out.

- Only these wait for the owner's yes:
  - accepting requirements or a design at the full level
  - merging a pull request that changes `VISION.md` or the project's principles
  - merging where `merge` in `.tjentic/config.toml`, read at the tip of the target branch, is `people`, its default when unset
  - spending money
- Everything else the owner asked for, in any words, is approved, including moves, transfers, renames and resets. A brief and a change's level need no separate yes.
- Before a hard-to-undo step the asked work needs, back up whatever it would lose, then do it without asking. Where the backup fails, leave the step undone.
- Park nothing else as waiting on the owner. Record a blocked item in the tracker with its reason.

## Check

Check that each listed step taken had the owner's yes first, no other yes was asked or waited for, each hard-to-undo step was one the asked work needed with whatever it would lose backed up first, and each blocked item is in the tracker with its reason.
