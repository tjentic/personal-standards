---
name: implementation
description: Use when planning or implementing a change, especially one that adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Implementation

Owns how large an implementation should be and how it is exercised: the smallest change, concrete justification for additions and verification of the normal path and failures.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards rather than by the size of the diff. When existing code needs reworking, replace it outright and remove the old path in the same change, keeping a compatibility shim, fallback or alias only when the owner asks for one. In your own projects nobody else uses the code or its data, so every caller, installation and database is yours to change or reset. Add a dependency, abstraction or configuration option only when a concrete use justifies it. Exercise the normal entry point and meaningful failures. For an operation that can fail halfway, verify that a retry preserves the work already completed.

## Check

Check that the change is the smallest that delivers the outcome, that it removes any path it replaces, that each new dependency, abstraction or option has a concrete use, and that the normal entry point, meaningful failures and a retry after a halfway failure were exercised.
