"""Bootstrap project root & module folders onto sys.path for scripts in subfolders."""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]


def setup_project_paths() -> Path:
    """Ensure project root, common, dsa, and branding folders are importable."""
    for folder in (ROOT_DIR, ROOT_DIR / "common", ROOT_DIR / "dsa", ROOT_DIR / "branding"):
        s = str(folder)
        if s not in sys.path:
            sys.path.insert(0, s)
    return ROOT_DIR
