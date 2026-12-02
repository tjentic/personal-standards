---
name: migrations
description: Use when a change reworks, rewrites or resets a database's migration history or baseline while the schema is still in development.
---

# Migrations

Owns when a development migration baseline may be rewritten and what must be preserved or confirmed first.

Establish which databases depend on the migration history and which records must survive. While the schema is in development, rewrite the baseline and rebuild or reset the databases that depend on it, rather than adding migrations that only carry them forward. Verify that the application works against a fresh database built from the baseline. Keep upgrade migrations only for a schema the owner has declared stable, and test those upgrades on a representative copy. Resetting or deleting live data requires a separate, explicit decision from its owner. Confirm that even development data is disposable before resetting it.
