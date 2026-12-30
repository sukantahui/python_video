"""Bengali tutorial (4K): Master-Slave JK Flip-Flop Wire Diagram Solving Race-Around."""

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
    make_not_gate,
    make_pin_badge,
    make_table_group,
    make_table_row_hl,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_master_phase",
    "seg_03_slave_phase",
    "seg_04_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.18),
        ("Race-Around condition চিরতরে দূর করার সেরা উপায় হলো", 2.18, 8.89),
        ("Master-Slave JK Flip-Flop!", 8.89, 10.74),
        ("এখানে দুটি Flip-Flop একসাথে series-এ জোড়া থাকে:", 10.74, 14.07),
        ("প্রথমটি Master ও দ্বিতীয়টি Slave,", 14.07, 15.63),
        ("আর মাঝখানে থাকে একটি Clock Inverter NOT gate।", 15.63, 19.392),
    ],
    "seg_02_master_phase": [
        ("দেখুন, Master-এর Clock সরাসরি যুক্ত,", 0.00, 3.20),
        ("কিন্তু Slave-এর Clock একটি NOT gate হয়ে উল্টে যায়।", 3.20, 7.01),
        ("যখন Clock = 1 হয়,", 7.01, 9.48),
        ("তখন Master active হয়ে J ও K অনুযায়ী নতুন মান গ্রহণ করে।", 9.48, 13.52),
        ("কিন্তু NOT gate-এর কারণে Slave-এর Clock হয় 0,", 13.52, 16.96),
        ("তাই Slave লক থাকে এবং outer feedback-ও বদলায় না!", 16.96, 21.552),
    ],
    "seg_03_slave_phase": [
        ("এবার Clock যখন 1 থেকে 0-তে নামে তখন ঠিক উল্টো হয়:", 0.00, 4.33),
        ("Master-এর Clock 0 হওয়ায় Master লক হয়ে যায়।", 4.33, 7.81),
        ("আর Inverter-এ Slave Clock 1 হয়ে Master-এর মান Q-তে পাঠায়!", 7.81, 14.06),
        ("ফলে পুরো Clock cycle-এ output কেবল একবারই toggle হয়—", 14.06, 18.24),
        ("Race-Around সম্পূর্ণ দূর হয়!", 18.24, 20.448),
    ],
    "seg_04_summary": [
        ("তাহলে Master-Slave configuration Negative Edge-এর মতো কাজ করে", 0.00, 4.85),
        ("ও প্রতি Clock cycle-এ একটি নির্ভুল transition দেয়।", 4.85, 9.76),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 9.76, 16.44),
        ("ধন্যবাদ!", 16.44, 17.736),
    ],
}

MS_ROWS = [
    ("CLK", "Master", "Slave", "Action / Output"),
    ("1 (High)", "ACTIVE", "LOCKED", "Master reads J, K -> Y"),
    ("1 (High)", "ACTIVE", "LOCKED", "Q fixed -> NO Race!"),
    ("0 (Low)", "LOCKED", "ACTIVE", "Slave copies Y -> Q (1x)"),
    ("Full Cycle", "1->0", "Toggle", "Exact 1 Toggle / CLK!"),
]


class MasterSlaveJKBengali(Scene):
    """4K Bengali tutorial on the 9-gate Master-Slave JK Flip-Flop wire diagram."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "06_master_slave_jk_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Master-Slave JK Flip-Flop",
            "Master + Clock Inverter + Slave = Zero Race-Around!",
            "Master-Slave Operation Table & Symbol",
            "Complete 9-Gate Wire Diagram (Master G1-G4 + NOT + Slave G5-G8)",
            "Cascaded Stages: Master active on CLK=1, Slave on CLK=0",
            "J = 1, K = 1   |   CLK = --   ->   Y = 0, Q = 0",
            "Clock Inverter ensures Master & Slave NEVER run together!",
            SEGMENT_CUES,
            clip_map,
        )

        rule_pill = RoundedRectangle(
            width=5.78, height=0.54, corner_radius=0.09, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([LEFT_X, 1.82, 0.0]))
        rule_txt = Text(
            "NOT gate splits CLK into two non-overlapping phases:\nCLK=1: Master ACTIVE, Slave LOCKED | CLK=0: Slave ACTIVE",
            font="Consolas",
            font_size=10.0,
            color="#7CE0F7",
            line_spacing=1.18,
        ).move_to(rule_pill.get_center())

        ms_tbl, row_ys = make_table_group(
            MS_ROWS, LEFT_X, 1.18, col_offsets=[-2.12, -1.08, -0.15, 1.48], row_step=0.43, font_size=11.4
        )
        mini_block = make_mini_block_diagram("J", "K", has_clk=True, neg_clk=True, accent="#4ECDC4", caption="MSJK\nSymbol").move_to(
            np.array([LEFT_X - 2.02, -1.94, 0.0])
        )
        left_foot = RoundedRectangle(
            width=3.84, height=1.14, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.92, stroke_color="#3D4C7A", stroke_width=1.3
        ).move_to(np.array([LEFT_X + 0.94, -1.94, 0.0]))
        left_foot_txt = Text(
            "• Total Gates: 8 NANDs + 1 NOT Inverter\n• Y captures J,K during CLK=1\n• Q updates ONCE when CLK falls 1->0!",
            font_size=11.8,
            color="#D2D8EE",
            line_spacing=1.20,
        ).move_to(left_foot.get_center())

        # Right Panel: Complete 9-Gate Master-Slave Wire Diagram (x in [-0.05, 6.75])
        master_box = RoundedRectangle(
            width=2.04, height=1.74, corner_radius=0.10, fill_color="#101B33", fill_opacity=0.45, stroke_color="#FFD166", stroke_width=1.4
        ).move_to(np.array([1.96, 0.92, 0.0]))
        slave_box = RoundedRectangle(
            width=2.04, height=1.74, corner_radius=0.10, fill_color="#0D2230", fill_opacity=0.45, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([4.32, 0.92, 0.0]))
        m_tag = Text("MASTER", font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(np.array([1.96, 1.66, 0.0]))
        s_tag = Text("SLAVE", font="Consolas", font_size=10.5, color="#4ECDC4", weight=BOLD).move_to(np.array([4.32, 1.66, 0.0]))

        # Master 4 NAND gates (w=0.46, h=0.34, bubble tip +0.31)
        mg1 = make_logic_gate("G1", color="#FFD166", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([1.36, 1.32, 0]))
        mg2 = make_logic_gate("G2", color="#FFD166", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([1.36, 0.54, 0]))
        mg3 = make_logic_gate("G3", color="#FFD166", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([2.50, 1.24, 0]))
        mg4 = make_logic_gate("G4", color="#FFD166", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([2.50, 0.62, 0]))

        # Slave 4 NAND gates
        sg5 = make_logic_gate("G5", color="#4ECDC4", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([3.72, 1.30, 0]))
        sg6 = make_logic_gate("G6", color="#4ECDC4", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([3.72, 0.56, 0]))
        sg7 = make_logic_gate("G7", color="#4ECDC4", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([4.86, 1.24, 0]))
        sg8 = make_logic_gate("G8", color="#4ECDC4", width=0.46, height=0.34, nand=True, font_size=9.0).move_to(np.array([4.86, 0.62, 0]))

        # Input & Output Pins
        pin_j = make_pin_badge("J=1", "#FFD166", width=0.66, height=0.28, font_size=11.5).move_to(np.array([0.34, 1.40, 0]))
        pin_k = make_pin_badge("K=1", "#FFD166", width=0.66, height=0.28, font_size=11.5).move_to(np.array([0.34, 0.46, 0]))
        pin_clk = make_pin_badge("CLK=0", "#8D9EC4", width=0.72, height=0.28, font_size=11.0).move_to(np.array([0.34, -0.14, 0]))
        pin_q = make_pin_badge("Q=0", "#7CE0F7", width=0.74, height=0.34, font_size=12.0).move_to(np.array([6.24, 1.24, 0]))
        pin_qb = make_pin_badge("Q'=1", "#C3E88D", width=0.74, height=0.34, font_size=12.0).move_to(np.array([6.24, 0.62, 0]))

        # Wires inside Master & Slave + Intermediate Y, Y'
        w_j = Line(np.array([0.67, 1.40, 0]), np.array([1.13, 1.40, 0]), color="#FFD166", stroke_width=2.2)
        w_k = Line(np.array([0.67, 0.46, 0]), np.array([1.13, 0.46, 0]), color="#FFD166", stroke_width=2.2)
        w_m13 = Line(np.array([1.67, 1.32, 0]), np.array([2.27, 1.32, 0]), color="#58C4DD", stroke_width=2.2)
        w_m24 = Line(np.array([1.67, 0.54, 0]), np.array([2.27, 0.54, 0]), color="#58C4DD", stroke_width=2.2)
        w_y = Line(np.array([2.81, 1.24, 0]), np.array([3.49, 1.38, 0]), color="#7CE0F7", stroke_width=2.4)
        w_yb = Line(np.array([2.81, 0.62, 0]), np.array([3.49, 0.48, 0]), color="#8D9EC4", stroke_width=2.4)
        lbl_y = Text("Y=0", font="Consolas", font_size=10, color="#7CE0F7", weight=BOLD).move_to(np.array([3.14, 1.44, 0]))

        w_s57 = Line(np.array([4.03, 1.30, 0]), np.array([4.63, 1.30, 0]), color="#58C4DD", stroke_width=2.2)
        w_s68 = Line(np.array([4.03, 0.56, 0]), np.array([4.63, 0.56, 0]), color="#58C4DD", stroke_width=2.2)
        w_q = Line(np.array([5.17, 1.24, 0]), np.array([5.87, 1.24, 0]), color="#7CE0F7", stroke_width=2.4)
        w_qb = Line(np.array([5.17, 0.62, 0]), np.array([5.87, 0.62, 0]), color="#C3E88D", stroke_width=2.4)

        # Master & Slave Internal Cross Feedbacks
        m_fb1 = Line(np.array([2.90, 1.24, 0]), np.array([2.27, 0.70, 0]), color="#7CE0F7", stroke_width=1.8)
        m_fb2 = Line(np.array([2.90, 0.62, 0]), np.array([2.27, 1.16, 0]), color="#8D9EC4", stroke_width=1.8)
        s_fb1 = Line(np.array([5.26, 1.24, 0]), np.array([4.63, 0.70, 0]), color="#7CE0F7", stroke_width=1.8)
        s_fb2 = Line(np.array([5.26, 0.62, 0]), np.array([4.63, 1.16, 0]), color="#C3E88D", stroke_width=1.8)

        # Clock Wire + Master Branch + Clock Inverter (NOT) -> Slave Branch
        clk_not = make_not_gate(color="#FF8A8A", scale=0.88).move_to(np.array([2.80, -0.14, 0.0]))
        w_clk_main = Line(np.array([0.70, -0.14, 0]), np.array([2.66, -0.14, 0]), color="#8D9EC4", stroke_width=2.4)
        w_clk_master = VMobject(color="#8D9EC4", stroke_width=2.2)
        w_clk_master.set_points_as_corners([np.array([0.98, -0.14, 0]), np.array([0.98, 1.22, 0]), np.array([1.13, 1.22, 0])])
        w_clk_master_b = Line(np.array([0.98, 0.64, 0]), np.array([1.13, 0.64, 0]), color="#8D9EC4", stroke_width=2.2)
        w_clk_inv = VMobject(color="#4ECDC4", stroke_width=2.4)
        w_clk_inv.set_points_as_corners([np.array([3.00, -0.14, 0]), np.array([3.32, -0.14, 0]), np.array([3.32, 1.22, 0]), np.array([3.49, 1.22, 0])])
        w_clk_inv_b = Line(np.array([3.32, 0.64, 0]), np.array([3.49, 0.64, 0]), color="#4ECDC4", stroke_width=2.2)
        lbl_clk_inv = Text("CLK'=1", font="Consolas", font_size=9.5, color="#4ECDC4", weight=BOLD).move_to(np.array([2.82, -0.38, 0.0]))

        # Outer Global Feedback Loops (Q' -> Master G1, Q -> Master G2)
        outer_qb_fb = VMobject(color="#C3E88D", stroke_width=2.2)
        outer_qb_fb.set_points_as_corners([np.array([5.56, 0.62, 0]), np.array([5.56, 1.98, 0]), np.array([0.84, 1.98, 0]), np.array([0.84, 1.32, 0]), np.array([1.13, 1.32, 0])])
        outer_q_fb = VMobject(color="#7CE0F7", stroke_width=2.2)
        outer_q_fb.set_points_as_corners([np.array([5.44, 1.24, 0]), np.array([5.44, -0.58, 0]), np.array([0.84, -0.58, 0]), np.array([0.84, 0.54, 0]), np.array([1.13, 0.54, 0])])

        # --- Segment 1: Intro ---
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], rule_pill, rule_txt, ms_tbl, mini_block, left_foot, left_foot_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], master_box, slave_box, m_tag, s_tag)),
            run_time=1.0,
        )
        self.play(
            FadeIn(VGroup(mg1, mg2, mg3, mg4, sg5, sg6, sg7, sg8, clk_not, lbl_y, lbl_clk_inv, pin_j, pin_k, pin_clk, pin_q, pin_qb)),
            Create(VGroup(w_j, w_k, w_m13, w_m24, w_y, w_yb, w_s57, w_s68, w_q, w_qb, m_fb1, m_fb2, s_fb1, s_fb2)),
            Create(VGroup(w_clk_main, w_clk_master, w_clk_master_b, w_clk_inv, w_clk_inv_b, outer_qb_fb, outer_q_fb)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=2.2,
        )
        self.play(Indicate(master_box, color="#FFD166"), Indicate(slave_box, color="#4ECDC4"), Indicate(clk_not, color="#FF8A8A"), run_time=1.1)
        ui["wait_until"](t_end)

        # --- Segment 2: Phase 1 (CLK = 1 -> Master ACTIVE, Slave LOCKED) ---
        t0, t_end = ui["start_voice"]("seg_02_master_phase")
        ui["set_status"]("Phase 1 (CLK = 1): Master ACTIVE (Reads J,K), Slave LOCKED!", color="#FFD166")
        row_hl = make_table_row_hl(LEFT_X, row_ys[0], color="#FFD166", height=0.38)
        self.play(
            Create(row_hl),
            Transform(pin_clk, make_pin_badge("CLK=1", "#FFD166", width=0.72, height=0.28, font_size=11.0).move_to(pin_clk.get_center())),
            Transform(lbl_clk_inv, Text("CLK'=0", font="Consolas", font_size=9.5, color="#8D9EC4", weight=BOLD).move_to(lbl_clk_inv.get_center())),
            Transform(lbl_y, Text("Y=1", font="Consolas", font_size=10, color="#C3E88D", weight=BOLD).move_to(lbl_y.get_center())),
            w_clk_main.animate.set_color("#FFD166"),
            w_clk_master.animate.set_color("#FFD166"),
            w_clk_master_b.animate.set_color("#FFD166"),
            w_clk_inv.animate.set_color("#455B8F"),
            w_clk_inv_b.animate.set_color("#455B8F"),
            w_y.animate.set_color("#C3E88D"),
            master_box.animate.set_stroke("#FFD166", width=2.4),
            slave_box.animate.set_stroke("#455B8F", width=1.2),
            run_time=1.2,
        )
        ui["set_mode_vars"]("CLK=1: Master toggles Y=1, Slave LOCKED so Q stays 0!", "#FFD166", "J=1, K=1  |  CLK=1 (CLK'=0)  ->  Y=1, Q=0")
        ui["set_trace"]("Because Q stays 0, outer feedback DOES NOT race!", color="#FFD166")
        ui["wait_until"](t_end)

        # --- Segment 3: Phase 2 (CLK = 0 -> Master LOCKED, Slave ACTIVE -> Q toggles ONCE!) ---
        t0, t_end = ui["start_voice"]("seg_03_slave_phase")
        ui["set_status"]("Phase 2 (CLK = 0): Master LOCKED, Slave Copies Y=1 -> Q=1 ONCE!", color="#4ECDC4")
        self.play(
            Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[2], color="#4ECDC4", height=0.38)),
            Transform(pin_clk, make_pin_badge("CLK=0", "#8D9EC4", width=0.72, height=0.28, font_size=11.0).move_to(pin_clk.get_center())),
            Transform(lbl_clk_inv, Text("CLK'=1", font="Consolas", font_size=9.5, color="#4ECDC4", weight=BOLD).move_to(lbl_clk_inv.get_center())),
            Transform(pin_q, make_pin_badge("Q=1", "#C3E88D", width=0.74, height=0.34, font_size=12.0).move_to(pin_q.get_center())),
            Transform(pin_qb, make_pin_badge("Q'=0", "#7C8DB8", width=0.74, height=0.34, font_size=12.0).move_to(pin_qb.get_center())),
            w_clk_main.animate.set_color("#8D9EC4"),
            w_clk_master.animate.set_color("#455B8F"),
            w_clk_master_b.animate.set_color("#455B8F"),
            w_clk_inv.animate.set_color("#4ECDC4"),
            w_clk_inv_b.animate.set_color("#4ECDC4"),
            w_q.animate.set_color("#C3E88D"),
            w_qb.animate.set_color("#7C8DB8"),
            outer_q_fb.animate.set_color("#C3E88D"),
            outer_qb_fb.animate.set_color("#7C8DB8"),
            master_box.animate.set_stroke("#455B8F", width=1.2),
            slave_box.animate.set_stroke("#4ECDC4", width=2.4),
            run_time=1.3,
        )
        ui["set_mode_vars"]("CLK=0: Slave outputs Q=1 ONCE; Master now LOCKED!", "#C3E88D", "CLK=0 (CLK'=1)  ->  Q toggles 0->1 ONCE per CLK!")
        ui["set_trace"]("Only ONE Toggle per Clock Cycle -> Race-Around SOLVED!", color="#C3E88D")
        ui["wait_until"](t_end)

        # --- Segment 4: Summary ---
        t0, t_end = ui["start_voice"]("seg_04_summary")
        ui["set_status"]("Summary: Master-Slave Acts Like Negative-Edge JK Flip-Flop!", color=GREEN_C)
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[3], color=GREEN_C, height=0.38)), run_time=0.4)
        ui["set_trace"]("Visit www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 8.0)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "06_master_slave_jk_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        MasterSlaveJKBengali().render()
