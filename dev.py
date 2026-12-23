#!/usr/bin/env python3
"""Check the DevFabric environment or run the frontend and backend together."""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FRONTEND = ROOT / "frontend"
FRONTEND_START = FRONTEND / "node_modules" / "react-scripts" / "scripts" / "start.js"


def check_environment() -> None:
    """Print available tooling and project setup instructions."""
    print("DevFabric - AI Developer Experience Platform")
    print("Selected for Social Winter of Code (https://www.swoc.in/)\n")

    print("Environment check:")
    print(f"  - Python: {sys.version.split()[0]}")
    print(f"  - Node:   {shutil.which('node') or 'not found'}")
    print(f"  - npm:    {shutil.which('npm') or 'not found'}")
    print(f"  - Cargo:  {shutil.which('cargo') or 'not found (optional for Rust CLI prototype)'}")

    print("\nAfter installing dependencies, start both services:")
    print("  python dev.py --run")
    print("\nRun tests:")
    print("  pytest -v")
    print(f"\nProject root: {ROOT}")


def run_services() -> int:
    node = shutil.which("node")
    if node is None:
        print("Node.js is required to start the frontend. Install Node.js and try again.")
        return 1

    if importlib.util.find_spec("uvicorn") is None:
        print("Backend dependencies are missing. Run `python -m pip install -r requirements.txt` first.")
        return 1

    if not FRONTEND_START.is_file():
        print("Frontend dependencies are missing. Run `npm install --prefix frontend` first.")
        return 1

    processes: list[tuple[str, subprocess.Popen]] = []
    try:
        backend = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app:app", "--reload"],
            cwd=ROOT,
        )
        processes.append(("Backend", backend))

        frontend = subprocess.Popen(
            [node, str(FRONTEND_START)],
            cwd=FRONTEND,
        )
        processes.append(("Frontend", frontend))

        print("DevFabric is starting.")
        print("Frontend: http://localhost:3000")
        print("Backend:  http://127.0.0.1:8000")
        print("Press Ctrl+C to stop both services.")

        while True:
            for name, process in processes:
                exit_code = process.poll()
                if exit_code is not None:
                    print(f"{name} stopped with exit code {exit_code}; stopping DevFabric.")
                    return exit_code
            time.sleep(0.25)
    except KeyboardInterrupt:
        print("\nStopping DevFabric...")
        return 0
    finally:
        for _, process in processes:
            if process.poll() is None:
                process.terminate()
        for _, process in processes:
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the DevFabric environment or run the app.")
    parser.add_argument(
        "--run",
        action="store_true",
        help="start the backend and frontend together",
    )
    args = parser.parse_args()

    if args.run:
        return run_services()

    check_environment()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
