# Coder & AccoTax — 4K Manim Educational Video Studio

Python & Manim Community (`v0.22.1`) animation suite producing 4K (`3840x2160`, `60 fps`) Bengali + English technical tutorials, C/Python DSA visualizations, Digital Electronics wire-diagram lessons, and YouTube branding animations for **Coder & AccoTax** (`www.codernaccotax.co.in`).

> **Note:** Generated videos (`.mp4`), audio/voiceover files (`.mp3`, `.wav`), `media/`, `videos/`, and `.venv/` are excluded via `.gitignore` and generated on demand.

## Folder Structure

- `dsa/` — Data Structures & Algorithms tutorials (`.py`, `.srt`, `.md`):
  - `singly_linked_list_c_bengali.py`, `avl_tree_bengali.py`, `queue_c_bengali.py`, `circular_queue_c_bengali.py`, `bst_delete*.py`, `binary_tree.py`, `graph_c_bengali.py`, `insertion_sort_c_bengali.py`
- `excel/` — Microsoft Excel Formula & Function tutorials in Bengali (`.py`, `.srt`, `.md`)
- `digital_electronics/` — Digital Logic & Electronics tutorials (`.py`, `.srt`):
  - `flip_flop_bengali.py`, `sr_latch_nand_bengali.py`, `sr_flipflop_clock_nand_bengali.py`, `jk_flipflop_race_around_bengali.py`, `clock_triggering_bengali.py`, `master_slave_jk_bengali.py`, `encoder_bengali.py`, `priority_encoder_bengali.py`
- `branding/` — YouTube Intros, Outros, Logo Animations & Music:
  - `youtube_intro.py`, `youtube_intro_full.py`, `youtube_end.py`, `logo_animation.py`, `logo_assemble.py`, `logo_showcase.py`, `dot_portrait.py`, `happy_xmas.py`, `intro_music.py`
- `basics/` — Starter experiments (`arrow_move.py`, `main.py`)
- `common/` — Shared UI chrome, IEEE logic gates, SRT alignment, path bootstrap & video organizer (`digital_logic_common.py`, `bst_voiceover.py`, `project_paths.py`, `organize_videos.py`)
- `assets/` — Brand images & portraits (`coder_accotax_logo.png`, `santa.png`, `sukanta_hui.png`)

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Regenerating Videos on Demand

`manim.cfg` defaults to 4K (`2160p60`). Run any script from the project root:

```powershell
# Quick low-quality draft preview
.\.venv\Scripts\manim.exe --disable_caching -ql dsa/singly_linked_list_c_bengali.py SinglyLinkedListCBengali

# Full 4K (3840x2160 @ 60fps) render + SRT export
.\.venv\Scripts\manim.exe --disable_caching dsa/singly_linked_list_c_bengali.py SinglyLinkedListCBengali

# Organize rendered 4K MP4s & SRTs into ./videos/{dsa,digital_electronics,branding}/
.\.venv\Scripts\python.exe common/organize_videos.py
```
