---
name: postgres-sql
category: stack
description: Safe PostgreSQL schema design, indexing, and query practices.
prevents: Unindexed foreign keys, destructive migrations, and N+1 queries.
globs: ["**/*.sql", "**/migrations/**"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# PostgreSQL

- Use `TIMESTAMPTZ` for timestamps, `TEXT` over arbitrary `VARCHAR(N)` unless length-constrained, and `BIGINT`/`UUID` for primary keys.
- Index foreign keys and columns frequently used in `WHERE`, `JOIN`, or `ORDER BY` clauses.
- Wrap multi-step data changes in explicit transactions (`BEGIN ... COMMIT`).
- Avoid `SELECT *` in application queries; select only required columns.
- Check query plans with `EXPLAIN (ANALYZE, BUFFERS)` for new complex queries or reporting endpoints.
