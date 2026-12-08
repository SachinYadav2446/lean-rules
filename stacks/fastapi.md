---
name: fastapi
category: stack
description: Guardrails for FastAPI services using Pydantic v2 and async patterns.
prevents: Blocking the event loop, unvalidated payloads, and leaking internal exceptions.
globs: ["**/*.py"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# FastAPI

- Define explicit Pydantic v2 request and response schemas; never return raw ORM models or `dict` directly from public endpoints.
- Keep `async def` routes non-blocking: use `httpx.AsyncClient` and async DB drivers, or declare synchronous blocking routes with plain `def`.
- Inject dependencies via `Depends()` for auth, DB sessions, and config rather than global singletons.
- Raise `HTTPException` with explicit status codes and safe error details; never expose raw stack traces.
- Test endpoints with `TestClient` or `httpx.AsyncClient` covering both `2xx` and `4xx` validation/auth paths.
