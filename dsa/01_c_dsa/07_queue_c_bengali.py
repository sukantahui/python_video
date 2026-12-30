"""Bengali-narrated C language tutorial explaining Linear Queue (FIFO) operations.

Split-screen 4K (2160p60) instructional video covering C array-based Linear Queue:
  - Left IDE panel (``queue.c``): Complete ``enqueue``, ``dequeue``, ``Overflow``,
    ``Underflow``, and pointer reset (``front = rear = -1``) code with live line highlights.
  - Right queue panel: 5-slot array ``q[0..4]``, live ``FRONT`` & ``REAR`` pointer
    arrows, animated element insertion/removal, FIFO flow indicators, state variables,
    and O(1) time complexity summary.
  - Bottom subtitle bar: Time-synced Bengali captions in ``Nirmala UI`` plus
    matching UTF-8 ``.srt`` export.

Usage:
    manim --disable_caching -p queue_c_bengali.py QueueCBengali
"""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[2]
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

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

RIGHT_X = RIGHT_CARD_CENTER[0]
MAX_CAP = 5
SLOT_W = 0.96
SLOT_H = 0.80
SLOT_GAP = 0.08
ARRAY_Y = 0.28

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_enqueue_start",
    "seg_03_enqueue_fill",
    "seg_04_overflow",
    "seg_05_dequeue",
    "seg_06_empty_reset",
    "seg_07_complexity",
]

QUEUE_C_LINES: list[tuple[str, str]] = [
    ("#define MAX 5", "#C792EA"),
    ("int q[MAX];", "#82AAFF"),
    ("int front = -1, rear = -1;", "#FFCB6B"),
    ("void enqueue(int val) {", "#82AAFF"),
    ("    if (rear == MAX - 1) {", "#FF6B6B"),
    ('        printf("Overflow\\n");', "#F78C6C"),
    ("        return;", "#C792EA"),
    ("    }", "#FF6B6B"),
    ("    if (front == -1) front = 0;", "#4ECDC4"),
    ("    rear++;", "#FFCB6B"),
    ("    q[rear] = val;", "#C3E88D"),
    ("}", "#82AAFF"),
    ("int dequeue() {", "#82AAFF"),
    ("    if (front == -1 || front > rear) {", "#FF6B6B"),
    ('        printf("Underflow\\n");', "#F78C6C"),
    ("        return -1;", "#C792EA"),
    ("    }", "#FF6B6B"),
    ("    int item = q[front];", "#C3E88D"),
    ("    front++;", "#4ECDC4"),
    ("    if (front > rear)", "#FFCB6B"),
    ("        front = rear = -1;", "#FFCB6B"),
    ("    return item;", "#F78C6C"),
    ("}", "#82AAFF"),
]

SEGMENT_CUES: dict[str, list[str]] = {
    "seg_01_intro": [
        "কোডার অ্যান্ড অ্যাকোট্যাক্স-এ স্বাগতম।",
        "আজ আমরা সি ল্যাঙ্গুয়েজে লিনিয়ার কিউ অ্যালগরিদম শিখবো।",
        "কিউ ফিফো অর্থাৎ ফার্স্ট ইন ফার্স্ট আউট নিয়ম মেনে চলে,",
        "যেখানে ম্যাক্স সাইজ ৫ এবং শুরুতে ফ্রন্ট ও রিয়ার মাইনাস ওয়ান থাকে।",
    ],
    "seg_02_enqueue_start": [
        "প্রথমে এনকিউ ফাংশন দেখি, যা কিউ-তে নতুন ডেটা যোগ করে।",
        "শুরুতে চেক হয় রিয়ার ম্যাক্স মাইনাস ওয়ান কিনা।",
        "প্রথম এলিমেন্ট ১০ ঢোকানোর সময় ফ্রন্ট জিরো হয়,",
        "রিয়ার বেড়ে জিরো হয়ে কিউ অফ জিরোতে ১০ বসে।",
    ],
    "seg_03_enqueue_fill": [
        "এরপর একে একে ২০, ৩০, ৪০, এবং ৫০ এনকিউ করলে",
        "রিয়ার এক এক করে বেড়ে ৪-এ পৌঁছায়।",
        "এখন কিউ সম্পূর্ণ ভর্তি হয়ে গেছে, আর ফ্রন্ট ০ ও রিয়ার ৪ অবস্থায় থাকে।",
    ],
    "seg_04_overflow": [
        "এ অবস্থায় আবার ৬০ এনকিউ করতে চাইলে রিয়ার ইকুয়ালস ম্যাক্স মাইনাস ওয়ান শর্ত সত্য হয়।",
        "তাই ওভারফ্লো মেসেজ প্রিন্ট হয়ে ফাংশন রিটার্ন করে।",
    ],
    "seg_05_dequeue": [
        "এবার ডিকিউ ফাংশন দেখি, যা সবসময় ফ্রন্ট থেকে ডেটা বের করে।",
        "প্রথমে আন্ডারফ্লো চেক হয়। তারপর ফ্রন্ট ০ থেকে ১০ বের হয়ে ফ্রন্ট বেড়ে ১ হয়,",
        "এবং ২০ বের করলে ফ্রন্ট ২-এ যায়—এটাই ফিফো।",
    ],
    "seg_06_empty_reset": [
        "বাকি ৩০, ৪০, ও ৫০ ডিকিউ করলে ফ্রন্ট রিয়ারের চেয়ে বড় হয়ে যায়।",
        "তখন ইফ ফ্রন্ট গ্রেটার দ্যান রিয়ার শর্তে ফ্রন্ট ও রিয়ার আবার মাইনাস ওয়ান রিসেট হয়,",
        "আর ফাঁকা কিউ-তে ডিকিউ করলে আন্ডারফ্লো হয়।",
    ],
    "seg_07_complexity": [
        "লিনিয়ার কিউ-তে এনকিউ ও ডিকিউ দুটি অপারেশনেরই টাইম কমপ্লেক্সিটি অর্ডার অফ ওয়ান,",
        "এবং স্পেস অর্ডার অফ এন।",
        "আরও শিখতে ভিজিট করুন www.codernaccotax.co.in। ধন্যবাদ!",
    ],
}


def load_queue_clips(audio_dir: Path) -> dict[str, tuple[Path, float]]:
    """Load all 7 Bengali Queue WAV clips and return {seg_id: (path, duration_s)}."""
    clips: dict[str, tuple[Path, float]] = {}
    for seg_id in SEGMENT_IDS:
        wav_path = audio_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            raise FileNotFoundError(f"Missing voiceover clip: {wav_path}")
        clips[seg_id] = (wav_path, get_wav_duration(wav_path))
    return clips


def write_queue_srt(voice_spans: list[tuple[str, float, float]], srt_path: Path) -> Path:
    """Write a phrase-timed UTF-8 Bengali SRT file for the Queue tutorial."""
    blocks: list[str] = []
    cue_idx = 1
    for seg_id, t_start, dur in voice_spans:
        phrases = SEGMENT_CUES[seg_id]
        weights = [max(1, len(p.replace(" ", ""))) for p in phrases]
        total_w = sum(weights)
        cursor = t_start
        for i, (phrase, w) in enumerate(zip(phrases, weights)):
            cue_end = t_start + dur if i == len(phrases) - 1 else cursor + dur * (w / total_w)
            blocks.append(
                f"{cue_idx}\n"
                f"{format_srt_timestamp(cursor)} --> {format_srt_timestamp(cue_end)}\n"
                f"{phrase}\n"
            )
            cursor = cue_end
            cue_idx += 1
    srt_path.parent.mkdir(parents=True, exist_ok=True)
    srt_path.write_text("\n".join(blocks), encoding="utf-8")
    return srt_path


def build_queue_code_panel() -> tuple[VGroup, list[float]]:
    """Build the dark C IDE panel housing the 23-line Linear Queue code."""
    card = RoundedRectangle(
        width=6.28,
        height=5.38,
        corner_radius=0.14,
        fill_color="#0D1220",
        fill_opacity=0.94,
        stroke_color="#2D3B63",
        stroke_width=2.0,
    ).move_to(CODE_CARD_CENTER)

    header_bar = RoundedRectangle(
        width=6.28,
        height=0.38,
        corner_radius=0.0,
        fill_color="#141C33",
        fill_opacity=0.96,
        stroke_width=0,
    ).move_to(np.array([CODE_CARD_CENTER[0], card.get_top()[1] - 0.19, 0.0]))
    header_lbl = Text("queue.c  —  C Linear Queue (FIFO)", font_size=14, color="#9FB3E8", weight=BOLD)
    header_lbl.move_to(header_bar.get_center()).set_z_index(2)

    row_ys: list[float] = []
    left_x = card.get_left()[0] + 0.28
    top_y = header_bar.get_bottom()[1] - 0.26
    row_step = 0.200
    indent_step = 0.088

    lines_grp = VGroup()
    for idx, (raw, col) in enumerate(QUEUE_C_LINES):
        y = top_y - idx * row_step
        row_ys.append(y)
        stripped = raw.lstrip(" ")
        spaces = len(raw) - len(stripped)
        t = Text(stripped, font="Consolas", font_size=12.4, color=col)
        t.move_to(np.array([left_x + spaces * indent_step + t.width / 2.0, y, 0.0]))
        t.set_z_index(2)
        lines_grp.add(t)

    panel = VGroup(card, header_bar, header_lbl, lines_grp)
    return panel, row_ys


def make_q_highlight(row_ys: list[float], start_idx: int, end_idx: int, color: str = "#FFD166") -> RoundedRectangle:
    """Create a line highlight bar aligned to the 23-row C Queue code grid."""
    y_top = row_ys[start_idx] + 0.095
    y_bot = row_ys[end_idx] - 0.095
    box = RoundedRectangle(
        width=5.96,
        height=y_top - y_bot,
        corner_radius=0.05,
        fill_color=color,
        fill_opacity=0.16,
        stroke_color=color,
        stroke_width=1.5,
    ).move_to(np.array([CODE_CARD_CENTER[0], (y_top + y_bot) / 2.0, 0.0]))
    box.set_z_index(1)
    return box


def make_pointer_badge(name: str, color: str, points_down: bool) -> VGroup:
    """Create a labeled pointer arrow for FRONT (down) or REAR (up)."""
    badge = RoundedRectangle(
        width=0.90,
        height=0.30,
        corner_radius=0.08,
        fill_color="#121A2F",
        fill_opacity=0.95,
        stroke_color=color,
        stroke_width=1.8,
    )
    txt = Text(name, font_size=13, color=color, weight=BOLD).move_to(badge.get_center())
    if points_down:
        arrow = Arrow(
            badge.get_bottom() + DOWN * 0.02,
            badge.get_bottom() + DOWN * 0.36,
            buff=0.0,
            stroke_width=3.2,
            tip_length=0.14,
            color=color,
        )
    else:
        arrow = Arrow(
            badge.get_top() + UP * 0.02,
            badge.get_top() + UP * 0.36,
            buff=0.0,
            stroke_width=3.2,
            tip_length=0.14,
            color=color,
        )
    return VGroup(badge, txt, arrow)


class QueueCBengali(Scene):
    """Split-screen Bengali C tutorial demonstrating Linear Queue (Enqueue & Dequeue)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_queue_clips(root_dir / "media" / "audio" / "07_queue_c_bengali")

        # --- Top Header, Brand Logo & Website ---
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

        title = Text("Linear Queue in C Language (FIFO)", font_size=30, color="#F2F2F8", weight=BOLD).to_edge(
            UP, buff=0.16
        )
        status = Text("Array Implementation: enqueue() & dequeue()", font_size=21, color="#B1AFCB").next_to(
            title, DOWN, buff=0.10
        )
        self.add(bg_mark, logo_badge, brand_ur)

        # --- Left C Code Card & Right Queue Card ---
        code_panel, row_ys = build_queue_code_panel()

        right_card = RoundedRectangle(
            width=6.92,
            height=5.38,
            corner_radius=0.14,
            fill_color="#090D18",
            fill_opacity=0.80,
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
        right_hdr_lbl = Text("Linear Queue (q[5]) — Live FIFO Execution", font_size=14, color="#9FB3E8", weight=BOLD)
        right_hdr_lbl.move_to(right_hdr.get_center()).set_z_index(2)

        fifo_pill = RoundedRectangle(
            width=5.40,
            height=0.36,
            corner_radius=0.10,
            fill_color="#111C33",
            fill_opacity=0.90,
            stroke_color="#3E5485",
            stroke_width=1.4,
        ).move_to(np.array([RIGHT_X, 1.84, 0.0]))
        fifo_lbl = Text("<- OUT (Front)    |    FIFO: First In First Out    |    IN (Rear) <-", font_size=13, color="#9FB3E8")
        fifo_lbl.move_to(fifo_pill.get_center())

        # Build 5 array slots q[0..4] shifted slightly right so front/rear=-1 badge fits cleanly at left
        total_arr_w = MAX_CAP * SLOT_W + (MAX_CAP - 1) * SLOT_GAP
        x0 = (RIGHT_X + 0.24) - total_arr_w / 2.0 + SLOT_W / 2.0
        slot_xs = [x0 + i * (SLOT_W + SLOT_GAP) for i in range(MAX_CAP)]
        neg1_x = 0.44

        slots: list[RoundedRectangle] = []
        idx_labels: list[Text] = []
        for i, sx in enumerate(slot_xs):
            cell = RoundedRectangle(
                width=SLOT_W,
                height=SLOT_H,
                corner_radius=0.08,
                fill_color="#10182C",
                fill_opacity=0.92,
                stroke_color="#455B8F",
                stroke_width=2.2,
            ).move_to(np.array([sx, ARRAY_Y, 0.0]))
            idx_lbl = Text(f"q[{i}]", font="Consolas", font_size=13, color="#8D9EC4").next_to(cell, DOWN, buff=0.10)
            slots.append(cell)
            idx_labels.append(idx_lbl)

        front_ptr = make_pointer_badge("FRONT", "#4ECDC4", points_down=True).move_to(np.array([neg1_x, 1.15, 0.0]))
        rear_ptr = make_pointer_badge("REAR", "#FFD166", points_down=False).move_to(np.array([neg1_x, -0.78, 0.0]))

        vars_pill = RoundedRectangle(
            width=5.60,
            height=0.44,
            corner_radius=0.09,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.4,
        ).move_to(np.array([RIGHT_X, -1.56, 0.0]))
        vars_txt = Text("front = -1    |    rear = -1    |    count = 0 / 5", font="Consolas", font_size=14, color="#EAEAF2")
        vars_txt.move_to(vars_pill.get_center())

        trace_text = Text("Initial Empty Queue (MAX = 5)", font_size=16, color="#EAEAF2").move_to(
            np.array([RIGHT_X, TRACE_Y, 0.0])
        )
        trace_box = SurroundingRectangle(trace_text, color="#3D4C7A", buff=0.13, corner_radius=0.08)

        # --- Subtitle Host ---
        self.voice_spans: list[tuple[str, float, float]] = []
        live_cues: list[tuple[float, float, VGroup]] = []
        active_cue_idx = [-1]
        subtitle_host = VGroup().set_z_index(20)
        self.add(subtitle_host)

        def update_subtitle(mob: VMobject) -> None:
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
            phrases = SEGMENT_CUES[seg_id]
            weights = [max(1, len(p.replace(" ", ""))) for p in phrases]
            total_w = sum(weights)
            cursor = t0
            for i, (phrase, w) in enumerate(zip(phrases, weights)):
                ce = t0 + dur if i == len(phrases) - 1 else cursor + dur * (w / total_w)
                pill = make_subtitle_pill(phrase)
                pill.move_to(np.array([0.0, SUBTITLE_Y, 0.0]))
                live_cues.append((cursor, ce, pill))
                cursor = ce
            return t0, t0 + dur + 0.45

        def wait_until(target_t: float) -> None:
            rem = target_t - self.renderer.time
            if rem > 0.04:
                self.wait(rem)

        def set_status(msg: str, color: str = YELLOW) -> None:
            new_s = Text(msg, font_size=21, color=color).next_to(title, DOWN, buff=0.10)
            self.play(Transform(status, new_s), run_time=0.4)

        def set_trace(msg: str, color: str = "#EAEAF2") -> None:
            nt = Text(msg, font_size=16, color=color).move_to(np.array([RIGHT_X, TRACE_Y, 0.0]))
            nb = SurroundingRectangle(nt, color=color, buff=0.13, corner_radius=0.08)
            self.play(Transform(trace_text, nt), Transform(trace_box, nb), run_time=0.4)

        def update_vars(f: int, r: int, cnt: int) -> None:
            nv = Text(
                f"front = {f}    |    rear = {r}    |    count = {cnt} / 5",
                font="Consolas",
                font_size=14,
                color="#EAEAF2",
            ).move_to(vars_pill.get_center())
            self.play(Transform(vars_txt, nv), run_time=0.3)

        def move_hl(hl: RoundedRectangle, start_i: int, end_i: int, color: str = "#FFD166") -> None:
            target_hl = make_q_highlight(row_ys, start_i, end_i, color=color)
            self.play(Transform(hl, target_hl), run_time=0.45)

        item_mobs: dict[int, VGroup] = {}

        def make_item(val: int, color: str = "#38BDF8") -> VGroup:
            box = RoundedRectangle(
                width=SLOT_W - 0.16,
                height=SLOT_H - 0.16,
                corner_radius=0.06,
                fill_color="#16325C",
                fill_opacity=0.95,
                stroke_color=color,
                stroke_width=2.0,
            )
            lbl = Text(str(val), font_size=22, color=WHITE, weight=BOLD).move_to(box.get_center())
            return VGroup(box, lbl)

        # --- Segment 1 (16.46s): Intro, FIFO diagram & front = rear = -1 ---
        t0, t_end = start_voice("seg_01_intro")
        self.play(
            FadeIn(title, shift=DOWN * 0.12),
            FadeIn(status),
            FadeIn(code_panel),
            FadeIn(right_card),
            FadeIn(right_hdr),
            FadeIn(right_hdr_lbl),
            run_time=1.0,
        )
        self.play(
            FadeIn(fifo_pill),
            FadeIn(fifo_lbl),
            LaggedStart(*[FadeIn(s, scale=0.85) for s in slots], lag_ratio=0.08),
            LaggedStart(*[FadeIn(l) for l in idx_labels], lag_ratio=0.08),
            FadeIn(front_ptr),
            FadeIn(rear_ptr),
            FadeIn(vars_pill),
            FadeIn(vars_txt),
            FadeIn(trace_box),
            FadeIn(trace_text),
            run_time=2.5,
        )
        wait_until(t0 + 7.2)

        code_hl = make_q_highlight(row_ys, 0, 2, color="#FFCB6B")
        self.play(Create(code_hl), run_time=0.6)
        self.play(Indicate(front_ptr, color="#4ECDC4"), Indicate(rear_ptr, color="#FFD166"), run_time=1.0)
        wait_until(t_end)

        # --- Segment 2 (15.62s): Enqueue First Element (10) ---
        t0, t_end = start_voice("seg_02_enqueue_start")
        set_status("Enqueue(10): Insert at Rear (First Element)", color="#C3E88D")
        move_hl(code_hl, 3, 7, color="#FF6B6B")
        set_trace("enqueue(10): rear (-1) != 4 -> Not Full", color="#C3E88D")
        wait_until(t0 + 5.8)

        move_hl(code_hl, 8, 10, color="#4ECDC4")
        item10 = make_item(10).move_to(slots[0].get_center() + RIGHT * 1.4)
        self.play(
            front_ptr.animate.move_to(np.array([slot_xs[0], 1.15, 0.0])),
            rear_ptr.animate.move_to(np.array([slot_xs[0], -0.78, 0.0])),
            run_time=1.1,
        )
        self.play(
            FadeIn(item10),
            item10.animate.move_to(slots[0].get_center()),
            Flash(slots[0].get_center(), color="#4ECDC4", line_length=0.20),
            run_time=1.0,
        )
        item_mobs[0] = item10
        update_vars(0, 0, 1)
        set_trace("q[0] = 10;  (front = 0, rear = 0)", color="#C3E88D")
        wait_until(t_end)

        # --- Segment 3 (13.42s): Enqueue 20, 30, 40, 50 until Queue Full ---
        t0, t_end = start_voice("seg_03_enqueue_fill")
        set_status("Enqueue 20, 30, 40, 50 -> Fill Queue to MAX", color="#FFD166")
        move_hl(code_hl, 9, 10, color="#FFD166")

        for idx, val in enumerate((20, 30, 40, 50), start=1):
            mob = make_item(val).move_to(slots[idx].get_center() + RIGHT * 0.75)
            self.play(
                rear_ptr.animate.move_to(np.array([slot_xs[idx], -0.78, 0.0])),
                FadeIn(mob),
                mob.animate.move_to(slots[idx].get_center()),
                run_time=0.95,
            )
            item_mobs[idx] = mob
            update_vars(0, idx, idx + 1)

        set_trace("Queue Full! front = 0, rear = 4 (MAX - 1)", color="#FFD166")
        wait_until(t_end)

        # --- Segment 4 (9.84s): Enqueue(60) -> Overflow ---
        t0, t_end = start_voice("seg_04_overflow")
        set_status("Enqueue(60): rear == MAX - 1 -> Queue Overflow!", color="#FF6B6B")
        move_hl(code_hl, 4, 7, color="#FF6B6B")

        item60 = make_item(60, color="#FF6B6B").move_to(slots[4].get_center() + RIGHT * 1.3)
        self.play(FadeIn(item60), item60.animate.shift(LEFT * 0.45), run_time=0.8)
        self.play(
            Flash(slots[4].get_right() + RIGHT * 0.25, color="#FF6B6B", line_length=0.22),
            FadeOut(item60, shift=RIGHT * 0.5),
            run_time=0.9,
        )
        set_trace('Overflow! rear (4) == MAX - 1 -> return;', color="#FF6B6B")
        wait_until(t_end)

        # --- Segment 5 (14.98s): Dequeue 10 then 20 (FIFO) ---
        t0, t_end = start_voice("seg_05_dequeue")
        set_status("Dequeue(): Remove from Front (FIFO Order)", color="#4ECDC4")
        move_hl(code_hl, 12, 16, color="#89DDFF")
        set_trace("dequeue(): front (0) <= rear (4) -> Not Empty", color="#89DDFF")
        wait_until(t0 + 4.8)

        move_hl(code_hl, 17, 18, color="#4ECDC4")
        self.play(
            Flash(slots[0].get_center(), color="#4ECDC4", line_length=0.18),
            FadeOut(item_mobs[0], shift=LEFT * 1.1),
            front_ptr.animate.move_to(np.array([slot_xs[1], 1.15, 0.0])),
            run_time=1.3,
        )
        update_vars(1, 4, 4)
        set_trace("Removed 10 -> front moves to 1", color="#4ECDC4")
        wait_until(t0 + 9.4)

        self.play(
            Flash(slots[1].get_center(), color="#4ECDC4", line_length=0.18),
            FadeOut(item_mobs[1], shift=LEFT * 1.1),
            front_ptr.animate.move_to(np.array([slot_xs[2], 1.15, 0.0])),
            run_time=1.3,
        )
        update_vars(2, 4, 3)
        set_trace("Removed 20 -> front moves to 2 (FIFO)", color="#4ECDC4")
        wait_until(t_end)

        # --- Segment 6 (14.30s): Dequeue Remaining, Reset (-1), & Underflow ---
        t0, t_end = start_voice("seg_06_empty_reset")
        set_status("Empty Reset (front = rear = -1) & Underflow Check", color="#FFCB6B")
        for idx, val in enumerate((30, 40, 50), start=2):
            next_x = slot_xs[idx + 1] if idx + 1 < MAX_CAP else slot_xs[4] + 0.52
            self.play(
                FadeOut(item_mobs[idx], shift=LEFT * 0.9),
                front_ptr.animate.move_to(np.array([next_x, 1.15, 0.0])),
                run_time=0.85,
            )
            update_vars(idx + 1, 4, 4 - idx)

        move_hl(code_hl, 19, 20, color="#FFCB6B")
        set_trace("front (5) > rear (4) -> Reset front = rear = -1", color="#FFCB6B")
        self.play(
            front_ptr.animate.move_to(np.array([neg1_x, 1.15, 0.0])),
            rear_ptr.animate.move_to(np.array([neg1_x, -0.78, 0.0])),
            run_time=1.1,
        )
        update_vars(-1, -1, 0)
        wait_until(t0 + 9.4)

        move_hl(code_hl, 13, 15, color="#FF6B6B")
        set_trace('dequeue() on empty -> "Underflow" -> return -1;', color="#FF6B6B")
        self.play(Flash(front_ptr.get_center(), color="#FF6B6B", line_length=0.20), run_time=0.8)
        wait_until(t_end)

        # --- Segment 7 (14.50s): O(1) Complexity & Website CTA ---
        t0, t_end = start_voice("seg_07_complexity")
        set_status("Linear Queue Complexity: Time O(1)  |  Space O(N)", color="#7CE0F7")
        self.play(FadeOut(code_hl), run_time=0.4)

        complexity_card = RoundedRectangle(
            width=6.10,
            height=0.92,
            corner_radius=0.12,
            fill_color="#11223D",
            fill_opacity=0.96,
            stroke_color="#58C4DD",
            stroke_width=1.8,
        ).move_to(np.array([RIGHT_X, ARRAY_Y, 0.0]))
        comp_txt = Text(
            "enqueue(): O(1)   |   dequeue(): O(1)   |   Space: O(N)",
            font_size=14,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(complexity_card.get_center())

        self.play(
            FadeOut(VGroup(*slots, *idx_labels, front_ptr, rear_ptr)),
            FadeIn(complexity_card),
            FadeIn(comp_txt),
            run_time=1.0,
        )
        set_trace("Visit www.codernaccotax.co.in for More C & DSA!", color=GREEN_C)
        wait_until(t0 + 7.5)

        self.play(
            Indicate(brand_ur, scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(trace_box, color=GREEN_C, time_width=1.0),
            run_time=1.3,
        )
        wait_until(t_end)
        self.wait(1.0)

        root_srt = Path(__file__).resolve().parent / "07_queue_c_bengali.srt"
        write_queue_srt(self.voice_spans, root_srt)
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
        QueueCBengali().render()
