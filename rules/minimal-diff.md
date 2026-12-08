---
name: minimal-diff
category: rule
description: Keep edits strictly scoped to the task without unrelated refactoring.
prevents: Unrequested reformatting, noisy diffs, and accidental regressions in untouched code.
globs: ["**/*"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Minimal Diff

- Change only the files and lines required to solve the current task.
- Never reformat, reorder imports, or rename unrelated symbols in files you did not need to touch.
- Preserve existing comments and docstrings unless they contradict your change.
- Reuse existing repository helpers and patterns before introducing new abstractions.
- If you notice an unrelated bug, mention it separately instead of silently modifying it.
