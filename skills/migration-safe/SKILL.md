---
name: migration-safe
category: skill
description: Zero-downtime expand-and-contract workflow for database and API migrations.
prevents: Table locks, breaking live deployments, and irreversible data loss.
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Safe Schema & API Migrations

Follow expand-and-contract so old and new application code can run concurrently:

1. **Expand:** Add new nullable columns, tables, or additive API fields without removing or renaming existing ones.
2. **Dual-write / Backfill:** Update writers to populate both old and new fields, then backfill historical rows in small batches.
3. **Switch readers:** Deploy code reading from the new column/field and verify in production.
4. **Contract:** In a separate follow-up migration, drop the old column, trigger, or deprecated field once no active code references it.
5. **Rollback check:** Verify every migration has a safe down-path or non-destructive recovery plan before merging.
