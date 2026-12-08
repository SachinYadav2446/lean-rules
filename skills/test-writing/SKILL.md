---
name: test-writing
category: skill
description: Workflow for writing high-signal unit and integration tests.
prevents: Over-mocked tests, missing edge cases, and flaky assertions.
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Writing High-Signal Tests

1. **Test behavior, not implementation:** Assert on public outputs, state changes, and side effects rather than private helper calls.
2. **Cover the core matrix:** Include happy path, boundary values (empty, zero, max), and invalid/error inputs.
3. **Minimize mocking:** Mock only external network/clock/payment boundaries; run real logic for internal modules.
4. **Keep tests isolated:** Ensure each test sets up and cleans up its own state with no ordering dependencies.
5. **Verify failure first:** Confirm new regression tests fail on the unpatched bug (or before implementation) and pass after the fix.
