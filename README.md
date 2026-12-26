# Coder & AccoTax — 4K Manim Educational Video Studio

Python & Manim Community (`v0.22.1`) animation suite producing 4K (`3840x2160`, `60 fps`) Bengali + English technical tutorials, C/Python DSA visualizations, Digital Electronics wire-diagram lessons, and YouTube branding animations for **Coder & AccoTax** (`www.codernaccotax.co.in`).

> **Note:** Generated videos (`.mp4`), audio/voiceover files (`.mp3`, `.wav`), `.venv/`, and `media/` are intentionally excluded via `.gitignore` and generated on demand.

## Repository Contents

- **C / Python DSA Tutorials (with UTF-8 `.srt` subtitles):**
  - `singly_linked_list_c_bengali.py` — Singly Linked List in C (`insertFront`, `insertEnd`, `deleteNode`, 3-pointer `reverseList`)
  - `avl_tree_bengali.py` — Self-Balancing AVL Tree (`LL`, `RR`, `LR`, `RL` rotations, subtree transfer & complexity)
  - `queue_c_bengali.py` / `circular_queue_c_bengali.py` — Linear vs Circular Queue in C
  - `bst_delete.py` / `bst_delete_bengali.py` / `bst_delete_c_bengali.py` / `bst_delete_algorithm_bengali.py` — BST Node Deletion tutorials
  - `binary_tree.py`, `bst_voiceover.py`
- **Digital Electronics Tutorials (with IEEE gate wire diagrams & `.srt`):**
  - `digital_logic_common.py` — Shared 4K UI chrome, IEEE logic gates, live subtitle & SRT engine
  - `flip_flop_bengali.py`, `sr_latch_nand_bengali.py`, `sr_flipflop_clock_nand_bengali.py`, `jk_flipflop_race_around_bengali.py`, `clock_triggering_bengali.py`, `master_slave_jk_bengali.py`, `encoder_bengali.py`, `priority_encoder_bengali.py`
- **YouTube Branding & Creative Animations:**
  - `youtube_intro.py`, `youtube_intro_full.py`, `youtube_end.py`, `intro_music.py`
  - `logo_animation.py`, `logo_assemble.py`, `logo_showcase.py`, `dot_portrait.py`, `happy_xmas.py`, `arrow_move.py`
- **Source Assets & Config:**
  - `coder_accotax_logo.png`, `assets/santa.png`, `assets/sukanta_hui.png`
  - `manim.cfg` (`quality = fourk_quality`, `disable_caching_warning = True`)

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Regenerating Videos on Demand

`manim.cfg` defaults to 4K (`2160p60`). Render any scene with:

```powershell
# Quick low-quality draft preview
.\.venv\Scripts\manim.exe --disable_caching -ql singly_linked_list_c_bengali.py SinglyLinkedListCBengali

# Full 4K (3840x2160 @ 60fps) render + SRT export
.\.venv\Scripts\manim.exe --disable_caching singly_linked_list_c_bengali.py SinglyLinkedListCBengali
```

For narrated tutorials (`*_bengali.py`), place the corresponding `.wav` segment clips under `media/audio/<tutorial_name>/` before rendering (voiceover scripts and cue timings are preserved in each Python file and `.srt`).
