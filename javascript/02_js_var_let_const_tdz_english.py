"""4K English JavaScript Tutorial (Segment 1): var vs let vs const, Scope, Hoisting, TDZ & Loop Trap.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/js_var_let_const_tdz_english/``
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
    "seg_01_intro",
    "seg_02_hoisting_tdz",
    "seg_03_loop_trap",
    "seg_04_window_module",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax's JavaScript Masterclass!", 0.00, 3.88),
        ("Today's topic: var vs let vs const and Scoping Rules.", 3.88, 14.55),
        ("var is function-scoped (leaks out); let & const are block-scoped ({}).", 14.55, 28.75),
        ("let allows reassign; const throws TypeError; redeclaring throws SyntaxError!", 28.75, 39.672),
    ],
    "seg_02_hoisting_tdz": [
        ("Inside V8 Engine: how Hoisting and Temporal Dead Zone (TDZ) work.", 0.00, 9.95),
        ("Creation Phase scans every declaration and reserves memory first.", 9.95, 17.12),
        ("var legacyTax starts as undefined -> early console.log prints undefined.", 17.12, 27.35),
        ("let & const stay uninitialized (TDZ) -> early access throws ReferenceError!", 27.35, 41.424),
    ],
    "seg_03_loop_trap": [
        ("Classic classroom lab trap: setTimeout inside a for-loop!", 0.00, 6.97),
        ("var i shares ONE memory slot -> loop ends at 5 -> prints 5, 5, 5, 5, 5!", 6.97, 21.70),
        ("let j creates a fresh binding per iteration -> prints 0, 1, 2, 3, 4!", 21.70, 33.672),
    ],
    "seg_04_window_module": [
        ("Keep one more crucial difference in mind between scripts and modules:", 0.00, 3.02),
        ("Classic script: global var attaches to window and pollutes global scope.", 3.02, 11.35),
        ("Top-level let & const never touch window; type='module' adds strict scope!", 11.35, 27.048),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: default to const, use let when mutating, and avoid var!", 0.00, 14.88),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap for labs & notes!", 14.88, 27.912),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. var vs let vs const — TDZ Demo (V8)", "#82AAFF"),
    ("function testTDZ() {", "#C792EA"),
    ("  // console.log(taxRate); // ReferenceError!", "#FF6B6B"),
    ("  console.log(legacyTax);  // undefined", "#FFD166"),
    ("  let taxRate = 0.18;      // TDZ ends here", "#4ECDC4"),
    ("  var legacyTax = 0.05;    // function-scoped", "#F78C6C"),
    ("  const GST_CAP = 0.28;    // read-only!", "#C3E88D"),
    ("  return taxRate;", "#EAEAF2"),
    ("}", "#C792EA"),
    ("", "#EAEAF2"),
    ("// 2. Classic Loop Closure Trap:", "#82AAFF"),
    ("for (var i = 0; i < 5; i++) {", "#FF6B6B"),
    ("  setTimeout(() => console.log(i), 100);", "#FFD166"),
    ("} // Output: 5, 5, 5, 5, 5  (1 shared i!)", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("for (let j = 0; j < 5; j++) {", "#C3E88D"),
    ("  setTimeout(() => console.log(j), 100);", "#7CE0F7"),
    ("} // Output: 0, 1, 2, 3, 4  (5 bindings!)", "#C3E88D"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 13.5,
    body_size: float = 11.0,
) -> VGroup:
    """Build a crisp dark rounded panel card for Scope/Memory visualizations."""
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
    body = VGroup(
        *[Text(ln, font="Consolas", font_size=body_size, color="#DCE6F7") for ln in lines]
    ).arrange(DOWN, buff=0.09, aligned_edge=LEFT)
    body.move_to(np.array([center[0], bg.get_center()[1] - 0.14, 0.0]))
    return VGroup(bg, hdr, body)


class JSVarLetConstTDZEnglish(Scene):
    """4K English JS Tutorial (Segment 1): var vs let vs const, Hoisting, TDZ & Loop Trap."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "02_js_var_let_const_tdz_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: var vs let vs const & TDZ",
            "Segment 1 • Scoping Rules, V8 Hoisting, TDZ & Loop Closure Trap",
            "VS Code • scope_tdz_demo.js",
            "V8 Memory, Scope & Console Output",
            "Mode: Comparison & V8 Memory",
            "window.x | Block Scope | TDZ",
            "const by default -> let to reassign -> avoid var",
            SEGMENT_CUES,
            clip_map,
        )

        # Left IDE Code Listing
        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.82,
            row_step=0.225,
            font_size=9.2,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.24,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.3) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.24,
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
            run_time=0.6,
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
            run_time=0.65,
        )
        self.play(FadeIn(code_grp), run_time=0.55)

        # ── SEG 1: var vs let vs const comparison cards ───────────────────
        _, end_t = ui["start_voice"]("seg_01_intro")
        card_var = make_info_card(
            np.array([RIGHT_X - 2.12, 0.72, 0.0]),
            1.96,
            2.38,
            "var",
            ["Scope: Func", "Hoist: undef", "Redecl: YES", "Reassign: YES", "window: YES"],
            "#FF6B6B",
        )
        card_let = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            1.96,
            2.38,
            "let",
            ["Scope: Block", "Hoist: TDZ", "Redecl: NO", "Reassign: YES", "window: NO"],
            "#4ECDC4",
        )
        card_const = make_info_card(
            np.array([RIGHT_X + 2.12, 0.72, 0.0]),
            1.96,
            2.38,
            "const",
            ["Scope: Block", "Hoist: TDZ", "Redecl: NO", "Reassign: NO", "window: NO"],
            "#C3E88D",
        )
        cmp_grp = VGroup(card_var, card_let, card_const)
        self.play(LaggedStart(FadeIn(card_var), FadeIn(card_let), FadeIn(card_const), lag_ratio=0.2), run_time=1.0)
        ui["set_mode_vars"]("Comparison: ES5 vs ES6+", "#7CE0F7", "Block {} locks let & const")
        ui["wait_until"](end_t)

        # ── SEG 2: Hoisting & TDZ inside V8 ───────────────────────────────
        _, end_t = ui["start_voice"]("seg_02_hoisting_tdz")
        ui["set_status"]("V8 Creation Phase vs Execution Phase (TDZ)", "#FFD166")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        self.play(FadeOut(cmp_grp), FadeIn(line_hl), run_time=0.45)

        creation_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.78, 0.0]),
            2.96,
            2.18,
            "1. Creation Phase",
            [
                "legacyTax -> undefined",
                "taxRate   -> <uninit> [TDZ]",
                "GST_CAP   -> <uninit> [TDZ]",
            ],
            "#FFD166",
            body_size=10.6,
        )
        exec_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.78, 0.0]),
            2.96,
            2.18,
            "2. Execution Phase",
            [
                "line 3: ReferenceError!",
                "line 4: logs undefined",
                "line 5: taxRate = 0.18",
            ],
            "#4ECDC4",
            body_size=10.6,
        )
        tdz_grp = VGroup(creation_card, exec_card)
        self.play(FadeIn(creation_card, shift=UP * 0.15), run_time=0.55)
        move_hl(3, "#FFD166")
        self.play(FadeIn(exec_card, shift=UP * 0.15), run_time=0.55)
        move_hl(4, "#4ECDC4")
        ui["set_mode_vars"]("TDZ Active Before Init", "#FF6B6B", "ReferenceError if read early")
        ui["wait_until"](end_t)

        # ── SEG 3: Loop Closure Trap (var vs let) ─────────────────────────
        _, end_t = ui["start_voice"]("seg_03_loop_trap")
        ui["set_status"]("Classic Lab Trap: for + setTimeout()", "#FF6B6B")
        self.play(FadeOut(tdz_grp), run_time=0.4)
        move_hl(11, "#FF6B6B")

        var_loop = make_info_card(
            np.array([RIGHT_X, 1.30, 0.0]),
            6.08,
            1.18,
            "var i  (1 Shared Memory Slot)",
            ["[ i = 5 ]  -->  Console: 5, 5, 5, 5, 5  (BUG!)"],
            "#FF6B6B",
            body_size=11.6,
        )
        self.play(FadeIn(var_loop, shift=RIGHT * 0.15), run_time=0.55)
        move_hl(15, "#C3E88D")

        let_loop = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.18,
            "let j  (5 Separate Block Bindings)",
            ["[0] [1] [2] [3] [4]  -->  Console: 0, 1, 2, 3, 4"],
            "#C3E88D",
            body_size=11.6,
        )
        self.play(FadeIn(let_loop, shift=RIGHT * 0.15), run_time=0.55)
        loop_grp = VGroup(var_loop, let_loop)
        ui["set_mode_vars"]("Loop Lexical Bindings", "#C3E88D", "let creates fresh j per step")
        ui["wait_until"](end_t)

        # ── SEG 4: Global window object vs ES Modules ─────────────────────
        _, end_t = ui["start_voice"]("seg_04_window_module")
        ui["set_status"]("Classic Script (window) vs ES Module Scope", "#7CE0F7")
        self.play(FadeOut(loop_grp), FadeOut(line_hl), run_time=0.4)

        win_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.78, 0.0]),
            2.96,
            2.12,
            "Classic <script>",
            [
                "var x = 1;  -> window.x!",
                "let y = 2;  -> NOT on window",
                "const z=3;  -> NOT on window",
            ],
            "#F78C6C",
            body_size=10.4,
        )
        mod_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.78, 0.0]),
            2.96,
            2.12,
            'type="module" (ES6+)',
            [
                "Private module scope",
                "Auto 'use strict' mode",
                "Share via export / import",
            ],
            "#C792EA",
            body_size=10.4,
        )
        mod_grp = VGroup(win_card, mod_card)
        self.play(FadeIn(win_card), FadeIn(mod_card), run_time=0.6)
        ui["set_mode_vars"]("Module Isolation", "#C792EA", "No global window pollution")
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        _, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(mod_grp), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.92, height=1.92, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.80, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_var_let_const_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.74
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.3, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.24, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Modern JS", font="Consolas", font_size=13.0, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Default to const (safer ref)\n"
            "2. Use let if value changes\n"
            "3. Avoid var (hoist & loop bugs)\n"
            "4. Prefer ES Modules (type=module)",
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

        ui["set_mode_vars"]("Golden Rule: const -> let -> avoid var", "#C3E88D", "Study notes: codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Ready! Next: Data Types & Type Coercion (Segment 1)", "#C3E88D")
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "02_js_var_let_const_tdz_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSVarLetConstTDZEnglish().render()
