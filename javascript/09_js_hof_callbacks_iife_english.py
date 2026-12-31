"""HD/4K English JavaScript Tutorial (Segment 2, Ep 8): Higher-Order Functions, Callbacks & IIFE.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/09_js_hof_callbacks_iife_english/``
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
    "seg_01_intro_callbacks",
    "seg_02_hof_examples",
    "seg_03_builtin_hof",
    "seg_04_iife_pattern",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_callbacks": [
        ("Welcome back! Today: Higher-Order Functions, Callbacks & IIFE.", 0.00, 12.22),
        ("Functions are first-class values: pass, store & return them!", 12.22, 23.07),
        ("A function passed into another function is called a callback.", 23.07, 27.480),
    ],
    "seg_02_hof_examples": [
        ("Higher-Order Function: accepts a callback or returns a function.", 0.00, 6.75),
        ("repeat(3, cb) runs the callback 3 times -> collects [0, 1, 2].", 6.75, 17.74),
        ("applyOp(6, 7, (x,y) => x*y) -> 42 (flexible, no duplicate logic!).", 17.74, 29.616),
    ],
    "seg_03_builtin_hof": [
        ("Built-in Array HOFs: filter & map transform data immutably!", 0.00, 5.42),
        ("scores.filter(s => s >= 60) -> keeps [75, 92, 84].", 5.42, 22.27),
        (".map(s => s * 2) -> transforms into [150, 184, 168]!", 22.27, 34.464),
    ],
    "seg_04_iife_pattern": [
        ("IIFE: wraps a function in ( ) and invokes it immediately!", 0.00, 13.39),
        ("secret stays private — never leaks to global window scope.", 13.39, 23.80),
        ("Only the returned result 'INIT-OK' is stored in token.", 23.80, 30.288),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: callbacks for behavior, HOFs for reuse, IIFE setup.", 0.00, 16.84),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: Currying.", 16.84, 31.200),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Custom Higher-Order Functions", "#82AAFF"),
    ("function repeat(n, action) {", "#C792EA"),
    ("  for (let i = 0; i < n; i++) action(i);", "#EAEAF2"),
    ("} // repeat(3, cb) -> 0, 1, 2", "#C3E88D"),
    ("", "#EAEAF2"),
    ("const applyOp = (a, b, op) => op(a, b);", "#4ECDC4"),
    ("applyOp(6, 7, (x, y) => x * y); // 42", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Built-in Array HOFs (Immutable)", "#82AAFF"),
    ("const scores = [40, 75, 92, 55, 84];", "#EAEAF2"),
    ("const passed = scores.filter(s => s >= 60);", "#FFD166"),
    ("// [75, 92, 84]", "#FFD166"),
    ("const doubled = passed.map(s => s * 2);", "#4ECDC4"),
    ("// [150, 184, 168]", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 3. IIFE (Isolated One-Time Setup)", "#82AAFF"),
    ("const token = (() => {", "#C792EA"),
    ("  const secret = 'init-ok';  // private!", "#FF6B6B"),
    ("  return secret.toUpperCase();", "#C3E88D"),
    ("})(); // 'INIT-OK'", "#C3E88D"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.6,
    body_size: float = 9.8,
    line_buff: float = 0.082,
) -> VGroup:
    """Build a dark rounded card preserving blank-line spacing and leading indentation."""
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.1,
        fill_color="#0F182D",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.8,
    ).move_to(center)
    hdr = Text(title, font="Consolas", font_size=title_size, color=accent, weight=BOLD)
    hdr.move_to(np.array([center[0], bg.get_top()[1] - 0.24, 0.0]))
    line_mobs = []
    indent_unit = body_size * 0.0085
    indents = []
    for ln in lines:
        if ln.strip() == "":
            line_mobs.append(Rectangle(width=0.1, height=0.12, fill_opacity=0.0, stroke_opacity=0.0))
            indents.append(0)
        else:
            spaces = len(ln) - len(ln.lstrip(" "))
            line_mobs.append(Text(ln.lstrip(" "), font="Consolas", font_size=body_size, color="#DCE6F7"))
            indents.append(spaces)
    body = VGroup(*line_mobs).arrange(DOWN, buff=line_buff, aligned_edge=LEFT)
    for mob, sp in zip(line_mobs, indents):
        if sp > 0:
            mob.shift(RIGHT * (sp * indent_unit))
    body.move_to(np.array([center[0], bg.get_center()[1] - 0.14, 0.0]))
    return VGroup(bg, hdr, body)


class JSHOFCallbacksIIFEEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 2, Ep 8): HOFs, Callbacks & IIFE."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "09_js_hof_callbacks_iife_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: HOFs, Callbacks & IIFE",
            "Segment 2 • First-Class Functions, filter/map & IIFE",
            "VS Code • hof_callbacks_iife.js",
            "Higher-Order Pipelines & Private Scope",
            "Mode: First-Class Functions",
            "Pass | Store | Return functions",
            "Functions passed as args are called callbacks",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.94,
            row_step=0.205,
            font_size=8.0,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.205,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.205,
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

        # ── SEG 1: First-Class Functions & Callbacks ──────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_callbacks")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 11.9)

        fc_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Functions Are First-Class Values in JS",
            [
                "1. Assign to variables:   const fn = x => x * 2;",
                "2. Pass as arguments:     applyOp(6, 7, multiply);",
                "3. Return from functions: makeMultiplier(3);",
                "",
                "CALLBACK = a function passed into another function",
                "           to be invoked later on demand.",
            ],
            "#7CE0F7",
            title_size=11.6,
            body_size=9.0,
            line_buff=0.078,
        )
        self.play(FadeIn(fc_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_trace"]("Functions travel just like numbers or strings!", "#7CE0F7")
        ui["wait_until"](end_t)

        # ── SEG 2: Custom HOFs (repeat & applyOp) ─────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_hof_examples")
        ui["set_status"]("Custom Higher-Order Functions: repeat & applyOp", "#4ECDC4")
        self.play(FadeOut(fc_card), run_time=0.4)
        move_hl(2, "#C3E88D")
        ui["wait_until"](t0 + 6.5)

        rep_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "repeat(3, action)",
            [
                "action(0) -> pushes 0",
                "action(1) -> pushes 1",
                "action(2) -> pushes 2",
                "",
                "Result: [0, 1, 2]",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=8.8,
            line_buff=0.078,
        )
        self.play(FadeIn(rep_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("repeat(3, cb) invokes callback 3 times", "#C3E88D")
        ui["wait_until"](t0 + 17.4)

        move_hl(6, "#4ECDC4")
        op_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "applyOp(6, 7, op)",
            [
                "op = (x, y) => x * y",
                "",
                "Calls op(6, 7)",
                "==>  42",
                "",
                "Swap op anytime!",
            ],
            "#4ECDC4",
            title_size=11.0,
            body_size=8.8,
            line_buff=0.078,
        )
        self.play(FadeIn(op_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Reusable Behavior via HOFs", "#4ECDC4", "repeat=[0,1,2] | applyOp=42")
        ui["set_trace"]("Pass behavior without duplicating loops/logic", "#4ECDC4")
        seg2_grp = VGroup(rep_card, op_card)
        ui["wait_until"](end_t)

        # ── SEG 3: Built-in Array HOFs (filter -> map) ────────────────────
        t0, end_t = ui["start_voice"]("seg_03_builtin_hof")
        ui["set_status"]("Immutable Pipeline: filter() -> map()", "#FFD166")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(10, "#FFD166")
        ui["wait_until"](t0 + 5.2)

        pipe_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Step 1: scores.filter(s => s >= 60)",
            [
                "Input :  [40, 75, 92, 55, 84]",
                "Output:  [75, 92, 84]     (original untouched!)",
            ],
            "#FFD166",
            title_size=11.4,
            body_size=9.2,
        )
        self.play(FadeIn(pipe_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["set_trace"]("filter keeps items where callback returns true", "#FFD166")
        ui["wait_until"](t0 + 22.0)

        move_hl(12, "#4ECDC4")
        pipe_bot = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Step 2: passed.map(s => s * 2)",
            [
                "Input :  [75, 92, 84]",
                "Output:  [150, 184, 168]  (new transformed array!)",
                "Original scores still [40, 75, 92, 55, 84]",
            ],
            "#4ECDC4",
            title_size=11.4,
            body_size=9.0,
        )
        self.play(FadeIn(pipe_bot, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Chained Array HOF Pipeline", "#FFD166", "filter -> map (immutable)")
        ui["set_trace"]("map transforms every element cleanly!", "#4ECDC4")
        seg3_grp = VGroup(pipe_top, pipe_bot)
        ui["wait_until"](end_t)

        # ── SEG 4: IIFE Pattern ───────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_iife_pattern")
        ui["set_status"]("IIFE — Isolated One-Time Execution Scope", "#C792EA")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(16, "#C792EA")
        ui["wait_until"](t0 + 13.1)

        iife_priv = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Inside ( () => { } )()",
            [
                "secret = 'init-ok'",
                "",
                "Runs IMMEDIATELY!",
                "Private scope only:",
                "NO window pollution!",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.8,
            line_buff=0.078,
        )
        self.play(FadeIn(iife_priv, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("secret stays locked inside the IIFE scope", "#FF6B6B")
        ui["wait_until"](t0 + 23.5)

        move_hl(19, "#C3E88D")
        iife_out = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Outside Result",
            [
                "token  ==> 'INIT-OK'",
                "",
                "secret ==> Error",
                "  (not accessible!)",
                "",
                "Clean 1-time init!",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=8.8,
            line_buff=0.078,
        )
        self.play(FadeIn(iife_out, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("IIFE Encapsulation", "#C792EA", "token='INIT-OK' | secret hidden")
        ui["set_trace"]("Only the returned value leaves the IIFE", "#C3E88D")
        seg4_grp = VGroup(iife_priv, iife_out)
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.86, height=1.86, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.86, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_hof_callbacks_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: HOFs & IIFE", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Pass behavior via callbacks\n"
            "2. Reuse logic w/ HOF functions\n"
            "3. Chain filter/map immutably\n"
            "4. IIFE for isolated 1-time init",
            font="Consolas",
            font_size=8.0,
            color="#DCE6F7",
            line_spacing=1.32,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=5.96, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.55, 0.0])).set_z_index(11)
        url_lbl = Text(
            "codernaccotax.co.in/javascript/roadmap",
            font="Consolas",
            font_size=10.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        ui["set_mode_vars"]("HOFs, Callbacks & IIFE Done", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Currying, Partial App & Recursion!", "#C3E88D")
        ui["wait_until"](t0 + 16.6)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "09_js_hof_callbacks_iife_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSHOFCallbacksIIFEEnglish().render()
