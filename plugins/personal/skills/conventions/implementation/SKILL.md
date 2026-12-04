---
name: implementation
description: Use when planning or implementing a change, especially one that replaces or rewrites existing code, adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Implementation

Owns how large an implementation is, how it replaces old code and how it is exercised.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards, not by the diff. Replace code that needs reworking outright and remove the old path in the same change, adding a compatibility shim, fallback or alias only when the owner asks. Add a dependency, abstraction or configuration option only for a concrete use. Exercise the normal entry point and meaningful failures, and for an operation that can fail halfway, verify that a retry keeps the work already done.

Build a replacement, including a rewrite in another language, as if the old code doesn't exist: depend on none of the old code's internals, such as its private tables or internal flags, and keep every contract the outcome keeps, such as documented commands, settings files and output. Data follows `personal:migrations`, and a one-time conversion at the switch may read the old data. Until the switch, give the old code only fixes that keep it running and safe. Switch over in one change that deletes the old code. Running both together, or shaping the new code around the old, needs the owner's explicit decision.

## Check

Check that the change is the smallest that delivers the outcome and removes any path it replaces, each new dependency, abstraction or option has a concrete use, and the normal entry point, meaningful failures and a retry after a halfway failure were exercised. For a replacement, check that it depends on none of the old code's internals, keeps every contract the outcome keeps, handled data as `personal:migrations` says, gave the old code only running and safety fixes, and switched over in one change that deleted the old code, unless the owner explicitly decided to run both together.
