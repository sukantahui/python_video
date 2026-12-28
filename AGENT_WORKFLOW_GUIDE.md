# Agent & Developer Workflow Guide — 4K Bengali Technical Video Studio

This document enables an AI coding agent (Antigravity, Claude Code, Codex, Cursor, etc.) or developer on **any machine** to reproduce, verify, and extend the **Coder & AccoTax** (`www.codernaccotax.co.in`) 4K Bengali + English educational video series using the exact pipeline established in this repository.

---

## 1. Tech Stack & Environment Setup

- **Animation Engine:** Manim Community `v0.22.1` (configured via `manim.cfg` to default to `quality = fourk_quality`, i.e. `3840x2160` @ `60 fps`, `disable_caching_warning = True`).
- **Python Environment:** Local virtual environment at `.venv` (`.\.venv\Scripts\python.exe`, `.\.venv\Scripts\manim.exe` on Windows).
- **Video/Audio Processing:** `PyAV` (`import av`) is installed in `.venv` for audio resampling (`mp3` -> `44.1 kHz` stereo `pcm_s16le` `.wav`), pause detection, MP4 verification, and frame extraction (`ffmpeg`/`ffprobe` do not need to be on system `PATH`).
- **QR Assets:** `qrcode` (`pip install -r requirements.txt`) generates `450x450` white-background PNG QR cards stored under `assets/`.
- **Voiceover TTS:** AI Awaaz MCP (`v2` engine), primary Bengali+English educator voice ID: `AIA-K8H7-N9JZ-5AKE` (*Sukanta Hui Bengali new*, `language: "auto"`).
- **Website Notes Reference (Optional Local Repo):** Topic JSX pages live under `E:\React Project\react_routing_tailwind\src\components\study\` and map to `https://codernaccotax.co.in/excel/topic/<module_slug>/<topic_index>` (or `/isc-12/topic/...`).

### Fresh Machine Setup
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> **Important `.gitignore` Rule:** Rendered `.mp4`, `.mp3`, `.wav`, `media/`, `videos/`, and `.venv/` are intentionally excluded from Git. Always regenerate audio/video locally on demand and commit only `.py`, `.srt`, `.png` (QR/branding assets), and documentation files.

---

## 2. Repository Structure & Shared Primitives

| Path | Purpose |
| :--- | :--- |
| `manim.cfg` | Sets default render quality to `fourk_quality` (`2160p60`). |
| `common/project_paths.py` | Root path resolution (`setup_project_paths()`). |
| `common/bst_voiceover.py` | `get_wav_duration(wav_path)` helper. |
| `common/digital_logic_common.py` | Shared 2-column scene layout (`setup_scene_chrome`), `LEFT_X`, `RIGHT_X`, `make_aligned_code_block`, `load_audio_clips`, `resolve_segment_cues`, `write_segment_srt`, `export_srt_copies`. |
| `common/excel_common.py` | Excel UI primitives: `make_excel_formula_bar`, `set_formula_bar`, `make_syntax_bar`, `set_syntax_bar`, `make_excel_sheet`, `update_excel_cell`, `make_range_box`. |
| `common/organize_videos.py` | Hardlinks (zero extra disk space on NTFS) or copies `media/videos/*/2160p60/*.mp4` + `.srt` into `videos/<category>/` (`dsa`, `digital_electronics`, `excel`, `javascript`, `branding`, `basics`). |
| `assets/` | `coder_accotax_logo.png` and per-topic `qr_*.png` files (`450x450`). |
| `media/audio/<script_stem>/` | Segment `.wav` files (`44.1 kHz` stereo PCM) matching `SEGMENT_IDS`. |
| `excel/`, `dsa/`, `digital_electronics/`, `branding/` | Source Manim scripts (`.py`) and synced UTF-8 subtitles (`.srt`). |

---

## 3. Standard 7-Phase Tutorial Production Pipeline

Follow these 7 phases in order for every new tutorial so visuals, math, voiceover, and SRT subtitles remain 100% synchronized with zero visual overlap.

### Phase 1: Syllabus Alignment, Math Verification & QR Generation
1. Identify the exact topic URL on `codernaccotax.co.in` (from the React study folder if available).
2. Verify **every example formula, dataset row, and numeric output** in Python first so spoken numbers match on-screen table cells identically.
3. Generate the `450x450` QR code PNG in `assets/`:
   ```powershell
   .\.venv\Scripts\python.exe -c "
   import qrcode
   url = 'https://codernaccotax.co.in/excel/topic/<module>/<id>'
   qr = qrcode.QRCode(version=2, box_size=12, border=2)
   qr.add_data(url); qr.make(fit=True)
   qr.make_image(fill_color='black', back_color='white').resize((450, 450)).save('assets/qr_excel_<topic>_notes.png')
   "
   ```

### Phase 2: Pronunciations & AI Awaaz Voiceover Generation
1. Split the lesson into **5 logical segments** (`seg_01_...` through `seg_05_...`), keeping each script clear, steady, and around `350–600` characters (`~28–45s` per segment, `~2.5–3.5` min total).
2. Insert `<break time="1s"/>` between major points so Manim has clean visual transition anchors.
3. Register technical English terms via `add_pronunciation` before generating speech when Bengali TTS might mispronounce them:
   - Keep **numbers in English** inside arrays, cell coordinates, and examples (e.g., `"37"`, `"17000"`, `"B3"`, `"সি ফোর"` instead of `"চার"`, `"এ ওয়ান"` for `a1`, `"হ্যাশ আর ই এফ এরর"` for `#REF!`, `"হ্যাশ ভ্যালু এরর"` for `#VALUE!`).
   - Do NOT use raw underscore parameter names in Bengali prose (`row_num`, `function_num`, `area_num`)—write `"রো নাম্বার"`, `"ফাংশন নাম্বার"`, `"এরিয়া নাম্বার"` so TTS never spells letters weirdly.
4. Generate all 5 clips with AI Awaaz MCP:
   - `voice_id`: `"AIA-K8H7-N9JZ-5AKE"`
   - `model`: `"v2"`
   - `language`: `"auto"`

### Phase 3: Download, 44.1 kHz Stereo WAV Conversion & Audio Audit
1. Download each `.mp3` into `media/audio/<script_stem>/<seg_id>.wav` as `44.1 kHz` stereo `pcm_s16le` using `PyAV` and extract exact duration (`dur`) + silence pause midpoints (`pauses`):
   ```python
   arr = np.concatenate(samples, axis=0).astype(np.float32)  # samples from rf.to_ndarray().reshape(-1, 2)
   mono = np.abs(arr).mean(axis=1)
   dur = len(mono) / 44100.0
   ```
   *(Important: `pcm_s16le` stereo frames from `PyAV` are packed interleaved `(1, N*2)`, so `.reshape(-1, 2)` is required to get true frame count `N` and avoid 2x duration miscalculation.)*
2. **Listen to every generated `.wav` file** before writing the Manim script to verify clear pronunciation and ensure every number matches Phase 1. Regenerate only affected segments if anything sounds off.

### Phase 4: Author the Manim Script (`<category>/<script_stem>.py`)
Use existing masterclasses (such as `excel/excel_sumproduct_complete_bengali.py`, `excel/excel_offset_complete_bengali.py`, `excel/excel_indirect_complete_bengali.py`) as structural templates.

#### Required Synchronization Pattern
- Map each segment's exact WAV duration (`dur`) and measured pause midpoints into `SEGMENT_CUES`:
  ```python
  SEGMENT_CUES = {
      "seg_01_anatomy": [
          ("Bengali caption line 1...", 0.00, 10.40),
          ("Bengali caption line 2...", 10.40, 25.20),
          ("Bengali caption line 3...", 25.20, 38.544),  # match exact WAV dur
      ],
      ...
  }
  ```
- Drive animations from `t0, t_end = ui["start_voice"]("seg_01_...")` and `ui["wait_until"](t0 + pause_sec)` / `ui["wait_until"](t_end)`.
- Export root + video-adjacent `.srt` files at the end of `construct()`:
  ```python
  export_srt_copies(self, root_dir, "<script_stem>", ui["voice_spans"], SEGMENT_CUES)
  ```

#### Strict Visual Guardrails (Prevent Pill Overflow & Clipping)
| UI Element | Safe Width / Limit | Notes |
| :--- | :--- | :--- |
| `title_text` | `<= 40` chars | Prevents touching top-right `"Coder & AccoTax"` branding. |
| `mode_pill` (1st arg of `set_mode_vars`) | `<= 55` chars | Fits cleanly inside `width=6.04` rounded pill. |
| `vars_pill` (2nd arg of `set_mode_vars`) | `<= 55` chars | `Consolas font_size=13.0`; keep concise. |
| `trace_box` (`set_trace`) | `<= 58` chars | **Must update on every example** so old hints never stay stale. |
| `make_excel_formula_bar` / `set_formula_bar` | `<= 42` chars | **Does NOT accept `font_size` kwarg!** |
| `make_syntax_bar` vs `set_syntax_bar` | `<= 56` chars (`font_size ~6.8-7.4`) | `make_syntax_bar` does NOT take `font_size`; `set_syntax_bar` DOES. |
| `code_mobs` (`make_aligned_code_block`) | 14 lines, `<= 52` chars/line | `row_step=0.205`, `font_size=6.5–6.7`, `left_pad=2.88`. |
| Bottom QR URL (`url_txt`) | `font_size=4.2–4.8` | Adjust font size so full `codernaccotax.co.in/...` path fits cleanly in `url_pill`. |

### Phase 5: `-ql` Smoke Render & Frame-by-Frame Visual Inspection
1. Syntax check and run fast `480p15` render first:
   ```powershell
   .\.venv\Scripts\python.exe -m py_compile excel/<script_stem>.py; if ($?) { .\.venv\Scripts\manim.exe -ql --disable_caching excel/<script_stem>.py <SceneClassName> }
   ```
2. Confirm **`0` warnings** in Manim stdout/log.
3. Extract **5 PNG frames** across all 5 segments via `PyAV` (`av.open(...)`, `c.seek(int(t * 1_000_000))`) and **visually inspect all 5 images** to catch pill overflows, stale `trace_text`, cell clipping, or QR alignment issues before starting a 25-minute 4K render.
4. Fix any visual flaw and re-run `-ql` + re-inspect before proceeding.

### Phase 6: 4K (`2160p60`) Render & Video Organization
1. **Never run two Manim renders concurrently** (prevents CPU contention and timeouts).
2. Run full 4K render (`manim.cfg` handles `2160p60`) chained with `organize_videos.py`:
   ```powershell
   .\.venv\Scripts\manim.exe --disable_caching excel/<script_stem>.py <SceneClassName>; if ($?) { .\.venv\Scripts\python.exe common/organize_videos.py }
   ```
   Expect ~22–26 minutes per 3-minute 4K60 video.

### Phase 7: Final 4K Verification & Git Commit
1. Inspect the final organized `videos/<category>/<SceneClassName>.mp4` via `PyAV`:
   - `0` render warnings
   - Resolution `3840x2160`
   - `AUDIO_STREAMS = 1`
   - Both `<category>/<script_stem>.srt` and `videos/<category>/<SceneClassName>.srt` exist with identical non-zero byte counts
   - Extract 2 representative 4K PNG frames (one mid-demo, one QR slide) and inspect them visually.
2. Stage and commit **only** tracked source/asset artifacts (never `.mp4`/`.wav`/`.mp3`):
   ```powershell
   git add assets/qr_<...>.png <category>/<script_stem>.py <category>/<script_stem>.srt
   git commit -m "Add Bengali 4K tutorial: <Title>"
   ```

---

## 4. Windows PowerShell Notes

- Use Windows PowerShell `;` and `if ($?) { ... }` instead of bash `&&` / `||`.
- `manim.cfg` already targets 4K (`2160p60`); pass `-ql` explicitly only for draft smoke checks.
- Do not rely on `ffmpeg` or `ffprobe` on global `PATH`; use `.venv` Python + `av` (`PyAV`).

---

## 5. Curriculum Status & Next Recommended Tutorials (Excel Series)

### Completed 4K Tutorials (`excel/`)
- **Core Series (Parts 1–10):** Basic Functions, Logical/Conditional, Lookup (`VLOOKUP`/`HLOOKUP`/`INDEX+MATCH`/`XLOOKUP`), Text/Date/Time, Business Dynamic Arrays, Financial Functions, Array Reshaping & `TEXTSPLIT`, `LET`/`LAMBDA`/Regex, Database/Stats/Rounding, Information & Auditing.
- **What-If Analysis Series (Parts 1–4):** Part 1 (`Goal Seek`), Part 2 (`1D & 2D Data Tables`), Part 3 (`Scenario Manager`), Part 4 (`Excel Solver`).
- **Single-Function Deep-Dive Masterclasses:** `OFFSET`, `INDIRECT`, `Deep INDEX` (Non-Volatile + Multi-Area), `AGGREGATE`, `SUMPRODUCT`.

### Recommended Next Tutorials
1. **Custom Number Formatting Masterclass (`001_005`)** — 4-section format codes (`Positive;Negative;Zero;Text`), Indian Lakhs/Crores scaling (`0.00," L"` / `0.00,," Cr"`), conditional colors & arrows, zero suppression, custom text prefixes (`"INV-"0000`).
2. **Pivot Tables & Interactive MIS Dashboards (`002_006` + `003_004`)** — Multi-part series covering Pivot architecture, grouping, `% of Total`, Calculated Fields, `GETPIVOTDATA`, Slicers, Timelines, and Pivot Charts.
3. **Data Validation, Cleaning & Sheet Protection (`003_002`)** — Custom formulas, duplicate blocking, PAN/GST checks, `TRIM`/`CLEAN`, formula cell locking.
4. **Power Query (`005_001`–`005_002`), Power Pivot & DAX (`005_003`–`005_004`), VBA Macros (`006_001`), Python in Excel (`007_001`).**
