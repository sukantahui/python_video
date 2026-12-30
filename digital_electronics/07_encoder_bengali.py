"""Bengali tutorial (4K): Binary Encoder (8-to-3 OR-Gate Matrix Wire Diagram & Priority Encoder)."""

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
    "seg_02_wire_diagram",
    "seg_03_live_examples",
    "seg_04_priority_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.06),
        ("আজ আমরা শিখবো Digital Electronics-এর Binary Encoder।", 2.06, 7.03),
        ("Encoder হলো এমন combinational circuit", 7.03, 10.03),
        ("যা 2^n input line-কে n টি binary bit-এ রূপান্তর করে,", 10.03, 15.03),
        ("যেমন এই 8-to-3 Encoder-এ 8 টি input থেকে 3 টি output!", 15.03, 20.664),
    ],
    "seg_02_wire_diagram": [
        ("এবার 8-to-3 Encoder-এর OR gate wire diagram দেখুন।", 0.00, 4.08),
        ("D0 থেকে D7 মোট আটটি input এবং তিনটি OR gate দিয়ে", 4.08, 8.52),
        ("তৈরি হয় A2, A1 এবং A0 binary output।", 8.52, 13.95),
        ("লক্ষ্য করুন, D0 = 1 হলে", 13.95, 16.49),
        ("কোনো OR gate-ই চালু না থাকায় output হয় 000!", 16.49, 21.744),
    ],
    "seg_03_live_examples": [
        ("এবার দেখুন, live signal কীভাবে যায়:", 0.00, 2.91),
        ("D3 active করলে A1 ও A0 OR gate চালু হয়ে output দেয় 011।", 2.91, 8.73),
        ("তেমনি D5 দিলে A2 ও A0 চালু হয়ে output হয় 101,", 8.73, 14.36),
        ("আর D7 দিলে তিনটি OR gate-ই মিলে দেয় 111!", 14.36, 18.504),
    ],
    "seg_04_priority_summary": [
        ("কিন্তু সমস্যা হলো দুটি input একসাথে 1 হলে", 0.00, 3.58),
        ("বা সব input 0 থাকলে ভুল output আসতে পারে।", 3.58, 7.12),
        ("এর সমাধান হলো Priority Encoder,", 7.12, 9.82),
        ("যা সর্বোচ্চ priority input ধরে ও Valid bit V দেয়।", 9.82, 13.76),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 13.76, 19.80),
        ("ধন্যবাদ!", 19.80, 21.048),
    ],
}

ENC_ROWS = [
    ("Active", "A2", "A1", "A0"),
    ("D0 = 1", "0", "0", "0"),
    ("D1 = 1", "0", "0", "1"),
    ("D2 = 1", "0", "1", "0"),
    ("D3 = 1", "0", "1", "1"),
    ("D4 = 1", "1", "0", "0"),
    ("D5 = 1", "1", "0", "1"),
    ("D6 = 1", "1", "1", "0"),
    ("D7 = 1", "1", "1", "1"),
]


class EncoderBengali(Scene):
    """4K Bengali tutorial covering 8-to-3 Binary Encoder wire diagram & Priority Encoder."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "07_encoder_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Binary Encoder (8-to-3 & Priority)",
            "Converts 2^n Active Input Lines into n Binary Bits",
            "8-to-3 Encoder — Truth Table & Boolean Logic",
            "OR-Gate Matrix Wire Diagram — Live Binary Encoding",
            "8-to-3 OR Matrix Ready  |  One Active Line -> 3 Bits",
            "Active Input: None   |   A2 A1 A0 = 0 0 0",
            "Only ONE input line should be HIGH (1) at a time!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: Boolean Equations + 8-Row Truth Table + Block Symbol + Notes
        rule_pill = RoundedRectangle(
            width=5.78, height=0.62, corner_radius=0.09, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([LEFT_X, 1.84, 0.0]))
        rule_txt = Text(
            "A2 = D4 + D5 + D6 + D7\nA1 = D2 + D3 + D6 + D7    |    A0 = D1 + D3 + D5 + D7",
            font="Consolas",
            font_size=10.8,
            color="#7CE0F7",
            line_spacing=1.18,
        ).move_to(rule_pill.get_center())

        enc_tbl, row_ys = make_table_group(
            ENC_ROWS, LEFT_X, 1.24, col_offsets=[-1.80, -0.15, 0.85, 1.85], row_step=0.285, font_size=11.0, row_height=0.25
        )
        # Compact box height tweak isn't needed cleanly; let's check visually or tighten left_foot cleanly
        blk_box = RoundedRectangle(
            width=1.22, height=0.92, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.8
        ).move_to(np.array([LEFT_X - 2.02, -1.96, 0.0]))
        blk_txt = Text("8 : 3\nEncoder", font="Consolas", font_size=11.0, color="#FFD166", weight=BOLD, line_spacing=1.05).move_to(
            blk_box.get_center()
        )
        blk_in = Line(blk_box.get_left() + np.array([-0.26, 0, 0]), blk_box.get_left(), color="#7CE0F7", stroke_width=2.2)
        blk_in_lbl = Text("8", font="Consolas", font_size=10, color="#7CE0F7").next_to(blk_in, UP, buff=0.04)
        blk_out = Line(blk_box.get_right(), blk_box.get_right() + np.array([0.26, 0, 0]), color="#C3E88D", stroke_width=2.2)
        blk_out_lbl = Text("3", font="Consolas", font_size=10, color="#C3E88D").next_to(blk_out, UP, buff=0.04)
        enc_block = VGroup(blk_box, blk_txt, blk_in, blk_in_lbl, blk_out, blk_out_lbl)

        left_foot = RoundedRectangle(
            width=3.84, height=1.02, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.92, stroke_color="#3D4C7A", stroke_width=1.3
        ).move_to(np.array([LEFT_X + 0.94, -1.96, 0.0]))
        left_foot_txt = Text(
            "• Opposite of Decoder (2^n -> n bits)\n• D0=1 & all-0 both give 000!\n• Priority Enc picks highest + Valid V",
            font_size=11.6,
            color="#D2D8EE",
            line_spacing=1.18,
        ).move_to(left_foot.get_center())

        # Right Panel: 8-to-3 OR-Gate Matrix Wire Diagram
        rail_ys = [1.72 - i * 0.27 for i in range(8)]  # 1.72 down to -0.17
        x_pin = 0.42
        x_rail_start, x_rail_end = 0.74, 2.96
        x_buses = [1.55, 2.15, 2.75]  # A2 (left), A1 (mid), A0 (right)

        input_badges: list[VGroup] = []
        input_rails: list[Line] = []
        for i, y in enumerate(rail_ys):
            b = make_pin_badge(f"D{i}=0", "#8D9EC4", width=0.64, height=0.22, font_size=10.5).move_to(np.array([x_pin, y, 0.0]))
            r = Line(np.array([x_rail_start, y, 0.0]), np.array([x_rail_end, y, 0.0]), color="#384973", stroke_width=2.1)
            input_badges.append(b)
            input_rails.append(r)

        # 3 IEEE OR Gates on the right: A2 (y=1.48), A1 (y=0.70), A0 (y=-0.08)
        or_ys = [1.48, 0.70, -0.08]
        or_names = ["OR\n(A2)", "OR\n(A1)", "OR\n(A0)"]
        or_gates = [make_or_gate(nm, color="#58C4DD", width=0.92, height=0.56, font_size=9.5).move_to(np.array([4.42, oy, 0.0])) for nm, oy in zip(or_names, or_ys)]
        or_in_x = 4.42 - 0.30
        or_out_x = 4.42 + 0.46

        # Output Badges A2, A1, A0
        out_badges = [
            make_pin_badge(f"A{bit}=0", "#8D9EC4", width=0.82, height=0.34, font_size=12.5).move_to(np.array([6.02, oy, 0.0]))
            for bit, oy in zip((2, 1, 0), or_ys)
        ]
        out_wires = [
            Line(np.array([or_out_x, oy, 0.0]), np.array([5.61, oy, 0.0]), color="#455B8F", stroke_width=2.8)
            for oy in or_ys
        ]

        # Vertical collector buses cleanly exiting above D0 (A2) or below D7 (A1, A0)
        bus_a2 = VMobject(color="#455B8F", stroke_width=2.4)
        bus_a2.set_points_as_corners([
            np.array([x_buses[0], rail_ys[7], 0]),
            np.array([x_buses[0], 1.96, 0]),
            np.array([3.30, 1.96, 0]),
            np.array([3.30, or_ys[0], 0]),
            np.array([or_in_x, or_ys[0], 0]),
        ])
        bus_a1 = VMobject(color="#455B8F", stroke_width=2.4)
        bus_a1.set_points_as_corners([
            np.array([x_buses[1], rail_ys[2], 0]),
            np.array([x_buses[1], -0.42, 0]),
            np.array([3.54, -0.42, 0]),
            np.array([3.54, or_ys[1], 0]),
            np.array([or_in_x, or_ys[1], 0]),
        ])
        bus_a0 = VMobject(color="#455B8F", stroke_width=2.4)
        bus_a0.set_points_as_corners([
            np.array([x_buses[2], rail_ys[1], 0]),
            np.array([x_buses[2], -0.60, 0]),
            np.array([3.78, -0.60, 0]),
            np.array([3.78, or_ys[2], 0]),
            np.array([or_in_x, or_ys[2], 0]),
        ])
        buses = [bus_a2, bus_a1, bus_a0]

        # Matrix Junction Dots: {input_idx: [(bus_col_idx, Dot), ...]}
        tap_groups: dict[int, list[tuple[int, Dot]]] = {i: [] for i in range(8)}
        all_dots = VGroup()
        for i, y in enumerate(rail_ys):
            for bit_pos, col_idx in ((2, 0), (1, 1), (0, 2)):
                if (i >> bit_pos) & 1:
                    d = Dot(np.array([x_buses[col_idx], y, 0.0]), radius=0.052, color="#7CE0F7").set_z_index(7)
                    tap_groups[i].append((col_idx, d))
                    all_dots.add(d)

        active_state = {"idx": -1}

        def activate_input(idx: int, col: str = "#C3E88D") -> None:
            anims = []
            prev = active_state["idx"]
            if prev >= 0:
                anims.append(
                    Transform(
                        input_badges[prev],
                        make_pin_badge(f"D{prev}=0", "#8D9EC4", width=0.64, height=0.22, font_size=10.5).move_to(
                            input_badges[prev].get_center()
                        ),
                    )
                )
                anims.append(input_rails[prev].animate.set_color("#384973"))
                for _, d in tap_groups[prev]:
                    anims.append(d.animate.set_color("#7CE0F7").scale(1.0 / 1.35))

            active_state["idx"] = idx
            anims.append(
                Transform(
                    input_badges[idx],
                    make_pin_badge(f"D{idx}=1", col, width=0.64, height=0.22, font_size=10.5).move_to(
                        input_badges[idx].get_center()
                    ),
                )
            )
            anims.append(input_rails[idx].animate.set_color(col))
            for _, d in tap_groups[idx]:
                anims.append(d.animate.set_color(col).scale(1.35))

            bits = [(idx >> 2) & 1, (idx >> 1) & 1, idx & 1]
            for b_idx, b_val in enumerate(bits):
                b_col = col if b_val == 1 else "#8D9EC4"
                bit_name = 2 - b_idx
                anims.append(buses[b_idx].animate.set_color(col if b_val == 1 else "#455B8F"))
                anims.append(out_wires[b_idx].animate.set_color(col if b_val == 1 else "#455B8F"))
                anims.append(
                    Transform(
                        out_badges[b_idx],
                        make_pin_badge(f"A{bit_name}={b_val}", b_col, width=0.82, height=0.34, font_size=12.5).move_to(
                            out_badges[b_idx].get_center()
                        ),
                    )
                )
            self.play(*anims, run_time=1.0)

        # --- Segment 1: Intro ---
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], rule_pill, rule_txt, enc_tbl, enc_block, left_foot, left_foot_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            run_time=1.0,
        )
        self.play(
            LaggedStart(*[FadeIn(b) for b in input_badges], lag_ratio=0.04),
            LaggedStart(*[Create(r) for r in input_rails], lag_ratio=0.04),
            Create(VGroup(*buses)),
            FadeIn(VGroup(*or_gates, *out_badges, all_dots)),
            Create(VGroup(*out_wires)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=2.2,
        )
        self.play(Indicate(enc_block, color="#FFD166"), Indicate(VGroup(*or_gates), color="#58C4DD"), run_time=1.1)
        ui["wait_until"](t_end)

        # --- Segment 2: Wire Diagram & D0 = 1 -> 000 ---
        t0, t_end = ui["start_voice"]("seg_02_wire_diagram")
        ui["set_status"]("OR-Gate Matrix Wire Diagram: D0 = 1 -> 000", color="#7CE0F7")
        row_hl = make_table_row_hl(LEFT_X, row_ys[0], color="#7CE0F7", height=0.25)
        self.play(Create(row_hl), run_time=0.45)
        activate_input(0, col="#7CE0F7")
        ui["set_mode_vars"]("D0 = 1 connects to NO OR Gate -> A2 A1 A0 = 0 0 0", "#7CE0F7", "Active: D0 = 1   |   A2=0, A1=0, A0=0 (000)")
        ui["set_trace"]("D0 = 1 has NO junction dots on any OR gate -> 000!", color="#7CE0F7")
        ui["wait_until"](t_end)

        # --- Segment 3: Live Examples D3 -> 011, D5 -> 101, D7 -> 111 ---
        t0, t_end = ui["start_voice"]("seg_03_live_examples")
        ui["set_status"]("Live Encoding Examples: D3 (011), D5 (101), D7 (111)", color="#C3E88D")

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[3], color="#C3E88D", height=0.25)), run_time=0.35)
        activate_input(3, col="#C3E88D")
        ui["set_mode_vars"]("D3 = 1 triggers OR(A1) + OR(A0) -> 011!", "#C3E88D", "Active: D3 = 1   |   A2=0, A1=1, A0=1 (011)")
        ui["set_trace"]("D3 = 1 lights A1 & A0 OR gates -> Binary 011!", color="#C3E88D")
        ui["wait_until"](t0 + 7.2)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[5], color="#FFD166", height=0.25)), run_time=0.35)
        activate_input(5, col="#FFD166")
        ui["set_mode_vars"]("D5 = 1 triggers OR(A2) + OR(A0) -> 101!", "#FFD166", "Active: D5 = 1   |   A2=1, A1=0, A0=1 (101)")
        ui["set_trace"]("D5 = 1 lights A2 & A0 OR gates -> Binary 101!", color="#FFD166")
        ui["wait_until"](t0 + 13.5)

        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, row_ys[7], color="#4ECDC4", height=0.25)), run_time=0.35)
        activate_input(7, col="#4ECDC4")
        ui["set_mode_vars"]("D7 = 1 triggers ALL THREE OR Gates -> 111!", "#4ECDC4", "Active: D7 = 1   |   A2=1, A1=1, A0=1 (111)")
        ui["set_trace"]("D7 = 1 lights A2, A1 & A0 -> Binary 111!", color="#4ECDC4")
        ui["wait_until"](t_end)

        # --- Segment 4: Priority Encoder & Summary ---
        t0, t_end = ui["start_voice"]("seg_04_priority_summary")
        ui["set_status"]("Problem & Solution: Priority Encoder + Valid Bit (V)", color=GREEN_C)
        ui["set_mode_vars"]("2+ inputs HIGH or all 0 -> Use Priority Encoder (with V bit)!", "#FFD166", "Keyboard Matrix  |  Interrupt Controller  |  Priority Enc")
        ui["set_trace"]("Learn more at www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 10.5)
        self.play(Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.2)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "07_encoder_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        EncoderBengali().render()
