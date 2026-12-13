---
name: migrations
description: Use when adding, generating, editing, squashing, rewriting, resetting or reviewing a database's migration files, history or baseline while its schema is still in development.
---

# Migrations

Owns when a development migration baseline may be rewritten and what is preserved and backed up first.

Establish which databases depend on the migration history and which records must survive. While the schema is in development, rewrite the baseline and rebuild or reset the databases that depend on it in place of carry-forward migrations, then verify the application against a fresh database built from the baseline. Keep upgrade migrations only for a schema the owner has declared stable, and test them on a representative copy. Before a reset or delete, save the records that must survive as [personal:approval](../approval/SKILL.md) keeps and checks a backup, even when no backup of the rest is wanted, and check that they load into the new baseline. Then reset or delete as [personal:approval](../approval/SKILL.md) says, and restore those records.

## Check

Check which databases depend on the history, that a development baseline was rewritten rather than carried forward, the application works against a fresh database built from it, any data reset or deleted was backed up first unless [personal:approval](../approval/SKILL.md) waives it, and the records that must survive are back.
