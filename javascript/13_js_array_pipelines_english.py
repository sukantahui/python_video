"""Full HD English JavaScript Tutorial (Segment 3, Ep 12): Array Transformation Pipelines.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/13_js_array_pipelines_english/``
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
    "seg_01_intro_map_filter",
    "seg_02_reduce_trap",
    "seg_03_map_vs_flatmap",
    "seg_04_chained_pipeline",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_map_filter": [
        ("Build clean declarative pipelines: map, filter, reduce, flatMap!", 0.00, 12.80),
        (".map() transforms every item 1-to-1 (same array length).", 12.80, 20.80),
        (".filter() keeps passing items; original array stays untouched.", 20.80, 29.568),
    ],
    "seg_02_reduce_trap": [
        (".reduce() folds an entire array into one single value.", 0.00, 16.98),
        ("TRAP: [].reduce(fn) with no initial value throws TypeError!", 16.98, 24.53),
        ("Always pass a safe initial value: 0, {}, or [].", 24.53, 30.120),
    ],
    "seg_03_map_vs_flatmap": [
        ("Compare .map() vs .flatMap() when callbacks return arrays!", 0.00, 10.12),
        (".map() produces nested 2D arrays: [['js','es6'], ['node','v8']].", 10.12, 16.68),
        (".flatMap() maps & flattens 1 level in one clean pass!", 16.68, 28.344),
    ],
    "seg_04_chained_pipeline": [
        ("Real order pipeline: filter(>=20) -> map(*1.1) -> reduce(99).", 0.00, 18.20),
        ("Pro tip: huge datasets allocate temp arrays per chained step.", 18.20, 24.00),
        ("Use a single for...of loop in hot paths if profiling shows it.", 24.00, 29.496),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: pure callbacks, init reduce, flatMap for nesting!", 0.00, 17.48),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Typed Arrays", 17.48, 31.296),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. filter -> map -> reduce", "#82AAFF"),
    ("const nums = [1, 2, 3, 4, 5, 6];", "#EAEAF2"),
    ("const d = nums.filter(x => x%2===0)", "#4ECDC4"),
    ("              .map(x => x * 2);", "#C3E88D"),
    ("d.reduce((a, x) => a + x, 0); // 24", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 2. Empty Reduce Trap!", "#82AAFF"),
    ("[].reduce((a, b) => a + b); // Error!", "#FF6B6B"),
    ("[].reduce((a, b) => a + b, 0); // 0", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 3. map vs flatMap", "#82AAFF"),
    ("const tags = ['js,es6', 'node,v8'];", "#EAEAF2"),
    ("tags.map(t => t.split(',')); // nested", "#FFD166"),
    ("tags.flatMap(t => t.split(',')); // 1D", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// orders: filter(>=20)->map(*1.1)->99", "#82AAFF"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.6,
    body_size: float = 9.0,
    line_buff: float = 0.088,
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
    ).move_to(np.array([center[0], center[1] + height / 2.0 - 0.30, 0.0])).set_z_index(11)

    rows = []
    for ln in lines:
        if ln == "":
            rows.append(Rectangle(width=0.1, height=0.12, fill_opacity=0.0, stroke_opacity=0.0))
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


class JSArrayPipelinesEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "13_js_array_pipelines_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Transformation Pipelines",
            "Segment 3 • map, filter, reduce & flatMap",
            "VS Code • array_pipelines.js",
            "Declarative Data Flow & Common Traps",
            "Mode: Pure Pipelines",
            "filter -> map -> reduce",
            "All four methods leave the original array untouched!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=7.6,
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

        # ── SEG 1: map() & filter() ───────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_map_filter")
        line_hl.move_to(np.array([LEFT_X, line_ys[3], 0.0]))
        ui["wait_until"](t0 + 12.6)

        map_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            ".map()  1-to-1",
            [
                "Transforms every",
                "element in array",
                "",
                "[2, 4, 6].map(x*2)",
                "  ==> [4, 8, 12]",
                "",
                "Same length!",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.6,
            line_buff=0.072,
        )
        self.play(FadeIn(map_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 20.6)

        move_hl(2, "#4ECDC4")
        flt_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            ".filter()  Select",
            [
                "Keeps items where",
                "predicate is true",
                "",
                "[1..6].filter(even)",
                "  ==> [2, 4, 6]",
                "",
                "Source untouched!",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.6,
            line_buff=0.072,
        )
        self.play(FadeIn(flt_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("map() & filter() return brand-new arrays", "#C3E88D")
        seg1_grp = VGroup(map_card, flt_card)
        ui["wait_until"](end_t)

        # ── SEG 2: reduce() & Empty Array Trap ────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_reduce_trap")
        ui["set_status"](".reduce() Folding & Empty-Array Trap", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(4, "#FFD166")
        ui["wait_until"](t0 + 7.0)

        red_card = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "reduce(fn, init) — Fold Many Into One",
            [
                "[4, 8, 12].reduce((acc, x) => acc + x, 0)",
                "0 -> 4 -> 12 -> 24   ==>   single value: 24",
            ],
            "#FFD166",
            title_size=11.0,
            body_size=8.9,
        )
        self.play(FadeIn(red_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 16.8)

        move_hl(7, "#FF6B6B")
        trap_card = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "TRAP: Empty Array Without Initial Value!",
            [
                "[].reduce((a, b) => a + b)    ==>  TypeError!",
                "[].reduce((a, b) => a + b, 0) ==>  0  (safe!)",
                "Always pass init:  0,  {},  or  []",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.8,
        )
        self.play(FadeIn(trap_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("reduce() Safe Init", "#FFD166", "Always pass initial accumulator!")
        ui["set_trace"]("[].reduce(fn) throws TypeError with no init", "#FF6B6B")
        seg2_grp = VGroup(red_card, trap_card)
        ui["wait_until"](end_t)

        # ── SEG 3: map() vs flatMap() ─────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_map_vs_flatmap")
        ui["set_status"](".map() vs .flatMap() — Flatten One Level", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(12, "#FFD166")
        ui["wait_until"](t0 + 8.0)

        m_nest = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "tags.map(t => t.split(','))  — Nested 2D!",
            [
                "Input:  ['js,es6', 'node,v8']",
                "Output: [['js', 'es6'], ['node', 'v8']]   (nested!)",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.8,
        )
        self.play(FadeIn(m_nest, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 16.5)

        move_hl(13, "#4ECDC4")
        fm_flat = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "tags.flatMap(t => t.split(','))  — Clean 1D!",
            [
                "Maps AND flattens 1 level in a single pass:",
                "Output: ['js', 'es6', 'node', 'v8']",
                "Replaces  .map(...).flat(1)  cleanly!",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.8,
        )
        self.play(FadeIn(fm_flat, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("map vs flatMap", "#4ECDC4", "flatMap = map + flat(1)")
        ui["set_trace"]("flatMap() yields one flat array in 1 pass", "#4ECDC4")
        seg3_grp = VGroup(m_nest, fm_flat)
        ui["wait_until"](end_t)

        # ── SEG 4: Chained Order Pipeline & Hot-Path Tip ──────────────────
        t0, end_t = ui["start_voice"]("seg_04_chained_pipeline")
        ui["set_status"]("Real Order Pipeline & Memory Trade-Off", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(15, "#C3E88D")
        ui["wait_until"](t0 + 4.0)

        pipe_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Order Pipeline: Readable & Immutable",
            [
                "orders: pen(10), book(50), bag(40)",
                "filter(>=20) -> [50,40] -> map(*1.1) -> [55,44] -> 99",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(pipe_c, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 18.0)

        perf_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Pro Tip: Chained Allocation on Huge Data",
            [
                "Normal arrays (100..10k)  ==> pipelines shine!",
                "Millions of rows (hot)    ==> 1 array per step",
                "Use a single for...of loop when profiling shows it.",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.6,
        )
        self.play(FadeIn(perf_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Pipeline Trade-Off", "#C3E88D", "Clarity first; profile hot paths")
        ui["set_trace"]("orders pipeline result ==> 99 (zero mutation)", "#C3E88D")
        seg4_grp = VGroup(pipe_c, perf_c)
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_array_pipelines_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Pipelines", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Keep callbacks pure\n"
            "2. Always pass init to reduce\n"
            "3. Use flatMap over map+flat\n"
            "4. Profile before optimizing",
            font="Consolas",
            font_size=8.0,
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

        ui["set_mode_vars"]("Pipelines Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Sorting, Searching & Typed Arrays!", "#C3E88D")
        ui["wait_until"](t0 + 17.3)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "13_js_array_pipelines_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSArrayPipelinesEnglish().render()
