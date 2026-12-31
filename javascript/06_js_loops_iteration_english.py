"""HD/4K English JavaScript Tutorial (Segment 1, Ep 5): Loops & Iteration (for, while, do...while, for...of, for...in).

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/06_js_loops_iteration_english/``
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
    "seg_01_intro_for",
    "seg_02_while_dowhile",
    "seg_03_forof_forin",
    "seg_04_break_continue",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_for": [
        ("Welcome back! Today: JavaScript Loops & Iteration.", 0.00, 15.05),
        ("Use classic for when you know the count or need the index.", 15.05, 22.33),
        ("i = 0; i < 3; i++ logs 0, 1, and 2 cleanly before exiting.", 22.33, 30.936),
    ],
    "seg_02_while_dowhile": [
        ("while & do...while repeat until a condition turns false.", 0.00, 7.11),
        ("while checks BEFORE the body -> false start runs 0 times!", 7.11, 16.45),
        ("do...while checks at the END -> d = 5 (< 3) still logs 5 once!", 16.45, 29.664),
    ],
    "seg_03_forof_forin": [
        ("Modern JS loops: for...of vs for...in — do NOT confuse them!", 0.00, 8.18),
        ("for...of yields VALUES on arrays/strings/Sets: 10, 20, 30.", 8.18, 23.18),
        ("for...in yields KEYS on objects: 'name', 'role', 'city'!", 23.18, 37.344),
    ],
    "seg_04_break_continue": [
        ("continue & break control execution inside any loop.", 0.00, 6.40),
        ("continue skips one pass; break exits the loop immediately!", 6.40, 15.83),
        ("1..5, skip 2, stop at 5 -> outputs exactly 1, 3, and 4.", 15.83, 25.824),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: for=index, while=cond, for...of=values, for...in=keys.", 0.00, 17.46),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: Closures.", 17.46, 31.632),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Classic for Loop (index)", "#82AAFF"),
    ("for (let i = 0; i < 3; i++) {", "#C792EA"),
    ("  console.log(i);            // 0, 1, 2", "#C3E88D"),
    ("}", "#C792EA"),
    ("", "#EAEAF2"),
    ("// 2. while vs do...while", "#82AAFF"),
    ("let w = 1;", "#EAEAF2"),
    ("while (w <= 3) { console.log(w++); } // 1,2,3", "#4ECDC4"),
    ("let d = 5;", "#EAEAF2"),
    ("do { console.log(d++); } while (d < 3); // 5!", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 3. for...of (values) vs for...in (keys)", "#82AAFF"),
    ("for (const v of [10, 20, 30]) log(v); // 10,20,30", "#C3E88D"),
    ("const user={name:'Asha',role:'Dev',city:'Kolkata'};", "#EAEAF2"),
    ("for (const k in user) log(k); // name,role,city", "#F78C6C"),
    ("", "#EAEAF2"),
    ("// 4. continue & break", "#82AAFF"),
    ("for (let k = 1; k <= 5; k++) {", "#C792EA"),
    ("  if (k === 2) continue;     // skip 2", "#FFD166"),
    ("  if (k === 5) break;        // stop at 5", "#FF6B6B"),
    ("  console.log(k);            // 1, 3, 4", "#4ECDC4"),
    ("}", "#C792EA"),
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


class JSLoopsIterationEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 1, Ep 5): Loops & Iteration."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "06_js_loops_iteration_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Loops & Iteration",
            "Segment 1 • for, while, do...while, for...of & for...in",
            "VS Code • loops_iteration_demo.js",
            "Loop Control & Output Traces",
            "Mode: Classic for Loop",
            "init -> check -> body -> update",
            "Use for loop when you need a numeric index",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.96,
            row_step=0.194,
            font_size=8.0,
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

        # ── SEG 1: Classic for Loop ───────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_for")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 14.8)

        for_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Classic for (init; condition; update)",
            [
                "for (let i = 0; i < 3; i++) {",
                "  console.log(i);",
                "}",
                "",
                "Pass 1: i = 0  (< 3)  ==>  logs 0",
                "Pass 2: i = 1  (< 3)  ==>  logs 1",
                "Pass 3: i = 2  (< 3)  ==>  logs 2",
                "Exit:   i = 3  (false) -> loop ends!",
            ],
            "#C3E88D",
            title_size=11.6,
            body_size=9.2,
            line_buff=0.070,
        )
        self.play(FadeIn(for_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_trace"]("Output: 0, 1, 2 (exits when i reaches 3)", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 2: while vs do...while ────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_while_dowhile")
        ui["set_status"]("while (Entry Check) vs do...while (Exit Check)", "#4ECDC4")
        self.play(FadeOut(for_card), run_time=0.4)
        move_hl(7, "#4ECDC4")
        ui["wait_until"](t0 + 6.9)

        while_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "while (Entry Check)",
            [
                "Checks FIRST!",
                "",
                "let w = 1;",
                "while (w <= 3) {",
                "  log(w++);",
                "} // 1, 2, 3",
                "",
                "False start -> 0 runs",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.6,
            line_buff=0.068,
        )
        self.play(FadeIn(while_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("while checks condition BEFORE running body", "#4ECDC4")
        ui["wait_until"](t0 + 16.2)

        move_hl(9, "#FFD166")
        dowhile_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "do...while (Exit Check)",
            [
                "Runs FIRST, checks END!",
                "",
                "let d = 5;",
                "do {",
                "  log(d++);",
                "} while (d < 3);",
                "",
                "Logs 5 ONCE even false!",
            ],
            "#FFD166",
            title_size=10.5,
            body_size=8.5,
            line_buff=0.068,
        )
        self.play(FadeIn(dowhile_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Entry vs Exit Check Loops", "#FFD166", "while >= 0 | do...while >= 1")
        ui["set_trace"]("do...while guarantees at least 1 execution!", "#FFD166")
        seg2_grp = VGroup(while_card, dowhile_card)
        ui["wait_until"](end_t)

        # ── SEG 3: for...of vs for...in ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_forof_forin")
        ui["set_status"]("for...of (Values) vs for...in (Object Keys)", "#F78C6C")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(12, "#C3E88D")
        ui["wait_until"](t0 + 7.9)

        forof_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "for...of  (VALUES)",
            [
                "Use for iterables:",
                "Array, String, Map, Set",
                "",
                "const a = [10, 20, 30];",
                "for (const v of a) {",
                "  // 10, 20, 30",
                "}",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=8.5,
            line_buff=0.070,
        )
        self.play(FadeIn(forof_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("for...of reads actual VALUES cleanly", "#C3E88D")
        ui["wait_until"](t0 + 22.9)

        move_hl(14, "#F78C6C")
        forin_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "for...in  (KEYS)",
            [
                "Use for plain objects:",
                "{ name, role, city }",
                "",
                "for (const k in user) {",
                "  // 'name','role','city'",
                "}",
                "Avoid on arrays!",
            ],
            "#F78C6C",
            title_size=11.0,
            body_size=8.4,
            line_buff=0.070,
        )
        self.play(FadeIn(forin_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Specialized Modern Loops", "#F78C6C", "for...of=values | for...in=keys")
        ui["set_trace"]("Never use for...in to iterate JS arrays!", "#FF6B6B")
        seg3_grp = VGroup(forof_card, forin_card)
        ui["wait_until"](end_t)

        # ── SEG 4: continue & break ───────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_break_continue")
        ui["set_status"]("Loop Control: continue (Skip) & break (Stop)", "#7CE0F7")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(18, "#FFD166")
        ui["wait_until"](t0 + 6.2)

        bc_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "continue vs break",
            [
                "continue  ==>  skips CURRENT pass -> next iteration",
                "break     ==>  exits the ENTIRE loop immediately",
            ],
            "#7CE0F7",
            title_size=11.8,
            body_size=9.2,
        )
        self.play(FadeIn(bc_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 15.6)

        move_hl(19, "#FF6B6B")
        bc_trace = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Trace: k = 1..5  (skip 2, stop 5)",
            [
                "k=1: logs 1   |   k=2: CONTINUE (skipped!)",
                "k=3: logs 3   |   k=4: logs 4   |   k=5: BREAK!",
                "Final Console Output  ==>  1, 3, 4",
            ],
            "#C3E88D",
            title_size=11.4,
            body_size=8.9,
        )
        self.play(FadeIn(bc_trace, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("continue & break Control", "#7CE0F7", "Output: 1, 3, 4 (skip 2, stop 5)")
        ui["set_trace"]("continue skips 2; break terminates loop at 5", "#C3E88D")
        seg4_grp = VGroup(bc_top, bc_trace)
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Segment 2 Preview", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.86, height=1.86, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.86, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_loops_iteration_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: JS Loops", font="Consolas", font_size=12.4, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. for -> when index matters\n"
            "2. while -> condition repeats\n"
            "3. for...of -> array/set values\n"
            "4. for...in -> plain object keys",
            font="Consolas",
            font_size=8.1,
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

        ui["set_mode_vars"]("Segment 1 Complete! Loops Done", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next Segment: Functions, Scopes & Closures!", "#C3E88D")
        ui["wait_until"](t0 + 17.2)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "06_js_loops_iteration_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSLoopsIterationEnglish().render()
