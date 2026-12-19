#!/usr/bin/env python3
"""Safe local development helper for DevFabric.

Prints quick-start commands and verifies basic environment readiness without
overwriting existing project files.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_environment() -> None:
    """Print available tooling and project setup instructions."""
    print("DevFabric — AI Developer Experience Platform")
    print("Selected for Social Winter of Code (https://www.swoc.in/)\n")

    print("Environment check:")
    print(f"  - Python: {sys.version.split()[0]}")
    print(f"  - Node:   {shutil.which('node') or 'not found'}")
    print(f"  - npm:    {shutil.which('npm') or 'not found'}")
    print(f"  - Cargo:  {shutil.which('cargo') or 'not found (optional for Rust CLI prototype)'}")

    print("\nQuick start:")
    print("  1. Backend:  python -m uvicorn backend.app:app --reload")
    print("  2. Frontend: cd frontend && npm install && npm start")
    print("  3. Tests:    pytest -v")
    print(f"\nProject root: {ROOT}")


def main() -> None:
    check_environment()


if __name__ == "__main__":
    main()
