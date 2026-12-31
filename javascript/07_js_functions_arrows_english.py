"""HD/4K English JavaScript Tutorial (Segment 2, Ep 6): Function Declarations, Expressions & Arrow Functions.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/07_js_functions_arrows_english/``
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
    "seg_01_intro_decl_expr",
    "seg_02_defaults_params",
    "seg_03_arrow_syntax",
    "seg_04_this_difference",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_decl_expr": [
        ("Welcome to Segment 2! Functions, Scopes & Closures.", 0.00, 14.57),
        ("Function Declarations hoist fully — callable before definition!", 14.57, 22.60),
        ("const Function Expressions stay in TDZ -> ReferenceError if early!", 22.60, 32.280),
    ],
    "seg_02_defaults_params": [
        ("Default parameters keep function signatures clean & safe.", 0.00, 5.50),
        ("add(10, 5) -> 15 | add(10) -> 10 (defaults b = 0 when omitted).", 5.50, 21.23),
        ("Defaults trigger ONLY for undefined — never null, 0, or ''!", 21.23, 28.032),
    ],
    "seg_03_arrow_syntax": [
        ("ES6 Arrow Functions: concise syntax for callbacks & transforms.", 0.00, 8.00),
        ("Single expression = implicit return: double(7) -> 14!", 8.00, 19.18),
        ("Gotcha: wrap implicit object literals in ({ ... }) parentheses!", 19.18, 30.240),
    ],
    "seg_04_this_difference": [
        ("Biggest difference: how the keyword `this` behaves!", 0.00, 4.86),
        ("Regular method binds `this` dynamically -> returns 'Course'.", 4.86, 13.81),
        ("Arrow inherits outer `this` lexically -> returns undefined!", 13.81, 31.128),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: hoisted decl, TDZ expr, ({obj}) arrows, dynamic `this`.", 0.00, 16.84),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: Closures.", 16.84, 29.448),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Declaration (Hoisted) vs Expression (TDZ)", "#82AAFF"),
    ("greet('Asha');              // 'Hello, Asha' (OK!)", "#C3E88D"),
    ("function greet(name) { return `Hello, ${name}`; }", "#C792EA"),
    ("// add(2, 3);               // ReferenceError!", "#FF6B6B"),
    ("const add = function (a, b = 0) {", "#4ECDC4"),
    ("  return a + b;             // add(10) -> 10", "#EAEAF2"),
    ("};", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 2. ES6 Arrow Functions & Object Gotcha", "#82AAFF"),
    ("const double = n => n * 2;  // double(7) -> 14", "#C3E88D"),
    ("const makeUser = name => ({ name, role:'Student'});", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 3. `this` Binding: Regular vs Arrow", "#82AAFF"),
    ("const obj = {", "#C792EA"),
    ("  label: 'Course',", "#EAEAF2"),
    ("  regular() { return this.label; }, // 'Course'", "#C3E88D"),
    ("  arrow: () => this?.label,         // undefined", "#FF6B6B"),
    ("};", "#C792EA"),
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


class JSFunctionsArrowsEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 2, Ep 6): Functions & Arrow Functions."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "07_js_functions_arrows_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Functions & Arrows",
            "Segment 2 • Declarations, Expressions, Arrows & `this`",
            "VS Code • functions_arrows_demo.js",
            "Hoisting, Syntax & `this` Binding",
            "Mode: Declaration vs Expression",
            "Hoisted fn | TDZ const expression",
            "Declarations hoist fully; const stays in TDZ",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.215,
            font_size=7.9,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.215,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.215,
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

        # ── SEG 1: Declaration (Hoisted) vs Expression (TDZ) ─────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_decl_expr")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 14.3)

        decl_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Declaration (Hoisted)",
            [
                "function greet(n) {...}",
                "",
                "Call BEFORE definition:",
                "greet('Asha')",
                "=> 'Hello, Asha'  (OK!)",
                "",
                "Full body hoisted!",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.6,
            line_buff=0.070,
        )
        self.play(FadeIn(decl_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_trace"]("greet('Asha') works even before line 3!", "#C3E88D")
        ui["wait_until"](t0 + 22.3)

        move_hl(3, "#FF6B6B")
        expr_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Expression (const/TDZ)",
            [
                "const add = function..",
                "",
                "Call BEFORE init:",
                "add(2, 3)",
                "=> ReferenceError!",
                "",
                "Stays in TDZ first.",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.6,
            line_buff=0.070,
        )
        self.play(FadeIn(expr_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Hoisting Rules Compared", "#FFD166", "function=OK | const=TDZ")
        ui["set_trace"]("const expression throws ReferenceError early", "#FF6B6B")
        seg1_grp = VGroup(decl_card, expr_card)
        ui["wait_until"](end_t)

        # ── SEG 2: Default Parameters ─────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_defaults_params")
        ui["set_status"]("Default Parameters — Triggered ONLY by undefined", "#4ECDC4")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(4, "#4ECDC4")
        ui["wait_until"](t0 + 5.2)

        def_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "const add = (a, b = 0) => a + b",
            [
                "add(10, 5)        ==>  15   (b = 5 passed)",
                "add(10)           ==>  10   (b omitted -> 0)",
                "add(10, undefined)==>  10   (undefined -> 0)",
            ],
            "#4ECDC4",
            title_size=11.6,
            body_size=9.1,
        )
        self.play(FadeIn(def_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 21.0)

        def_bot = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "When Default Does NOT Trigger",
            [
                "null       -> stays null  (NOT replaced!)",
                "0 or ''    -> kept as-is  (valid values!)",
                "Only missing / undefined activates default.",
            ],
            "#FFD166",
            title_size=11.4,
            body_size=9.0,
        )
        self.play(FadeIn(def_bot, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Default Parameter Safety", "#4ECDC4", "Only undefined uses default")
        ui["set_trace"]("add(10) -> 10 | null, 0, '' keep their values", "#FFD166")
        seg2_grp = VGroup(def_top, def_bot)
        ui["wait_until"](end_t)

        # ── SEG 3: Arrow Syntax & Object Return Gotcha ────────────────────
        t0, end_t = ui["start_voice"]("seg_03_arrow_syntax")
        ui["set_status"]("ES6 Arrow Functions & ({ Object }) Return Gotcha", "#FFD166")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(9, "#C3E88D")
        ui["wait_until"](t0 + 7.8)

        arrow_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Implicit Return (Single Expression)",
            [
                "const double = n => n * 2;   // no { }, no return",
                "double(7)  ==>  14",
            ],
            "#C3E88D",
            title_size=11.6,
            body_size=9.2,
        )
        self.play(FadeIn(arrow_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 18.9)

        move_hl(10, "#FFD166")
        gotcha_bad = make_info_card(
            np.array([RIGHT_X - 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "BUG: Missing ( )",
            [
                "n => { name: n }",
                "Parsed as block!",
                "Returns undefined",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.8,
        )
        gotcha_ok = make_info_card(
            np.array([RIGHT_X + 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "FIX: Wrap in ( )",
            [
                "n => ({ name: n })",
                "Object literal!",
                "Returns {name:'Ravi'}",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.7,
        )
        self.play(FadeIn(gotcha_bad, shift=UP * 0.12), FadeIn(gotcha_ok, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Arrow Implicit Return", "#FFD166", "Wrap object literals in ({ })")
        ui["set_trace"]("makeUser('Ravi') => {name:'Ravi',role:'Student'}", "#C3E88D")
        seg3_grp = VGroup(arrow_top, gotcha_bad, gotcha_ok)
        ui["wait_until"](end_t)

        # ── SEG 4: `this` Binding Difference ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_this_difference")
        ui["set_status"]("Biggest Difference: Dynamic vs Lexical `this`", "#C792EA")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(15, "#C3E88D")
        ui["wait_until"](t0 + 4.6)

        reg_this = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Regular Method",
            [
                "Own dynamic `this`",
                "bound to caller obj:",
                "",
                "obj.regular()",
                "==> 'Course'  (OK!)",
                "",
                "Best for obj methods",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=8.8,
            line_buff=0.070,
        )
        self.play(FadeIn(reg_this, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 13.5)

        move_hl(16, "#FF6B6B")
        arr_this = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Arrow Function",
            [
                "NO own `this`!",
                "Inherits outer scope:",
                "",
                "obj.arrow()",
                "==> undefined (BUG!)",
                "",
                "Best for callbacks",
            ],
            "#FF6B6B",
            title_size=11.0,
            body_size=8.8,
            line_buff=0.070,
        )
        self.play(FadeIn(arr_this, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("`this` Binding Compared", "#C792EA", "method=dynamic | arrow=lexical")
        ui["set_trace"]("Regular methods on objects; arrows in callbacks", "#C792EA")
        seg4_grp = VGroup(reg_this, arr_this)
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
        qr_path = root_dir / "assets" / "qr_js_functions_arrows_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Functions", font="Consolas", font_size=12.4, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Declarations hoist completely\n"
            "2. const expressions stay in TDZ\n"
            "3. Wrap object returns: ({ ... })\n"
            "4. Methods=regular | callbacks=arrow",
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

        ui["set_mode_vars"]("Functions & Arrows Mastery", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Lexical Scope & Closures (Segment 2)", "#C3E88D")
        ui["wait_until"](t0 + 16.6)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "07_js_functions_arrows_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSFunctionsArrowsEnglish().render()
