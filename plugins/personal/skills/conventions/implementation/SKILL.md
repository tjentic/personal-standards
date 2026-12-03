---
name: implementation
description: Use when planning or implementing a change, especially one that adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Implementation

Owns how large an implementation is and how it is exercised.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards, not by the diff. Replace code that needs reworking outright and remove the old path in the same change, adding a compatibility shim, fallback or alias only when the owner asks. Add a dependency, abstraction or configuration option only for a concrete use. Exercise the normal entry point and meaningful failures, and for an operation that can fail halfway, verify that a retry keeps the work already done.
