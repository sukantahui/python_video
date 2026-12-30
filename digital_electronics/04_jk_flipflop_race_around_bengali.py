"""Bengali tutorial (4K): JK Flip-Flop & the Race-Around Condition."""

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
    "seg_01_jk_fix",
    "seg_02_toggle",
    "seg_03_race_around",
    "seg_04_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_jk_fix": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.01),
        ("আজ শিখবো JK Flip-Flop এবং জরুরি Race-Around condition!", 2.01, 7.83),
        ("SR Flip-Flop-এর 1-1 Invalid state চিরতরে দূর করতে", 7.83, 11.53),
        ("Q-bar থেকে G1 এবং Q থেকে G2-তে", 11.53, 14.88),
        ("দুটি outer feedback wire যুক্ত হয়।", 14.88, 19.320),
    ],
    "seg_02_toggle": [
        ("এতে J = 1 এবং K = 1 অবস্থায় Clock pulse এলে", 0.00, 5.60),
        ("feedback-এর কারণে কেবল একটিই gate active থাকে।", 5.60, 8.68),
        ("ফলে output Q সুন্দরভাবে 0 থেকে 1 বা 1 থেকে 0-তে উল্টে যায়—", 8.68, 14.40),
        ("একেই বলে Toggle state, এখানে কোনো Invalid state নেই!", 14.40, 18.648),
    ],
    "seg_03_race_around": [
        ("কিন্তু সাবধান! এবার দেখুন Race-Around condition!", 0.00, 4.08),
        ("যখন Level-triggered Clock pulse দীর্ঘ সময় High থাকে,", 4.08, 7.93),
        ("অর্থাৎ pulse width যদি gate delay Δt-এর চেয়ে বড় হয়,", 7.93, 14.18),
        ("তখন একই Clock pulse-এর মধ্যে Q বারবার 0->1->0->1 toggle করে—", 14.18, 21.31),
        ("একেই বলে বিপজ্জনক Race-Around condition!", 21.31, 26.448),
    ],
    "seg_04_summary": [
        ("Race-Around condition-এর ফলে Clock শেষে Q 0 হবে না 1,", 0.00, 4.39),
        ("তা আর বোঝা যায় না—output অস্থির হয়ে পড়ে।", 4.39, 7.45),
        ("এই সমস্যা সমাধানে আমরা ব্যবহার করি Edge Triggering", 7.45, 13.05),
        ("অথবা Master-Slave JK Flip-Flop!", 13.05, 14.80),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 14.80, 19.83),
        ("ধন্যবাদ!", 19.83, 21.240),
    ],
}

JK_ROWS = [
    ("CLK", "J", "K", "Q(t+1)  State"),
    ("0", "X", "X", "Q(t)    HOLD (Lock)"),
    ("1", "0", "0", "Q(t)    HOLD"),
    ("1", "0", "1", "0       RESET"),
    ("1", "1", "0", "1       SET"),
    ("1", "1", "1", "Q'(t)   TOGGLE / RACE!"),
]


class JKFlipFlopRaceAroundBengali(Scene):
    """4K Bengali tutorial on JK Flip-Flop wire diagram & Race-Around Condition."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "04_jk_flipflop_race_around_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "JK Flip-Flop & Race-Around Condition",
            "Outer Feedback Fixes 1-1 Invalid, But Causes Race-Around!",
            "JK Flip-Flop — Truth Table & Symbol",
            "4-NAND JK Wire Diagram — Live Feedback & Race",
            "Outer Feedback: Q' feeds G1 (top), Q feeds G2 (bottom)",
            "CLK = 1   |   J = 1, K = 1   ->   Q = 0, Q' = 1",
            "Check what happens when wide CLK = 1 stays High!",
            SEGMENT_CUES,
            clip_map,
        )

        rule_pill = RoundedRectangle(
            width=5.78, height=0.54, corner_radius=0.09, fill_color="#131E36", fill_opacity=0.94, stroke_color="#FFD166", stroke_width=1.4
        ).move_to(np.array([LEFT_X, 1.82, 0.0]))
        rule_txt = Text(
            "JK Fix: Q'->G1 & Q->G2 feedback turns 1-1 into TOGGLE\nRace Risk: In Level Triggering, tp > Δt causes multiple toggles!",
            font="Consolas",
            font_size=10.6,
            color="#FFD166",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())

        jk_tbl, row_ys = make_table_group(JK_ROWS, LEFT_X, 1.18, row_step=0.41, font_size=12.0)
        mini_block = make_mini_block_diagram("J", "K", has_clk=True, accent="#FFD166", caption="JK Block\nSymbol").move_to(
            np.array([LEFT_X - 2.02, -1.94, 0.0])
        )
        left_foot = RoundedRectangle(
            width=3.84, height=1.14, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.92, stroke_color="#3D4C7A", stroke_width=1.3
        ).move_to(np.array([LEFT_X + 0.94, -1.94, 0.0]))
        left_foot_txt = Text(
            "• Solves SR's S=1, R=1 Invalid state\n• Single toggle works if tp ≈ Δt\n• Wide CLK pulse triggers Race-Around!",
            font_size=12.0,
            color="#D2D8EE",
            line_spacing=1.20,
        ).move_to(left_foot.get_center())

        # Right Panel: 4-NAND JK Wire Diagram
        pin_x, out_x = 0.46, 6.08
        g1 = make_logic_gate("G1", color="#FFD166", nand=True).move_to(np.array([2.02, 1.46, 0.0]))
        g2 = make_logic_gate("G2", color="#FFD166", nand=True).move_to(np.array([2.02, -0.02, 0.0]))
        g3 = make_logic_gate("G3", color="#4ECDC4", nand=True).move_to(np.array([4.30, 1.36, 0.0]))
        g4 = make_logic_gate("G4", color="#4ECDC4", nand=True).move_to(np.array([4.30, 0.08, 0.0]))
        g1_l, g1_r = 2.02 - 0.36, 2.02 + 0.48
        g2_l, g2_r = 2.02 - 0.36, 2.02 + 0.48
        g3_l, g3_r = 4.30 - 0.36, 4.30 + 0.48
        g4_l, g4_r = 4.30 - 0.36, 4.30 + 0.48

        pin_j = make_pin_badge("J = 1", "#FFD166").move_to(np.array([pin_x, 1.56, 0.0]))
        pin_c = make_pin_badge("CLK=1", "#FFD166").move_to(np.array([pin_x, 0.72, 0.0]))
        pin_k = make_pin_badge("K = 1", "#FFD166").move_to(np.array([pin_x, -0.12, 0.0]))
        pin_q = make_pin_badge("Q = 0", "#7CE0F7", width=0.92, height=0.38).move_to(np.array([out_x, 1.36, 0.0]))
        pin_qb = make_pin_badge("Q'= 1", "#C3E88D", width=0.92, height=0.38).move_to(np.array([out_x, 0.08, 0.0]))

        wire_j = Line(np.array([pin_x + 0.39, 1.56, 0]), np.array([g1_l, 1.56, 0]), color="#FFD166", stroke_width=2.8)
        wire_k = Line(np.array([pin_x + 0.39, -0.12, 0]), np.array([g2_l, -0.12, 0]), color="#FFD166", stroke_width=2.8)
        clk_split = VMobject(color="#FFD166", stroke_width=2.6)
        clk_split.set_points_as_corners([np.array([g1_l, 1.36, 0]), np.array([1.40, 1.36, 0]), np.array([1.40, 0.08, 0]), np.array([g2_l, 0.08, 0])])
        wire_c = Line(np.array([pin_x + 0.39, 0.72, 0]), np.array([1.40, 0.72, 0]), color="#FFD166", stroke_width=2.8)
        clk_dot = Dot(np.array([1.40, 0.72, 0]), radius=0.055, color="#FFD166").set_z_index(7)

        wire_g1_g3 = Line(np.array([g1_r, 1.46, 0]), np.array([g3_l, 1.46, 0]), color="#58C4DD", stroke_width=2.8)
        wire_g2_g4 = Line(np.array([g2_r, -0.02, 0]), np.array([g4_l, -0.02, 0]), color="#58C4DD", stroke_width=2.8)

        fb_q_to_g4 = VMobject(color="#7CE0F7", stroke_width=2.5)
        fb_q_to_g4.set_points_as_corners([np.array([5.04, 1.36, 0]), np.array([5.04, 0.96, 0]), np.array([3.56, 0.48, 0]), np.array([3.56, 0.20, 0]), np.array([g4_l, 0.20, 0])])
        fb_qb_to_g3 = VMobject(color="#C3E88D", stroke_width=2.5)
        fb_qb_to_g3.set_points_as_corners([np.array([5.04, 0.08, 0]), np.array([5.04, 0.48, 0]), np.array([3.56, 0.96, 0]), np.array([3.56, 1.24, 0]), np.array([g3_l, 1.24, 0])])
        dot_q = Dot(np.array([5.04, 1.36, 0]), radius=0.055, color="#7CE0F7").set_z_index(7)
        dot_qb = Dot(np.array([5.04, 0.08, 0]), radius=0.055, color="#C3E88D").set_z_index(7)

        jk_fb_qb_to_g1 = VMobject(color="#C3E88D", stroke_width=2.6)
        jk_fb_qb_to_g1.set_points_as_corners([np.array([5.32, 0.08, 0]), np.array([5.32, 1.94, 0]), np.array([1.48, 1.94, 0]), np.array([1.48, 1.46, 0]), np.array([g1_l, 1.46, 0])])
        jk_fb_q_to_g2 = VMobject(color="#7CE0F7", stroke_width=2.6)
        jk_fb_q_to_g2.set_points_as_corners([np.array([5.20, 1.36, 0]), np.array([5.20, -0.52, 0]), np.array([1.48, -0.52, 0]), np.array([1.48, -0.02, 0]), np.array([g2_l, -0.02, 0])])
        dot_jk_qb = Dot(np.array([5.32, 0.08, 0]), radius=0.05, color="#C3E88D").set_z_index(7)
        dot_jk_q = Dot(np.array([5.20, 1.36, 0]), radius=0.05, color="#7CE0F7").set_z_index(7)

        wire_q = Line(np.array([g3_r, 1.36, 0]), np.array([out_x - 0.46, 1.36, 0]), color="#7CE0F7", stroke_width=2.8)
        wire_qb = Line(np.array([g4_r, 0.08, 0]), np.array([out_x - 0.46, 0.08, 0]), color="#C3E88D", stroke_width=2.8)

        # --- Segment 1: JK Fix ---
        t0, t_end = ui["start_voice"]("seg_01_jk_fix")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], rule_pill, rule_txt, jk_tbl, mini_block, left_foot, left_foot_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            run_time=1.0,
        )
        self.play(
            FadeIn(VGroup(g1, g2, g3, g4, pin_j, pin_c, pin_k, pin_q, pin_qb, clk_dot, dot_q, dot_qb, dot_jk_q, dot_jk_qb)),
            Create(wire_j),
            Create(wire_c),
            Create(clk_split),
            Create(wire_k),
            Create(wire_g1_g3),
            Create(wire_g2_g4),
            Create(fb_q_to_g4),
            Create(fb_qb_to_g3),
            Create(wire_q),
            Create(wire_qb),
            Create(jk_fb_qb_to_g1),
            Create(jk_fb_q_to_g2),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=2.0,
        )
        ui["wait_until"](t0 + 10.5)
        self.play(Indicate(jk_fb_qb_to_g1, color="#FFD166"), Indicate(jk_fb_q_to_g2, color="#FFD166"), run_time=1.2)
        ui["wait_until"](t_end)

        # --- Segment 2: Clean Toggle ---
        t0, t_end = ui["start_voice"]("seg_02_toggle")
        ui["set_status"]("J = 1, K = 1 -> Clean TOGGLE Mode (Q' -> Q)", color="#C3E88D")
        row_hl = make_table_row_hl(LEFT_X, row_ys[4], color="#FFD166", height=0.38)
        self.play(Create(row_hl), run_time=0.4)
        self.play(
            Transform(pin_q, make_pin_badge("Q = 1", "#C3E88D", width=0.92, height=0.38).move_to(pin_q.get_center())),
            Transform(pin_qb, make_pin_badge("Q'= 0", "#7C8DB8", width=0.92, height=0.38).move_to(pin_qb.get_center())),
            wire_q.animate.set_color("#C3E88D"),
            wire_qb.animate.set_color("#7C8DB8"),
            jk_fb_q_to_g2.animate.set_color("#C3E88D"),
            jk_fb_qb_to_g1.animate.set_color("#7C8DB8"),
            run_time=1.0,
        )
        ui["set_mode_vars"]("TOGGLE: Q flips cleanly 0 -> 1!", "#C3E88D", "CLK = 1   |   J = 1, K = 1   ->   Q = 1, Q' = 0")
        ui["set_trace"]("Only G1 fired because Q'=1 initially (No Race!)", color="#C3E88D")
        ui["wait_until"](t_end)

        # --- Segment 3: RACE-AROUND CONDITION! ---
        t0, t_end = ui["start_voice"]("seg_03_race_around")
        ui["set_status"]("RACE-AROUND CONDITION: Wide CLK (tp > Δt) Causes Repeated Toggles!", color="#FF6B6B")
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[4], color="#FF6B6B", height=0.38)), run_time=0.4)

        # Show wide CLK vs oscillating Q waveform card inside mode/vars slot
        wave_box = RoundedRectangle(
            width=6.04, height=1.12, corner_radius=0.10, fill_color="#1B0F17", fill_opacity=0.96, stroke_color="#FF6B6B", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, -1.36, 0.0]))
        clk_lbl_w = Text("CLK\n(tp>>Δt)", font="Consolas", font_size=10, color="#FFD166", line_spacing=1.0).move_to(np.array([0.86, -1.04, 0.0]))
        q_lbl_w = Text("Q\n(Race!)", font="Consolas", font_size=10, color="#FF6B6B", line_spacing=1.0).move_to(np.array([0.86, -1.60, 0.0]))
        clk_wave = VMobject(color="#FFD166", stroke_width=2.6)
        clk_wave.set_points_as_corners([
            np.array([1.40, -1.16, 0]), np.array([1.80, -1.16, 0]), np.array([1.80, -0.90, 0]),
            np.array([5.50, -0.90, 0]), np.array([5.50, -1.16, 0]), np.array([6.05, -1.16, 0]),
        ])
        race_pts = [np.array([1.40, -1.72, 0]), np.array([1.80, -1.72, 0])]
        xs = np.linspace(1.80, 5.45, 13)
        high = True
        for x in xs:
            y = -1.44 if high else -1.72
            race_pts.append(np.array([x, y, 0]))
            if x < xs[-1]:
                race_pts.append(np.array([x, -1.72 if high else -1.44, 0]))
            high = not high
        race_pts.append(np.array([6.05, -1.72, 0]))
        race_wave = VMobject(color="#FF6B6B", stroke_width=2.6)
        race_wave.set_points_as_corners(race_pts)

        self.play(
            FadeOut(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"])),
            FadeIn(VGroup(wave_box, clk_lbl_w, q_lbl_w)),
            Create(clk_wave),
            run_time=0.8,
        )
        ui["set_trace"]("Wide CLK=1 lets feedback loop around multiple times!", color="#FF6B6B")

        # Oscillate Q/Q' back and forth rapidly while drawing race_wave!
        self.play(Create(race_wave), run_time=2.4)
        for q_v, qb_v, q_c, qb_c in [("Q = 0", "Q'= 1", "#7CE0F7", "#C3E88D"), ("Q = 1", "Q'= 0", "#C3E88D", "#7C8DB8"), ("Q = ?", "Q'= ?", "#FF6B6B", "#FF6B6B")]:
            self.play(
                Transform(pin_q, make_pin_badge(q_v, q_c, width=0.92, height=0.38).move_to(pin_q.get_center())),
                Transform(pin_qb, make_pin_badge(qb_v, qb_c, width=0.92, height=0.38).move_to(pin_qb.get_center())),
                jk_fb_q_to_g2.animate.set_color("#FF6B6B"),
                jk_fb_qb_to_g1.animate.set_color("#FF6B6B"),
                Indicate(jk_fb_q_to_g2, color="#FF6B6B"),
                Indicate(jk_fb_qb_to_g1, color="#FF6B6B"),
                run_time=0.85,
            )
        ui["set_trace"]("Race-Around: Final Q (0 or 1) becomes UNPREDICTABLE!", color="#FF6B6B")
        ui["wait_until"](t_end)

        # --- Segment 4: Summary ---
        t0, t_end = ui["start_voice"]("seg_04_summary")
        ui["set_status"]("Solution to Race-Around: Edge Triggering or Master-Slave!", color=GREEN_C)
        ui["set_trace"]("Visit www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 8.5)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "04_jk_flipflop_race_around_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JKFlipFlopRaceAroundBengali().render()
