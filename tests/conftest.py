"""Pytest setup: tests never call OpenAI, so a placeholder key is enough.

The real key lives in a local, git-ignored `.env` (see `.env.example`).
"""

import os

os.environ.setdefault("OPENAI_API_KEY", "test-key-not-used")
