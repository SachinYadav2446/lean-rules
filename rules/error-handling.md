---
name: error-handling
category: rule
description: Fail loudly with actionable context instead of swallowing errors silently.
prevents: Empty catch blocks, generic error messages, and masked failures.
globs: ["**/*"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Error Handling

- Never swallow exceptions or errors with empty `catch`/`except` blocks.
- Preserve the original error or stack trace when wrapping or rethrowing (`raise ... from err`, `fmt.Errorf("...: %w", err)`).
- Catch specific error types rather than broad `Exception` or bare `catch (e)` unless at a top-level boundary.
- Validate inputs and fail fast at public/API boundaries with clear, actionable messages.
- Clean up resources deterministically using `with`, `defer`, `using`, or `try/finally`.
