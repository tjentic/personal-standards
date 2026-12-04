---
name: implementation
description: Use when planning or implementing a change, especially one that replaces or rewrites existing code, adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Implementation

Owns how large an implementation is, how it replaces old code and how it is exercised.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards, not by the diff. Replace code that needs reworking outright and remove the old path in the same change, adding a compatibility shim, fallback or alias only when the owner asks. Add a dependency, abstraction or configuration option only for a concrete use. Exercise the normal entry point and meaningful failures, and for an operation that can fail halfway, verify that a retry keeps the work already done.

Build a replacement of any size, including a rewrite in another language or framework, as if the old code doesn't exist. It keeps only the contracts the requested outcome keeps, such as the user's settings files and documented output, and uses none of the old code's internals: its store, schema, commands or flags. Records that must survive are carried over once, at the switch, as `personal:migrations` says. From the decision on, the old code gets only fixes that keep it running and safe, and one change switches over and deletes it. Running old and new code together, or shaping the new around the old, is the owner's decision: put it to them as one, never as a detail.

## Check

Check that the change is the smallest that delivers the outcome and removes any path it replaces, each new dependency, abstraction or option has a concrete use, and the normal entry point, meaningful failures and a retry after a halfway failure were exercised, and that a replacement keeps only the contracts the outcome keeps, uses none of the old code's internals and switches over in one change that deletes the old code, unless the owner decided otherwise.
