---
name: implementation
description: Use when planning or implementing a change, especially one that replaces or rewrites existing code, adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Implementation

Owns how large an implementation is, how it replaces old code and how it is exercised.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards, not by the diff. Replace code that needs reworking outright and remove the old path, in the cutover for a replacement, adding a compatibility shim, fallback or alias only when the owner asks. Add a dependency, abstraction or configuration option only for a concrete use. Exercise the normal entry point and meaningful failures, and for an operation that can fail halfway, verify that a retry keeps the work already done.

Build a replacement, including a rewrite in another language, as if the old code doesn't exist: depend on nothing only the old code uses, such as its private tables or internal flags, and keep every contract that people or other code rely on, such as documented commands, settings files, output and shared stores, unless the owner drops it. Data follows `personal:migrations`, and a one-time conversion at the switch may read the old data. Until the switch, give the old code only fixes that keep it running and safe. Switch over in one cutover that deletes the old code, as `personal:replacements` says. Any departure from this, such as running both together or shaping the new code around the old, needs the owner's explicit decision.

## Check

Check that the change is the smallest that delivers the outcome and removes any path it replaces (at the cutover, for a replacement) unless the owner asked to keep it, each new dependency, abstraction or option has a concrete use, and the normal entry point, meaningful failures and a retry after a halfway failure were exercised. For a replacement, check each part of the paragraph above, and that any part not followed was the owner's explicit decision.
