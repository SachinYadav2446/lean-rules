---
name: pr-review
category: skill
description: High-signal code review checklist focused on correctness, security, and maintainability.
prevents: Nitpicky style reviews that miss logic bugs, regressions, or missing tests.
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# PR Review Workflow

Review the diff in priority order and report only actionable findings with `file:line` references:

1. **Correctness & Edge Cases:** Check null/empty handling, off-by-one errors, race conditions, and error propagation.
2. **Security & Data Integrity:** Flag unvalidated inputs, injection risks, leaked secrets, or missing auth/permission checks.
3. **Backward Compatibility:** Identify breaking API, schema, or config changes.
4. **Tests:** Verify new behavior and bug fixes have regression tests; flag mocked-out logic that hides real failures.
5. **Duplication & Complexity:** Point out duplicated logic or unnecessary abstractions; skip formatting nitpicks covered by linters.
