"""Bengali tutorial (4K): NAND-based Active-Low SR Latch with 2-NAND Wire Diagram."""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import warnings
import av
import numpy as np
from manim import *
from digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_logic_gate,
    make_mini_block_diagram,
    make_pin_badge,
    make_table_group,
    make_table_row_hl,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_set_hold",
    "seg_03_reset_invalid",
    "seg_04_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.23),
        ("আজ শিখবো Digital Electronics-এর সবচেয়ে basic circuit:", 2.23, 7.31),
        ("NAND gate ভিত্তিক 1-bit SR Latch!", 7.31, 10.75),
        ("এর wire diagram দেখুন—দুটি cross-coupled NAND gate", 10.75, 13.96),
        ("G1 ও G2 রয়েছে, কিন্তু এখানে কোনো Clock নেই।", 13.96, 19.704),
    ],
    "seg_02_set_hold": [
        ("মনে রাখবেন, NAND SR Latch Active-Low logic-এ কাজ করে।", 0.00, 3.29),
        ("যখন S-bar = 0 ও R-bar = 1 হয়,", 3.29, 7.55),
        ("তখন G1-এর output Q হয় 1 ও Q-bar হয় 0—", 7.55, 10.49),
        ("এটাই Set state!", 10.49, 13.71),
        ("এরপর দুটি input-ই 1-1 করলেও cross-feedback wire-এর জন্য", 13.71, 18.50),
        ("Q তার মান 1 ধরে রাখে—একেই বলে Hold বা Memory state।", 18.50, 22.728),
    ],
    "seg_03_reset_invalid": [
        ("এবার S-bar = 1 ও R-bar = 0 দিলে G2-এর মাধ্যমে Q-bar হয় 1", 0.00, 6.47),
        ("এবং G1-এর output Q হয়ে যায় 0—এটাই Reset state।", 6.47, 10.62),
        ("কিন্তু দুটি input-ই 0-0 দিলে", 10.62, 14.91),
        ("G1 ও G2 উভয়ের output-ই 1 হয়ে যায়—", 14.91, 17.64),
        ("এটি হলো Forbidden বা Invalid state!", 17.64, 21.03),
        ("Clock না থাকায় input বদলালেই output সাথে সাথে বদলায়।", 21.03, 25.752),
    ],
    "seg_04_summary": [
        ("তাহলে NAND SR Latch হলো Active-Low async memory circuit:", 0.00, 5.48),
        ("0-1 এ Set, 1-0 এ Reset, 1-1 এ Hold এবং 0-0 হলো Invalid।", 5.48, 10.80),
        ("পরের ভিডিও-তে দেখবো কীভাবে Clock যোগ করা হয়।", 10.80, 14.85),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 14.85, 19.45),
        ("ধন্যবাদ!", 19.45, 20.856),
    ],
}

LATCH_ROWS = [
    ("S'", "R'", "Q(t+1)   State (Active-Low)"),
    ("0", "1", "1        SET (Q = 1)"),
    ("1", "1", "Q(t)     HOLD (Memory)"),
    ("1", "0", "0        RESET (Q = 0)"),
    ("0", "0", "1 / 1    INVALID (Forbidden!)"),
]


class SRLatchNandBengali(Scene):
    """4K Bengali tutorial on the 2-NAND Active-Low SR Latch wire diagram."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "02_sr_latch_nand_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "SR Latch (NAND-Based)",
            "Active-Low Cross-Coupled 2-NAND Latch (No Clock)",
            "Active-Low Truth Table & Latch Symbol",
            "2-NAND Gate-Level Wire Diagram — Live Signals",
            "2-NAND Latch Ready  |  Active Input = 0, Idle = 1",
            "S' = 1   |   R' = 1   ->   Q = 0, Q' = 1 (Memory)",
            "Asynchronous 1-Bit Latch (Output changes immediately)",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel Content
        rule_pill = RoundedRectangle(
            width=5.78,
            height=0.54,
            corner_radius=0.09,
            fill_color="#131E36",
            fill_opacity=0.94,
            stroke_color="#4ECDC4",
            stroke_width=1.4,
        ).move_to(np.array([LEFT_X, 1.80, 0.0]))
        rule_txt = Text(
            "NAND Active-Low Rule: Any 0 input forces Gate output to 1\nNo Clock Pin -> Asynchronous Memory Element",
            font="Consolas",
            font_size=11.2,
            color="#7CE0F7",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())

        latch_tbl, row_ys = make_table_group(LATCH_ROWS, LEFT_X, 1.12, col_offsets=[-2.20, -1.25, 0.85], row_step=0.46)
        mini_block = make_mini_block_diagram(
            "S'", "R'", has_clk=False, active_low_inputs=True, accent="#58C4DD", caption="Active-Low\nBlock"
        ).move_to(np.array([LEFT_X - 2.02, -1.86, 0.0]))
        left_foot = RoundedRectangle(
            width=3.84,
            height=1.22,
            corner_radius=0.10,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.3,
        ).move_to(np.array([LEFT_X + 0.94, -1.86, 0.0]))
        left_foot_txt = Text(
            "• Inputs S', R' are Active-Low (0 = active)\n• 1-1 retains stored bit via feedback\n• 0-0 breaks Q != Q' complement rule",
            font_size=12.4,
            color="#D2D8EE",
            line_spacing=1.22,
        ).move_to(left_foot.get_center())

        # Right Panel: 2-NAND Cross-Coupled Wire Diagram
        g1 = make_logic_gate("G1", color="#4ECDC4", width=0.92, height=0.66, nand=True, font_size=13).move_to(
            np.array([3.16, 1.38, 0.0])
        )
        g2 = make_logic_gate("G2", color="#4ECDC4", width=0.92, height=0.66, nand=True, font_size=13).move_to(
            np.array([3.16, 0.04, 0.0])
        )
        g_left, g_right = 3.16 - 0.46, 3.16 + 0.58

        pin_sbar = make_pin_badge("S' = 1", "#8D9EC4", width=0.90).move_to(np.array([0.96, 1.54, 0.0]))
        pin_rbar = make_pin_badge("R' = 1", "#8D9EC4", width=0.90).move_to(np.array([0.96, -0.12, 0.0]))
        pin_q = make_pin_badge("Q = 0", "#7CE0F7", width=0.94, height=0.38).move_to(np.array([5.66, 1.38, 0.0]))
        pin_qb = make_pin_badge("Q'= 1", "#C3E88D", width=0.94, height=0.38).move_to(np.array([5.66, 0.04, 0.0]))

        wire_sbar = Line(np.array([1.41, 1.54, 0]), np.array([g_left, 1.54, 0]), color="#8D9EC4", stroke_width=3.0)
        wire_rbar = Line(np.array([1.41, -0.12, 0]), np.array([g_left, -0.12, 0]), color="#8D9EC4", stroke_width=3.0)
        wire_q = Line(np.array([g_right, 1.38, 0]), np.array([5.19, 1.38, 0]), color="#7CE0F7", stroke_width=3.0)
        wire_qb = Line(np.array([g_right, 0.04, 0]), np.array([5.19, 0.04, 0]), color="#C3E88D", stroke_width=3.0)

        fb_q_to_g2 = VMobject(color="#7CE0F7", stroke_width=2.6)
        fb_q_to_g2.set_points_as_corners(
            [
                np.array([4.38, 1.38, 0]),
                np.array([4.38, 0.92, 0]),
                np.array([2.32, 0.50, 0]),
                np.array([2.32, 0.20, 0]),
                np.array([g_left, 0.20, 0]),
            ]
        )
        fb_qb_to_g1 = VMobject(color="#C3E88D", stroke_width=2.6)
        fb_qb_to_g1.set_points_as_corners(
            [
                np.array([4.38, 0.04, 0]),
                np.array([4.38, 0.50, 0]),
                np.array([2.32, 0.92, 0]),
                np.array([2.32, 1.22, 0]),
                np.array([g_left, 1.22, 0]),
            ]
        )
        dot_q = Dot(np.array([4.38, 1.38, 0]), radius=0.06, color="#7CE0F7").set_z_index(7)
        dot_qb = Dot(np.array([4.38, 0.04, 0]), radius=0.06, color="#C3E88D").set_z_index(7)

        def set_wires(sb_lbl: str, sb_col: str, rb_lbl: str, rb_col: str, q_lbl: str, q_col: str, qb_lbl: str, qb_col: str) -> None:
            self.play(
                Transform(pin_sbar, make_pin_badge(sb_lbl, sb_col, width=0.90).move_to(pin_sbar.get_center())),
                Transform(pin_rbar, make_pin_badge(rb_lbl, rb_col, width=0.90).move_to(pin_rbar.get_center())),
                Transform(pin_q, make_pin_badge(q_lbl, q_col, width=0.94, height=0.38).move_to(pin_q.get_center())),
                Transform(pin_qb, make_pin_badge(qb_lbl, qb_col, width=0.94, height=0.38).move_to(pin_qb.get_center())),
                wire_sbar.animate.set_color(sb_col),
                wire_rbar.animate.set_color(rb_col),
                wire_q.animate.set_color(q_col),
                wire_qb.animate.set_color(qb_col),
                fb_q_to_g2.animate.set_color(q_col),
                fb_qb_to_g1.animate.set_color(qb_col),
                dot_q.animate.set_color(q_col),
                dot_qb.animate.set_color(qb_col),
                run_time=1.0,
            )

        # --- Segment 1: Intro ---
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(ui["left_card"]),
            FadeIn(ui["left_hdr"]),
            FadeIn(ui["left_hdr_lbl"]),
            FadeIn(rule_pill),
            FadeIn(rule_txt),
            FadeIn(latch_tbl),
            FadeIn(mini_block),
            FadeIn(left_foot),
            FadeIn(left_foot_txt),
            FadeIn(ui["right_card"]),
            FadeIn(ui["right_hdr"]),
            FadeIn(ui["right_hdr_lbl"]),
            run_time=1.0,
        )
        self.play(
            FadeIn(VGroup(g1, g2, pin_sbar, pin_rbar, pin_q, pin_qb, dot_q, dot_qb)),
            Create(wire_sbar),
            Create(wire_rbar),
            Create(wire_q),
            Create(wire_qb),
            Create(fb_q_to_g2),
            Create(fb_qb_to_g1),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.8,
        )
        ui["wait_until"](t0 + 9.0)
        self.play(Indicate(g1, color="#4ECDC4"), Indicate(g2, color="#4ECDC4"), Indicate(mini_block, color="#FFD166"), run_time=1.2)
        ui["wait_until"](t_end)

        # --- Segment 2: Active-Low SET (0, 1) & HOLD (1, 1) ---
        t0, t_end = ui["start_voice"]("seg_02_set_hold")
        ui["set_status"]("Possibility 1 & 2: Active-Low SET (0,1) & HOLD (1,1)", color="#C3E88D")
        row_hl = make_table_row_hl(LEFT_X, row_ys[0], color="#C3E88D")
        self.play(Create(row_hl), run_time=0.45)
        set_wires("S' = 0", "#C3E88D", "R' = 1", "#8D9EC4", "Q = 1", "#C3E88D", "Q'= 0", "#7C8DB8")
        self.play(Indicate(g1, color="#C3E88D"), run_time=0.9)
        ui["set_mode_vars"]("SET State: S' = 0 forces NAND G1 -> Q = 1", "#C3E88D", "S' = 0   |   R' = 1   ->   Q = 1, Q' = 0")
        ui["set_trace"]("SET (S'=0, R'=1): G1 immediately outputs Q = 1!", color="#C3E88D")
        ui["wait_until"](t0 + 10.5)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[1], color="#4ECDC4")), run_time=0.45)
        set_wires("S' = 1", "#8D9EC4", "R' = 1", "#8D9EC4", "Q = 1", "#4ECDC4", "Q'= 0", "#7C8DB8")
        self.play(Indicate(fb_q_to_g2, color="#4ECDC4"), Indicate(fb_qb_to_g1, color="#4ECDC4"), run_time=0.9)
        ui["set_mode_vars"]("HOLD State: 1-1 locks previous Q = 1 in latch!", "#4ECDC4", "S' = 1   |   R' = 1   ->   Q = 1 (Memory!)")
        ui["set_trace"]("HOLD (S'=1, R'=1): Feedback loop keeps Q = 1!", color="#4ECDC4")
        ui["wait_until"](t_end)

        # --- Segment 3: RESET (1, 0) & INVALID (0, 0) ---
        t0, t_end = ui["start_voice"]("seg_03_reset_invalid")
        ui["set_status"]("Possibility 3 & 4: RESET (1,0) & FORBIDDEN (0,0)", color="#FF8A8A")
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[2], color="#7CE0F7")), run_time=0.45)
        set_wires("S' = 1", "#8D9EC4", "R' = 0", "#7CE0F7", "Q = 0", "#7CE0F7", "Q'= 1", "#C3E88D")
        self.play(Indicate(g2, color="#7CE0F7"), run_time=0.9)
        ui["set_mode_vars"]("RESET State: R' = 0 forces G2 -> Q' = 1, Q = 0", "#7CE0F7", "S' = 1   |   R' = 0   ->   Q = 0, Q' = 1")
        ui["set_trace"]("RESET (S'=1, R'=0): G2 sets Q' = 1, forcing Q = 0!", color="#7CE0F7")
        ui["wait_until"](t0 + 9.2)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[3], color="#FF6B6B")), run_time=0.45)
        set_wires("S' = 0", "#FF6B6B", "R' = 0", "#FF6B6B", "Q = 1!", "#FF6B6B", "Q'= 1!", "#FF6B6B")
        self.play(Indicate(g1, color="#FF6B6B"), Indicate(g2, color="#FF6B6B"), run_time=1.0)
        ui["set_mode_vars"]("INVALID State: Both 0 inputs force Q = Q' = 1!", "#FF6B6B", "S' = 0   |   R' = 0   ->   INVALID (Race!)")
        ui["set_trace"]("INVALID (0,0) & No Clock -> Needs Clock Control!", color="#FF6B6B")
        ui["wait_until"](t_end)

        # --- Segment 4: Summary ---
        t0, t_end = ui["start_voice"]("seg_04_summary")
        ui["set_status"]("Summary: Active-Low SR Latch (Async 1-Bit Memory)", color="#7CE0F7")
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[1], color="#7CE0F7")), run_time=0.45)
        ui["set_mode_vars"]("0-1 Set | 1-0 Reset | 1-1 Hold | 0-0 Invalid", "#7CE0F7", "Next Video: Add Clock to build SR Flip-Flop!")
        ui["set_trace"]("Visit www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 6.5)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "02_sr_latch_nand_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        SRLatchNandBengali().render()
