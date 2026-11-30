---
name: migration-baselines
description: Use when a change reworks, rewrites or resets a database's migration history or baseline while the schema is still in development.
---

# Rework development migration baselines

Owns when a development migration baseline may be rewritten and what must be preserved or confirmed first.

Establish which databases depend on the migration history and which records must survive. When the schema is in development and its history can be replaced, prefer rewriting the baseline. Consider resetting a disposable database or rebuilding it from its source when that gives a simpler result. Verify that the application works against a fresh database built from the baseline.

Preserve migration history that live installations still need. Test upgrades on a representative copy when records must survive. Resetting or deleting live data requires a separate, explicit decision from its owner. Confirm that even development data is disposable before resetting it.
