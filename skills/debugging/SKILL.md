---
name: debugging
category: skill
description: Systematic root-cause debugging workflow before applying code fixes.
prevents: Shotgun edits, symptom masking, and fixing the wrong layer.
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Root-Cause Debugging

Follow this sequence before editing production code:

1. **Reproduce deterministically:** Run the failing command or write a minimal failing test that reproduces the exact error.
2. **Isolate the boundary:** Inspect stack traces, logs, and inputs at the boundary where expected state diverges from actual state.
3. **Form one hypothesis:** State the suspected root cause and verify it by reading the relevant code or adding temporary diagnostics.
4. **Apply the minimal fix:** Fix the underlying cause rather than adding defensive workarounds at callers.
5. **Verify & clean up:** Re-run the reproduction test and full relevant suite, then remove any temporary debug logging.
