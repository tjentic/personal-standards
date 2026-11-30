---
name: proportionate-implementation
description: Use when planning or implementing a change, especially one that adds a dependency, abstraction or configuration option, or touches an operation that can fail halfway.
---

# Keep implementation proportionate

Owns how large an implementation should be and how it is exercised: the smallest change, concrete justification for additions and verification of the normal path and failures.

Choose the smallest change that delivers the requested outcome and preserves behavior existing callers rely on. Add a dependency, abstraction or configuration option when a concrete use justifies it. Exercise the normal entry point and meaningful failures. For an operation that can fail halfway, verify that a retry preserves the work already completed.
