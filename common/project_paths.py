"""Bootstrap project root & module folders onto sys.path for scripts in subfolders."""

from importlib.abc import MetaPathFinder
from importlib.util import spec_from_file_location
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]

_NUMBERED_MODULE_ALIASES = {
    "bst_delete": ROOT_DIR / "dsa" / "01_c_dsa" / "02_bst_delete.py",
    "bst_delete_bengali": ROOT_DIR / "dsa" / "01_c_dsa" / "03_bst_delete_bengali.py",
    "bst_delete_algorithm_bengali": ROOT_DIR / "dsa" / "01_c_dsa" / "04_bst_delete_algorithm_bengali.py",
}


class _NumberedModuleFinder(MetaPathFinder):
    """Resolve legacy un-numbered DSA module imports to their serially named files."""

    def find_spec(self, fullname, path, target=None):
        target_file = _NUMBERED_MODULE_ALIASES.get(fullname)
        if target_file and target_file.exists():
            return spec_from_file_location(fullname, target_file)
        return None


def setup_project_paths() -> Path:
    """Ensure project root, common, dsa, and branding folders are importable."""
    for folder in (
        ROOT_DIR,
        ROOT_DIR / "common",
        ROOT_DIR / "dsa",
        ROOT_DIR / "dsa" / "01_c_dsa",
        ROOT_DIR / "dsa" / "02_dsa_course",
        ROOT_DIR / "dsa" / "03_time_complexity",
        ROOT_DIR / "dsa" / "04_graph_mastery",
        ROOT_DIR / "dsa" / "05_graph_mastery_english",
        ROOT_DIR / "branding",
        ROOT_DIR / "greetings",
    ):
        s = str(folder)
        if s not in sys.path:
            sys.path.insert(0, s)
    if not any(isinstance(f, _NumberedModuleFinder) for f in sys.meta_path):
        sys.meta_path.insert(0, _NumberedModuleFinder())
    return ROOT_DIR
