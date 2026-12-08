# Before & After: Why Lean Rules Matter

Typical community rules mix persona fluff, generic coding advice, and duplicate explanations. **Lean Rules** strips everything down to concrete, verifiable constraints.

## Before (Bloated Community Style — ~210 tokens for 1 idea)

> You are an expert senior Python software engineer with 15 years of experience writing clean, maintainable, production-grade code. Always follow PEP 8 and best practices. Make sure your code is modular, readable, well-documented, and handles all edge cases gracefully. When writing tests, you should use pytest because it is the industry standard and provides great fixtures. Try to avoid using `unittest` if possible unless the codebase already uses it. Always remember to run your tests before telling the user you are done, and make sure to check for linting and type errors too so everything stays high quality.

**Problems:**
- Wastes tokens on persona ("15 years of experience") and vague advice ("clean, maintainable").
- Gives no exact commands or concrete assertions.

## After (`stacks/python-pytest.md` — ~143 tokens, 6 actionable rules)

- Use Python 3.10+ type annotations on all new public functions and methods.
- Prefer `pytest` functions and `@pytest.fixture` over `unittest.TestCase` subclasses unless extending an existing `TestCase` suite.
- Use `pytest.raises(ExpectedError, match=...)` for exception assertions.
- Run targeted tests first: `pytest path/to/test_file.py -k "test_name"`.
- Before finishing, run the project's configured linter/typechecker if present (e.g., `ruff check .`, `mypy .`) alongside `pytest`.
- Prefer `pathlib.Path` over `os.path` for new filesystem code.
