"""Bengali-narrated Digital Electronics tutorial explaining Flip-Flops with Gate-Level Wire Diagrams.

Split-screen 4K (2160p60) instructional video demonstrating Flip-Flops with both
compact Block Diagrams and live Gate-Level Wire Diagrams:
  - Why Flip-Flops are needed (Combinational AND gate with 0 memory vs
    Cross-coupled NAND Latch + Clock Edge 1-bit storage).
  - Clocked 4-NAND SR Flip-Flop wire diagram: Set (1,0), Hold/Memory (0,0),
    Reset (0,1), and Invalid/Forbidden Race state (1,1).
  - JK Flip-Flop wire diagram: Outer feedback from Q'->G1 and Q->G2 solving
    SR's 1-1 Invalid state via Toggle mode.
  - D Flip-Flop (Inverter/NOT gate wiring for Data storage in RAM & Registers)
    and T Flip-Flop (Tied J=K=T wiring for Binary Counters & Clock ÷ 2).
  - Natural Bengali narration keeping English technical terms in English,
    plus matching Nirmala UI subtitles and UTF-8 .srt export.

Usage:
    manim --disable_caching -p flip_flop_bengali.py FlipFlopBengali
"""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import shutil
import warnings
import av
import numpy as np
from manim import *
from bst_delete_algorithm_bengali import CODE_CARD_CENTER, RIGHT_CARD_CENTER, TRACE_Y
from bst_delete_bengali import SUBTITLE_Y, format_srt_timestamp, make_brand_logo, make_subtitle_pill
from bst_voiceover import get_wav_duration
from digital_logic_common import resolve_segment_cues

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

LEFT_X = CODE_CARD_CENTER[0]
RIGHT_X = RIGHT_CARD_CENTER[0]

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_01b_why_flipflop",
    "seg_02_sr_set_hold",
    "seg_03_sr_reset_invalid",
    "seg_04_jk_toggle",
    "seg_05_d_t_flipflops",
    "seg_06_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.99),
        ("আজ আমরা Digital Electronics-এ", 1.99, 4.22),
        ("Flip-Flop-এর সম্পূর্ণ wire diagram ও কাজ শিখবো।", 4.22, 8.13),
        ("Flip-Flop হলো Clock-controlled 1-bit memory element,", 8.13, 12.10),
        ("যা 0 বা 1 store করে এবং Q ও Q-bar output দেয়।", 12.10, 16.728),
    ],
    "seg_01b_why_flipflop": [
        ("প্রশ্ন হলো, সাধারণ Logic Gate-এর বদলে Flip-Flop কেন দরকার?", 0.00, 4.38),
        ("Combinational circuit-এ input সরিয়ে নিলে", 4.38, 7.65),
        ("output সাথে সাথে হারিয়ে যায়—", 7.65, 9.65),
        ("কোনো memory থাকে না।", 9.65, 11.28),
        ("কিন্তু Flip-Flop-এ cross-coupled gate ও Feedback loop থাকে,", 11.28, 15.30),
        ("যা Rising Clock edge-এ 1 bit data hold করে—", 15.30, 18.58),
        ("এ থেকেই তৈরি হয় RAM, Register ও Counter!", 18.58, 22.176),
    ],
    "seg_02_sr_set_hold": [
        ("এবার Clocked SR Flip-Flop-এর NAND gate wire diagram দেখুন।", 0.00, 3.90),
        ("S = 1 আর R = 0 দিলে Rising Clock edge-এ G1 ও G3-এর মাধ্যমে", 3.90, 9.65),
        ("output Q হয় 1—এটাই Set state!", 9.65, 15.44),
        ("এরপর S ও R দুটিই 0 করলেও cross-feedback wire-এর জন্য", 15.44, 20.75),
        ("Q আগের মান 1 ধরে রাখে—একে বলে Hold বা Memory state।", 20.75, 25.632),
    ],
    "seg_03_sr_reset_invalid": [
        ("এবার S = 0 আর R = 1 দিলে Clock edge-এ", 0.00, 3.96),
        ("G2 ও G4 active হয়ে Q = 0, Q-bar = 1 হয়—এটাই Reset state।", 3.96, 7.30),
        ("কিন্তু S ও R দুটিই 1 দিলে G1 ও G2-এর কারণে", 7.30, 13.97),
        ("Q ও Q-bar দুটিই 1 হওয়ার চেষ্টা করে—", 13.97, 19.36),
        ("তাই 1-1 হলো Invalid বা Forbidden state!", 19.36, 23.208),
    ],
    "seg_04_jk_toggle": [
        ("SR Flip-Flop-এর এই Invalid state solve করে JK Flip-Flop!", 0.00, 4.30),
        ("এখানে Q-bar থেকে G1-এ এবং Q থেকে G2-তে", 4.30, 6.54),
        ("extra feedback wire জোড়া থাকে।", 6.54, 10.11),
        ("তাই J = 1 আর K = 1 হলেও Race condition হয় না;", 10.11, 14.83),
        ("বরং প্রতিটি Clock pulse-এ output 0->1 ও 1->0 হয়—", 14.83, 18.99),
        ("একে বলে Toggle state!", 18.99, 22.896),
    ],
    "seg_05_d_t_flipflops": [
        ("JK বা SR-এর দুই input-এর মাঝে NOT gate বা Inverter বসালে", 0.00, 5.90),
        ("তৈরি হয় D Flip-Flop,", 5.90, 7.46),
        ("যেখানে D input সরাসরি Q-তে store হয়—", 7.46, 10.75),
        ("এটি RAM ও Register-এ কাজে লাগে।", 10.75, 13.31),
        ("আর J ও K wire একসাথে জুড়ে দিলে তৈরি হয় T Flip-Flop,", 13.31, 18.12),
        ("যা Binary Counter ও Frequency Divider-এ ব্যবহৃত হয়।", 18.12, 21.840),
    ],
    "seg_06_summary": [
        ("তাহলে এক নজরে: Set-Reset-এ SR, Toggle solution-এ JK,", 0.00, 5.41),
        ("Data storage-এ D এবং Counting-এ T Flip-Flop ব্যবহার হয়।", 5.41, 9.70),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 9.70, 15.96),
        ("ধন্যবাদ!", 15.96, 17.112),
    ],
}

SR_ROWS = [
    ("CLK", "S", "R", "Q(t+1)   State"),
    ("↑", "0", "0", "Q(t)     Hold / Memory"),
    ("↑", "0", "1", "0        Reset"),
    ("↑", "1", "0", "1        Set"),
    ("↑", "1", "1", "?        INVALID (Race!)"),
]

JK_ROWS = [
    ("CLK", "J", "K", "Q(t+1)   State"),
    ("↑", "0", "0", "Q(t)     Hold / Memory"),
    ("↑", "0", "1", "0        Reset"),
    ("↑", "1", "0", "1        Set"),
    ("↑", "1", "1", "Q'(t)    TOGGLE!"),
]


def load_ff_clips(audio_dir: Path) -> dict[str, tuple[Path, float]]:
    """Load all 7 Bengali+English Flip-Flop WAV clips."""
    clips: dict[str, tuple[Path, float]] = {}
    for seg_id in SEGMENT_IDS:
        wav_path = audio_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            raise FileNotFoundError(f"Missing voiceover clip: {wav_path}")
        clips[seg_id] = (wav_path, get_wav_duration(wav_path))
    return clips


def write_ff_srt(voice_spans: list[tuple[str, float, float]], srt_path: Path) -> Path:
    """Write a phrase-timed UTF-8 SRT file for the Flip-Flop tutorial."""
    blocks: list[str] = []
    cue_idx = 1
    for seg_id, t_start, dur in voice_spans:
        for phrase, cs, ce in resolve_segment_cues(t_start, dur, SEGMENT_CUES[seg_id]):
            blocks.append(
                f"{cue_idx}\n"
                f"{format_srt_timestamp(cs)} --> {format_srt_timestamp(ce)}\n"
                f"{phrase}\n"
            )
            cue_idx += 1
    srt_path.parent.mkdir(parents=True, exist_ok=True)
    srt_path.write_text("\n".join(blocks), encoding="utf-8")
    return srt_path


def make_pin_badge(label: str, color: str, width: float = 0.78, height: float = 0.32) -> VGroup:
    """Create a crisp pill badge for digital signals."""
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.09,
        fill_color="#0F172A",
        fill_opacity=0.96,
        stroke_color=color,
        stroke_width=1.9,
    )
    txt = Text(label, font="Consolas", font_size=13.0, color=color, weight=BOLD).move_to(bg.get_center())
    return VGroup(bg, txt).set_z_index(8)


def make_logic_gate(
    label: str,
    color: str = "#58C4DD",
    fill_color: str = "#111D38",
    width: float = 0.72,
    height: float = 0.52,
    nand: bool = True,
) -> VGroup:
    """Build an IEEE D-shaped AND/NAND gate symbol centered so inputs sit at x=-width/2."""
    hw, hh = width / 2.0, height / 2.0
    straight_x = hw - hh
    body = VMobject(color=color, fill_color=fill_color, fill_opacity=0.96, stroke_width=2.1)
    arc = Arc(radius=hh, start_angle=-PI / 2.0, angle=PI, arc_center=np.array([straight_x, 0.0, 0.0]))
    body.set_points_as_corners(
        [
            np.array([straight_x, hh, 0.0]),
            np.array([-hw, hh, 0.0]),
            np.array([-hw, -hh, 0.0]),
            np.array([straight_x, -hh, 0.0]),
        ]
    )
    body.append_points(arc.points)
    lbl = Text(label, font="Consolas", font_size=11.5, color="#EAEAF2", weight=BOLD).move_to(
        np.array([-0.04, 0.0, 0.0])
    )
    parts = [body, lbl]
    if nand:
        bubble = Circle(radius=0.06, color=color, fill_color="#090D18", fill_opacity=1.0, stroke_width=2.0).move_to(
            np.array([hw + 0.06, 0.0, 0.0])
        )
        parts.append(bubble)
    return VGroup(*parts).set_z_index(5)


def make_not_gate(color: str = "#4ECDC4") -> VGroup:
    """Build a compact IEEE NOT (Inverter) gate symbol centered at ORIGIN."""
    tri = Polygon(
        np.array([-0.15, 0.14, 0.0]),
        np.array([0.13, 0.0, 0.0]),
        np.array([-0.15, -0.14, 0.0]),
        color=color,
        fill_color="#111D38",
        fill_opacity=0.96,
        stroke_width=2.0,
    )
    bubble = Circle(radius=0.05, color=color, fill_color="#090D18", fill_opacity=1.0, stroke_width=1.8).move_to(
        np.array([0.18, 0.0, 0.0])
    )
    return VGroup(tri, bubble).set_z_index(6)


def make_mini_block_diagram(top_pin: str, bot_pin: str, accent: str = "#58C4DD") -> VGroup:
    """Create a compact Flip-Flop block diagram reference symbol."""
    box = RoundedRectangle(
        width=0.96,
        height=0.94,
        corner_radius=0.08,
        fill_color="#111D38",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.8,
    )
    t_lbl = Text(top_pin, font="Consolas", font_size=10.5, color="#C3E88D", weight=BOLD).move_to(
        box.get_left() + np.array([0.16, 0.25, 0.0])
    )
    b_lbl = Text(bot_pin, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(
        box.get_left() + np.array([0.16, -0.25, 0.0])
    )
    clk_tri = Polygon(
        box.get_left() + np.array([0.0, 0.09, 0.0]),
        box.get_left() + np.array([0.14, 0.0, 0.0]),
        box.get_left() + np.array([0.0, -0.09, 0.0]),
        color="#FFD166",
        fill_color="#FFD166",
        fill_opacity=0.4,
        stroke_width=1.4,
    )
    q_lbl = Text("Q", font="Consolas", font_size=10.5, color="#4ECDC4", weight=BOLD).move_to(
        box.get_right() + np.array([-0.15, 0.25, 0.0])
    )
    qb_lbl = Text("Q'", font="Consolas", font_size=10.5, color="#9FB3E8", weight=BOLD).move_to(
        box.get_right() + np.array([-0.16, -0.25, 0.0])
    )
    cap = Text("Block\nSymbol", font_size=9.5, color="#8D9EC4", line_spacing=1.0).move_to(
        box.get_bottom() + np.array([0.0, -0.22, 0.0])
    )
    in_stub1 = Line(box.get_left() + np.array([-0.20, 0.25, 0]), box.get_left() + np.array([0, 0.25, 0]), color=accent, stroke_width=1.6)
    in_stub2 = Line(box.get_left() + np.array([-0.20, 0.0, 0]), box.get_left(), color="#FFD166", stroke_width=1.6)
    in_stub3 = Line(box.get_left() + np.array([-0.20, -0.25, 0]), box.get_left() + np.array([0, -0.25, 0]), color=accent, stroke_width=1.6)
    out_stub1 = Line(box.get_right() + np.array([0, 0.25, 0]), box.get_right() + np.array([0.20, 0.25, 0]), color="#4ECDC4", stroke_width=1.6)
    out_stub2 = Line(box.get_right() + np.array([0, -0.25, 0]), box.get_right() + np.array([0.20, -0.25, 0]), color="#9FB3E8", stroke_width=1.6)
    return VGroup(box, t_lbl, b_lbl, clk_tri, q_lbl, qb_lbl, in_stub1, in_stub2, in_stub3, out_stub1, out_stub2, cap)


def make_table_group(
    rows: list[tuple[str, str, str, str]],
    center_x: float,
    top_y: float,
    row_step: float = 0.46,
) -> tuple[VGroup, list[float]]:
    """Build a crisp 4-column truth table and return (group, data_row_ys)."""
    col_xs = [center_x - 2.30, center_x - 1.45, center_x - 0.65, center_x + 1.25]
    grp = VGroup()
    row_ys: list[float] = []

    hdr_y = top_y
    hdr_bg = RoundedRectangle(
        width=5.72,
        height=0.38,
        corner_radius=0.07,
        fill_color="#172445",
        fill_opacity=0.96,
        stroke_color="#3B4F82",
        stroke_width=1.2,
    ).move_to(np.array([center_x, hdr_y, 0.0]))
    grp.add(hdr_bg)
    for x, htxt in zip(col_xs, rows[0]):
        t = Text(htxt, font="Consolas", font_size=13.0, color="#9FB3E8", weight=BOLD)
        t.move_to(np.array([x, hdr_y, 0.0])).set_z_index(2)
        grp.add(t)

    for r_idx, row in enumerate(rows[1:], start=1):
        y = hdr_y - r_idx * row_step
        row_ys.append(y)
        r_bg = RoundedRectangle(
            width=5.72,
            height=0.38,
            corner_radius=0.07,
            fill_color="#0F162A",
            fill_opacity=0.90,
            stroke_color="#253358",
            stroke_width=1.0,
        ).move_to(np.array([center_x, y, 0.0]))
        grp.add(r_bg)
        for c_idx, (x, cell_txt) in enumerate(zip(col_xs, row)):
            col = "#EAEAF2"
            if c_idx == 0:
                col = "#FFD166"
            elif c_idx == 3:
                if "INVALID" in cell_txt:
                    col = "#FF6B6B"
                elif "TOGGLE" in cell_txt or "Set" in cell_txt:
                    col = "#C3E88D"
                elif "Reset" in cell_txt:
                    col = "#7CE0F7"
                else:
                    col = "#B8C4E0"
            ct = Text(cell_txt, font="Consolas", font_size=12.8, color=col)
            ct.move_to(np.array([x, y, 0.0])).set_z_index(2)
            grp.add(ct)

    return grp, row_ys


def make_dt_tables(center_x: float, top_y: float) -> VGroup:
    """Build stacked compact D Flip-Flop & T Flip-Flop truth tables for left panel."""
    grp = VGroup()
    sections = [
        (
            "D Flip-Flop (Data: Q_next = D)",
            "#4ECDC4",
            [("CLK", "D", "Q(t+1)", "Mode"), ("↑", "0", "0", "Store 0"), ("↑", "1", "1", "Store 1")],
            top_y,
        ),
        (
            "T Flip-Flop (Toggle: Q_next = T XOR Q)",
            "#FFD166",
            [("CLK", "T", "Q(t+1)", "Mode"), ("↑", "0", "Q(t)", "Hold Bit"), ("↑", "1", "Q'(t)", "Toggle Bit")],
            top_y - 1.66,
        ),
    ]
    col_xs = [center_x - 2.30, center_x - 1.45, center_x - 0.50, center_x + 1.35]
    for title_str, accent, rows, sy in sections:
        sec_lbl = Text(title_str, font_size=14, color=accent, weight=BOLD).move_to(np.array([center_x, sy, 0.0]))
        grp.add(sec_lbl)
        for r_idx, row in enumerate(rows):
            y = sy - 0.36 - r_idx * 0.39
            bg = RoundedRectangle(
                width=5.72,
                height=0.34,
                corner_radius=0.06,
                fill_color="#172445" if r_idx == 0 else "#0F162A",
                fill_opacity=0.95,
                stroke_color="#3B4F82" if r_idx == 0 else "#253358",
                stroke_width=1.1,
            ).move_to(np.array([center_x, y, 0.0]))
            grp.add(bg)
            for c_idx, (x, cell_txt) in enumerate(zip(col_xs, row)):
                col = "#9FB3E8" if r_idx == 0 else ("#FFD166" if c_idx == 0 else ("#C3E88D" if "1" in cell_txt or "Toggle" in cell_txt else "#EAEAF2"))
                ct = Text(cell_txt, font="Consolas", font_size=12.5, color=col, weight=BOLD if r_idx == 0 else NORMAL)
                ct.move_to(np.array([x, y, 0.0])).set_z_index(2)
                grp.add(ct)
    return grp


def make_table_row_hl(center_x: float, y: float, color: str = "#FFD166") -> RoundedRectangle:
    """Create a glowing row highlight aligned cleanly to a truth-table row."""
    return RoundedRectangle(
        width=5.78,
        height=0.42,
        corner_radius=0.07,
        fill_color=color,
        fill_opacity=0.18,
        stroke_color=color,
        stroke_width=2.0,
    ).move_to(np.array([center_x, y, 0.0])).set_z_index(4)


class FlipFlopBengali(Scene):
    """Split-screen Bengali Digital Electronics tutorial with Gate-Level Wire Diagrams."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_ff_clips(root_dir / "media" / "audio" / "01_flip_flop_bengali")

        # --- Top Branding, Gradient Rule & Pill Status Banner ---
        logo_badge = make_brand_logo(root_dir / "assets" / "coder_accotax_logo.png")
        logo_badge.height = 0.68
        logo_badge.to_corner(UL, buff=0.18)

        bg_mark = (
            Text("Coder & AccoTax", font_size=56, color=WHITE, weight=BOLD)
            .set_opacity(0.045)
            .rotate(22 * DEGREES)
            .move_to(ORIGIN)
            .set_z_index(-1)
        )
        brand_ur = VGroup(
            Text("Coder & AccoTax", font_size=16, color="#EAEAF2", weight=BOLD),
            Text("www.codernaccotax.co.in", font_size=13, color="#7CE0F7"),
        ).arrange(DOWN, buff=0.05, aligned_edge=RIGHT).to_corner(UR, buff=0.18).set_z_index(10)

        title = Text("Flip-Flop: Wire Diagram & Working", font_size=30, color="#F2F2F8", weight=BOLD).to_edge(UP, buff=0.14)
        title_accent = Line(
            LEFT * 3.2,
            RIGHT * 3.2,
            stroke_width=2.6,
            color=["#4ECDC4", "#7CE0F7", "#FFD166"],
        ).next_to(title, DOWN, buff=0.06)

        status_txt = Text("1-Bit Clocked Memory: Block Symbol + Wire Diagram", font_size=18.5, color="#B8D4F8")
        status_pill = RoundedRectangle(
            width=max(status_txt.width + 0.56, 5.8),
            height=0.40,
            corner_radius=0.12,
            fill_color="#111A30",
            fill_opacity=0.92,
            stroke_color="#3A4E82",
            stroke_width=1.4,
        ).next_to(title_accent, DOWN, buff=0.08)
        status_txt.move_to(status_pill.get_center())
        status = VGroup(status_pill, status_txt)
        self.add(bg_mark, logo_badge, brand_ur)

        # --- Left Card: Truth Table + Mini Block Diagram Reference ---
        left_card = RoundedRectangle(
            width=6.28,
            height=5.38,
            corner_radius=0.14,
            fill_color="#0D1220",
            fill_opacity=0.94,
            stroke_color="#2D3B63",
            stroke_width=2.0,
        ).move_to(CODE_CARD_CENTER)
        left_hdr = RoundedRectangle(
            width=6.28,
            height=0.38,
            corner_radius=0.0,
            fill_color="#141C33",
            fill_opacity=0.96,
            stroke_width=0,
        ).move_to(np.array([LEFT_X, left_card.get_top()[1] - 0.19, 0.0]))
        left_hdr_lbl = Text("SR Flip-Flop  —  Truth Table & Block Symbol", font_size=14, color="#9FB3E8", weight=BOLD).move_to(
            left_hdr.get_center()
        ).set_z_index(2)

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
            "Rule: Q and Q' are ALWAYS Complements\nQ(t+1) = S + R'·Q(t)   (on ↑ CLK Edge)",
            font="Consolas",
            font_size=12.0,
            color="#7CE0F7",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())

        sr_table, sr_row_ys = make_table_group(SR_ROWS, LEFT_X, 1.12, row_step=0.46)

        # Left bottom split: Mini Block Symbol on left + Key Notes on right
        mini_block = make_mini_block_diagram("S", "R", accent="#58C4DD").move_to(np.array([LEFT_X - 2.02, -1.86, 0.0]))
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
            "• Block Diagram (left) vs Wire\n  Diagram (right) = 4 NAND Gates\n• Cross-feedback holds 1 Bit",
            font_size=12.8,
            color="#D2D8EE",
            line_spacing=1.22,
        ).move_to(left_foot.get_center())

        # --- Right Card: Live 4-NAND Gate-Level Wire Diagram ---
        right_card = RoundedRectangle(
            width=6.92,
            height=5.38,
            corner_radius=0.14,
            fill_color="#090D18",
            fill_opacity=0.88,
            stroke_color="#2D3B63",
            stroke_width=2.0,
        ).move_to(RIGHT_CARD_CENTER)
        right_hdr = RoundedRectangle(
            width=6.92,
            height=0.38,
            corner_radius=0.0,
            fill_color="#141C33",
            fill_opacity=0.96,
            stroke_width=0,
        ).move_to(np.array([RIGHT_X, right_card.get_top()[1] - 0.19, 0.0]))
        right_hdr_lbl = Text("4-NAND Gate-Level Wire Diagram — Live Signals", font_size=14, color="#9FB3E8", weight=BOLD).move_to(
            right_hdr.get_center()
        ).set_z_index(2)

        # Gate coordinates inside right_card (x in [-0.11, 6.81], y in [-2.77, 2.23])
        pin_x = 0.46
        out_x = 6.08
        y_top_pin, y_clk_pin, y_bot_pin = 1.56, 0.72, -0.12

        g1 = make_logic_gate("G1", color="#58C4DD", nand=True).move_to(np.array([2.02, 1.46, 0.0]))
        g2 = make_logic_gate("G2", color="#58C4DD", nand=True).move_to(np.array([2.02, -0.02, 0.0]))
        g3 = make_logic_gate("G3", color="#4ECDC4", nand=True).move_to(np.array([4.30, 1.36, 0.0]))
        g4 = make_logic_gate("G4", color="#4ECDC4", nand=True).move_to(np.array([4.30, 0.08, 0.0]))

        # Left walls & bubble nose tips
        g1_l, g1_r = 2.02 - 0.36, 2.02 + 0.48
        g2_l, g2_r = 2.02 - 0.36, 2.02 + 0.48
        g3_l, g3_r = 4.30 - 0.36, 4.30 + 0.48
        g4_l, g4_r = 4.30 - 0.36, 4.30 + 0.48

        pin_s = make_pin_badge("S = 0", "#8D9EC4").move_to(np.array([pin_x, y_top_pin, 0.0]))
        pin_c = make_pin_badge("CLK ↑", "#FFD166").move_to(np.array([pin_x, y_clk_pin, 0.0]))
        pin_r = make_pin_badge("R = 0", "#8D9EC4").move_to(np.array([pin_x, y_bot_pin, 0.0]))
        pin_q = make_pin_badge("Q = 0", "#4ECDC4", width=0.92, height=0.38).move_to(np.array([out_x, 1.36, 0.0]))
        pin_qb = make_pin_badge("Q'= 1", "#9FB3E8", width=0.92, height=0.38).move_to(np.array([out_x, 0.08, 0.0]))

        # Input wires + Clock split junction (x=1.40 leaves [0.85..1.40] open for NOT/T)
        wire_s = Line(np.array([pin_x + 0.39, y_top_pin, 0]), np.array([g1_l, y_top_pin, 0]), color="#455B8F", stroke_width=2.8)
        wire_r = Line(np.array([pin_x + 0.39, y_bot_pin, 0]), np.array([g2_l, y_bot_pin, 0]), color="#455B8F", stroke_width=2.8)
        clk_split = VMobject(color="#FFD166", stroke_width=2.6)
        clk_split.set_points_as_corners(
            [
                np.array([g1_l, 1.36, 0]),
                np.array([1.40, 1.36, 0]),
                np.array([1.40, 0.08, 0]),
                np.array([g2_l, 0.08, 0]),
            ]
        )
        wire_c = Line(np.array([pin_x + 0.39, y_clk_pin, 0]), np.array([1.40, y_clk_pin, 0]), color="#FFD166", stroke_width=2.8)
        clk_dot = Dot(np.array([1.40, y_clk_pin, 0]), radius=0.055, color="#FFD166").set_z_index(7)

        # Steering to Latch wires (G1->G3 and G2->G4)
        wire_g1_g3 = Line(np.array([g1_r, 1.46, 0]), np.array([g3_l, 1.46, 0]), color="#58C4DD", stroke_width=2.8)
        wire_g2_g4 = Line(np.array([g2_r, -0.02, 0]), np.array([g4_l, -0.02, 0]), color="#58C4DD", stroke_width=2.8)

        # Cross-coupled latch feedback X-wires inside central corridor x in [3.54, 5.04]
        fb_q_to_g4 = VMobject(color="#4ECDC4", stroke_width=2.5)
        fb_q_to_g4.set_points_as_corners(
            [
                np.array([5.04, 1.36, 0]),
                np.array([5.04, 0.96, 0]),
                np.array([3.56, 0.48, 0]),
                np.array([3.56, 0.20, 0]),
                np.array([g4_l, 0.20, 0]),
            ]
        )
        fb_qb_to_g3 = VMobject(color="#9FB3E8", stroke_width=2.5)
        fb_qb_to_g3.set_points_as_corners(
            [
                np.array([5.04, 0.08, 0]),
                np.array([5.04, 0.48, 0]),
                np.array([3.56, 0.96, 0]),
                np.array([3.56, 1.24, 0]),
                np.array([g3_l, 1.24, 0]),
            ]
        )
        dot_q = Dot(np.array([5.04, 1.36, 0]), radius=0.055, color="#4ECDC4").set_z_index(7)
        dot_qb = Dot(np.array([5.04, 0.08, 0]), radius=0.055, color="#9FB3E8").set_z_index(7)

        wire_q = Line(np.array([g3_r, 1.36, 0]), np.array([out_x - 0.46, 1.36, 0]), color="#4ECDC4", stroke_width=2.8)
        wire_qb = Line(np.array([g4_r, 0.08, 0]), np.array([out_x - 0.46, 0.08, 0]), color="#9FB3E8", stroke_width=2.8)

        # Lower readout cards inside right_card
        mode_pill = RoundedRectangle(
            width=6.00,
            height=0.40,
            corner_radius=0.09,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.4,
        ).move_to(np.array([RIGHT_X, -1.06, 0.0]))
        mode_txt = Text("4-NAND Wire Diagram Ready  |  Cross-Feedback Active", font_size=13.5, color="#B8D4F8").move_to(
            mode_pill.get_center()
        )

        vars_pill = RoundedRectangle(
            width=6.00,
            height=0.40,
            corner_radius=0.09,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.4,
        ).move_to(np.array([RIGHT_X, -1.66, 0.0]))
        vars_txt = Text("CLK: --   |   S = 0, R = 0   ->   Q = 0, Q' = 1", font="Consolas", font_size=13.2, color="#EAEAF2").move_to(
            vars_pill.get_center()
        )

        trace_text = Text("Initial State: Reset (Q = 0, Q' = 1)", font_size=15.5, color="#EAEAF2").move_to(
            np.array([RIGHT_X, TRACE_Y, 0.0])
        )
        trace_box = SurroundingRectangle(trace_text, color="#3D4C7A", buff=0.13, corner_radius=0.08)

        # --- Subtitle & SRT Engine ---
        self.always_update_mobjects = True
        self.voice_spans: list[tuple[str, float, float]] = []
        live_cues: list[tuple[float, float, VGroup]] = []
        active_cue_idx = [-1]
        subtitle_host = VGroup().set_z_index(20)
        self.add(subtitle_host)

        def update_subtitle(mob: VMobject, dt: float = 0.0) -> None:
            t = self.renderer.time
            found = -1
            for idx, (cs, ce, _) in enumerate(live_cues):
                if cs <= t <= ce:
                    found = idx
                    break
            if found != active_cue_idx[0]:
                active_cue_idx[0] = found
                if found >= 0:
                    mob.become(live_cues[found][2])
                else:
                    mob.become(VGroup())

        subtitle_host.add_updater(update_subtitle)

        def start_voice(seg_id: str) -> tuple[float, float]:
            wav_path, dur = clip_map[seg_id]
            t0 = self.renderer.time
            self.add_sound(str(wav_path))
            self.voice_spans.append((seg_id, t0, dur))
            for phrase, cs, ce in resolve_segment_cues(t0, dur, SEGMENT_CUES[seg_id]):
                pill = make_subtitle_pill(phrase)
                pill.move_to(np.array([0.0, SUBTITLE_Y, 0.0]))
                live_cues.append((cs, ce, pill))
            return t0, t0 + dur + 0.45

        def wait_until(target_t: float) -> None:
            rem = target_t - self.renderer.time
            if rem > 0.04:
                self.wait(rem, frozen_frame=False)

        def set_status(msg: str, color: str = YELLOW) -> None:
            nt = Text(msg, font_size=18.5, color=color, weight=BOLD)
            npill = RoundedRectangle(
                width=max(nt.width + 0.56, 5.8),
                height=0.40,
                corner_radius=0.12,
                fill_color="#111A30",
                fill_opacity=0.94,
                stroke_color=color,
                stroke_width=1.5,
            ).move_to(status_pill.get_center())
            nt.move_to(npill.get_center())
            self.play(Transform(status, VGroup(npill, nt)), run_time=0.4)

        def set_trace(msg: str, color: str = "#EAEAF2") -> None:
            nt = Text(msg, font_size=15.5, color=color).move_to(np.array([RIGHT_X, TRACE_Y, 0.0]))
            nb = SurroundingRectangle(nt, color=color, buff=0.13, corner_radius=0.08)
            self.play(Transform(trace_text, nt), Transform(trace_box, nb), run_time=0.4)

        def set_mode_vars(mode_str: str, mode_col: str, vars_str: str) -> None:
            nm = Text(mode_str, font_size=13.5, color=mode_col, weight=BOLD).move_to(mode_pill.get_center())
            nv = Text(vars_str, font="Consolas", font_size=13.2, color="#EAEAF2").move_to(vars_pill.get_center())
            self.play(Transform(mode_txt, nm), Transform(vars_txt, nv), run_time=0.35)

        def update_wire_state(
            top_lbl: str,
            top_col: str,
            bot_lbl: str,
            bot_col: str,
            g13_col: str,
            g24_col: str,
            q_lbl: str,
            q_col: str,
            qb_lbl: str,
            qb_col: str,
            clk_pulse: bool = True,
        ) -> None:
            anims = [
                Transform(pin_s, make_pin_badge(top_lbl, top_col).move_to(pin_s.get_center())),
                Transform(pin_r, make_pin_badge(bot_lbl, bot_col).move_to(pin_r.get_center())),
                wire_s.animate.set_color(top_col),
                wire_r.animate.set_color(bot_col),
                wire_g1_g3.animate.set_color(g13_col),
                wire_g2_g4.animate.set_color(g24_col),
                wire_q.animate.set_color(q_col),
                wire_qb.animate.set_color(qb_col),
                fb_q_to_g4.animate.set_color(q_col),
                fb_qb_to_g3.animate.set_color(qb_col),
                dot_q.animate.set_color(q_col),
                dot_qb.animate.set_color(qb_col),
                Transform(pin_q, make_pin_badge(q_lbl, q_col, width=0.92, height=0.38).move_to(pin_q.get_center())),
                Transform(pin_qb, make_pin_badge(qb_lbl, qb_col, width=0.92, height=0.38).move_to(pin_qb.get_center())),
            ]
            if clk_pulse:
                anims.extend(
                    [
                        Indicate(pin_c, color="#FFD166", scale_factor=1.10),
                        Indicate(clk_split, color="#FFD166"),
                    ]
                )
            self.play(*anims, run_time=1.05)

        wire_diagram_mobs = VGroup(
            g1,
            g2,
            g3,
            g4,
            pin_s,
            pin_c,
            pin_r,
            pin_q,
            pin_qb,
            wire_s,
            wire_r,
            wire_c,
            clk_split,
            clk_dot,
            wire_g1_g3,
            wire_g2_g4,
            fb_q_to_g4,
            fb_qb_to_g3,
            dot_q,
            dot_qb,
            wire_q,
            wire_qb,
        )

        # --- Segment 1 (16.73s): Intro + Block Symbol & Gate-Level Wire Diagram ---
        t0, t_end = start_voice("seg_01_intro")
        self.play(
            FadeIn(title, shift=DOWN * 0.12),
            Create(title_accent),
            FadeIn(status),
            FadeIn(left_card),
            FadeIn(left_hdr),
            FadeIn(left_hdr_lbl),
            FadeIn(rule_pill),
            FadeIn(rule_txt),
            FadeIn(sr_table),
            FadeIn(mini_block),
            FadeIn(left_foot),
            FadeIn(left_foot_txt),
            FadeIn(right_card),
            FadeIn(right_hdr),
            FadeIn(right_hdr_lbl),
            run_time=1.1,
        )
        self.play(
            LaggedStart(*[FadeIn(g) for g in (g1, g2, g3, g4)], lag_ratio=0.10),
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
            FadeIn(VGroup(clk_dot, dot_q, dot_qb, pin_s, pin_c, pin_r, pin_q, pin_qb)),
            FadeIn(VGroup(mode_pill, mode_txt, vars_pill, vars_txt, trace_box, trace_text)),
            run_time=2.2,
        )
        wait_until(t0 + 9.2)
        self.play(
            Indicate(mini_block, color="#FFD166"),
            Indicate(fb_q_to_g4, color="#4ECDC4"),
            Indicate(fb_qb_to_g3, color="#9FB3E8"),
            run_time=1.2,
        )
        wait_until(t_end)

        # --- Segment 1B (22.18s): WHY Flip-Flop? Combinational Wire vs Cross-Coupled Latch Wire ---
        t0, t_end = start_voice("seg_01b_why_flipflop")
        live_stage = VGroup(
            left_card,
            left_hdr,
            left_hdr_lbl,
            rule_pill,
            rule_txt,
            sr_table,
            mini_block,
            left_foot,
            left_foot_txt,
            right_card,
            right_hdr,
            right_hdr_lbl,
            wire_diagram_mobs,
            mode_pill,
            mode_txt,
            vars_pill,
            vars_txt,
            trace_box,
            trace_text,
        )
        set_status("Why Flip-Flop Instead of Combinational Logic Gates?", color="#FFD166")
        self.play(FadeOut(live_stage), run_time=0.55)

        comb_center = np.array([-3.42, 0.06, 0.0])
        seq_center = np.array([3.42, 0.06, 0.0])
        comb_card = RoundedRectangle(
            width=6.30, height=4.45, corner_radius=0.14, fill_color="#170D14", fill_opacity=0.94, stroke_color="#FF6B6B", stroke_width=2.0
        ).move_to(comb_center)
        comb_hdr = RoundedRectangle(width=6.30, height=0.42, corner_radius=0.0, fill_color="#2A121C", fill_opacity=0.98, stroke_width=0).move_to(
            np.array([comb_center[0], comb_card.get_top()[1] - 0.21, 0.0])
        )
        comb_hdr_lbl = Text("PROBLEM: Combinational Gate (0 Memory)", font_size=14.5, color="#FF8A8A", weight=BOLD).move_to(comb_hdr.get_center())

        seq_card = RoundedRectangle(
            width=6.30, height=4.45, corner_radius=0.14, fill_color="#0A1626", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=2.0
        ).move_to(seq_center)
        seq_hdr = RoundedRectangle(width=6.30, height=0.42, corner_radius=0.0, fill_color="#10283E", fill_opacity=0.98, stroke_width=0).move_to(
            np.array([seq_center[0], seq_card.get_top()[1] - 0.21, 0.0])
        )
        seq_hdr_lbl = Text("SOLUTION: Cross-Coupled Gate Feedback (1-Bit)", font_size=14.5, color="#7CE0F7", weight=BOLD).move_to(seq_hdr.get_center())

        vs_circle = Circle(radius=0.30, fill_color="#141E36", fill_opacity=1.0, stroke_color="#FFD166", stroke_width=2.2).move_to(
            np.array([0.0, 0.06, 0.0])
        ).set_z_index(12)
        vs_txt = Text("VS", font_size=15, color="#FFD166", weight=BOLD).move_to(vs_circle.get_center()).set_z_index(13)

        # Left: True IEEE AND Gate Wire Diagram
        and_gate = make_logic_gate("AND", color="#C3E88D", fill_color="#231624", width=1.18, height=0.82, nand=False).move_to(
            np.array([comb_center[0], 0.38, 0.0])
        )
        c_in_a = make_pin_badge("A = 1", "#C3E88D", width=0.84).move_to(np.array([comb_center[0] - 2.08, 0.64, 0.0]))
        c_in_b = make_pin_badge("B = 1", "#C3E88D", width=0.84).move_to(np.array([comb_center[0] - 2.08, 0.12, 0.0]))
        c_out_y = make_pin_badge("Y = 1", "#C3E88D", width=0.90).move_to(np.array([comb_center[0] + 2.02, 0.38, 0.0]))
        c_wire_a = Line(c_in_a.get_right(), np.array([comb_center[0] - 0.59, 0.64, 0.0]), color="#C3E88D", stroke_width=2.8)
        c_wire_b = Line(c_in_b.get_right(), np.array([comb_center[0] - 0.59, 0.12, 0.0]), color="#C3E88D", stroke_width=2.8)
        c_wire_y = Line(np.array([comb_center[0] + 0.59, 0.38, 0.0]), c_out_y.get_left(), color="#C3E88D", stroke_width=2.8)
        comb_note = Text("Inputs ON -> Output Y = 1 (No Feedback Wire)", font_size=14.5, color="#C3E88D").move_to(
            np.array([comb_center[0], -1.35, 0.0])
        )
        comb_note_box = SurroundingRectangle(comb_note, color="#4B5A87", buff=0.14, corner_radius=0.08)

        # Right: Real 2-NAND Cross-Coupled Latch Wire Diagram
        sg1 = make_logic_gate("G3", color="#4ECDC4", width=0.80, height=0.56, nand=True).move_to(np.array([seq_center[0] + 0.12, 0.94, 0.0]))
        sg2 = make_logic_gate("G4", color="#4ECDC4", width=0.80, height=0.56, nand=True).move_to(np.array([seq_center[0] + 0.12, -0.22, 0.0]))
        s_in_top = make_pin_badge("S' = 0", "#C3E88D", width=0.90).move_to(np.array([seq_center[0] - 2.04, 1.08, 0.0]))
        s_in_bot = make_pin_badge("R' = 1", "#8D9EC4", width=0.90).move_to(np.array([seq_center[0] - 2.04, -0.36, 0.0]))
        s_out_q = make_pin_badge("Q = 1", "#4ECDC4", width=0.90).move_to(np.array([seq_center[0] + 2.06, 0.94, 0.0]))
        s_out_qb = make_pin_badge("Q'= 0", "#7C8DB8", width=0.90).move_to(np.array([seq_center[0] + 2.06, -0.22, 0.0]))

        sw_t = Line(s_in_top.get_right(), np.array([seq_center[0] - 0.28, 1.08, 0.0]), color="#C3E88D", stroke_width=2.8)
        sw_b = Line(s_in_bot.get_right(), np.array([seq_center[0] - 0.28, -0.36, 0.0]), color="#8D9EC4", stroke_width=2.8)
        sw_q = Line(np.array([seq_center[0] + 0.64, 0.94, 0.0]), s_out_q.get_left(), color="#4ECDC4", stroke_width=3.0)
        sw_qb = Line(np.array([seq_center[0] + 0.64, -0.22, 0.0]), s_out_qb.get_left(), color="#7C8DB8", stroke_width=3.0)

        sfb_1 = VMobject(color="#4ECDC4", stroke_width=2.6)
        sfb_1.set_points_as_corners(
            [
                np.array([seq_center[0] + 1.04, 0.94, 0]),
                np.array([seq_center[0] + 1.04, 0.58, 0]),
                np.array([seq_center[0] - 0.64, 0.14, 0]),
                np.array([seq_center[0] - 0.64, -0.08, 0]),
                np.array([seq_center[0] - 0.28, -0.08, 0]),
            ]
        )
        sfb_2 = VMobject(color="#9FB3E8", stroke_width=2.6)
        sfb_2.set_points_as_corners(
            [
                np.array([seq_center[0] + 1.04, -0.22, 0]),
                np.array([seq_center[0] + 1.04, 0.14, 0]),
                np.array([seq_center[0] - 0.64, 0.58, 0]),
                np.array([seq_center[0] - 0.64, 0.80, 0]),
                np.array([seq_center[0] - 0.28, 0.80, 0]),
            ]
        )
        fb_tag = Text("Cross-Feedback Wires Lock Bit!", font_size=12.5, color="#4ECDC4", weight=BOLD).move_to(
            np.array([seq_center[0] + 0.08, -0.84, 0.0])
        )
        seq_note = Text("Triggered -> Cross-Feedback locks Q = 1", font_size=14.5, color="#7CE0F7").move_to(
            np.array([seq_center[0], -1.42, 0.0])
        )
        seq_note_box = SurroundingRectangle(seq_note, color="#4ECDC4", buff=0.14, corner_radius=0.08)

        takeaway_txt = Text(
            "Combinational: Output drops when input stops   |   Flip-Flop: Cross-Feedback Wires hold 1 Bit!",
            font_size=15,
            color="#EAEAF2",
        ).move_to(np.array([0.0, -2.56, 0.0]))
        takeaway_pill = RoundedRectangle(
            width=12.6, height=0.50, corner_radius=0.10, fill_color="#111A30", fill_opacity=0.95, stroke_color="#58C4DD", stroke_width=1.5
        ).move_to(takeaway_txt.get_center())

        self.play(
            FadeIn(VGroup(comb_card, comb_hdr, comb_hdr_lbl, seq_card, seq_hdr, seq_hdr_lbl, vs_circle, vs_txt)),
            FadeIn(VGroup(and_gate, c_in_a, c_in_b, c_out_y, comb_note_box, comb_note)),
            Create(c_wire_a),
            Create(c_wire_b),
            Create(c_wire_y),
            FadeIn(VGroup(sg1, sg2, s_in_top, s_in_bot, s_out_q, s_out_qb, fb_tag, seq_note_box, seq_note)),
            Create(sw_t),
            Create(sw_b),
            Create(sw_q),
            Create(sw_qb),
            Create(sfb_1),
            Create(sfb_2),
            FadeIn(takeaway_pill),
            FadeIn(takeaway_txt),
            run_time=1.4,
        )
        wait_until(t0 + 6.5)

        n_comb = Text("Inputs OFF -> Output Lost! (0 Memory)", font_size=14.5, color="#FF6B6B", weight=BOLD).move_to(comb_note.get_center())
        nb_comb = SurroundingRectangle(n_comb, color="#FF6B6B", buff=0.14, corner_radius=0.08)
        self.play(
            Transform(c_in_a, make_pin_badge("A = 0", "#FF6B6B", width=0.84).move_to(c_in_a.get_center())),
            Transform(c_in_b, make_pin_badge("B = 0", "#FF6B6B", width=0.84).move_to(c_in_b.get_center())),
            Transform(c_out_y, make_pin_badge("Y = 0", "#FF6B6B", width=0.90).move_to(c_out_y.get_center())),
            c_wire_a.animate.set_color("#FF6B6B"),
            c_wire_b.animate.set_color("#FF6B6B"),
            c_wire_y.animate.set_color("#FF6B6B"),
            Transform(comb_note, n_comb),
            Transform(comb_note_box, nb_comb),
            run_time=1.5,
        )
        wait_until(t0 + 13.0)

        # Idle/Hold inputs on Latch (S'=1, R'=1) -> Cross-feedback holds Q = 1!
        n_seq = Text("Inputs Idle -> Feedback STILL holds Q = 1!", font_size=14.5, color="#C3E88D", weight=BOLD).move_to(seq_note.get_center())
        nb_seq = SurroundingRectangle(n_seq, color="#C3E88D", buff=0.14, corner_radius=0.08)
        self.play(
            Transform(s_in_top, make_pin_badge("S' = 1", "#8D9EC4", width=0.90).move_to(s_in_top.get_center())),
            sw_t.animate.set_color("#8D9EC4"),
            Indicate(sfb_1, color="#FFD166"),
            Indicate(sfb_2, color="#FFD166"),
            Indicate(s_out_q, color="#4ECDC4"),
            Transform(seq_note, n_seq),
            Transform(seq_note_box, nb_seq),
            run_time=1.5,
        )
        self.play(Indicate(takeaway_pill, color="#7CE0F7"), run_time=1.0)
        wait_until(t_end)

        comp_stage = VGroup(
            comb_card,
            comb_hdr,
            comb_hdr_lbl,
            seq_card,
            seq_hdr,
            seq_hdr_lbl,
            vs_circle,
            vs_txt,
            and_gate,
            c_wire_a,
            c_wire_b,
            c_wire_y,
            c_in_a,
            c_in_b,
            c_out_y,
            comb_note_box,
            comb_note,
            sg1,
            sg2,
            s_in_top,
            s_in_bot,
            s_out_q,
            s_out_qb,
            sw_t,
            sw_b,
            sw_q,
            sw_qb,
            sfb_1,
            sfb_2,
            fb_tag,
            seq_note_box,
            seq_note,
            takeaway_pill,
            takeaway_txt,
        )
        self.play(FadeOut(comp_stage), FadeIn(live_stage), run_time=0.75)

        # --- Segment 2 (25.90s): SR Wire Diagram — SET (1,0) & HOLD (0,0) ---
        t0, t_end = start_voice("seg_02_sr_set_hold")
        set_status("SR Wire Diagram: SET State (S=1, R=0) & HOLD State (0,0)", color="#C3E88D")
        row_hl = make_table_row_hl(LEFT_X, sr_row_ys[2], color="#C3E88D")
        self.play(Create(row_hl), run_time=0.5)
        update_wire_state(
            "S = 1", "#C3E88D",
            "R = 0", "#455B8F",
            "#58C4DD", "#9FB3E8",
            "Q = 1", "#C3E88D",
            "Q'= 0", "#7C8DB8",
            clk_pulse=True,
        )
        self.play(Indicate(g1, color="#C3E88D"), Indicate(g3, color="#C3E88D"), run_time=1.0)
        set_mode_vars("SET State: G1 -> G3 drives Q = 1, Q' = 0", "#C3E88D", "CLK: ↑   |   S = 1, R = 0   ->   Q = 1, Q' = 0")
        set_trace("SET (S=1, R=0): G1 outputs 0 -> G3 forces Q = 1!", color="#C3E88D")
        wait_until(t0 + 13.0)

        # HOLD (S=0, R=0)
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, sr_row_ys[0], color="#4ECDC4")), run_time=0.5)
        update_wire_state(
            "S = 0", "#455B8F",
            "R = 0", "#455B8F",
            "#7C8DB8", "#7C8DB8",
            "Q = 1", "#4ECDC4",
            "Q'= 0", "#7C8DB8",
            clk_pulse=True,
        )
        self.play(Indicate(fb_q_to_g4, color="#4ECDC4"), Indicate(fb_qb_to_g3, color="#4ECDC4"), run_time=1.0)
        set_mode_vars("HOLD State: Cross-Feedback Wires retain Q = 1!", "#4ECDC4", "CLK: ↑   |   S = 0, R = 0   ->   Q = 1 (Memory!)")
        set_trace("HOLD (S=0, R=0): Cross-feedback holds Q = 1!", color="#4ECDC4")
        wait_until(t_end)

        # --- Segment 3 (24.70s): SR Wire Diagram — RESET (0,1) & INVALID (1,1) ---
        t0, t_end = start_voice("seg_03_sr_reset_invalid")
        set_status("SR Wire Diagram: RESET (0,1) & INVALID / FORBIDDEN (1,1)", color="#FF8A8A")
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, sr_row_ys[1], color="#7CE0F7")), run_time=0.5)
        update_wire_state(
            "S = 0", "#455B8F",
            "R = 1", "#7CE0F7",
            "#9FB3E8", "#7CE0F7",
            "Q = 0", "#7CE0F7",
            "Q'= 1", "#C3E88D",
            clk_pulse=True,
        )
        self.play(Indicate(g2, color="#7CE0F7"), Indicate(g4, color="#7CE0F7"), run_time=0.9)
        set_mode_vars("RESET State: G2 -> G4 sets Q' = 1, Q = 0", "#7CE0F7", "CLK: ↑   |   S = 0, R = 1   ->   Q = 0, Q' = 1")
        set_trace("RESET (S=0, R=1): G2 & G4 reset Q = 0, Q' = 1!", color="#7CE0F7")
        wait_until(t0 + 11.2)

        # INVALID (S=1, R=1)
        self.play(Transform(row_hl, make_table_row_hl(LEFT_X, sr_row_ys[3], color="#FF6B6B")), run_time=0.5)
        update_wire_state(
            "S = 1", "#FF6B6B",
            "R = 1", "#FF6B6B",
            "#FF6B6B", "#FF6B6B",
            "Q = 1?", "#FF6B6B",
            "Q'= 1?", "#FF6B6B",
            clk_pulse=True,
        )
        self.play(Indicate(g1, color="#FF6B6B"), Indicate(g2, color="#FF6B6B"), Indicate(g3, color="#FF6B6B"), Indicate(g4, color="#FF6B6B"), run_time=1.0)
        set_mode_vars("FORBIDDEN State: Both Q & Q' forced to 1!", "#FF6B6B", "CLK: ↑   |   S = 1, R = 1   ->   INVALID (Race!)")
        set_trace("S=1, R=1 INVALID! Breaks Q != Q' (Race Condition)", color="#FF6B6B")
        wait_until(t_end)

        # --- Segment 4 (22.90s): JK Flip-Flop Wire Diagram (Outer Q/Q' Feedback!) ---
        t0, t_end = start_voice("seg_04_jk_toggle")
        set_status("JK Wire Diagram: Q'->G1 & Q->G2 Feedback Fixes 1-1!", color="#FFD166")

        jk_table, jk_row_ys = make_table_group(JK_ROWS, LEFT_X, 1.12, row_step=0.46)
        jk_mini_block = make_mini_block_diagram("J", "K", accent="#FFD166").move_to(mini_block.get_center())
        new_left_hdr = Text("JK Flip-Flop  —  Truth Table & Block Symbol", font_size=14, color="#FFD166", weight=BOLD).move_to(
            left_hdr.get_center()
        )
        new_rule_txt = Text(
            "Wire Change: Q' feeds G1(J),  Q feeds G2(K)!\nQ(t+1) = J·Q'(t) + K'·Q(t)   (No Invalid State!)",
            font="Consolas",
            font_size=11.6,
            color="#FFD166",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())
        new_foot_txt = Text(
            "• Outer wires stop G1 & G2 from\n  firing together at J=1, K=1\n• Output toggles every ↑ CLK!",
            font_size=12.8,
            color="#D2D8EE",
            line_spacing=1.22,
        ).move_to(left_foot.get_center())

        # Outer JK feedback wires cleanly outside top (y=1.94) & bottom (y=-0.52)
        jk_fb_qb_to_g1 = VMobject(color="#4ECDC4", stroke_width=2.5)
        jk_fb_qb_to_g1.set_points_as_corners(
            [
                np.array([5.32, 0.08, 0]),
                np.array([5.32, 1.94, 0]),
                np.array([1.48, 1.94, 0]),
                np.array([1.48, 1.46, 0]),
                np.array([g1_l, 1.46, 0]),
            ]
        )
        jk_fb_q_to_g2 = VMobject(color="#FFD166", stroke_width=2.5)
        jk_fb_q_to_g2.set_points_as_corners(
            [
                np.array([5.20, 1.36, 0]),
                np.array([5.20, -0.52, 0]),
                np.array([1.48, -0.52, 0]),
                np.array([1.48, -0.02, 0]),
                np.array([g2_l, -0.02, 0]),
            ]
        )
        dot_jk_qb = Dot(np.array([5.32, 0.08, 0]), radius=0.05, color="#4ECDC4").set_z_index(7)
        dot_jk_q = Dot(np.array([5.20, 1.36, 0]), radius=0.05, color="#FFD166").set_z_index(7)

        self.play(
            Transform(left_hdr_lbl, new_left_hdr),
            Transform(rule_txt, new_rule_txt),
            FadeOut(sr_table),
            FadeIn(jk_table),
            Transform(mini_block, jk_mini_block),
            Transform(left_foot_txt, new_foot_txt),
            Transform(row_hl, make_table_row_hl(LEFT_X, jk_row_ys[3], color="#FFD166")),
            Create(jk_fb_qb_to_g1),
            Create(jk_fb_q_to_g2),
            FadeIn(dot_jk_qb),
            FadeIn(dot_jk_q),
            run_time=1.3,
        )

        # Toggle #1: Q=0 -> Q=1 (with J=1, K=1)
        update_wire_state(
            "J = 1", "#FFD166",
            "K = 1", "#FFD166",
            "#FFD166", "#58C4DD",
            "Q = 1", "#C3E88D",
            "Q'= 0", "#7C8DB8",
            clk_pulse=True,
        )
        set_mode_vars("TOGGLE #1: Q' Feedback triggers G1 -> Q = 1!", "#C3E88D", "CLK: ↑   |   J = 1, K = 1   ->   Q: 0 -> 1")
        set_trace("JK Toggle (J=1, K=1): Flips Q: 0 -> 1 cleanly!", color="#FFD166")
        wait_until(t0 + 12.2)

        # Toggle #2: Q=1 -> Q=0!
        self.play(Indicate(jk_fb_q_to_g2, color="#FFD166"), run_time=0.8)
        update_wire_state(
            "J = 1", "#FFD166",
            "K = 1", "#FFD166",
            "#58C4DD", "#4ECDC4",
            "Q = 0", "#7CE0F7",
            "Q'= 1", "#C3E88D",
            clk_pulse=True,
        )
        set_mode_vars("TOGGLE #2: Q Feedback triggers G2 -> Q = 0!", "#7CE0F7", "CLK: ↑   |   J = 1, K = 1   ->   Q: 1 -> 0")
        set_trace("Next ↑ CLK: Outer feedback flips Q: 1 -> 0!", color="#4ECDC4")
        wait_until(t_end)

        # --- Segment 5 (21.84s): D Flip-Flop (NOT Wire) & T Flip-Flop (Tied J=K Wire) ---
        t0, t_end = start_voice("seg_05_d_t_flipflops")
        set_status("D (NOT Gate Wire) & T (Tied J=K Wire) Flip-Flops", color="#7CE0F7")

        dt_tables = make_dt_tables(LEFT_X, 1.15)
        d_left_hdr = Text("D & T Flip-Flops  —  Truth Tables & Uses", font_size=14, color="#7CE0F7", weight=BOLD).move_to(
            left_hdr.get_center()
        )
        d_rule_txt = Text(
            "D Flip-Flop: NOT gate ties K = D'  -> Q_next = D\nT Flip-Flop: Single wire J = K = T -> Q_next = T^Q",
            font="Consolas",
            font_size=11.4,
            color="#7CE0F7",
            line_spacing=1.15,
        ).move_to(rule_pill.get_center())
        d_foot_box = RoundedRectangle(
            width=5.78,
            height=0.64,
            corner_radius=0.09,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.3,
        ).move_to(np.array([LEFT_X, -2.28, 0.0]))
        d_foot_txt = Text(
            "D-FF: RAM, Registers   |   T-FF: Binary Counters, Clock ÷ 2",
            font_size=13.0,
            color="#D2D8EE",
        ).move_to(d_foot_box.get_center())

        # Build NOT gate + Inverter branch wire cleanly inside x in [0.96, 1.40]
        not_gate = make_not_gate(color="#4ECDC4").move_to(np.array([1.18, -0.12, 0.0]))
        d_branch = VMobject(color="#4ECDC4", stroke_width=2.6)
        d_branch.set_points_as_corners(
            [
                np.array([0.96, 1.56, 0]),
                np.array([0.96, -0.12, 0]),
                np.array([1.03, -0.12, 0]),
            ]
        )
        d_dot = Dot(np.array([0.96, 1.56, 0]), radius=0.055, color="#4ECDC4").set_z_index(8)

        self.play(
            FadeOut(VGroup(row_hl, jk_fb_qb_to_g1, jk_fb_q_to_g2, dot_jk_qb, dot_jk_q, jk_table, mini_block, left_foot, left_foot_txt)),
            Transform(left_hdr_lbl, d_left_hdr),
            Transform(rule_txt, d_rule_txt),
            FadeIn(VGroup(dt_tables, d_foot_box, d_foot_txt)),
            FadeIn(not_gate),
            Create(d_branch),
            FadeIn(d_dot),
            run_time=1.1,
        )
        update_wire_state(
            "D = 1", "#4ECDC4",
            "D'= 0", "#455B8F",
            "#4ECDC4", "#7C8DB8",
            "Q = 1", "#4ECDC4",
            "Q'= 0", "#7C8DB8",
            clk_pulse=True,
        )
        set_mode_vars("D Flip-Flop: NOT gate sets K = D' -> Q = D (RAM/Reg)", "#4ECDC4", "CLK: ↑   |   D = 1  (S=1, R=0)   ->   Q = 1")
        set_trace("D-FF Wire: Single input D + NOT gate -> Stores 1 Bit!", color="#4ECDC4")
        wait_until(t0 + 11.2)

        # Convert NOT wire -> Tied J=K=T wire + restore outer JK feedback wires!
        t_tie = Line(np.array([0.96, -0.12, 0]), np.array([g2_l, -0.12, 0]), color="#FFD166", stroke_width=2.8)
        self.play(
            FadeOut(not_gate),
            Create(t_tie),
            d_branch.animate.set_color("#FFD166"),
            d_dot.animate.set_color("#FFD166"),
            Create(jk_fb_qb_to_g1),
            Create(jk_fb_q_to_g2),
            FadeIn(dot_jk_qb),
            FadeIn(dot_jk_q),
            run_time=0.85,
        )
        update_wire_state(
            "T = 1", "#FFD166",
            "J=K=1", "#FFD166",
            "#FFD166", "#4ECDC4",
            "Q = 0", "#7CE0F7",
            "Q'= 1", "#C3E88D",
            clk_pulse=True,
        )
        set_mode_vars("T Flip-Flop: J & K tied to T -> Toggle on ↑ CLK!", "#FFD166", "CLK: ↑   |   T = 1  (J=K=1)   ->   Clock ÷ 2!")
        set_trace("T-FF Wire: Tied J=K=T divides Clock by 2 in Counters!", color="#FFD166")
        wait_until(t_end)

        # --- Segment 6 (17.11s): Summary & Branding ---
        t0, t_end = start_voice("seg_06_summary")
        set_status("Flip-Flop Summary: SR  |  JK  |  D  |  T", color="#7CE0F7")

        summary_card = RoundedRectangle(
            width=6.28,
            height=2.62,
            corner_radius=0.14,
            fill_color="#11223D",
            fill_opacity=0.96,
            stroke_color="#58C4DD",
            stroke_width=1.8,
        ).move_to(np.array([RIGHT_X, 0.56, 0.0]))
        sum_title = Text("All 4 Flip-Flops at a Glance", font_size=16.5, color="#FFD166", weight=BOLD)
        sum_bullets = VGroup(
            Text("• SR : 4 NANDs (S=1, R=1 Forbidden)", font="Consolas", font_size=13.0, color="#FF8A8A"),
            Text("• JK : Outer Q/Q' Wires Solve 1-1!", font="Consolas", font_size=13.0, color="#FFD166"),
            Text("• D  : NOT Wire -> RAM & Registers", font="Consolas", font_size=13.0, color="#4ECDC4"),
            Text("• T  : Tied J=K=T -> Binary Counters", font="Consolas", font_size=13.0, color="#C3E88D"),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        sum_rows = VGroup(sum_title, sum_bullets).arrange(DOWN, buff=0.22).move_to(summary_card.get_center())

        self.play(
            FadeOut(VGroup(wire_diagram_mobs, d_branch, d_dot, t_tie, jk_fb_qb_to_g1, jk_fb_q_to_g2, dot_jk_qb, dot_jk_q)),
            FadeIn(summary_card),
            FadeIn(sum_rows),
            run_time=1.0,
        )
        set_mode_vars("Sequential Memory Building Blocks", "#C3E88D", "RAM  |  Registers  |  Binary Counters  |  Dividers")
        set_trace("Learn more at www.codernaccotax.co.in", color=GREEN_C)
        wait_until(t0 + 9.0)

        self.play(
            Indicate(brand_ur, scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(trace_box, color=GREEN_C, time_width=1.0),
            run_time=1.3,
        )
        wait_until(t_end)
        self.wait(1.0)

        root_srt = Path(__file__).resolve().parent / "01_flip_flop_bengali.srt"
        write_ff_srt(self.voice_spans, root_srt)
        vid_srt = Path(self.renderer.file_writer.movie_file_path).with_suffix(".srt")
        if vid_srt.parent.exists():
            shutil.copy2(root_srt, vid_srt)


if __name__ == "__main__":
    with tempconfig(
        {
            "quality": "fourk_quality",
            "disable_caching": True,
            "disable_caching_warning": True,
            "preview": True,
        }
    ):
        FlipFlopBengali().render()
