"""Bengali tutorial (4K): Clocked SR Flip-Flop (Adding Clock to NAND SR Latch)."""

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
    "seg_01_why_clock",
    "seg_02_clk_zero",
    "seg_03_active_states",
    "seg_04_invalid_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_why_clock": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.03),
        ("আগের ভিডিও-তে দেখেছি basic Latch-এ Clock না থাকায়", 2.03, 6.30),
        ("সামান্য noise-এও output বদলে যায়।", 6.30, 8.98),
        ("তাই আজ দুটি steering NAND gate ও Clock যোগ করে", 8.98, 13.12),
        ("তৈরি করবো Active-High Clocked SR Flip-Flop!", 13.12, 16.872),
    ],
    "seg_02_clk_zero": [
        ("wire diagram দেখুন:", 0.00, 3.17),
        ("S ও R-এর সামনে G1 ও G2 দুটি NAND gate যোগ হয়েছে,", 3.17, 7.29),
        ("যাদের সাথে Clock wire যুক্ত।", 7.29, 9.76),
        ("যখন Clock = 0 থাকে, তখন S বা R যাই হোক না কেন,", 9.76, 14.93),
        ("G1 ও G2-এর output সবসময় 1 থাকে—", 14.93, 17.71),
        ("ফলে পেছনের Latch Hold state-এ সম্পূর্ণ লক থাকে।", 17.71, 22.800),
    ],
    "seg_03_active_states": [
        ("এবার Clock = 1 হলে circuit-টি active হয়!", 0.00, 3.25),
        ("S = 1, R = 0 দিলে G1 output দেয় 0 ও Q হয় 1—এটাই Set state!", 3.25, 9.25),
        ("উল্টোভাবে S = 0, R = 1 দিলে G2 output দেয় 0,", 9.25, 13.16),
        ("ফলে Q হয় 0 ও Q-bar হয় 1—এটাই Reset state।", 13.16, 17.80),
        ("আর দুটিই 0 দিলে আগের সংরক্ষিত bit Hold করে।", 17.80, 22.392),
    ],
    "seg_04_invalid_summary": [
        ("কিন্তু সাবধান! Clock = 1 অবস্থায় S = 1, R = 1 হলে", 0.00, 3.93),
        ("G1 ও G2 দুটিই পেছনের Latch-এ 0 পাঠায়।", 3.93, 7.43),
        ("ফলে Q ও Q-bar দুটিই 1 হয়—এটাই Invalid state!", 7.43, 10.85),
        ("এই সমস্যা সমাধানেই পরের ভিডিও-তে দেখবো JK Flip-Flop।", 10.85, 14.30),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 14.30, 19.95),
        ("ধন্যবাদ!", 19.95, 21.144),
    ],
}

CLK_SR_ROWS = [
    ("CLK", "S", "R", "Q(t+1)  State"),
    ("0", "X", "X", "Q(t)    HOLD (CLK=0 Lock)"),
    ("1", "0", "0", "Q(t)    HOLD (Memory)"),
    ("1", "0", "1", "0       RESET"),
    ("1", "1", "0", "1       SET"),
    ("1", "1", "1", "1 / 1   INVALID (Race!)"),
]


class SRFlipFlopClockNandBengali(Scene):
    """4K Bengali tutorial showing Clock addition to convert NAND SR Latch to SR Flip-Flop."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "03_sr_flipflop_clock_nand_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "SR Flip-Flop (Adding Clock, NAND)",
            "From Unclocked Latch to Clock-Controlled 4-NAND SR Flip-Flop",
            "Clocked SR Flip-Flop — Truth Table & Symbol",
            "4-NAND Wire Diagram: Steering (G1, G2) + Latch (G3, G4)",
            "Steering NANDs G1, G2 convert Active-Low Latch to Active-High",
            "CLK = 0   |   S = 1, R = 0   ->   G1=1, G2=1 (HOLD!)",
            "Adding Clock prevents unwanted noise changes!",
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
        ).move_to(np.array([LEFT_X, 1.82, 0.0]))
        rule_txt = Text(
            "Clock Gate Control: CLK = 0 locks G1 & G2 outputs at 1\nCLK = 1 enables S, R (Active-High Inputs!)",
            font="Consolas",
            font_size=11.0,
            color="#7CE0F7",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())

        sr_tbl, row_ys = make_table_group(CLK_SR_ROWS, LEFT_X, 1.18, row_step=0.41, font_size=12.0)
        mini_block = make_mini_block_diagram("S", "R", has_clk=True, accent="#FFD166", caption="Clocked\nBlock").move_to(
            np.array([LEFT_X - 2.02, -1.94, 0.0])
        )
        left_foot = RoundedRectangle(
            width=3.84,
            height=1.14,
            corner_radius=0.10,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.3,
        ).move_to(np.array([LEFT_X + 0.94, -1.94, 0.0]))
        left_foot_txt = Text(
            "• G1, G2 invert inputs -> Active-High S, R\n• CLK=0 disables inputs (Hold Latch)\n• CLK=1 with S=1, R=1 still Invalid",
            font_size=12.2,
            color="#D2D8EE",
            line_spacing=1.20,
        ).move_to(left_foot.get_center())

        # Right Panel: 4-NAND Wire Diagram
        pin_x, out_x = 0.46, 6.08
        g1 = make_logic_gate("G1", color="#FFD166", nand=True).move_to(np.array([2.02, 1.46, 0.0]))
        g2 = make_logic_gate("G2", color="#FFD166", nand=True).move_to(np.array([2.02, -0.02, 0.0]))
        g3 = make_logic_gate("G3", color="#4ECDC4", nand=True).move_to(np.array([4.30, 1.36, 0.0]))
        g4 = make_logic_gate("G4", color="#4ECDC4", nand=True).move_to(np.array([4.30, 0.08, 0.0]))

        g1_l, g1_r = 2.02 - 0.36, 2.02 + 0.48
        g2_l, g2_r = 2.02 - 0.36, 2.02 + 0.48
        g3_l, g3_r = 4.30 - 0.36, 4.30 + 0.48
        g4_l, g4_r = 4.30 - 0.36, 4.30 + 0.48

        pin_s = make_pin_badge("S = 1", "#C3E88D").move_to(np.array([pin_x, 1.56, 0.0]))
        pin_c = make_pin_badge("CLK=0", "#8D9EC4").move_to(np.array([pin_x, 0.72, 0.0]))
        pin_r = make_pin_badge("R = 0", "#8D9EC4").move_to(np.array([pin_x, -0.12, 0.0]))
        pin_q = make_pin_badge("Q = 0", "#7CE0F7", width=0.92, height=0.38).move_to(np.array([out_x, 1.36, 0.0]))
        pin_qb = make_pin_badge("Q'= 1", "#C3E88D", width=0.92, height=0.38).move_to(np.array([out_x, 0.08, 0.0]))

        wire_s = Line(np.array([pin_x + 0.39, 1.56, 0]), np.array([g1_l, 1.56, 0]), color="#C3E88D", stroke_width=2.8)
        wire_r = Line(np.array([pin_x + 0.39, -0.12, 0]), np.array([g2_l, -0.12, 0]), color="#455B8F", stroke_width=2.8)
        clk_split = VMobject(color="#8D9EC4", stroke_width=2.8)
        clk_split.set_points_as_corners(
            [
                np.array([g1_l, 1.36, 0]),
                np.array([1.40, 1.36, 0]),
                np.array([1.40, 0.08, 0]),
                np.array([g2_l, 0.08, 0]),
            ]
        )
        wire_c = Line(np.array([pin_x + 0.39, 0.72, 0]), np.array([1.40, 0.72, 0]), color="#8D9EC4", stroke_width=2.8)
        clk_dot = Dot(np.array([1.40, 0.72, 0]), radius=0.055, color="#8D9EC4").set_z_index(7)

        wire_g1_g3 = Line(np.array([g1_r, 1.46, 0]), np.array([g3_l, 1.46, 0]), color="#8D9EC4", stroke_width=2.8)
        wire_g2_g4 = Line(np.array([g2_r, -0.02, 0]), np.array([g4_l, -0.02, 0]), color="#8D9EC4", stroke_width=2.8)
        lbl_sp = Text("1", font="Consolas", font_size=11, color="#8D9EC4", weight=BOLD).move_to(np.array([3.12, 1.62, 0]))
        lbl_rp = Text("1", font="Consolas", font_size=11, color="#8D9EC4", weight=BOLD).move_to(np.array([3.12, -0.18, 0]))

        fb_q_to_g4 = VMobject(color="#7CE0F7", stroke_width=2.5)
        fb_q_to_g4.set_points_as_corners(
            [
                np.array([5.04, 1.36, 0]),
                np.array([5.04, 0.96, 0]),
                np.array([3.56, 0.48, 0]),
                np.array([3.56, 0.20, 0]),
                np.array([g4_l, 0.20, 0]),
            ]
        )
        fb_qb_to_g3 = VMobject(color="#C3E88D", stroke_width=2.5)
        fb_qb_to_g3.set_points_as_corners(
            [
                np.array([5.04, 0.08, 0]),
                np.array([5.04, 0.48, 0]),
                np.array([3.56, 0.96, 0]),
                np.array([3.56, 1.24, 0]),
                np.array([g3_l, 1.24, 0]),
            ]
        )
        dot_q = Dot(np.array([5.04, 1.36, 0]), radius=0.055, color="#7CE0F7").set_z_index(7)
        dot_qb = Dot(np.array([5.04, 0.08, 0]), radius=0.055, color="#C3E88D").set_z_index(7)
        wire_q = Line(np.array([g3_r, 1.36, 0]), np.array([out_x - 0.46, 1.36, 0]), color="#7CE0F7", stroke_width=2.8)
        wire_qb = Line(np.array([g4_r, 0.08, 0]), np.array([out_x - 0.46, 0.08, 0]), color="#C3E88D", stroke_width=2.8)

        def set_clk_sr(
            c_lbl: str,
            c_col: str,
            s_lbl: str,
            s_col: str,
            r_lbl: str,
            r_col: str,
            sp_str: str,
            sp_col: str,
            rp_str: str,
            rp_col: str,
            q_lbl: str,
            q_col: str,
            qb_lbl: str,
            qb_col: str,
        ) -> None:
            self.play(
                Transform(pin_c, make_pin_badge(c_lbl, c_col).move_to(pin_c.get_center())),
                Transform(pin_s, make_pin_badge(s_lbl, s_col).move_to(pin_s.get_center())),
                Transform(pin_r, make_pin_badge(r_lbl, r_col).move_to(pin_r.get_center())),
                Transform(pin_q, make_pin_badge(q_lbl, q_col, width=0.92, height=0.38).move_to(pin_q.get_center())),
                Transform(pin_qb, make_pin_badge(qb_lbl, qb_col, width=0.92, height=0.38).move_to(pin_qb.get_center())),
                Transform(lbl_sp, Text(sp_str, font="Consolas", font_size=11, color=sp_col, weight=BOLD).move_to(lbl_sp.get_center())),
                Transform(lbl_rp, Text(rp_str, font="Consolas", font_size=11, color=rp_col, weight=BOLD).move_to(lbl_rp.get_center())),
                wire_c.animate.set_color(c_col),
                clk_split.animate.set_color(c_col),
                clk_dot.animate.set_color(c_col),
                wire_s.animate.set_color(s_col),
                wire_r.animate.set_color(r_col),
                wire_g1_g3.animate.set_color(sp_col),
                wire_g2_g4.animate.set_color(rp_col),
                wire_q.animate.set_color(q_col),
                wire_qb.animate.set_color(qb_col),
                fb_q_to_g4.animate.set_color(q_col),
                fb_qb_to_g3.animate.set_color(qb_col),
                dot_q.animate.set_color(q_col),
                dot_qb.animate.set_color(qb_col),
                run_time=0.95,
            )

        # --- Segment 1: Why Add Clock? ---
        t0, t_end = ui["start_voice"]("seg_01_why_clock")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(ui["left_card"]),
            FadeIn(ui["left_hdr"]),
            FadeIn(ui["left_hdr_lbl"]),
            FadeIn(rule_pill),
            FadeIn(rule_txt),
            FadeIn(sr_tbl),
            FadeIn(mini_block),
            FadeIn(left_foot),
            FadeIn(left_foot_txt),
            FadeIn(ui["right_card"]),
            FadeIn(ui["right_hdr"]),
            FadeIn(ui["right_hdr_lbl"]),
            run_time=1.0,
        )
        self.play(
            FadeIn(VGroup(g1, g2, g3, g4, pin_s, pin_c, pin_r, pin_q, pin_qb, clk_dot, dot_q, dot_qb, lbl_sp, lbl_rp)),
            Create(wire_s),
            Create(wire_c),
            Create(clk_split),
            Create(wire_r),
            Create(wire_g1_g3),
            Create(wire_g2_g4),
            Create(fb_q_to_g4),
            Create(fb_qb_to_g3),
            Create(wire_q),
            Create(wire_qb),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.8,
        )
        ui["wait_until"](t0 + 10.5)
        self.play(Indicate(g1, color="#FFD166"), Indicate(g2, color="#FFD166"), Indicate(pin_c, color="#FFD166"), run_time=1.1)
        ui["wait_until"](t_end)

        # --- Segment 2: CLK = 0 Locks Latch ---
        t0, t_end = ui["start_voice"]("seg_02_clk_zero")
        ui["set_status"]("CLK = 0: Steering Gates G1, G2 Lock Out Changes", color="#8D9EC4")
        row_hl = make_table_row_hl(LEFT_X, row_ys[0], color="#8D9EC4", height=0.38)
        self.play(Create(row_hl), run_time=0.45)
        self.play(Indicate(wire_g1_g3, color="#8D9EC4"), Indicate(wire_g2_g4, color="#8D9EC4"), run_time=1.0)
        ui["set_mode_vars"]("CLK = 0: Both G1=1 & G2=1 -> Latch stays HOLD!", "#8D9EC4", "CLK = 0   |   S = 1, R = 0   ->   Q locked at 0!")
        ui["set_trace"]("CLK = 0 disables G1 & G2: Noise cannot flip Q!", color="#8D9EC4")
        ui["wait_until"](t_end)

        # --- Segment 3: CLK = 1 Enables Set, Reset, Hold ---
        t0, t_end = ui["start_voice"]("seg_03_active_states")
        ui["set_status"]("CLK = 1: SET (1,0), RESET (0,1) & HOLD (0,0)", color="#C3E88D")
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[3], color="#C3E88D", height=0.38)), run_time=0.4)
        set_clk_sr("CLK=1", "#FFD166", "S = 1", "#C3E88D", "R = 0", "#455B8F", "0", "#C3E88D", "1", "#8D9EC4", "Q = 1", "#C3E88D", "Q'= 0", "#7C8DB8")
        ui["set_mode_vars"]("CLK = 1, S = 1, R = 0 -> G1 sends 0 -> SET Q = 1", "#C3E88D", "CLK = 1   |   S = 1, R = 0   ->   Q = 1, Q' = 0")
        ui["set_trace"]("SET (CLK=1, S=1, R=0): Q becomes 1!", color="#C3E88D")
        ui["wait_until"](t0 + 8.5)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[2], color="#7CE0F7", height=0.38)), run_time=0.4)
        set_clk_sr("CLK=1", "#FFD166", "S = 0", "#455B8F", "R = 1", "#7CE0F7", "1", "#8D9EC4", "0", "#7CE0F7", "Q = 0", "#7CE0F7", "Q'= 1", "#C3E88D")
        ui["set_mode_vars"]("CLK = 1, S = 0, R = 1 -> G2 sends 0 -> RESET Q = 0", "#7CE0F7", "CLK = 1   |   S = 0, R = 1   ->   Q = 0, Q' = 1")
        ui["set_trace"]("RESET (CLK=1, S=0, R=1): Q becomes 0!", color="#7CE0F7")
        ui["wait_until"](t0 + 15.2)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[1], color="#4ECDC4", height=0.38)), run_time=0.4)
        set_clk_sr("CLK=1", "#FFD166", "S = 0", "#455B8F", "R = 0", "#455B8F", "1", "#8D9EC4", "1", "#8D9EC4", "Q = 0", "#4ECDC4", "Q'= 1", "#C3E88D")
        ui["set_mode_vars"]("CLK = 1, S = 0, R = 0 -> HOLD previous Q", "#4ECDC4", "CLK = 1   |   S = 0, R = 0   ->   Q = Hold!")
        ui["wait_until"](t_end)

        # --- Segment 4: Invalid (1, 1) & Bridge to JK ---
        t0, t_end = ui["start_voice"]("seg_04_invalid_summary")
        ui["set_status"]("Problem Left: CLK = 1 with S = 1, R = 1 -> INVALID!", color="#FF6B6B")
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[4], color="#FF6B6B", height=0.38)), run_time=0.4)
        set_clk_sr("CLK=1", "#FFD166", "S = 1", "#FF6B6B", "R = 1", "#FF6B6B", "0", "#FF6B6B", "0", "#FF6B6B", "Q = 1!", "#FF6B6B", "Q'= 1!", "#FF6B6B")
        self.play(Indicate(g1, color="#FF6B6B"), Indicate(g2, color="#FF6B6B"), Indicate(g3, color="#FF6B6B"), Indicate(g4, color="#FF6B6B"), run_time=1.0)
        ui["set_mode_vars"]("INVALID State: G1=0 & G2=0 forces Q = Q' = 1!", "#FF6B6B", "CLK = 1   |   S = 1, R = 1   ->   INVALID (Race!)")
        ui["set_trace"]("Next Video: JK Flip-Flop solves S=1, R=1!", color=GREEN_C)
        ui["wait_until"](t0 + 13.5)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "03_sr_flipflop_clock_nand_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        SRFlipFlopClockNandBengali().render()
