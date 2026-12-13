"""Render uchun kirish nuqtasi: loyiha arxivini ochib, serverni ishga tushiradi."""
import os, sys, zipfile
from pathlib import Path

here = Path(__file__).resolve().parent
root = here / "driving-exam"
if not (root / "server.py").exists():
    zipfile.ZipFile(here / "driving-exam.zip").extractall(here)
sys.path.insert(0, str(root))
os.chdir(root)
from server import app  # noqa: E402
