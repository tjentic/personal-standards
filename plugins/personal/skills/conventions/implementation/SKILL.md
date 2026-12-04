---
name: implementation
description: Use when planning or implementing a change, especially one that adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Implementation

Owns how large an implementation is, how it replaces old code and how it is exercised.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards, not by the diff. Replace code that needs reworking outright and remove the old path in the same change, adding a compatibility shim, fallback or alias only when the owner asks. Add a dependency, abstraction or configuration option only for a concrete use. Exercise the normal entry point and meaningful failures, and for an operation that can fail halfway, verify that a retry keeps the work already done.

A replacement of any size, including a rewrite in another language or framework, is built as if the old code doesn't exist: it shares no store, file or format with the old code, neither calls it nor is called by it, and takes no flag, field or path that only the old code needs. Once a replacement is decided, the old code gets only fixes that keep it running, and the switch is one change that deletes it. A plan that keeps old and new code running together, or shapes the new code around the old, puts that to the owner as a decision, never as a detail.

## Check

Check that the change is the smallest that delivers the outcome and removes any path it replaces, each new dependency, abstraction or option has a concrete use, and the normal entry point, meaningful failures and a retry after a halfway failure were exercised, and that a replacement shares nothing with the code it replaces and switches over in one change that deletes it.
