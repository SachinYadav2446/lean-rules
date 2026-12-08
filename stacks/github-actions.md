---
name: github-actions
category: stack
description: Secure, fast GitHub Actions workflow conventions.
prevents: Over-privileged tokens, unpinned third-party actions, and redundant CI runs.
globs: [".github/workflows/*.yml", ".github/workflows/*.yaml"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# GitHub Actions

- Set explicit minimal `permissions:` at the workflow or job level (e.g., `contents: read`).
- Pin third-party actions to a major version tag (or full commit SHA for security-sensitive workflows).
- Configure `concurrency:` with `cancel-in-progress: true` on PR workflows to avoid wasted runner minutes.
- Enable dependency caching on `setup-*` actions (`cache: 'npm'`, `cache: 'pip'`) and set `timeout-minutes` on jobs.
- Never interpolate untrusted PR titles, branch names, or issue bodies directly inside `run:` shell commands; pass them via `env:`.
