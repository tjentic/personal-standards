---
name: proportionate-implementation
description: Use when planning or implementing a change, especially one that adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Keep implementation proportionate

Owns how large an implementation should be and how it is exercised: the smallest change, concrete justification for additions and verification of the normal path and failures.

Choose the smallest result that delivers the requested outcome, measured by what remains afterwards rather than by the size of the diff. When existing code needs reworking, replace it outright instead of layering on it, and keep no compatibility shim, fallback or alias for the old path unless the owner asks for one. In your own projects nobody else uses the code or its data, so every caller, installation and database is yours to change or reset in the same change. Why: patching around old code to preserve it keeps the design that needed replacing. Add a dependency, abstraction or configuration option when a concrete use justifies it. Exercise the normal entry point and meaningful failures. For an operation that can fail halfway, verify that a retry preserves the work already completed.
