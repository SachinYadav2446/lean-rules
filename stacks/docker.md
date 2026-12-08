---
name: docker
category: stack
description: Lean, secure Dockerfile and container configuration practices.
prevents: Bloated images, running as root, and busted layer caching.
globs: ["**/Dockerfile*", "**/docker-compose*.yml", "**/.dockerignore"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Docker

- Use multi-stage builds to keep build tools and dev dependencies out of the final runtime image.
- Pin base image tags (e.g., `python:3.12-slim`) rather than `:latest`.
- Order `COPY` instructions from least-frequently changed (dependency manifests) to most-frequently changed (source code) to preserve layer cache.
- Run the container process as a non-root user (`USER`) in production images.
- Maintain a `.dockerignore` excluding `.git`, `.env`, `node_modules`, `__pycache__`, and local test artifacts.
