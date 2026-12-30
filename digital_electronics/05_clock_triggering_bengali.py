"""Bengali tutorial (4K): Clock Triggering (Level vs Edge Triggering & Edge Detector Wire Diagram)."""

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
    "seg_02_level",
    "seg_03_edge",
    "seg_04_detector_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.13),
        ("Sequential circuit-এ Flip-Flop কখন input গ্রহণ করবে,", 2.13, 8.72),
        ("তা নিয়ন্ত্রণ করে Clock Triggering।", 8.72, 10.65),
        ("এটি প্রধানত দুই প্রকার: Level Triggering ও Edge Triggering।", 10.65, 13.29),
        ("চলুন প্রতিটি symbol, waveform ও wire diagram সহ বুঝে নিই!", 13.29, 17.664),
    ],
    "seg_02_level": [
        ("প্রথমে Level Triggering দেখি:", 0.00, 1.70),
        ("Positive Level-এ Clock যতক্ষণ HIGH বা 1 থাকে", 1.70, 6.35),
        ("ততক্ষণ পুরো সময় ধরে input changes output-এ প্রভাব ফেলে।", 6.35, 10.70),
        ("Negative Level-এ bubble থাকায় Clock 0 থাকলে active থাকে।", 10.70, 16.72),
        ("দীর্ঘ সময় খোলা থাকায় এতে Race-Around ঝুঁকি থেকে যায়!", 16.72, 20.400),
    ],
    "seg_03_edge": [
        ("এই সমস্যা দূর করে Edge Triggering!", 0.00, 2.51),
        ("Positive বা Rising Edge ঠিক 0->1 ওঠার মুহূর্তেই trigger হয়।", 2.51, 8.93),
        ("Negative বা Falling Edge bubble সহ Clock 1->0 নামার", 8.93, 14.39),
        ("মুহূর্তেই circuit কাজ করে!", 14.39, 15.984),
    ],
    "seg_04_detector_summary": [
        ("ভেতরের wire diagram-এ NOT ও AND gate-এর delay দিয়ে", 0.00, 5.52),
        ("খুব সরু spike তৈরি করে Edge Detection করা হয়।", 5.52, 9.07),
        ("তাই Edge Triggering দ্রুত, নিখুঁত ও Race-Around মুক্ত।", 9.07, 13.09),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 13.09, 19.62),
        ("ধন্যবাদ!", 19.62, 20.856),
    ],
}

TRIG_ROWS = [
    ("Type", "Trigger", "When Active?"),
    ("Pos Level", "1", "Entire HIGH time"),
    ("Neg Level", "0", "Entire LOW time"),
    ("Pos Edge", "0->1", "Rising instant ↑"),
    ("Neg Edge", "1->0", "Falling instant ↓"),
]


class ClockTriggeringBengali(Scene):
    """4K Bengali tutorial comparing Level Triggering vs Edge Triggering & Edge Detector circuit."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "05_clock_triggering_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Clock Triggering in Digital Circuits",
            "Level Triggering (Wide Window) vs Edge Triggering (Instant)",
            "Clock Triggering Types & Symbols",
            "Live Clock Waveform & Edge Detector Wire Diagram",
            "Trigger Timing Controls Input Capture Window",
            "Level: Full Pulse   |   Edge: Instant 0->1 or 1->0",
            "Edge Detector uses NOT Gate delay (Δt) + AND Gate!",
            SEGMENT_CUES,
            clip_map,
        )

        rule_pill = RoundedRectangle(
            width=5.78, height=0.54, corner_radius=0.09, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([LEFT_X, 1.82, 0.0]))
        rule_txt = Text(
            "Level: Triangle absent -> active for entire High/Low width\nEdge : Triangle (>) present -> active ONLY on rising/falling edge!",
            font="Consolas",
            font_size=10.6,
            color="#7CE0F7",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())

        trig_tbl, row_ys = make_table_group(
            TRIG_ROWS, LEFT_X, 1.18, col_offsets=[-1.88, -0.58, 1.32], row_step=0.43, font_size=12.0
        )

        pos_edge_blk = make_mini_block_diagram("D", " ", has_clk=True, neg_clk=False, accent="#FFD166", caption="+ve Edge (↑)").scale(0.86).move_to(
            np.array([LEFT_X - 2.15, -1.86, 0.0])
        )
        neg_edge_blk = make_mini_block_diagram("D", " ", has_clk=True, neg_clk=True, accent="#7CE0F7", caption="-ve Edge (↓)").scale(0.86).move_to(
            np.array([LEFT_X - 0.85, -1.86, 0.0])
        )
        left_foot = RoundedRectangle(
            width=2.82, height=1.16, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.92, stroke_color="#3D4C7A", stroke_width=1.3
        ).move_to(np.array([LEFT_X + 1.44, -1.86, 0.0]))
        left_foot_txt = Text(
            "• Bubble = Active Low / Falling\n• Triangle (>) = Edge Trigger\n• Edge avoids Race-Around!",
            font_size=11.6,
            color="#D2D8EE",
            line_spacing=1.22,
        ).move_to(left_foot.get_center())

        # Right Top: Clean 2-Cycle Clock Waveform (y in [0.76, 1.66])
        wf_card = RoundedRectangle(
            width=6.04, height=1.28, corner_radius=0.10, fill_color="#0E172B", fill_opacity=0.94, stroke_color="#3D4C7A", stroke_width=1.5
        ).move_to(np.array([RIGHT_X, 1.30, 0.0]))
        wf_title = Text("Clock Signal (CLK)", font="Consolas", font_size=12, color="#9FB3E8", weight=BOLD).move_to(
            np.array([RIGHT_X, 1.80, 0.0])
        )
        clk_pts = [
            np.array([0.85, 0.92, 0]),
            np.array([1.55, 0.92, 0]),
            np.array([1.55, 1.54, 0]),
            np.array([3.15, 1.54, 0]),
            np.array([3.15, 0.92, 0]),
            np.array([4.35, 0.92, 0]),
            np.array([4.35, 1.54, 0]),
            np.array([5.85, 1.54, 0]),
        ]
        clk_wave = VMobject(color="#8D9EC4", stroke_width=3.0)
        clk_wave.set_points_as_corners(clk_pts)

        # Level highlights & Edge highlights
        hi_level_band = Rectangle(
            width=1.60, height=0.68, fill_color="#C3E88D", fill_opacity=0.22, stroke_color="#C3E88D", stroke_width=1.6
        ).move_to(np.array([2.35, 1.23, 0.0]))
        lo_level_band = Rectangle(
            width=1.20, height=0.68, fill_color="#7CE0F7", fill_opacity=0.22, stroke_color="#7CE0F7", stroke_width=1.6
        ).move_to(np.array([3.75, 1.23, 0.0]))
        pos_edge_arr = Arrow(np.array([1.55, 0.84, 0]), np.array([1.55, 1.62, 0]), buff=0, color="#FFD166", stroke_width=4.0, tip_length=0.16)
        neg_edge_arr = Arrow(np.array([3.15, 1.62, 0]), np.array([3.15, 0.84, 0]), buff=0, color="#4ECDC4", stroke_width=4.0, tip_length=0.16)

        # Right Middle: Edge Detector Wire Diagram (CLK -> NOT delay + AND -> Pulse!)
        det_hdr = Text("Edge Detector Wire Diagram (RC / Gate Delay)", font="Consolas", font_size=12, color="#9FB3E8", weight=BOLD).move_to(
            np.array([RIGHT_X, 0.44, 0.0])
        )
        pin_clk_in = make_pin_badge("CLK", "#FFD166", width=0.72).move_to(np.array([0.82, -0.14, 0.0]))
        and_gate = make_logic_gate("AND", color="#4ECDC4", width=0.80, height=0.56, nand=False).move_to(
            np.array([3.86, -0.14, 0.0])
        )
        not_gate = make_not_gate(color="#FF8A8A", scale=1.05).move_to(np.array([2.32, -0.44, 0.0]))
        pin_pulse = make_pin_badge("Spike ↑", "#C3E88D", width=0.96).move_to(np.array([5.72, -0.14, 0.0]))

        w_top = VMobject(color="#FFD166", stroke_width=2.8)
        w_top.set_points_as_corners([np.array([1.18, -0.14, 0]), np.array([1.52, -0.14, 0]), np.array([1.52, 0.02, 0]), np.array([3.46, 0.02, 0])])
        w_bot_in = VMobject(color="#FF8A8A", stroke_width=2.6)
        w_bot_in.set_points_as_corners([np.array([1.52, -0.14, 0]), np.array([1.52, -0.44, 0]), np.array([2.16, -0.44, 0])])
        w_bot_out = VMobject(color="#FF8A8A", stroke_width=2.6)
        w_bot_out.set_points_as_corners([np.array([2.55, -0.44, 0]), np.array([3.12, -0.44, 0]), np.array([3.12, -0.30, 0]), np.array([3.46, -0.30, 0])])
        w_out = Line(np.array([4.26, -0.14, 0]), np.array([5.24, -0.14, 0]), color="#C3E88D", stroke_width=3.0)
        det_dot = Dot(np.array([1.52, -0.14, 0]), radius=0.055, color="#FFD166").set_z_index(7)
        delay_lbl = Text("Δt delay", font="Consolas", font_size=10.5, color="#FF8A8A").move_to(np.array([2.32, -0.70, 0.0]))

        # --- Segment 1: Intro ---
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], rule_pill, rule_txt, trig_tbl, pos_edge_blk, neg_edge_blk, left_foot, left_foot_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], wf_card, wf_title)),
            Create(clk_wave),
            FadeIn(VGroup(det_hdr, pin_clk_in, and_gate, not_gate, pin_pulse, det_dot, delay_lbl)),
            Create(w_top),
            Create(w_bot_in),
            Create(w_bot_out),
            Create(w_out),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=2.0,
        )
        ui["wait_until"](t_end)

        # --- Segment 2: Level Triggering ---
        t0, t_end = ui["start_voice"]("seg_02_level")
        ui["set_status"]("Level Triggering: Active During Entire HIGH or LOW Level", color="#C3E88D")
        row_hl = make_table_row_hl(LEFT_X, row_ys[0], color="#C3E88D", height=0.38)
        self.play(Create(row_hl), FadeIn(hi_level_band), run_time=0.7)
        ui["set_mode_vars"]("Pos Level (CLK=1): Open full HIGH duration -> Race Risk!", "#C3E88D", "Active while CLK = 1 (Wide Capture Window)")
        ui["wait_until"](t0 + 9.2)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[1], color="#7CE0F7", height=0.38)), FadeIn(lo_level_band), run_time=0.7)
        ui["set_mode_vars"]("Neg Level (CLK=0): Bubble = Active full LOW duration", "#7CE0F7", "Active while CLK = 0 (Inverted Level)")
        ui["wait_until"](t_end)

        # --- Segment 3: Edge Triggering ---
        t0, t_end = ui["start_voice"]("seg_03_edge")
        ui["set_status"]("Edge Triggering: Triggers ONLY at Rising ↑ or Falling ↓ Instant!", color="#FFD166")
        self.play(FadeOut(hi_level_band), FadeOut(lo_level_band), Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[2], color="#FFD166", height=0.38)), run_time=0.5)
        self.play(GrowArrow(pos_edge_arr), Indicate(pos_edge_blk, color="#FFD166"), run_time=0.9)
        ui["set_mode_vars"]("Pos Edge (0->1 ↑): Captures bit only at Rising instant!", "#FFD166", "Triangle (>) = Rising Edge Triggered (0 -> 1)")
        ui["wait_until"](t0 + 8.5)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[3], color="#4ECDC4", height=0.38)), GrowArrow(neg_edge_arr), Indicate(neg_edge_blk, color="#4ECDC4"), run_time=0.9)
        ui["set_mode_vars"]("Neg Edge (1->0 ↓): Bubble + Triangle = Falling instant!", "#4ECDC4", "Bubble + Triangle = Falling Edge (1 -> 0)")
        ui["wait_until"](t_end)

        # --- Segment 4: Edge Detector Circuit & Summary ---
        t0, t_end = ui["start_voice"]("seg_04_detector_summary")
        ui["set_status"]("Edge Detector Circuit: NOT Delay (Δt) + AND Gate -> Narrow Pulse!", color=GREEN_C)
        self.play(Indicate(not_gate, color="#FF8A8A"), Indicate(and_gate, color="#4ECDC4"), Indicate(pin_pulse, color="#C3E88D"), run_time=1.3)
        ui["set_trace"]("Edge Triggering eliminates Race-Around! Visit www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 10.0)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "05_clock_triggering_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ClockTriggeringBengali().render()
