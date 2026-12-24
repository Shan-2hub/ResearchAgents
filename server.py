"""Render entrypoint that loads the bundled Topic 10 FastAPI app."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "Topic10_Research_Agents"
if not PROJECT.exists():
    raise RuntimeError("Topic10_Research_Agents source not restored. Run python unpack_bundle.py during build.")

sys.path.insert(0, str(PROJECT))
from app import app  # noqa: E402
