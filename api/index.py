"""Vercel serverless entrypoint for the DevFabric FastAPI backend.

Vercel automatically deploys Python ASGI apps exposed as ``app`` inside
``api/index.py`` and routes ``/api/*`` requests to this handler.
"""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.app import app  # noqa: E402, F401
