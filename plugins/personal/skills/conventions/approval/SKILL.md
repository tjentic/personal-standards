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
- Everything else the owner asked for, in any words, is approved, including moves, transfers, renames and resets. A brief and a change's level need no separate yes; lower a full level only when the owner asks.
- A request covers the steps it needs, except one that no backup can undo, such as publishing or sending, or one that deletes or overwrites what other people own or share: take those only when the owner asked for that step itself.
- Before a hard-to-undo step that destroys or overwrites something, back up what it would lose, then do it without asking. Keep the backup where neither the step nor a temporary-folder cleanup reaches it, no more readable than the original, and never committed or pushed if it holds a secret or private data. Check that it restores and say where it is. Where the backup can't be made or restored, leave the step undone. Make no backup of what the owner asked to destroy for good, such as a leaked secret, or said needs none.
- Park nothing else as waiting on the owner. Record a blocked item in the tracker with its reason.

## Check

Check that each listed step taken had the owner's yes first and no other yes was asked or waited for; each hard-to-undo step came from a request; each that destroyed or overwrote something had a backup made, kept and reported as above unless the owner wanted none; each step no backup undoes, or that deletes or overwrites what others own or share, was asked for itself; and each blocked item is in the tracker with its reason.
