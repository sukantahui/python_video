"""HD/4K English JavaScript Tutorial (Segment 1, Ep 4): Control Flow (if-else, switch, Ternary & Guard Clauses).

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/05_js_control_flow_english/``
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
    "seg_01_intro_ifelse",
    "seg_02_switch_strict",
    "seg_03_ternary",
    "seg_04_guard_clauses",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_ifelse": [
        ("Welcome back! Today: Control Flow & Conditional Branching.", 0.00, 15.41),
        ("if-else evaluates top to bottom and stops at the first true branch.", 15.41, 23.04),
        ("Order numeric thresholds highest-to-lowest: 92 -> 'A' immediately!", 23.04, 34.128),
    ],
    "seg_02_switch_strict": [
        ("switch matches one value against fixed choices cleanly.", 0.00, 6.17),
        ("switch uses strict === matching: 1 matches case 1, '1' matches '1'!", 6.17, 17.59),
        ("Always break/return — or group cases like 'editor' + 'author'!", 17.59, 31.824),
    ],
    "seg_03_ternary": [
        ("Ternary: condition ? valueIfTrue : valueIfFalse (one expression!).", 0.00, 15.28),
        ("With age = 20, ticket cleanly evaluates to 'Adult'.", 15.28, 22.19),
        ("Keep ternaries shallow — avoid nesting deeper than two levels.", 22.19, 33.144),
    ],
    "seg_04_guard_clauses": [
        ("Guard Clause (early return): reject invalid states at the top!", 0.00, 6.57),
        ("Avoid deep nested if pyramids — keep the happy path flat.", 6.57, 15.31),
        ("Missing user -> 'Login first'; no terms -> 'Accept terms'; else 'Submitted!'.", 15.31, 31.368),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: order if-else, strict switch + break, shallow ?:, guards!", 0.00, 17.96),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: Loops.", 17.96, 31.128),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. if-else Ladder (High -> Low)", "#82AAFF"),
    ("function getGrade(score) {", "#C792EA"),
    ('  if (score >= 90) return "A"; // 92 -> A', "#C3E88D"),
    ('  if (score >= 75) return "B"; // 78 -> B', "#4ECDC4"),
    ('  if (score >= 60) return "C";', "#FFD166"),
    ('  return "D";                  // 50 -> D', "#F78C6C"),
    ("}", "#C792EA"),
    ("", "#EAEAF2"),
    ("// 2. switch (uses strict ===)", "#82AAFF"),
    ("switch (role) {", "#C792EA"),
    ('  case "admin":  return "Full Access";', "#C3E88D"),
    ('  case "editor": // fall-through group', "#FFD166"),
    ('  case "author": return "Edit Access";', "#4ECDC4"),
    ('  default:       return "Read Only";', "#F78C6C"),
    ("}", "#C792EA"),
    ("", "#EAEAF2"),
    ("// 3. Ternary & Guard Clauses", "#82AAFF"),
    ('const ticket = age >= 18 ? "Adult" : "Child";', "#4ECDC4"),
    ("function canSubmit(user, agreed) {", "#C792EA"),
    ('  if (!user)   return "Login first";', "#FF6B6B"),
    ('  if (!agreed) return "Accept terms";', "#FFD166"),
    ('  return "Submitted!";', "#C3E88D"),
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
    """Build a dark rounded card using Rectangle spacers so blank lines never collapse."""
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


class JSControlFlowEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 1, Ep 4): Control Flow."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "05_js_control_flow_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Control Flow",
            "Segment 1 • if-else, switch (===), Ternary & Guard Clauses",
            "VS Code • control_flow_demo.js",
            "Branching Logic & Execution Flow",
            "Mode: if-else Ladder Order",
            "Top-to-bottom | First true wins",
            "Order thresholds high -> low for accurate grades",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.98,
            row_step=0.186,
            font_size=8.1,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.19,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.19,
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

        # ── SEG 1: if-else Ladder Order ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_ifelse")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 15.1)

        ladder_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "CORRECT: High -> Low",
            [
                "score = 92",
                ">= 90  -> TRUE! ('A')",
                "Stops immediately!",
                "",
                "score = 78 -> 'B'",
                "score = 50 -> 'D'",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=9.0,
            line_buff=0.075,
        )
        self.play(FadeIn(ladder_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 22.8)

        wrong_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "BUG: Low -> High",
            [
                "score = 92",
                ">= 60  -> TRUE! ('C')",
                "NEVER reaches >= 90!",
                "",
                "Always order numeric",
                "ranges descending.",
            ],
            "#FF6B6B",
            title_size=11.0,
            body_size=9.0,
            line_buff=0.075,
        )
        self.play(FadeIn(wrong_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("if-else: First Match Wins", "#C3E88D", "Order ranges highest -> lowest")
        ui["set_trace"]("getGrade(92) => 'A' | getGrade(78) => 'B'", "#C3E88D")
        seg1_grp = VGroup(ladder_card, wrong_card)
        ui["wait_until"](end_t)

        # ── SEG 2: switch (strict === & fall-through) ────────────────────
        t0, end_t = ui["start_voice"]("seg_02_switch_strict")
        ui["set_status"]("switch Statement — Strict === & Fall-Through", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(9, "#FFD166")
        ui["wait_until"](t0 + 5.9)

        strict_card = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Strict Equality (===) Inside switch",
            [
                'switch (1)   ==> case 1   => "Number 1"  (no coercion!)',
                'switch ("1") ==> case "1" => "String 1"',
            ],
            "#7CE0F7",
            title_size=11.6,
            body_size=9.1,
        )
        self.play(FadeIn(strict_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["set_trace"]("switch compares with === (no type coercion)", "#7CE0F7")
        ui["wait_until"](t0 + 17.3)

        move_hl(11, "#FFD166")
        ft_card = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "break/return vs Intentional Fall-Through",
            [
                'admin            => "Full Access"  (returns immediately)',
                'editor | author  => "Edit Access"  (grouped fall-through)',
                'guest / other    => "Read Only"    (default branch)',
            ],
            "#FFD166",
            title_size=11.4,
            body_size=8.9,
        )
        self.play(FadeIn(ft_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("switch: Strict === Matching", "#FFD166", "Always break or return!")
        ui["set_trace"]("Group 'editor' + 'author' cleanly via fall-through", "#FFD166")
        seg2_grp = VGroup(strict_card, ft_card)
        ui["wait_until"](end_t)

        # ── SEG 3: Ternary Operator ───────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_ternary")
        ui["set_status"]("Ternary Operator — Concise Value Expression", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(17, "#4ECDC4")

        tern_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Syntax: condition ? valueIfTrue : valueIfFalse",
            [
                "const age = 20;",
                'const ticket = age >= 18 ? "Adult" : "Child";  // "Adult"',
            ],
            "#4ECDC4",
            title_size=11.4,
            body_size=9.1,
        )
        self.play(FadeIn(tern_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 15.0)
        ui["set_trace"]("age = 20 -> ticket evaluates to 'Adult'", "#4ECDC4")
        ui["wait_until"](t0 + 21.9)

        good_t = make_info_card(
            np.array([RIGHT_X - 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Good: Single Choice",
            [
                "Returns one value",
                "Works inside JSX /",
                "template literals",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=9.0,
        )
        bad_t = make_info_card(
            np.array([RIGHT_X + 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Avoid Deep Nesting",
            [
                "3+ chained ternaries",
                "hurt readability!",
                "Use if-else or lookup",
            ],
            "#FF6B6B",
            title_size=11.0,
            body_size=9.0,
        )
        self.play(FadeIn(good_t, shift=UP * 0.12), FadeIn(bad_t, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Ternary Expression (?:)", "#4ECDC4", "Best for simple 2-way values")
        ui["set_trace"]("Keep ternaries shallow — max 1 to 2 levels", "#FFD166")
        seg3_grp = VGroup(tern_top, good_t, bad_t)
        ui["wait_until"](end_t)

        # ── SEG 4: Guard Clauses (Early Return) ───────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_guard_clauses")
        ui["set_status"]("Guard Clauses — Flatten Nested if Pyramids", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(19, "#FF6B6B")
        ui["wait_until"](t0 + 6.3)

        bad_nest = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Deep Nested (Avoid)",
            [
                "if (user) {",
                "  if (agreed) {",
                '    return "Submitted!";',
                "  } else {",
                '    return "Accept terms";',
                "  }",
                "} else { ... }",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.4,
            line_buff=0.068,
        )
        self.play(FadeIn(bad_nest, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 15.0)

        move_hl(21, "#C3E88D")
        good_guard = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Guard Clause (Clean)",
            [
                'if (!user)',
                '  return "Login first";',
                "",
                'if (!agreed)',
                '  return "Accept terms";',
                "",
                'return "Submitted!";',
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.6,
            line_buff=0.068,
        )
        self.play(FadeIn(good_guard, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Guard Clauses (Early Return)", "#C3E88D", "Reject invalid states first")
        ui["set_trace"]("Flat happy path: easy to read and debug!", "#C3E88D")
        seg4_grp = VGroup(bad_nest, good_guard)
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
        qr_path = root_dir / "assets" / "qr_js_control_flow_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Branching", font="Consolas", font_size=12.4, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Order if-else high -> low\n"
            "2. switch uses === & needs break\n"
            "3. Keep ternary ?: shallow\n"
            "4. Flatten code w/ guard clauses",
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

        ui["set_mode_vars"]("Control Flow Mastery", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Loops & Iteration (for, while, for...of)", "#C3E88D")
        ui["wait_until"](t0 + 17.7)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "05_js_control_flow_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSControlFlowEnglish().render()
