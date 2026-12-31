"""4K English JavaScript Tutorial (Segment 1, Ep 2): Data Types, typeof Quirks, Coercion & Equality.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/03_js_data_types_coercion_english/``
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
    "seg_01_intro_primitives",
    "seg_02_typeof_quirks",
    "seg_03_implicit_coercion",
    "seg_04_truthy_falsy_equality",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_primitives": [
        ("Welcome back! Today: JavaScript Data Types & Type Coercion.", 0.00, 8.01),
        ("7 primitives: Number, String, Boolean, Undefined, Null, BigInt, Symbol.", 8.01, 20.30),
        ("Primitives are immutable (value); Objects/Arrays/Functions use heap.", 20.30, 31.584),
    ],
    "seg_02_typeof_quirks": [
        ("Inspecting values with typeof — plus two classic interview quirks!", 0.00, 9.75),
        ("Numbers, strings, booleans work as expected; functions -> 'function'.", 9.75, 18.09),
        ("typeof null === 'object' (a famous 1995 legacy bug!).", 18.09, 26.68),
        ("typeof [] === 'object' too — always use Array.isArray(arr)!", 26.68, 34.104),
    ],
    "seg_03_implicit_coercion": [
        ("Implicit type coercion: JavaScript converts types automatically.", 0.00, 7.21),
        ("'+' favors strings: \"5\" + 2 turns 2 into text -> \"52\".", 7.21, 18.48),
        ("'-' & '*' force numbers: \"5\" - 2 -> 3, \"5\" * 2 -> 10.", 18.48, 30.50),
        ("true + 1 -> 2, null + 1 -> 1, undefined + 1 -> NaN.", 30.50, 39.768),
    ],
    "seg_04_truthy_falsy_equality": [
        ("Truthy & falsy rules prevent subtle bugs inside if conditions.", 0.00, 6.14),
        ("Only 8 falsy values: false, 0, -0, 0n, \"\", null, undefined, NaN.", 6.14, 24.79),
        ("Loose == coerces types: 5 == \"5\" & [] == false are both true!", 24.79, 35.24),
        ("Always prefer strict === and Number.isNaN(x) for NaN checks.", 35.24, 42.024),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: explicit Number/String/Boolean, ===, Array.isArray().", 0.00, 16.62),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap for labs!", 16.62, 28.95),
        ("Next episode: Modern JavaScript Operators (== vs ===, ??, ?.).", 28.95, 33.528),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. typeof Operator & Famous Quirks", "#82AAFF"),
    ('typeof 42;             // "number"', "#C3E88D"),
    ('typeof "hello";        // "string"', "#C3E88D"),
    ('typeof null;           // "object"  (BUG!)', "#FF6B6B"),
    ('typeof [];             // "object"', "#FFD166"),
    ("Array.isArray([]);     // true", "#4ECDC4"),
    ('typeof (() => {});     // "function"', "#C792EA"),
    ("", "#EAEAF2"),
    ("// 2. Implicit Type Coercion Traps", "#82AAFF"),
    ('"5" + 2;               // "52"  (string!)', "#F78C6C"),
    ('"5" - 2;               // 3     (number)', "#4ECDC4"),
    ('"5" * 2;               // 10    (number)', "#4ECDC4"),
    ("true + 1;              // 2", "#C3E88D"),
    ("null + 1;              // 1", "#FFD166"),
    ("undefined + 1;         // NaN", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 3. Equality & NaN Safety", "#82AAFF"),
    ('5 == "5";   // true  | 5 === "5";  // false', "#FFD166"),
    ("[] == false;// true  | Number.isNaN(NaN);// true", "#4ECDC4"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.8,
    body_size: float = 10.2,
    line_buff: float = 0.085,
) -> VGroup:
    """Build a crisp dark rounded panel card for Type/Coercion visualizations."""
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
    for ln in lines:
        if ln.strip() == "":
            line_mobs.append(Rectangle(width=0.1, height=0.12, fill_opacity=0.0, stroke_opacity=0.0))
        else:
            line_mobs.append(Text(ln, font="Consolas", font_size=body_size, color="#DCE6F7"))
    body = VGroup(*line_mobs).arrange(DOWN, buff=line_buff, aligned_edge=LEFT)
    body.move_to(np.array([center[0], bg.get_center()[1] - 0.14, 0.0]))
    return VGroup(bg, hdr, body)


class JSDataTypesCoercionEnglish(Scene):
    """4K English JS Tutorial (Segment 1, Ep 2): Data Types, typeof Quirks & Coercion."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "03_js_data_types_coercion_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Data Types & Coercion",
            "Segment 1 • 7 Primitives, typeof Quirks, Coercion & == vs ===",
            "VS Code • types_coercion_demo.js",
            "Type System, Coercion & Truthiness",
            "Mode: Dynamic Typing & Memory",
            "7 Primitives vs Reference Types",
            "Explicit cast -> strict === -> Array.isArray()",
            SEGMENT_CUES,
            clip_map,
        )

        # Left IDE Code Listing
        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.88,
            row_step=0.220,
            font_size=8.6,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.23,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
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

        # Intro chrome reveal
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

        # ── SEG 1: 7 Primitives vs Reference Types ────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_primitives")
        ui["wait_until"](t0 + 7.7)

        prim_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.42,
            "7 Primitives (Value)",
            [
                "1. Number    (42, 3.14)",
                "2. String    (\"hello\")",
                "3. Boolean   (true/false)",
                "4. Undefined (unassigned)",
                "5. Null      (empty)",
                "6. BigInt    (10n)",
                "7. Symbol    (unique id)",
            ],
            "#4ECDC4",
            title_size=12.0,
            body_size=9.3,
            line_buff=0.068,
        )
        self.play(FadeIn(prim_card, shift=UP * 0.15), run_time=0.55)
        ui["set_trace"]("Primitives: immutable & copied by value", "#4ECDC4")
        ui["wait_until"](t0 + 20.0)

        ref_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.42,
            "Reference (Heap)",
            [
                "Object   { name: 'JS' }",
                "Array    [ 1, 2, 3 ]",
                "Function () => {}",
                "",
                "Stored on heap memory;",
                "variables hold pointer",
                "references (mutable).",
            ],
            "#C792EA",
            title_size=12.0,
            body_size=9.3,
            line_buff=0.068,
        )
        self.play(FadeIn(ref_card, shift=UP * 0.15), run_time=0.55)
        ui["set_mode_vars"]("Primitives vs Reference", "#7CE0F7", "Value copy vs heap pointer")
        seg1_grp = VGroup(prim_card, ref_card)
        ui["wait_until"](end_t)

        # ── SEG 2: typeof Operator & Famous Quirks ────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_typeof_quirks")
        ui["set_status"]("typeof Operator & Classic Interview Quirks", "#FFD166")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        self.play(FadeOut(seg1_grp), FadeIn(line_hl), run_time=0.45)

        ok_card = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.18,
            "Standard typeof Results",
            [
                'typeof 42 => "number"   |  typeof "hi" => "string"',
                'typeof true => "boolean"|  typeof fn   => "function"',
            ],
            "#C3E88D",
            title_size=12.2,
            body_size=9.6,
        )
        self.play(FadeIn(ok_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 9.5)
        move_hl(6, "#C792EA")
        ui["wait_until"](t0 + 17.8)

        move_hl(3, "#FF6B6B")
        quirk_null = make_info_card(
            np.array([RIGHT_X - 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Quirk 1: null",
            [
                'typeof null => "object"',
                "1995 legacy engine bug",
                "Use: val === null",
            ],
            "#FF6B6B",
            title_size=11.6,
            body_size=9.2,
        )
        self.play(FadeIn(quirk_null, shift=UP * 0.12), run_time=0.5)
        ui["set_trace"]("Legacy bug: typeof null returns 'object'", "#FF6B6B")
        ui["wait_until"](t0 + 26.4)

        move_hl(5, "#4ECDC4")
        quirk_arr = make_info_card(
            np.array([RIGHT_X + 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Quirk 2: Array",
            [
                'typeof [] => "object"',
                "Arrays are objects!",
                "Use: Array.isArray(x)",
            ],
            "#4ECDC4",
            title_size=11.6,
            body_size=9.2,
        )
        self.play(FadeIn(quirk_arr, shift=UP * 0.12), run_time=0.5)
        ui["set_mode_vars"]("Safe Type Checks", "#4ECDC4", "val === null | Array.isArray()")
        ui["set_trace"]("Always use Array.isArray([]) -> true", "#4ECDC4")
        seg2_grp = VGroup(ok_card, quirk_null, quirk_arr)
        ui["wait_until"](end_t)

        # ── SEG 3: Implicit Type Coercion ─────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_implicit_coercion")
        ui["set_status"]("Implicit Type Coercion: + vs - / *", "#F78C6C")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(9, "#F78C6C")

        ui["wait_until"](t0 + 7.0)
        plus_card = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "'+' Favors String Concatenation",
            [
                '"5" + 2   ==>   "5" + "2"   ==>   "52"  (string)',
            ],
            "#F78C6C",
            title_size=12.0,
            body_size=10.2,
        )
        self.play(FadeIn(plus_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["set_mode_vars"]("String Coercion with '+'", "#F78C6C", '"5" + 2 -> "52" (text)')
        ui["set_trace"]("One string operand turns '+' into concat", "#F78C6C")
        ui["wait_until"](t0 + 18.2)

        move_hl(10, "#4ECDC4")
        math_card = make_info_card(
            np.array([RIGHT_X - 1.56, -0.02, 0.0]),
            2.96,
            1.30,
            "'-' & '*' -> Number",
            [
                '"5" - 2  ==>  3',
                '"5" * 2  ==>  10',
                'Number("abc") => NaN',
            ],
            "#4ECDC4",
            title_size=11.6,
            body_size=9.5,
        )
        self.play(FadeIn(math_card, shift=UP * 0.12), run_time=0.5)
        ui["set_trace"]("'-' and '*' always coerce to Number", "#4ECDC4")
        ui["wait_until"](t0 + 30.2)

        move_hl(14, "#FF6B6B")
        special_card = make_info_card(
            np.array([RIGHT_X + 1.56, -0.02, 0.0]),
            2.96,
            1.30,
            "Special Operands",
            [
                "true  + 1  ==>  2",
                "null  + 1  ==>  1",
                "undef + 1  ==>  NaN",
            ],
            "#FFD166",
            title_size=11.6,
            body_size=9.5,
        )
        self.play(FadeIn(special_card, shift=UP * 0.12), run_time=0.5)
        ui["set_mode_vars"]("Numeric Coercion Rules", "#FFD166", "null->0 | true->1 | undef->NaN")
        ui["set_trace"]("undefined + 1 yields NaN (Not a Number)", "#FFD166")
        seg3_grp = VGroup(plus_card, math_card, special_card)
        ui["wait_until"](end_t)

        # ── SEG 4: Truthy/Falsy & == vs === ───────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_truthy_falsy_equality")
        ui["set_status"]("8 Falsy Values & Loose (==) vs Strict (===)", "#7CE0F7")
        self.play(FadeOut(seg3_grp), FadeOut(line_hl), run_time=0.4)

        ui["wait_until"](t0 + 5.9)
        falsy_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Only 8 Falsy Values",
            [
                'false     0      -0',
                '0n        ""     null',
                "undefined NaN",
                "",
                "TRUTHY surprises:",
                'Boolean("0")  => true',
                "Boolean([])   => true",
                "Boolean({})   => true",
            ],
            "#FF6B6B",
            title_size=11.4,
            body_size=9.0,
            line_buff=0.064,
        )
        self.play(FadeIn(falsy_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]('"0", [], and {} are ALL truthy in JS!', "#FFD166")
        ui["wait_until"](t0 + 24.5)

        line_hl.move_to(np.array([LEFT_X, line_ys[17], 0.0]))
        eq_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "== vs === & NaN",
            [
                '5 == "5"      => true',
                '5 === "5"     => false',
                "[] == false   => true",
                "null == undef => true",
                "null === undef => false",
                "",
                "NaN === NaN => false",
                "Number.isNaN(NaN) => true",
            ],
            "#4ECDC4",
            title_size=11.4,
            body_size=8.2,
            line_buff=0.068,
        )
        self.play(FadeIn(eq_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_mode_vars"]("Strict Equality: ===", "#C3E88D", "No coercion | Number.isNaN()")
        ui["wait_until"](t0 + 35.0)
        move_hl(18, "#4ECDC4")
        ui["set_trace"]("Use === and Number.isNaN(x) every time", "#C3E88D")
        seg4_grp = VGroup(falsy_card, eq_card)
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
        qr_path = root_dir / "assets" / "qr_js_data_types_coercion_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Safe Types", font="Consolas", font_size=12.6, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Cast with Number/String/Boolean\n"
            "2. Always compare using strict ===\n"
            "3. Test arrays via Array.isArray()\n"
            "4. Check NaN via Number.isNaN(x)",
            font="Consolas",
            font_size=8.2,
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

        ui["set_mode_vars"]("Explicit Cast & Strict ===", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Modern JS Operators (== vs ===, ??, ?.)", "#C3E88D")
        ui["wait_until"](t0 + 16.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "03_js_data_types_coercion_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSDataTypesCoercionEnglish().render()
