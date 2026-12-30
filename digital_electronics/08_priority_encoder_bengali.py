"""Bengali tutorial (4K): 4-to-2 Priority Encoder — Why Needed (Normal Encoder Problems) & Gate Wire Diagram."""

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
    make_not_gate,
    make_or_gate,
    make_pin_badge,
    make_table_group,
    make_table_row_hl,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_01b_why_priority",
    "seg_02_allzero_d0_d1",
    "seg_03_d2_blocks_d1_d3",
    "seg_04_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.18),
        ("আজ আমরা শিখবো Priority Encoder—কেন এটি দরকার হয়", 2.18, 5.27),
        ("এবং সম্পূর্ণ circuit wire diagram সহ এর কাজ।", 5.27, 10.14),
        ("একটি Priority Encoder multiple active input-এর মধ্যে", 10.14, 14.00),
        ("সর্বোচ্চ priority-র input বেছে নেয়", 14.00, 16.58),
        ("এবং একটি Valid bit V দেয়।", 16.58, 18.912),
    ],
    "seg_01b_why_priority": [
        ("প্রশ্ন হলো, সাধারণ Encoder থাকতে", 0.00, 2.95),
        ("Priority Encoder কেন প্রয়োজন?", 2.95, 5.05),
        ("সাধারণ Encoder-এ দুটি বড় সমস্যা আছে:", 5.05, 8.51),
        ("প্রথমত, D1 ও D2 একসাথে 1 হলে", 8.51, 12.26),
        ("output হয় 11, অর্থাৎ ভুল D3!", 12.26, 15.87),
        ("দ্বিতীয়ত, D0 = 1 হলেও output 00,", 15.87, 19.02),
        ("আবার সব input 0 হলেও output 00!", 19.02, 22.37),
        ("Priority Encoder সবচেয়ে উঁচু input বেছে নেয়", 22.37, 26.50),
        ("এবং Valid bit V দিয়ে এই দুটি সমস্যা সমাধান করে।", 26.50, 30.576),
    ],
    "seg_02_allzero_d0_d1": [
        ("এবার 4-to-2 Priority Encoder-এর wire diagram দেখুন।", 0.00, 3.76),
        ("এখানে V = D3 + D2 + D1 + D0.", 3.76, 9.15),
        ("সব input 0 থাকলে V = 0, ফলে বোঝা যায় কোনো input নেই!", 9.15, 14.04),
        ("কিন্তু D0 = 1 হলে output 00-এর সাথে V = 1 হয়।", 14.04, 19.41),
        ("আর D1 active হলে D1, D0-কে override করে দেয় 01!", 19.41, 24.384),
    ],
    "seg_03_d2_blocks_d1_d3": [
        ("এবার আসল ম্যাজিক দেখুন: D2 ও D1 একসাথে 1 হলে কী হবে?", 0.00, 5.49),
        ("D2 একটি NOT gate হয়ে 0 তৈরি করে AND gate-এ পাঠায়,", 5.49, 10.25),
        ("যা D1-কে পুরোপুরি আটকে দেয়! ফলে output হয় 10—", 10.25, 15.44),
        ("অর্থাৎ D2 জিতে যায়!", 15.44, 17.36),
        ("আর D3 = 1 হলে সব নিচের input-কে হারিয়ে", 17.36, 21.44),
        ("output হয় 11 এবং V = 1!", 21.44, 24.336),
    ],
    "seg_04_summary": [
        ("তাই CPU Interrupt Controller, Keyboard Matrix", 0.00, 3.54),
        ("ও Flash ADC-তে Priority Encoder ব্যবহার হয়।", 3.54, 7.15),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 7.15, 14.01),
        ("ধন্যবাদ!", 14.01, 15.288),
    ],
}

PENC_ROWS = [
    ("D3", "D2", "D1", "D0", "Y1", "Y0", "V"),
    ("0", "0", "0", "0", "X", "X", "0"),
    ("0", "0", "0", "1", "0", "0", "1"),
    ("0", "0", "1", "X", "0", "1", "1"),
    ("0", "1", "X", "X", "1", "0", "1"),
    ("1", "X", "X", "X", "1", "1", "1"),
]


class PriorityEncoderBengali(Scene):
    """4K Bengali tutorial explaining why Priority Encoder is needed + 4-to-2 Gate Wire Diagram."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "08_priority_encoder_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Priority Encoder (4-to-2)",
            "Solves Normal Encoder Collisions & All-Zero Ambiguity",
            "4-to-2 Priority Encoder — Truth Table & Boolean Logic",
            "Priority Order Concept (D3 > D2 > D1 > D0)",
            "Priority Rule: Highest Active Input Wins  |  Valid Bit V",
            "D3 > D2 > D1 > D0   |   Outputs: Y1, Y0, Valid (V)",
            "X = Don't Care (lower-priority inputs are ignored)",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel: Boolean Equations + Truth Table + Block Symbol + Notes ---
        rule_pill = RoundedRectangle(
            width=5.78, height=0.64, corner_radius=0.09, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([LEFT_X, 1.82, 0.0]))
        rule_txt = Text(
            "Y1 = D3 + D2    |    Y0 = D3 + D2'·D1\nV  = D3 + D2 + D1 + D0   (Priority: D3 > D2 > D1 > D0)",
            font="Consolas",
            font_size=10.6,
            color="#7CE0F7",
            line_spacing=1.20,
        ).move_to(rule_pill.get_center())

        penc_tbl, row_ys = make_table_group(
            PENC_ROWS,
            LEFT_X,
            1.16,
            col_offsets=[-2.22, -1.48, -0.74, 0.00, 0.88, 1.58, 2.28],
            row_step=0.40,
            font_size=11.4,
            row_height=0.33,
        )

        blk_box = RoundedRectangle(
            width=1.24, height=1.06, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.8
        ).move_to(np.array([LEFT_X - 2.12, -1.86, 0.0]))
        blk_txt = Text("4 : 2\nPriority\nEncoder", font="Consolas", font_size=10.0, color="#FFD166", weight=BOLD, line_spacing=1.05).move_to(
            blk_box.get_center()
        )
        blk_in = Line(blk_box.get_left() + np.array([-0.24, 0, 0]), blk_box.get_left(), color="#7CE0F7", stroke_width=2.2)
        blk_in_lbl = Text("4", font="Consolas", font_size=9.8, color="#7CE0F7").next_to(blk_in, UP, buff=0.04)
        blk_out_y = Line(blk_box.get_right() + np.array([0, 0.20, 0]), blk_box.get_right() + np.array([0.44, 0.20, 0]), color="#C3E88D", stroke_width=2.2)
        blk_out_y_lbl = Text("Y1,Y0", font="Consolas", font_size=8.4, color="#C3E88D").next_to(blk_out_y, UP, buff=0.04)
        blk_out_v = Line(blk_box.get_right() + np.array([0, -0.22, 0]), blk_box.get_right() + np.array([0.44, -0.22, 0]), color="#4ECDC4", stroke_width=2.2)
        blk_out_v_lbl = Text("V", font="Consolas", font_size=9.0, color="#4ECDC4").next_to(blk_out_v, DOWN, buff=0.04)
        penc_block = VGroup(blk_box, blk_txt, blk_in, blk_in_lbl, blk_out_y, blk_out_y_lbl, blk_out_v, blk_out_v_lbl)

        left_foot = RoundedRectangle(
            width=3.62, height=1.12, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.92, stroke_color="#3D4C7A", stroke_width=1.3
        ).move_to(np.array([LEFT_X + 1.04, -1.86, 0.0]))
        left_foot_txt = Text(
            "• Higher priority overrides lower inputs\n• X = Don't Care (ignored in Truth Table)\n• V = 1 signals at least one active input",
            font_size=10.6,
            color="#D2D8EE",
            line_spacing=1.20,
        ).move_to(left_foot.get_center())

        # --- Right View 1 (Intro): Priority Tiers + Valid Bit Concept ---
        tier_specs = [
            ("D3  ->  11", "Priority 1 (Highest)", "#FF6B6B", 1.56),
            ("D2  ->  10", "Priority 2", "#FFD166", 0.96),
            ("D1  ->  01", "Priority 3", "#C3E88D", 0.36),
            ("D0  ->  00", "Priority 4 (Lowest)", "#7CE0F7", -0.24),
        ]
        tier_rows = VGroup()
        tier_arrows = VGroup()
        sel_box = RoundedRectangle(
            width=2.12, height=2.20, corner_radius=0.12, fill_color="#13203D", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=2.0
        ).move_to(np.array([5.18, 0.66, 0.0]))
        sel_lbl = Text("Priority\nSelector\n\nOutput:\nY1 Y0\n&\nValid (V)", font="Consolas", font_size=12.2, color="#EAEAF2", weight=BOLD, line_spacing=1.12).move_to(
            sel_box.get_center()
        )
        for lbl, rank, col, y in tier_specs:
            pill = RoundedRectangle(width=3.05, height=0.44, corner_radius=0.08, fill_color="#111A2E", fill_opacity=0.95, stroke_color=col, stroke_width=1.6).move_to(
                np.array([1.72, y, 0.0])
            )
            t1 = Text(lbl, font="Consolas", font_size=12.0, color=col, weight=BOLD).move_to(np.array([0.92, y, 0.0]))
            t2 = Text(rank, font_size=11.0, color="#D2D8EE").move_to(np.array([2.40, y, 0.0]))
            arr = Arrow(np.array([3.26, y, 0.0]), np.array([4.10, y, 0.0]), buff=0.02, color=col, stroke_width=2.4, max_tip_length_to_length_ratio=0.18)
            tier_rows.add(VGroup(pill, t1, t2))
            tier_arrows.add(arr)
        intro_concept_grp = VGroup(tier_rows, tier_arrows, sel_box, sel_lbl)

        # --- Right View 2 (Seg 1B): Normal Encoder Problems vs Priority Encoder Solution ---
        prob_card = RoundedRectangle(
            width=3.14, height=2.66, corner_radius=0.11, fill_color="#1B101E", fill_opacity=0.95, stroke_color="#FF6B6B", stroke_width=1.8
        ).move_to(np.array([1.66, 0.62, 0.0]))
        prob_hdr = RoundedRectangle(width=3.14, height=0.36, corner_radius=0.04, fill_color="#3D1724", fill_opacity=0.98, stroke_width=0).move_to(
            np.array([1.66, 1.77, 0.0])
        )
        prob_hdr_lbl = Text("PROBLEM: Normal Encoder", font="Consolas", font_size=11.4, color="#FF8E8E", weight=BOLD).move_to(prob_hdr.get_center())

        p1_box = RoundedRectangle(
            width=2.84, height=0.96, corner_radius=0.08, fill_color="#130D19", fill_opacity=0.95, stroke_color="#FF6B6B", stroke_width=1.2
        ).move_to(np.array([1.66, 1.00, 0.0]))
        p1_txt = Text(
            "1) 2+ Inputs HIGH (Collision)\nD2=1 & D1=1 -> OR gates give\nY1 Y0 = 1 1  (WRONG! Looks like D3)",
            font="Consolas",
            font_size=8.8,
            color="#FFD2D2",
            line_spacing=1.22,
        ).move_to(p1_box.get_center())

        p2_box = RoundedRectangle(
            width=2.84, height=0.96, corner_radius=0.08, fill_color="#130D19", fill_opacity=0.95, stroke_color="#FFB86C", stroke_width=1.2
        ).move_to(np.array([1.66, -0.14, 0.0]))
        p2_txt = Text(
            "2) All-Zero Ambiguity\n0000 (No input) -> 0 0\n0001 (D0 = 1)   -> 0 0  (SAME!)",
            font="Consolas",
            font_size=8.8,
            color="#FFE0B5",
            line_spacing=1.22,
        ).move_to(p2_box.get_center())

        sol_card = RoundedRectangle(
            width=3.14, height=2.66, corner_radius=0.11, fill_color="#0D1D29", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([5.04, 0.62, 0.0]))
        sol_hdr = RoundedRectangle(width=3.14, height=0.36, corner_radius=0.04, fill_color="#123842", fill_opacity=0.98, stroke_width=0).move_to(
            np.array([5.04, 1.77, 0.0])
        )
        sol_hdr_lbl = Text("SOLUTION: Priority Encoder", font="Consolas", font_size=11.4, color="#7CE0F7", weight=BOLD).move_to(sol_hdr.get_center())

        s1_box = RoundedRectangle(
            width=2.84, height=0.96, corner_radius=0.08, fill_color="#0A1622", fill_opacity=0.95, stroke_color="#C3E88D", stroke_width=1.2
        ).move_to(np.array([5.04, 1.00, 0.0]))
        s1_txt = Text(
            "1) Priority Rule (D3 > D2 > D1 > D0)\nD2=1 blocks D1 via NOT+AND\nOutput = 1 0  (D2 Wins Cleanly!)",
            font="Consolas",
            font_size=8.8,
            color="#D9F7BE",
            line_spacing=1.22,
        ).move_to(s1_box.get_center())

        s2_box = RoundedRectangle(
            width=2.84, height=0.96, corner_radius=0.08, fill_color="#0A1622", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.2
        ).move_to(np.array([5.04, -0.14, 0.0]))
        s2_txt = Text(
            "2) Valid Bit V = D3+D2+D1+D0\n0000 -> V = 0  (No Input!)\n0001 -> 00, V = 1  (D0 Valid!)",
            font="Consolas",
            font_size=8.8,
            color="#B5F5EC",
            line_spacing=1.22,
        ).move_to(s2_box.get_center())

        vs_badge = Circle(radius=0.21, fill_color="#172445", fill_opacity=1.0, stroke_color="#FFD166", stroke_width=1.8).move_to(
            np.array([3.35, 0.62, 0.0])
        ).set_z_index(6)
        vs_txt = Text("VS", font="Consolas", font_size=11.0, color="#FFD166", weight=BOLD).move_to(vs_badge.get_center()).set_z_index(7)
        why_prob_grp = VGroup(prob_card, prob_hdr, prob_hdr_lbl, p1_box, p1_txt, p2_box, p2_txt)
        why_sol_grp = VGroup(sol_card, sol_hdr, sol_hdr_lbl, s1_box, s1_txt, s2_box, s2_txt)
        why_vs_grp = VGroup(vs_badge, vs_txt)

        # --- Right View 3 (Seg 2-4): 5-Gate 4-to-2 Priority Encoder Wire Diagram ---
        in_ys = [1.68, 1.04, 0.40, -0.38]  # D3, D2, D1, D0
        in_names = ["D3", "D2", "D1", "D0"]
        in_badges = [
            make_pin_badge(f"{nm}=0", "#8D9EC4", width=0.72, height=0.28, font_size=11.2).move_to(np.array([0.48, y, 0.0]))
            for nm, y in zip(in_names, in_ys)
        ]

        # Gates
        or_y1 = make_or_gate("OR\n(Y1)", color="#58C4DD", width=0.90, height=0.52, font_size=9.4).move_to(np.array([4.46, 1.56, 0.0]))
        or_y0 = make_or_gate("OR\n(Y0)", color="#58C4DD", width=0.90, height=0.52, font_size=9.4).move_to(np.array([4.46, 0.72, 0.0]))
        or_v = make_or_gate("OR\n(V)", color="#4ECDC4", width=0.90, height=0.56, font_size=9.4).move_to(np.array([4.46, -0.20, 0.0]))
        not_d2 = make_not_gate("#4ECDC4", scale=1.0).move_to(np.array([2.40, 1.04, 0.0])).set_z_index(5)
        and_gate = make_logic_gate("AND", color="#58C4DD", width=0.62, height=0.44, nand=False, font_size=9.8).move_to(
            np.array([3.26, 0.54, 0.0])
        ).set_z_index(5)
        not_lbl = Text("D2'=1", font="Consolas", font_size=9.2, color="#7CE0F7").move_to(np.array([2.80, 1.24, 0.0]))
        block_tag = Text("OPEN", font="Consolas", font_size=8.6, color="#8D9EC4").move_to(np.array([3.84, 0.24, 0.0]))

        or_in_x = 4.46 - 0.25  # 4.21 (cleanly under concave crescent stroke)
        or_out_x = 4.46 + 0.45  # 4.91

        out_ys = [1.56, 0.72, -0.20]
        out_names = ["Y1=0", "Y0=0", "V=0"]
        out_badges = [
            make_pin_badge(nm, "#8D9EC4", width=0.92, height=0.34, font_size=12.5).move_to(np.array([5.98, y, 0.0]))
            for nm, y in zip(out_names, out_ys)
        ]

        # Wire traces (z_index=2 under gates)
        w_d3_top = Line(np.array([0.84, 1.68, 0]), np.array([or_in_x, 1.68, 0]), color="#384973", stroke_width=2.3).set_z_index(2)
        w_d3_to_y0 = VMobject(color="#384973", stroke_width=2.1).set_points_as_corners([
            np.array([3.76, 1.68, 0]), np.array([3.76, 0.84, 0]), np.array([or_in_x, 0.84, 0])
        ]).set_z_index(2)
        w_d3_to_v = VMobject(color="#384973", stroke_width=2.1).set_points_as_corners([
            np.array([1.12, 1.68, 0]), np.array([1.12, -0.02, 0]), np.array([or_in_x, -0.02, 0])
        ]).set_z_index(2)

        w_d2_in = Line(np.array([0.84, 1.04, 0]), np.array([2.25, 1.04, 0]), color="#384973", stroke_width=2.3).set_z_index(2)
        w_d2_to_y1 = VMobject(color="#384973", stroke_width=2.1).set_points_as_corners([
            np.array([1.62, 1.04, 0]), np.array([1.62, 1.44, 0]), np.array([or_in_x, 1.44, 0])
        ]).set_z_index(2)
        w_d2_to_v = VMobject(color="#384973", stroke_width=2.1).set_points_as_corners([
            np.array([1.28, 1.04, 0]), np.array([1.28, -0.14, 0]), np.array([or_in_x, -0.14, 0])
        ]).set_z_index(2)
        w_d2bar = VMobject(color="#4ECDC4", stroke_width=2.2).set_points_as_corners([
            np.array([2.63, 1.04, 0]), np.array([2.84, 1.04, 0]), np.array([2.84, 0.66, 0]), np.array([2.95, 0.66, 0])
        ]).set_z_index(2)

        w_d1_in = Line(np.array([0.84, 0.40, 0]), np.array([2.95, 0.40, 0]), color="#384973", stroke_width=2.3).set_z_index(2)
        w_d1_to_v = VMobject(color="#384973", stroke_width=2.1).set_points_as_corners([
            np.array([1.44, 0.40, 0]), np.array([1.44, -0.26, 0]), np.array([or_in_x, -0.26, 0])
        ]).set_z_index(2)
        w_and_out = VMobject(color="#384973", stroke_width=2.2).set_points_as_corners([
            np.array([3.57, 0.54, 0]), np.array([3.92, 0.54, 0]), np.array([3.92, 0.60, 0]), np.array([or_in_x, 0.60, 0])
        ]).set_z_index(2)

        w_d0_to_v = Line(np.array([0.84, -0.38, 0]), np.array([or_in_x, -0.38, 0]), color="#384973", stroke_width=2.3).set_z_index(2)

        w_out_y1 = Line(np.array([or_out_x, 1.56, 0]), np.array([5.52, 1.56, 0]), color="#455B8F", stroke_width=2.7).set_z_index(2)
        w_out_y0 = Line(np.array([or_out_x, 0.72, 0]), np.array([5.52, 0.72, 0]), color="#455B8F", stroke_width=2.7).set_z_index(2)
        w_out_v = Line(np.array([or_out_x, -0.20, 0]), np.array([5.52, -0.20, 0]), color="#455B8F", stroke_width=2.7).set_z_index(2)

        # Junction dots at wire branches
        dots = VGroup(
            Dot(np.array([1.12, 1.68, 0]), radius=0.048, color="#7CE0F7").set_z_index(7),
            Dot(np.array([3.76, 1.68, 0]), radius=0.048, color="#7CE0F7").set_z_index(7),
            Dot(np.array([1.28, 1.04, 0]), radius=0.048, color="#7CE0F7").set_z_index(7),
            Dot(np.array([1.62, 1.04, 0]), radius=0.048, color="#7CE0F7").set_z_index(7),
            Dot(np.array([1.44, 0.40, 0]), radius=0.048, color="#7CE0F7").set_z_index(7),
        )

        all_wires = VGroup(
            w_d3_top, w_d3_to_y0, w_d3_to_v,
            w_d2_in, w_d2_to_y1, w_d2_to_v, w_d2bar,
            w_d1_in, w_d1_to_v, w_and_out,
            w_d0_to_v, w_out_y1, w_out_y0, w_out_v,
        )
        wire_diagram_grp = VGroup(
            all_wires, dots, *in_badges, or_y1, or_y0, or_v, not_d2, and_gate, not_lbl, block_tag, *out_badges
        )

        def set_circuit_state(d3: int, d2: int, d1: int, d0: int, tag_text: str, tag_col: str, col_main: str) -> None:
            """Compute exact Priority Encoder gate states and animate live signal colors."""
            vals = [d3, d2, d1, d0]
            d2_bar = 1 - d2
            and_val = d2_bar & d1
            y1_val = d3 | d2
            y0_val = d3 | and_val
            v_val = d3 | d2 | d1 | d0

            off_wire = "#384973"
            off_out = "#455B8F"
            off_pin = "#8D9EC4"
            d_cols = [col_main if v else off_wire for v in vals]

            anims = []
            # Input badges
            for idx, (nm, v) in enumerate(zip(in_names, vals)):
                pcol = col_main if v else off_pin
                anims.append(
                    Transform(
                        in_badges[idx],
                        make_pin_badge(f"{nm}={v}", pcol, width=0.72, height=0.28, font_size=11.2).move_to(in_badges[idx].get_center()),
                    )
                )

            # Input & intermediate wires
            anims.extend([
                w_d3_top.animate.set_color(d_cols[0]),
                w_d3_to_y0.animate.set_color(d_cols[0]),
                w_d3_to_v.animate.set_color(d_cols[0]),
                w_d2_in.animate.set_color(d_cols[1]),
                w_d2_to_y1.animate.set_color(d_cols[1]),
                w_d2_to_v.animate.set_color(d_cols[1]),
                w_d2bar.animate.set_color("#4ECDC4" if d2_bar else "#FF6B6B"),
                w_d1_in.animate.set_color(d_cols[2]),
                w_d1_to_v.animate.set_color(d_cols[2]),
                w_and_out.animate.set_color(col_main if and_val else ("#FF6B6B" if (d2 == 1 and d1 == 1) else off_wire)),
                w_d0_to_v.animate.set_color(d_cols[3]),
                w_out_y1.animate.set_color(col_main if y1_val else off_out),
                w_out_y0.animate.set_color(col_main if y0_val else off_out),
                w_out_v.animate.set_color("#4ECDC4" if v_val else off_out),
            ])

            # Labels & Output Badges
            anims.append(
                Transform(
                    not_lbl,
                    Text(f"D2'={d2_bar}", font="Consolas", font_size=9.2, color="#4ECDC4" if d2_bar else "#FF6B6B", weight=BOLD).move_to(
                        not_lbl.get_center()
                    ),
                )
            )
            anims.append(
                Transform(
                    block_tag,
                    Text(tag_text, font="Consolas", font_size=8.6, color=tag_col, weight=BOLD).move_to(block_tag.get_center()),
                )
            )
            out_specs = [("Y1", y1_val, col_main if y1_val else off_pin), ("Y0", y0_val, col_main if y0_val else off_pin), ("V", v_val, "#4ECDC4" if v_val else off_pin)]
            for o_idx, (onm, oval, ocol) in enumerate(out_specs):
                lbl_str = f"{onm}=X" if (v_val == 0 and onm != "V") else f"{onm}={oval}"
                anims.append(
                    Transform(
                        out_badges[o_idx],
                        make_pin_badge(lbl_str, ocol, width=0.92, height=0.34, font_size=12.5).move_to(out_badges[o_idx].get_center()),
                    )
                )
            self.play(*anims, run_time=0.95)

        # === SEGMENT 1: Intro & Priority Ranking Overview ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], rule_pill, rule_txt, penc_tbl, penc_block, left_foot, left_foot_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            run_time=1.0,
        )
        self.play(
            LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in tier_rows], lag_ratio=0.14),
            LaggedStart(*[GrowArrow(a) for a in tier_arrows], lag_ratio=0.14),
            FadeIn(VGroup(sel_box, sel_lbl)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=2.3,
        )
        self.play(Indicate(tier_rows[0], color="#FF6B6B"), Indicate(sel_box, color="#4ECDC4"), run_time=1.2)
        ui["wait_until"](t_end)

        # === SEGMENT 1B: Why Priority Encoder is Required (Normal vs Priority) ===
        t0, t_end = ui["start_voice"]("seg_01b_why_priority")
        ui["set_status"]("Why Priority Encoder? Fixing Normal Encoder Problems", color="#FFD166")
        self.play(
            FadeOut(intro_concept_grp, shift=UP * 0.12),
            Transform(
                ui["right_hdr_lbl"],
                Text("Why Priority Encoder? (Normal Encoder Fails)", font_size=14, color="#FFD166", weight=BOLD)
                .move_to(ui["right_hdr"].get_center())
                .set_z_index(2),
            ),
            run_time=0.75,
        )
        self.play(FadeIn(why_prob_grp), FadeIn(why_vs_grp), FadeIn(why_sol_grp), run_time=1.1)
        ui["set_mode_vars"]("Normal Encoder fails when 2+ inputs = 1 OR all inputs = 0!", "#FF6B6B", "Collision: D2=1 & D1=1 -> 11?   |   All-0 -> 00?")
        ui["set_trace"]("Normal Encoder cannot resolve collisions or 0000 vs D0=1!", color="#FF6B6B")

        ui["wait_until"](t0 + 7.2)
        self.play(Indicate(p1_box, color="#FF6B6B"), run_time=1.2)

        ui["wait_until"](t0 + 15.0)
        self.play(Indicate(p2_box, color="#FFB86C"), run_time=1.2)

        ui["wait_until"](t0 + 21.8)
        ui["set_mode_vars"]("Priority Encoder picks highest input + adds Valid bit V!", "#4ECDC4", "Fix 1: D2 blocks D1 -> 10   |   Fix 2: Valid bit V = 0/1")
        ui["set_trace"]("Priority Order + Valid bit V solves BOTH problems cleanly!", color="#4ECDC4")
        self.play(Indicate(s1_box, color="#C3E88D"), Indicate(s2_box, color="#4ECDC4"), run_time=1.3)
        ui["wait_until"](t_end)

        # === SEGMENT 2: 4-to-2 Wire Diagram -> 0000 (V=0), D0=1 (00, V=1), D1=1 (01, V=1) ===
        t0, t_end = ui["start_voice"]("seg_02_allzero_d0_d1")
        ui["set_status"]("4-to-2 Priority Encoder Wire Diagram: V, D0 & D1", color="#7CE0F7")
        self.play(
            FadeOut(VGroup(why_prob_grp, why_vs_grp, why_sol_grp)),
            Transform(
                ui["right_hdr_lbl"],
                Text("4-to-2 Priority Encoder — Gate-Level Wire Diagram", font_size=14, color="#9FB3E8", weight=BOLD)
                .move_to(ui["right_hdr"].get_center())
                .set_z_index(2),
            ),
            FadeIn(wire_diagram_grp),
            run_time=1.0,
        )

        # Case 1: All zeros -> X X, V=0
        row_hl = make_table_row_hl(LEFT_X, row_ys[0], color="#FFB86C", height=0.33)
        self.play(Create(row_hl), run_time=0.4)
        set_circuit_state(0, 0, 0, 0, "IDLE", "#8D9EC4", "#7CE0F7")
        ui["set_mode_vars"]("All Inputs = 0000  ->  V = 0 (No Valid Input Present!)", "#FFB86C", "D3..D0 = 0000   |   Y1 Y0 = X X,  V = 0")
        ui["set_trace"]("V = D3+D2+D1+D0 = 0 distinguishes 0000 from D0 = 1!", color="#FFB86C")
        ui["wait_until"](t0 + 9.5)

        # Case 2: D0 = 1 -> 0 0, V=1
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[1], color="#7CE0F7", height=0.33)), run_time=0.35)
        set_circuit_state(0, 0, 0, 1, "OPEN", "#8D9EC4", "#7CE0F7")
        ui["set_mode_vars"]("D0 = 1 lights ONLY OR(V)  ->  Y1 Y0 = 0 0,  V = 1!", "#7CE0F7", "D3..D0 = 0001   |   Y1=0, Y0=0, V=1 (Valid!)")
        ui["set_trace"]("D0 = 1 gives binary 00 with Valid bit V = 1!", color="#7CE0F7")
        ui["wait_until"](t0 + 16.5)

        # Case 3: D1 = 1 (D0 = 1 ignored) -> 0 1, V=1
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[2], color="#C3E88D", height=0.33)), run_time=0.35)
        set_circuit_state(0, 0, 1, 1, "PASS", "#C3E88D", "#C3E88D")
        ui["set_mode_vars"]("D1 = 1 passes AND gate (since D2'=1) -> Y1 Y0 = 0 1, V=1!", "#C3E88D", "D3..D0 = 001X   |   D1 overrides D0 -> 0 1 (V=1)")
        ui["set_trace"]("D2=0 keeps AND gate open so D1 passes to Y0!", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: D2=1 & D1=1 (NOT+AND Blocking!) & D3=1 Highest Priority ===
        t0, t_end = ui["start_voice"]("seg_03_d2_blocks_d1_d3")
        ui["set_status"]("Collision Resolved: D2 Blocks D1 via NOT+AND Gate!", color="#FFD166")

        # Case 4: D2=1, D1=1 -> NOT gate makes D2'=0 blocking D1 -> Y1=1, Y0=0, V=1
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[3], color="#FFD166", height=0.33)), run_time=0.35)
        set_circuit_state(0, 1, 1, 0, "BLOCKED!", "#FF6B6B", "#FFD166")
        ui["set_mode_vars"]("D2=1 -> NOT makes D2'=0 -> AND blocks D1! Output = 1 0!", "#FFD166", "D2=1 & D1=1   |   Y1=1, Y0=0 (D2 Wins!), V=1")
        ui["set_trace"]("D2' = 0 blocks D1 at the AND gate so Y0 stays 0!", color="#FF6B6B")
        self.play(Indicate(not_d2, color="#FF6B6B"), Indicate(and_gate, color="#FF6B6B"), Indicate(block_tag, color="#FF6B6B"), run_time=1.35)
        ui["wait_until"](t0 + 13.5)

        # Case 5: D3 = 1 overrides everything -> Y1=1, Y0=1, V=1
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[4], color="#4ECDC4", height=0.33)), run_time=0.35)
        set_circuit_state(1, 1, 1, 1, "D3 WINS!", "#4ECDC4", "#4ECDC4")
        ui["set_mode_vars"]("D3 = 1 feeds BOTH OR(Y1) & OR(Y0) directly -> 1 1, V=1!", "#4ECDC4", "D3=1 (D2,D1,D0=X)   |   Y1=1, Y0=1, V=1")
        ui["set_trace"]("D3 has highest priority -> Output is always 11, V=1!", color="#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Applications & Closing ===
        t0, t_end = ui["start_voice"]("seg_04_summary")
        ui["set_status"]("Real-World Uses: Interrupts, Keyboard Matrix & Flash ADC", color=GREEN_C)
        ui["set_mode_vars"]("Used in CPU IRQ Priority, Keyboard Matrix & Flash ADC", GREEN_C, "Priority: D3 > D2 > D1 > D0   |   Valid Bit V = 1")
        ui["set_trace"]("Learn more at www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 9.2)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "08_priority_encoder_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        PriorityEncoderBengali().render()
