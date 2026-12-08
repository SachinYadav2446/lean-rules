---
name: python-pytest
category: stack
description: Conventions and verification commands for Python projects using pytest.
prevents: Unscoped test runs, missing type hints, and brittle unittest boilerplate.
globs: ["**/*.py", "**/pyproject.toml"]
targets: [agents, claude, cursor, copilot]
last_tested: 2026-12-09
---

# Python + pytest

- Use Python 3.10+ type annotations on all new public functions and methods.
- Prefer `pytest` functions and `@pytest.fixture` over `unittest.TestCase` subclasses unless extending an existing `TestCase` suite.
- Use `pytest.raises(ExpectedError, match=...)` for exception assertions.
- Run targeted tests first: `pytest path/to/test_file.py -k "test_name"`.
- Before finishing, run the project's configured linter/typechecker if present (e.g., `ruff check .`, `mypy .`) alongside `pytest`.
- Prefer `pathlib.Path` over `os.path` for new filesystem code.
