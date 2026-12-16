---
name: delivery
description: Use when planning, splitting, building, reviewing or merging a change in the user's own projects, handling its review rounds, or deciding whether a safeguard meant for live users applies there.
---

# Delivery in your own projects

Owns what your own projects skip because no live customer depends on them, and what they keep. It relaxes `dev:delivery`, `dev:pull-requests`, `dev:branching`, `dev:review`, `design:write` and `agent:lanes` only as listed here, and keeps their other rules; [personal:approval](../approval/SKILL.md) owns what waits for the owner's yes.

Skip what protects users you don't have:

- **One pull request** from the default branch, built by one agent, unless the owner asks for a split or `agent:lanes`' split test holds: no staged rollout, stacked layers or integration branch.
- **No compatibility** unless the owner asks: the old interface goes in the same PR, as `personal:replacements` says.
- **Broken interim commits:** only the PR's head must build and pass.
- **Two review rounds:** fix CRITICAL and HIGH findings and those on lines a fix touched, and file the rest. After round two, hand any open findings to the owner, and merge only if none is CRITICAL or HIGH; record a change that CRITICAL or HIGH findings keep unmerged in the tracker, with those findings as its reason.
- **No parallel agents** on one goal unless `agent:lanes`' split test holds.

Keep what protects the owner or can't be undone:

- Tests of the real behaviour through the entry point people use, on each supported platform.
- The owner's data: back up a store before a build that replaces it, as [personal:approval](../approval/SKILL.md) says, and reset data only as `personal:migrations` says.
- Secrets and credentials, and the full level `personal:designs` sets for a new feature or larger that changes who may approve, merge or use credentials.
- Anything irreversible or outside the repository: publishing, force-pushing, deleting data or branches, other people, and consumers released separately.

## Check

Check that the change was one PR by one agent unless the owner asked otherwise or the split test held, no compatibility path remains unless the owner asked for it, its head passes, review stopped by round two with the rest filed, open findings were handed to the owner, no CRITICAL or HIGH one stayed open at merge, a change that CRITICAL or HIGH findings keep unmerged is in the tracker with them as its reason, and nothing in the second list was skipped.
