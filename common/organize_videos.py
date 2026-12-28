"""Arrange rendered 4K MP4 videos and SRT files into topic subfolders under ./videos/ (zero extra disk space via hardlinks)."""

import os
import shutil
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

CATEGORY_FOLDERS = ("dsa", "digital_electronics", "excel", "javascript", "branding", "basics")


def link_or_copy(src: Path, dst: Path) -> None:
    """Create an NTFS hardlink when possible (no extra disk usage), else copy."""
    if dst.exists():
        dst.unlink()
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def main() -> None:
    stem_to_cat: dict[str, str] = {}
    for cat in CATEGORY_FOLDERS:
        for py in (ROOT_DIR / cat).glob("*.py"):
            stem_to_cat[py.stem] = cat

    out_root = ROOT_DIR / "videos"
    linked = 0
    for mp4 in sorted((ROOT_DIR / "media" / "videos").glob("*/2160p60/*.mp4")):
        stem = mp4.parts[-3]
        cat = stem_to_cat.get(stem, "other")
        target_dir = out_root / cat
        target_dir.mkdir(parents=True, exist_ok=True)
        link_or_copy(mp4, target_dir / mp4.name)
        linked += 1
        srt = mp4.with_suffix(".srt")
        if srt.exists():
            link_or_copy(srt, target_dir / srt.name)
    print(f"Organized {linked} 4K MP4 files into {out_root}")


if __name__ == "__main__":
    main()
