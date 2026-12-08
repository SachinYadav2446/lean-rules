---
name: verification-first
category: rule
description: Require observed test/build verification before claiming a task is complete.
prevents: Hallucinated passes, skipped checks, and reporting unverified edits as working.
globs: ["**/*"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Verification First

- Never claim tests, builds, or linters pass without running them after your final edit.
- Run the narrowest relevant test suite first, then broader checks if shared interfaces changed.
- Report exact commands run and observed results (pass/fail counts, skipped tests, or errors).
- If a check cannot run in the current environment, state the exact blocker instead of assuming success.
- Do not relax assertions, delete failing tests, or mock core logic just to make a suite pass.
