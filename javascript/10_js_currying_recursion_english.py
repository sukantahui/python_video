"""HD/4K English JavaScript Tutorial (Segment 2, Ep 9): Currying, Partial Application & Recursion.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/10_js_currying_recursion_english/``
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
    "seg_01_intro_currying",
    "seg_02_partial_app",
    "seg_03_recursion_base",
    "seg_04_factorial_trace",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_currying": [
        ("Welcome! Closing Segment 2: Currying, Partial App & Recursion.", 0.00, 9.77),
        ("Currying turns multi-arg functions into single-arg closure chains.", 9.77, 17.60),
        ("add3(1)(2)(3) receives one arg at a time -> returns 6!", 17.60, 25.896),
    ],
    "seg_02_partial_app": [
        ("Partial Application fixes 1+ leading args up front.", 0.00, 8.55),
        ("vat18 = partial(tax, 0.18) -> vat18(100)=118, vat18(200)=236!", 8.55, 25.73),
        ("Currying = 1 arg at a time | Partial = any number up front.", 25.73, 33.120),
    ],
    "seg_03_recursion_base": [
        ("Recursion: a function calls itself on a smaller subproblem.", 0.00, 7.06),
        ("Needs 2 parts: stopping case (base) + shrinking recursive step.", 7.06, 17.48),
        ("Missing stopping case -> Call Stack overflow (RangeError)!", 17.48, 26.472),
    ],
    "seg_04_factorial_trace": [
        ("factorial(5): 5 * 4 * 3 * 2 * 1 -> hits stopping case (1).", 0.00, 10.77),
        ("Stack unwinds back up: 2 -> 6 -> 24 -> returns 120!", 10.77, 21.14),
        ("countdown(3) collects [3, 2, 1] until n <= 0.", 21.14, 29.448),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: curry pipelines, partial helpers, verify base case!", 0.00, 14.26),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: Arrays.", 14.26, 29.712),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Currying (1 arg at a time)", "#82AAFF"),
    ("const add3 = a => b => c => a + b + c;", "#C3E88D"),
    ("add3(1)(2)(3);              // 6", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 2. Partial Application (preset args)", "#82AAFF"),
    ("const partial = (fn, ...f) => (...r) => fn(...f,...r);", "#C792EA"),
    ("const tax = (rate, price) => price + price * rate;", "#EAEAF2"),
    ("const vat18 = partial(tax, 0.18);", "#FFD166"),
    ("vat18(100);                 // 118", "#C3E88D"),
    ("vat18(200);                 // 236", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 3. Recursion (Stopping Case + Step)", "#82AAFF"),
    ("function factorial(n) {", "#C792EA"),
    ("  if (n <= 1) return 1;     // base case!", "#FF6B6B"),
    ("  return n * factorial(n - 1);", "#4ECDC4"),
    ("} // factorial(5) -> 120", "#C3E88D"),
    ("", "#EAEAF2"),
    ("function countdown(n, acc = []) {", "#C792EA"),
    ("  if (n <= 0) return acc;", "#FFD166"),
    ("  return countdown(n - 1, [...acc, n]);", "#4ECDC4"),
    ("} // countdown(3) -> [3, 2, 1]", "#C3E88D"),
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


class JSCurryingRecursionEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 2, Ep 9): Currying, Partial App & Recursion."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "10_js_currying_recursion_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Currying & Recursion",
            "Segment 2 • Currying, Partial Application & Call Stack",
            "VS Code • currying_recursion.js",
            "Closures, Composition & Stack Unwind",
            "Mode: Currying (1 Arg per Call)",
            "a => b => c => a + b + c",
            "Currying chains single-argument closures",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.94,
            row_step=0.198,
            font_size=7.6,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.20,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.20,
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

        # ── SEG 1: Currying ───────────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_currying")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 9.5)

        curry_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Currying: One Argument at a Time",
            [
                "const add3 = a => b => c => a + b + c;",
                "",
                "add3(1)         ==>  b => c => 1 + b + c",
                "add3(1)(2)      ==>  c => 1 + 2 + c",
                "add3(1)(2)(3)   ==>  6",
                "",
                "Each step remembers prior args via closure!",
            ],
            "#4ECDC4",
            title_size=11.6,
            body_size=9.1,
            line_buff=0.072,
        )
        self.play(FadeIn(curry_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_trace"]("add3(1)(2)(3) chains 3 closures -> returns 6", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 2: Partial Application ────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_partial_app")
        ui["set_status"]("Partial Application — Preset Leading Arguments", "#FFD166")
        self.play(FadeOut(curry_card), run_time=0.4)
        move_hl(7, "#FFD166")
        ui["wait_until"](t0 + 8.3)

        part_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "const vat18 = partial(tax, 0.18)",
            [
                "vat18(100)  ==>  100 + 18  ==>  118",
                "vat18(200)  ==>  200 + 36  ==>  236",
            ],
            "#FFD166",
            title_size=11.6,
            body_size=9.2,
        )
        self.play(FadeIn(part_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 25.5)

        cmp_c = make_info_card(
            np.array([RIGHT_X - 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Currying",
            [
                "Always 1 arg",
                "per call:",
                "f(a)(b)(c)",
            ],
            "#4ECDC4",
            title_size=11.0,
            body_size=9.0,
        )
        cmp_p = make_info_card(
            np.array([RIGHT_X + 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Partial App",
            [
                "Fixes 1 or more",
                "args up front:",
                "partial(fn, a, b)",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=8.8,
        )
        self.play(FadeIn(cmp_c, shift=UP * 0.12), FadeIn(cmp_p, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Currying vs Partial App", "#FFD166", "1 arg/step | fix N args upfront")
        ui["set_trace"]("vat18 reuses tax(0.18, price) cleanly!", "#C3E88D")
        seg2_grp = VGroup(part_top, cmp_c, cmp_p)
        ui["wait_until"](end_t)

        # ── SEG 3: Recursion Essentials ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_recursion_base")
        ui["set_status"]("Recursion — Stopping Case & Call Stack Safety", "#FF6B6B")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(13, "#FF6B6B")
        ui["wait_until"](t0 + 6.8)

        rec_parts = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "2 Required Parts",
            [
                "1. Stopping Case",
                "   if (n <= 1) return 1;",
                "",
                "2. Shrinking Step",
                "   factorial(n - 1)",
                "",
                "Always approaches base!",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.3,
            line_buff=0.070,
        )
        self.play(FadeIn(rec_parts, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 17.2)

        rec_err = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Missing Base Case",
            [
                "Infinite recursion:",
                "",
                "Call Stack fills up!",
                "",
                "Throws RangeError:",
                "Maximum call stack",
                "size exceeded!",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.5,
            line_buff=0.070,
        )
        self.play(FadeIn(rec_err, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Recursion Safety Rules", "#FF6B6B", "Base case + shrinking step")
        ui["set_trace"]("No stopping case -> RangeError stack overflow", "#FF6B6B")
        seg3_grp = VGroup(rec_parts, rec_err)
        ui["wait_until"](end_t)

        # ── SEG 4: Factorial Stack Trace & Countdown ──────────────────────
        t0, end_t = ui["start_voice"]("seg_04_factorial_trace")
        ui["set_status"]("Call Stack Unwind: factorial(5) & countdown(3)", "#C792EA")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(14, "#4ECDC4")
        ui["wait_until"](t0 + 10.5)

        stack_card = make_info_card(
            np.array([RIGHT_X, 1.32, 0.0]),
            6.08,
            1.28,
            "factorial(5) — Push Down, Multiply Up",
            [
                "Push:   5*f(4) -> 4*f(3) -> 3*f(2) -> 2*f(1)",
                "Base:   f(1) returns 1",
                "Unwind: 2*1=2 -> 3*2=6 -> 4*6=24 -> 5*24=120",
            ],
            "#C792EA",
            title_size=11.2,
            body_size=8.9,
        )
        self.play(FadeIn(stack_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["set_trace"]("Call Stack unwinds products back up to 120", "#C792EA")
        ui["wait_until"](t0 + 20.9)

        move_hl(20, "#C3E88D")
        cd_card = make_info_card(
            np.array([RIGHT_X, -0.06, 0.0]),
            6.08,
            1.14,
            "countdown(3) — Accumulator Recursion",
            [
                "f(3,[]) -> f(2,[3]) -> f(1,[3,2]) -> f(0,[3,2,1])",
                "Result  ==>  [3, 2, 1]",
            ],
            "#C3E88D",
            title_size=11.2,
            body_size=8.9,
        )
        self.play(FadeIn(cd_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Recursion Unwind Verified", "#C3E88D", "factorial(5)=120 | [3,2,1]")
        ui["set_trace"]("countdown(3) returns [3, 2, 1] when n <= 0", "#C3E88D")
        seg4_grp = VGroup(stack_card, cd_card)
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Segment 2 Complete! Next: Arrays & Iterables", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.86, height=1.86, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.86, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_currying_recursion_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: FP Patterns", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Curry = 1 arg closure chain\n"
            "2. Partial = preset leading args\n"
            "3. Recursion needs stopping case\n"
            "4. Guard against stack overflow",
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

        ui["set_mode_vars"]("Segment 2 Complete! FP Done", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next Segment: Arrays, Iterables & Typed Arrays", "#C3E88D")
        ui["wait_until"](t0 + 14.0)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "10_js_currying_recursion_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSCurryingRecursionEnglish().render()
