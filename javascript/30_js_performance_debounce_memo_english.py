"""Full HD English JavaScript Tutorial (Segment 7 Finale, Ep 29): Performance, Big-O, Debounce, Throttle & Memoization.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/30_js_performance_debounce_memo_english/``
"""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import numpy as np
from manim import *
from common.digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)

SEGMENT_IDS = [
    "seg_01_intro_bigo",
    "seg_02_debounce",
    "seg_03_throttle",
    "seg_04_memoization",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_bigo": [
        ("Segment 7 Finale! Big-O, Debounce, Throttle & Memoization.", 0.00, 10.80),
        ("Measure first, then turn O(n^2) loops into O(n) with Map!", 10.80, 27.384),
    ],
    "seg_02_debounce": [
        ("Debounce waits for a pause (e.g. 300ms) after typing stops.", 0.00, 13.20),
        ("Each keystroke resets the timer — slashing API requests!", 13.20, 24.360),
    ],
    "seg_03_throttle": [
        ("Throttle fires at most once per fixed interval (e.g. 100ms).", 0.00, 12.98),
        ("Ideal for continuous scroll, resize & analytics handlers!", 12.98, 25.392),
    ],
    "seg_04_memoization": [
        ("Memoization caches pure fn outputs in O(1) via Map!", 0.00, 15.10),
        ("Bound cache size or use WeakMap to avoid memory leaks.", 15.10, 26.520),
    ],
    "seg_05_summary_qr": [
        ("Segment 7 Complete! Generators, WeakMap, Errors & Perf!", 0.00, 13.98),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Seg 8!", 13.98, 28.320),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Debounce (wait for typing pause)", "#82AAFF"),
    ("function debounce(fn, ms = 300) {", "#4ECDC4"),
    ("  let t; return (...args) => {", "#C3E88D"),
    ("    clearTimeout(t);", "#FFD166"),
    ("    t = setTimeout(() => fn(...args), ms);", "#FFD166"),
    ("  };", "#C3E88D"),
    ("}", "#4ECDC4"),
    ("// 2. Throttle (at most once per ms)", "#82AAFF"),
    ("function throttle(fn, ms = 100) {", "#4ECDC4"),
    ("  let last = 0; return (...args) => {", "#C3E88D"),
    ("    if (Date.now()-last>=ms){last=Date.now();fn(...args);}", "#FFD166"),
    ("  };", "#C3E88D"),
    ("}", "#4ECDC4"),
    ("// 3. Memoize (closure + Map cache)", "#82AAFF"),
    ("const memo = (fn, c = new Map()) => (k) =>", "#C3E88D"),
    ("  c.has(k) ? c.get(k) : c.set(k, fn(k)).get(k);", "#4ECDC4"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.0,
    body_size: float = 8.8,
    line_buff: float = 0.085,
) -> VGroup:
    """Create a crisp bordered card with indent preservation and safe blank-line spacers."""
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.10,
        fill_color="#0D1528",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.6,
    ).move_to(center).set_z_index(10)

    hdr = Text(
        title, font="Consolas", font_size=title_size, color=accent, weight=BOLD
    ).move_to(np.array([center[0], center[1] + height / 2.0 - 0.28, 0.0])).set_z_index(11)

    rows = []
    for ln in lines:
        if ln == "":
            rows.append(Rectangle(width=0.1, height=0.11, fill_opacity=0.0, stroke_opacity=0.0))
        else:
            stripped = ln.lstrip(" ")
            sp = len(ln) - len(stripped)
            mob = Text(stripped, font="Consolas", font_size=body_size, color="#EAEAF2")
            rows.append((mob, sp))

    body_grp = VGroup(*[r[0] if isinstance(r, tuple) else r for r in rows]).arrange(
        DOWN, aligned_edge=LEFT, buff=line_buff
    )
    for r in rows:
        if isinstance(r, tuple):
            mob, sp = r
            if sp > 0:
                mob.shift(RIGHT * (sp * body_size * 0.0085))
    body_grp.move_to(np.array([center[0], center[1] - 0.14, 0.0])).set_z_index(11)
    if body_grp.width > width - 0.34:
        body_grp.scale_to_fit_width(width - 0.34)
    return VGroup(bg, hdr, body_grp)


def make_timeline_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    input_marks: list[float],
    output_marks: list[float],
    in_label: str,
    out_label: str,
    note: str,
    accent: str,
) -> VGroup:
    """Build a crisp event-rate timeline showing raw vs rate-limited fires."""
    bg = RoundedRectangle(
        width=width, height=height, corner_radius=0.10,
        fill_color="#0D1528", fill_opacity=0.96, stroke_color=accent, stroke_width=1.6,
    ).move_to(center).set_z_index(10)
    hdr = Text(title, font="Consolas", font_size=10.6, color=accent, weight=BOLD).move_to(
        np.array([center[0], center[1] + height / 2.0 - 0.30, 0.0])
    ).set_z_index(11)

    x_left = center[0] - 2.35
    x_right = center[0] + 2.55
    y_in = center[1] + 0.36
    y_out = center[1] - 0.24

    l_in = Line(np.array([x_left, y_in, 0]), np.array([x_right, y_in, 0]), color="#4A5568", stroke_width=2.0).set_z_index(11)
    l_out = Line(np.array([x_left, y_out, 0]), np.array([x_right, y_out, 0]), color="#4A5568", stroke_width=2.0).set_z_index(11)

    lbl_in = Text(in_label, font="Consolas", font_size=7.4, color="#F78C6C", weight=BOLD).move_to(
        np.array([x_left - 0.08, y_in + 0.24, 0.0])
    ).align_to(np.array([x_left, 0, 0]), LEFT).set_z_index(12)
    lbl_out = Text(out_label, font="Consolas", font_size=7.4, color=accent, weight=BOLD).move_to(
        np.array([x_left - 0.08, y_out + 0.24, 0.0])
    ).align_to(np.array([x_left, 0, 0]), LEFT).set_z_index(12)

    ticks = VGroup()
    for p in input_marks:
        x = x_left + p * (x_right - x_left)
        ticks.add(RoundedRectangle(width=0.10, height=0.26, corner_radius=0.03, fill_color="#F78C6C", fill_opacity=0.92, stroke_width=0).move_to(np.array([x, y_in, 0.0])).set_z_index(12))
    for p in output_marks:
        x = x_left + p * (x_right - x_left)
        ticks.add(RoundedRectangle(width=0.16, height=0.30, corner_radius=0.04, fill_color=accent, fill_opacity=1.0, stroke_color="#FFFFFF", stroke_width=0.8).move_to(np.array([x, y_out, 0.0])).set_z_index(12))

    note_t = Text(note, font="Consolas", font_size=7.9, color="#DCE6F7").move_to(
        np.array([center[0], center[1] - height / 2.0 + 0.34, 0.0])
    ).set_z_index(11)
    if note_t.width > width - 0.40:
        note_t.scale_to_fit_width(width - 0.40)

    return VGroup(bg, hdr, l_in, l_out, lbl_in, lbl_out, ticks, note_t)


class JSPerformanceDebounceMemoEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "30_js_performance_debounce_memo_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Performance & Memoization",
            "Segment 7 Finale • Big-O, Debounce & Throttle",
            "VS Code • performance.js",
            "Big-O, Rate Limiting & Memoization Caching",
            "Mode: Algorithmic Optimization",
            "Measure first -> fix Big-O first",
            "Nested loops O(n^2) -> Map lookup O(n)!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.0,
            left_pad=2.92,
            show_line_numbers=True,
        )

        line_hl = RoundedRectangle(
            width=5.94,
            height=0.23,
            corner_radius=0.04,
            fill_color="#4ECDC4",
            fill_opacity=0.14,
            stroke_color="#4ECDC4",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#4ECDC4", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.23,
                corner_radius=0.04,
                fill_color=color,
                fill_opacity=0.16,
                stroke_color=color,
                stroke_width=1.4,
            ).move_to(np.array([LEFT_X, line_ys[idx], 0.0]))
            self.play(Transform(line_hl, target), run_time=run_time)

        # Chrome reveal
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.15),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            run_time=0.55,
        )
        self.play(
            FadeIn(ui["left_card"]),
            FadeIn(ui["left_hdr"]),
            FadeIn(ui["left_hdr_lbl"]),
            FadeIn(ui["right_card"]),
            FadeIn(ui["right_hdr"]),
            FadeIn(ui["right_hdr_lbl"]),
            FadeIn(ui["mode_pill"]),
            FadeIn(ui["mode_txt"]),
            FadeIn(ui["vars_pill"]),
            FadeIn(ui["vars_txt"]),
            FadeIn(ui["trace_box"]),
            FadeIn(ui["trace_text"]),
            run_time=0.6,
        )
        self.play(FadeIn(code_grp), run_time=0.5)

        # ── SEG 1: Measure First & Big-O Optimization Order ───────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_bigo")
        line_hl.move_to(np.array([LEFT_X, line_ys[0], 0.0]))
        ui["wait_until"](t0 + 10.6)

        bigo_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "JavaScript Performance Priority Order",
            [
                "1. Measure first  -> DevTools Profiler / performance.now()",
                "2. Fix Big-O      -> nested loops O(n^2) => Map O(n)!",
                "3. Tame events    -> debounce() & throttle() rate limits",
                "4. Cache pure fn  -> memoize expensive calculations",
                "",
                "Big algorithmic wins beat micro-tweaks every time.",
            ],
            "#4ECDC4",
            title_size=10.3,
            body_size=7.8,
            line_buff=0.075,
        )
        self.play(FadeIn(bigo_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Debounce Visual Timeline ───────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_debounce")
        ui["set_status"]("Debounce: Wait for Typing Pause (300ms)", "#FFD166")
        self.play(FadeOut(bigo_c), run_time=0.4)
        move_hl(4, "#FFD166")
        ui["wait_until"](t0 + 3.2)

        deb_c = make_timeline_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Debounce — Fire ONLY After Pause (300ms)",
            input_marks=[0.08, 0.14, 0.21, 0.27, 0.34, 0.40],
            output_marks=[0.66],
            in_label="Raw Keystrokes (6 events):",
            out_label="Debounced API Call (1 call after 300ms quiet):",
            note="Best for: search autocomplete, live save, input validation",
            accent="#FFD166",
        )
        self.play(FadeIn(deb_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Debounce (300ms)", "#FFD166", "reset timer on each event")
        ui["set_trace"]("6 keystrokes -> 1 clean API request!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Throttle Visual Timeline ───────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_throttle")
        ui["set_status"]("Throttle: Max 1 Call per Interval (100ms)", "#4ECDC4")
        self.play(FadeOut(deb_c), run_time=0.4)
        move_hl(10, "#4ECDC4")
        ui["wait_until"](t0 + 3.0)

        thr_c = make_timeline_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Throttle — Steady Pace (1 per 100ms)",
            input_marks=[0.05, 0.11, 0.17, 0.24, 0.31, 0.38, 0.45, 0.52, 0.59, 0.66, 0.74, 0.81, 0.88],
            output_marks=[0.05, 0.31, 0.59, 0.88],
            in_label="Continuous Scroll / Resize Stream (13 events):",
            out_label="Throttled Handler (4 steady fires):",
            note="Best for: window scroll, resize, drag & analytics events",
            accent="#4ECDC4",
        )
        self.play(FadeIn(thr_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Throttle (100ms)", "#4ECDC4", "at most once per interval")
        ui["set_trace"]("Keeps animations & scroll smooth on main thread!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Memoization Caching & Leak Safety ──────────────────────
        t0, end_t = ui["start_voice"]("seg_04_memoization")
        ui["set_status"]("Memoization: O(1) Pure Function Caching", "#C3E88D")
        self.play(FadeOut(thr_c), run_time=0.4)
        move_hl(15, "#C3E88D")
        ui["wait_until"](t0 + 4.9)

        memo_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Memoization — Closure + Map Cache",
            [
                "First call  : fib(40)  -> computes & stores in Map",
                "Repeat call : fib(40)  -> instant O(1) cache hit!",
                "",
                "REQUIREMENT : pure function (same args -> same output)",
                "SAFETY      : bound cache size (LRU eviction) or use",
                "              WeakMap for object args (zero RAM leaks!)",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=7.9,
            line_buff=0.075,
        )
        self.play(FadeIn(memo_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Memoization Cache", "#C3E88D", "pure fn + Map / WeakMap")
        ui["set_trace"]("Bound cache size or use WeakMap to avoid leaks!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Segment 7 Complete + Roadmap QR Card ───────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Segment 7 Complete • Next: Segment 8!", "#C3E88D")
        self.play(FadeOut(memo_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_performance_debounce_memo_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Segment 7 Complete!", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Iterators & Generators\n"
            "2. Symbols & WeakMap/WeakSet\n"
            "3. Errors, cause & DevTools\n"
            "4. Big-O, Debounce & Memo",
            font="Consolas",
            font_size=7.7,
            color="#DCE6F7",
            line_spacing=1.32,
        ).move_to(np.array([RIGHT_X + 1.05, 0.72, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.45, 0.0])).set_z_index(11)
        url_lbl = Text(
            "codernaccotax.co.in/javascript/roadmap",
            font="Consolas",
            font_size=10.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        ui["set_mode_vars"]("Segment 7 Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Seg 8 — Node.js, Streams & Workers!", "#C3E88D")
        ui["wait_until"](t0 + 13.9)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "30_js_performance_debounce_memo_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSPerformanceDebounceMemoEnglish().render()
