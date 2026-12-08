#!/usr/bin/env python3
"""Convenience wrapper for running the Lean Rules CLI directly from the repository."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lean_rules.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
