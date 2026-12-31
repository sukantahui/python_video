"""Arrange rendered 4K MP4 videos and SRT files into topic subfolders under ./videos/ (zero extra disk space via hardlinks)."""

import os
import re
import shutil
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

CATEGORY_FOLDERS = ("dsa", "digital_electronics", "excel", "javascript", "branding", "greetings", "basics")


def link_or_copy(src: Path, dst: Path) -> None:
    """Create an NTFS hardlink when possible (no extra disk usage), else copy."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        dst.unlink()
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def serial_output_name(py_stem: str, rendered_name: str) -> str:
    """Preserve any leading NN_ serial prefix from the Python script stem on rendered MP4/SRT names."""
    m = re.match(r"^(\d{2}_)", py_stem)
    if m and not rendered_name.startswith(m.group(1)):
        return f"{m.group(1)}{rendered_name}"
    return rendered_name


def main() -> None:
    stem_to_rel_dir: dict[str, Path] = {}
    for cat in CATEGORY_FOLDERS:
        cat_root = ROOT_DIR / cat
        for py in cat_root.rglob("*.py"):
            if py.name == "__init__.py":
                continue
            rel_parent = py.relative_to(ROOT_DIR).parent
            stem_to_rel_dir[py.stem] = rel_parent

    out_root = ROOT_DIR / "videos"
    if out_root.exists():
        for existing in list(out_root.rglob("*")):
            if existing.is_file() and existing.suffix.lower() in {".mp4", ".srt"}:
                existing.unlink()
        for d in sorted(out_root.rglob("*"), reverse=True):
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()

    linked = 0
    seen_stems: set[str] = set()
    for mp4 in sorted((ROOT_DIR / "media" / "videos").glob("*/2160p60/*.mp4")) + sorted(
        (ROOT_DIR / "media" / "videos").glob("*/1920p60/*.mp4")
    ):
        stem = mp4.parts[-3]
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        rel_dir = stem_to_rel_dir.get(stem, Path("other"))
        target_dir = out_root / rel_dir
        out_mp4_name = serial_output_name(stem, mp4.name)
        link_or_copy(mp4, target_dir / out_mp4_name)
        linked += 1
        srt = mp4.with_suffix(".srt")
        if srt.exists():
            out_srt_name = Path(out_mp4_name).with_suffix(".srt").name
            link_or_copy(srt, target_dir / out_srt_name)
    print(f"Organized {linked} final MP4 files into {out_root}")


if __name__ == "__main__":
    main()
