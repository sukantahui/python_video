"""Bengali-narrated C language tutorial explaining Circular Queue with all edge cases.

Split-screen 4K (2160p60) instructional video demonstrating C array-based
Circular Queue using modulo arithmetic ``(index + 1) % MAX``:
  - Left IDE panel (``circular_queue.c``): Complete ``enqueue`` and ``dequeue``
    with live line highlights.
  - Right ring panel: 5-slot clockwise circular ring ``cq[0..4]``, non-colliding
    inner ``F`` (FRONT) and outer ``R`` (REAR) radial pointers, modulo wrap-around
    animations, straight full overflow, wrapped full overflow ``(front=2, rear=1)``,
    wrapped dequeue across ``4 -> 0``, single-element reset, empty underflow, and
    O(1) complexity summary.
  - Bottom subtitle bar: Time-synced Bengali captions in ``Nirmala UI`` plus
    matching UTF-8 ``.srt`` export.

Usage:
    manim --disable_caching -p circular_queue_c_bengali.py CircularQueueCBengali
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
RING_CENTER = np.array([RIGHT_X, 0.34, 0.0])
RING_R = 1.15
INNER_PTR_R = 0.58
SLOT_W = 0.80
SLOT_H = 0.56

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_01b_why_circular",
    "seg_02_empty_init",
    "seg_03_enqueue_fill",
    "seg_04_full_normal",
    "seg_05_wrap_enqueue",
    "seg_06_wrap_overflow",
    "seg_07_wrap_dequeue_reset",
    "seg_08_complexity",
]

CQUEUE_LINES: list[tuple[str, str]] = [
    ("#define MAX 5", "#C792EA"),
    ("int cq[MAX], front = -1, rear = -1;", "#FFCB6B"),
    ("void enqueue(int val) {", "#82AAFF"),
    ("    if ((rear + 1) % MAX == front) {", "#FF6B6B"),
    ('        printf("Overflow\\n");', "#F78C6C"),
    ("        return;", "#C792EA"),
    ("    }", "#FF6B6B"),
    ("    if (front == -1)", "#4ECDC4"),
    ("        front = rear = 0;", "#4ECDC4"),
    ("    else", "#C792EA"),
    ("        rear = (rear + 1) % MAX;", "#FFCB6B"),
    ("    cq[rear] = val;", "#C3E88D"),
    ("}", "#82AAFF"),
    ("int dequeue() {", "#82AAFF"),
    ("    if (front == -1) {", "#FF6B6B"),
    ('        printf("Underflow\\n");', "#F78C6C"),
    ("        return -1;", "#C792EA"),
    ("    }", "#FF6B6B"),
    ("    int item = cq[front];", "#C3E88D"),
    ("    if (front == rear)", "#FFCB6B"),
    ("        front = rear = -1;", "#FFCB6B"),
    ("    else", "#C792EA"),
    ("        front = (front + 1) % MAX;", "#4ECDC4"),
    ("    return item;", "#F78C6C"),
    ("}", "#82AAFF"),
]

SEGMENT_CUES: dict[str, list[str]] = {
    "seg_01_intro": [
        "কোডার অ্যান্ড অ্যাকোট্যাক্স-এ স্বাগতম।",
        "আজ আমরা সি ল্যাঙ্গুয়েজে সার্কুলার কিউ অ্যালগরিদম শিখবো।",
        "লিনিয়ার কিউ-এর খালি জায়গা নষ্ট না করে",
        "এটি মডুলো অপারেটর দিয়ে বৃত্তাকারভাবে মেমরি ব্যবহার করে, যেখানে ম্যাক্স সাইজ ৫।",
    ],
    "seg_01b_why_circular": [
        "কিন্তু প্রশ্ন হলো, লিনিয়ার কিউ-এর বদলে আমরা সার্কুলার কিউ কেন ব্যবহার করি?",
        "লিনিয়ার কিউ-তে সামনে থেকে ১০ ও ২০ ডিকিউ করলে জিরো ও ওয়ান নম্বর ঘর খালি হয়,",
        "তবুও রিয়ার ফোরে পৌঁছে গেলে নতুন ৬০ এনকিউ করতে গেলে ফলস ওভারফ্লো দেখায়",
        "এবং খালি মেমরি নষ্ট হয়! অন্যদিকে সার্কুলার কিউ-তে রিয়ার ফোর থেকে মডুলো সূত্রে ঘুরে",
        "আবার জিরোতে বসে, এবং একশ শতাংশ মেমরি কাজে লাগে।",
    ],
    "seg_02_empty_init": [
        "শুরুতে ফ্রন্ট ও রিয়ার দুটিই মাইনাস ওয়ান থাকে।",
        "তাই এই অবস্থায় ডিকিউ কল করলে ইফ ফ্রন্ট ইকুয়ালস মাইনাস ওয়ান শর্তে",
        "সাথে সাথে আন্ডারফ্লো হয় এবং মাইনাস ওয়ান রিটার্ন করে।",
    ],
    "seg_03_enqueue_fill": [
        "এবার এনকিউ দেখি: প্রথম এলিমেন্ট ১০ ঢোকালে ফ্রন্ট ও রিয়ার দুটোই জিরো হয়।",
        "এরপর ২০, ৩০, ৪০, ও ৫০ এনকিউ করলে রিয়ার প্লাস ওয়ান মড ৫ সূত্রে",
        "রিয়ার বেড়ে ৪-এ পৌঁছায় এবং পুরো রিং ভরে যায়।",
    ],
    "seg_04_full_normal": [
        "এখন ফ্রন্ট ০ ও রিয়ার ৪। এই অবস্থায় ৬০ এনকিউ করতে চাইলে,",
        "৪ যোগ ১ মড ৫ অর্থাৎ ০, যা ফ্রন্টের সমান। তাই ওভারফ্লো প্রিন্ট হয়ে রিটার্ন করে।",
    ],
    "seg_05_wrap_enqueue": [
        "এবার আসল ম্যাজিক দেখুন: ডিকিউ করে ১০ ও ২০ বের করলে",
        "ফ্রন্ট ২-এ যায় এবং ০ ও ১ নম্বর স্লট খালি হয়।",
        "এখন ৬০ এনকিউ করলে ৪ যোগ ১ মড ৫ সূত্রে রিয়ার ঘুরে ০-তে আসে,",
        "আর ৭০ এনকিউ করলে রিয়ার ১-এ বসে!",
    ],
    "seg_06_wrap_overflow": [
        "লক্ষ্য করুন, এখন ফ্রন্ট ২ ও রিয়ার ১। এই অবস্থায় ৮০ এনকিউ চাইলে",
        "১ যোগ ১ মড ৫ অর্থাৎ ২, যা আবার ফ্রন্টের সমান—তাই র‍্যাপ-অ্যারাউন্ড ওভারফ্লো হয়!",
    ],
    "seg_07_wrap_dequeue_reset": [
        "এবার বাকি সব ডিকিউ করি: ৩০, ৪০, ও ৫০ বের হলে",
        "ফ্রন্ট ৪ থেকে মড ৫ সূত্রে ঘুরে আবার ০-তে আসে, তারপর ৬০ বের হয়ে ফ্রন্ট ১-এ যায়।",
        "শেষে কেবল ৭০ থাকলে ফ্রন্ট ইকুয়ালস রিয়ার শর্তে দুটিই মাইনাস ওয়ান রিসেট হয়।",
    ],
    "seg_08_complexity": [
        "সার্কুলার কিউ-তে এনকিউ ও ডিকিউ দুটিই অর্ডার অফ ওয়ান সময়ে কাজ করে",
        "এবং মেমরির প্রতিটি বাইট পুনরায় ব্যবহার হয়।",
        "আরও শিখতে ভিজিট করুন www.codernaccotax.co.in। ধন্যবাদ!",
    ],
}


def load_cq_clips(audio_dir: Path) -> dict[str, tuple[Path, float]]:
    """Load all 8 Bengali Circular Queue WAV clips."""
    clips: dict[str, tuple[Path, float]] = {}
    for seg_id in SEGMENT_IDS:
        wav_path = audio_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            raise FileNotFoundError(f"Missing voiceover clip: {wav_path}")
        clips[seg_id] = (wav_path, get_wav_duration(wav_path))
    return clips


def write_cq_srt(voice_spans: list[tuple[str, float, float]], srt_path: Path) -> Path:
    """Write a phrase-timed UTF-8 Bengali SRT file for the Circular Queue tutorial."""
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


def build_cq_code_panel() -> tuple[VGroup, list[float]]:
    """Build the dark C IDE panel housing the 25-line Circular Queue code."""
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
    header_lbl = Text("circular_queue.c  —  C Circular Queue", font_size=14, color="#9FB3E8", weight=BOLD)
    header_lbl.move_to(header_bar.get_center()).set_z_index(2)

    row_ys: list[float] = []
    left_x = card.get_left()[0] + 0.28
    top_y = header_bar.get_bottom()[1] - 0.20
    row_step = 0.190
    indent_step = 0.085

    lines_grp = VGroup()
    for idx, (raw, col) in enumerate(CQUEUE_LINES):
        y = top_y - idx * row_step
        row_ys.append(y)
        stripped = raw.lstrip(" ")
        spaces = len(raw) - len(stripped)
        t = Text(stripped, font="Consolas", font_size=12.0, color=col)
        t.move_to(np.array([left_x + spaces * indent_step + t.width / 2.0, y, 0.0]))
        t.set_z_index(2)
        lines_grp.add(t)

    panel = VGroup(card, header_bar, header_lbl, lines_grp)
    return panel, row_ys


def make_cq_highlight(row_ys: list[float], start_idx: int, end_idx: int, color: str = "#FFD166") -> RoundedRectangle:
    """Create a line highlight bar aligned to the 25-row Circular Queue C grid."""
    y_top = row_ys[start_idx] + 0.090
    y_bot = row_ys[end_idx] - 0.090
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


def slot_angle(idx: int) -> float:
    """Clockwise angle around the circular ring starting from 12 o'clock."""
    return (PI / 2.0) - idx * (2.0 * PI / MAX_CAP)


def ring_point(radius: float, angle: float) -> np.ndarray:
    """Polar helper around RING_CENTER."""
    return RING_CENTER + np.array([radius * np.cos(angle), radius * np.sin(angle), 0.0])


def outer_badge_point(
    idx: int,
    center: np.ndarray = RING_CENTER,
    radius: float = RING_R,
    slot_w: float = SLOT_W,
    slot_h: float = SLOT_H,
    gap: float = 0.10,
) -> np.ndarray:
    """Place outer R badge clear of rectangular slot[idx] along its radial vector."""
    ang = slot_angle(idx)
    ux, uy = float(np.cos(ang)), float(np.sin(ang))
    box_r = min((slot_w / 2.0) / max(abs(ux), 1e-6), (slot_h / 2.0) / max(abs(uy), 1e-6))
    badge_r = min(0.23 / max(abs(ux), 1e-6), 0.14 / max(abs(uy), 1e-6))
    r = radius + box_r + badge_r + gap
    return center + np.array([r * ux, r * uy, 0.0])


def make_radial_badge(text: str, color: str) -> VGroup:
    """Create a compact F or R circular/pill pointer marker."""
    bg = RoundedRectangle(
        width=0.46,
        height=0.28,
        corner_radius=0.10,
        fill_color="#0F172A",
        fill_opacity=0.96,
        stroke_color=color,
        stroke_width=2.0,
    )
    lbl = Text(text, font="Consolas", font_size=13, color=color, weight=BOLD).move_to(bg.get_center())
    return VGroup(bg, lbl).set_z_index(8)


class CircularQueueCBengali(Scene):
    """Split-screen Bengali C tutorial covering every Circular Queue case & modulo wrap."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_cq_clips(root_dir / "media" / "audio" / "08_circular_queue_c_bengali")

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

        title = Text("Circular Queue in C Language", font_size=30, color="#F2F2F8", weight=BOLD).to_edge(UP, buff=0.14)
        title_accent = Line(
            LEFT * 2.9,
            RIGHT * 2.9,
            stroke_width=2.6,
            color=["#4ECDC4", "#7CE0F7", "#FFD166"],
        ).next_to(title, DOWN, buff=0.06)
        status_txt = Text("Modulo Wrap-Around: (index + 1) % MAX", font_size=19, color="#B8D4F8")
        status_pill = RoundedRectangle(
            width=max(status_txt.width + 0.56, 5.2),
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

        # --- Left C Code Card & Right Circular Ring Card ---
        code_panel, row_ys = build_cq_code_panel()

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
        right_hdr_lbl = Text("Circular Ring (cq[5]) — Live Execution", font_size=14, color="#9FB3E8", weight=BOLD)
        right_hdr_lbl.move_to(right_hdr.get_center()).set_z_index(2)

        # Circular track + clockwise modulo chevrons between slots
        ring_track = Circle(radius=RING_R, color="#253560", stroke_width=3.2).move_to(RING_CENTER).set_z_index(0)
        core_hub = Circle(radius=0.25, color="#33487D", fill_color="#101930", fill_opacity=0.9, stroke_width=1.6)
        core_hub.move_to(RING_CENTER)
        core_lbl = Text("% 5", font="Consolas", font_size=12, color="#7CE0F7", weight=BOLD).move_to(RING_CENTER)

        dir_arrows = VGroup()
        for i in range(MAX_CAP):
            mid_ang = slot_angle(i) - (PI / MAX_CAP)
            pt = ring_point(RING_R, mid_ang)
            tangent = np.array([np.sin(mid_ang), -np.cos(mid_ang), 0.0])  # clockwise tangent
            tri = Triangle(color="#4C649E", fill_color="#4C649E", fill_opacity=0.85, stroke_width=0).scale(0.07)
            tri.rotate(np.arctan2(tangent[1], tangent[0]) - PI / 2.0)
            tri.move_to(pt)
            dir_arrows.add(tri)

        slots: list[RoundedRectangle] = []
        slot_idx_lbls: list[Text] = []
        slot_centers: list[np.ndarray] = []
        for i in range(MAX_CAP):
            ang = slot_angle(i)
            pos = ring_point(RING_R, ang)
            slot_centers.append(pos)
            cell = RoundedRectangle(
                width=SLOT_W,
                height=SLOT_H,
                corner_radius=0.10,
                fill_color="#10182C",
                fill_opacity=0.95,
                stroke_color="#455B8F",
                stroke_width=2.2,
            ).move_to(pos).set_z_index(3)
            idx_lbl = Text(f"[{i}]", font="Consolas", font_size=10, color="#8D9EC4").move_to(
                pos + np.array([0.0, -0.16, 0.0])
            ).set_z_index(4)
            slots.append(cell)
            slot_idx_lbls.append(idx_lbl)

        # Non-colliding radial pointers: F on inner ring (r=0.60), R on outer ring (r=1.74)
        f_rest_pos = RING_CENTER + np.array([-2.62, 1.38, 0.0])
        r_rest_pos = RING_CENTER + np.array([-2.62, -1.05, 0.0])
        front_badge = make_radial_badge("F", "#4ECDC4").move_to(f_rest_pos)
        rear_badge = make_radial_badge("R", "#FFD166").move_to(r_rest_pos)

        legend_txt = Text("F = front (Inner)   |   R = rear (Outer)", font_size=12, color="#8D9EC4").move_to(
            np.array([RIGHT_X, -1.36, 0.0])
        )

        vars_pill = RoundedRectangle(
            width=6.00,
            height=0.40,
            corner_radius=0.09,
            fill_color="#111A2E",
            fill_opacity=0.92,
            stroke_color="#3D4C7A",
            stroke_width=1.4,
        ).move_to(np.array([RIGHT_X, -1.73, 0.0]))
        vars_txt = Text("front = -1   |   rear = -1   |   used = 0 / 5", font="Consolas", font_size=13.5, color="#EAEAF2")
        vars_txt.move_to(vars_pill.get_center())

        trace_text = Text("Empty Circular Queue (MAX = 5)", font_size=16, color="#EAEAF2").move_to(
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
            nt = Text(msg, font_size=19, color=color, weight=BOLD)
            npill = RoundedRectangle(
                width=max(nt.width + 0.56, 5.6),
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
            nt = Text(msg, font_size=16, color=color).move_to(np.array([RIGHT_X, TRACE_Y, 0.0]))
            nb = SurroundingRectangle(nt, color=color, buff=0.13, corner_radius=0.08)
            self.play(Transform(trace_text, nt), Transform(trace_box, nb), run_time=0.4)

        def update_vars(f: int, r: int, used: int) -> None:
            nv = Text(
                f"front = {f}   |   rear = {r}   |   used = {used} / 5",
                font="Consolas",
                font_size=13.5,
                color="#EAEAF2",
            ).move_to(vars_pill.get_center())
            self.play(Transform(vars_txt, nv), run_time=0.28)

        def move_hl(hl: RoundedRectangle, start_i: int, end_i: int, color: str = "#FFD166") -> None:
            target_hl = make_cq_highlight(row_ys, start_i, end_i, color=color)
            self.play(Transform(hl, target_hl), run_time=0.45)

        val_mobs: dict[int, Text] = {}

        def set_slot_value(idx: int, val: int, color: str = WHITE) -> Text:
            lbl = Text(str(val), font_size=18.5, color=color, weight=BOLD).move_to(
                slot_centers[idx] + np.array([0.0, 0.08, 0.0])
            )
            lbl.set_z_index(5)
            val_mobs[idx] = lbl
            return lbl

        # --- Segment 1 (14.88s): Intro & Circular Modulo Concept ---
        t0, t_end = start_voice("seg_01_intro")
        self.play(
            FadeIn(title, shift=DOWN * 0.12),
            Create(title_accent),
            FadeIn(status),
            FadeIn(code_panel),
            FadeIn(right_card),
            FadeIn(right_hdr),
            FadeIn(right_hdr_lbl),
            run_time=1.0,
        )
        self.play(
            Create(ring_track),
            FadeIn(core_hub),
            FadeIn(core_lbl),
            FadeIn(dir_arrows),
            LaggedStart(*[FadeIn(s, scale=0.85) for s in slots], lag_ratio=0.08),
            LaggedStart(*[FadeIn(l) for l in slot_idx_lbls], lag_ratio=0.08),
            FadeIn(front_badge),
            FadeIn(rear_badge),
            FadeIn(legend_txt),
            FadeIn(vars_pill),
            FadeIn(vars_txt),
            FadeIn(trace_box),
            FadeIn(trace_text),
            run_time=2.5,
        )
        wait_until(t0 + 7.4)

        code_hl = make_cq_highlight(row_ys, 0, 1, color="#FFCB6B")
        self.play(Create(code_hl), run_time=0.55)
        self.play(Indicate(core_hub, color="#7CE0F7"), Indicate(dir_arrows, color="#7CE0F7"), run_time=1.0)
        wait_until(t_end)

        # --- Segment 1B (26.93s): WHY Circular Queue instead of Linear Queue? ---
        t0, t_end = start_voice("seg_01b_why_circular")
        live_stage = VGroup(
            code_panel,
            code_hl,
            right_card,
            right_hdr,
            right_hdr_lbl,
            ring_track,
            core_hub,
            core_lbl,
            dir_arrows,
            *slots,
            *slot_idx_lbls,
            front_badge,
            rear_badge,
            legend_txt,
            vars_pill,
            vars_txt,
            trace_box,
            trace_text,
        )
        set_status("Why Circular Queue Instead of Linear Queue?", color="#FFD166")
        self.play(FadeOut(live_stage), run_time=0.55)

        # Side-by-side comparison cards
        lin_center = np.array([-3.42, 0.06, 0.0])
        cir_center = np.array([3.42, 0.06, 0.0])
        lin_card = RoundedRectangle(
            width=6.30, height=4.45, corner_radius=0.14, fill_color="#170D14", fill_opacity=0.94, stroke_color="#FF6B6B", stroke_width=2.0
        ).move_to(lin_center)
        lin_hdr = RoundedRectangle(width=6.30, height=0.42, corner_radius=0.0, fill_color="#2A121C", fill_opacity=0.98, stroke_width=0).move_to(
            np.array([lin_center[0], lin_card.get_top()[1] - 0.21, 0.0])
        )
        lin_hdr_lbl = Text("PROBLEM: Linear Queue (q[5])", font_size=15, color="#FF8A8A", weight=BOLD).move_to(lin_hdr.get_center())

        cir_card = RoundedRectangle(
            width=6.30, height=4.45, corner_radius=0.14, fill_color="#0A1626", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=2.0
        ).move_to(cir_center)
        cir_hdr = RoundedRectangle(width=6.30, height=0.42, corner_radius=0.0, fill_color="#10283E", fill_opacity=0.98, stroke_width=0).move_to(
            np.array([cir_center[0], cir_card.get_top()[1] - 0.21, 0.0])
        )
        cir_hdr_lbl = Text("SOLUTION: Circular Queue (cq[5])", font_size=15, color="#7CE0F7", weight=BOLD).move_to(cir_hdr.get_center())

        vs_circle = Circle(radius=0.30, fill_color="#141E36", fill_opacity=1.0, stroke_color="#FFD166", stroke_width=2.2).move_to(
            np.array([0.0, 0.06, 0.0])
        ).set_z_index(12)
        vs_txt = Text("VS", font_size=15, color="#FFD166", weight=BOLD).move_to(vs_circle.get_center()).set_z_index(13)

        # Build Linear Array q[0..4] filled with 10..50
        lin_cells: list[RoundedRectangle] = []
        lin_idxs: list[Text] = []
        lin_vals: list[Text] = []
        lin_xs = [lin_center[0] + (i - 2) * 1.12 for i in range(5)]
        for i, val in enumerate((10, 20, 30, 40, 50)):
            cx = lin_xs[i]
            cell = RoundedRectangle(
                width=0.98, height=0.72, corner_radius=0.08, fill_color="#1F243D", fill_opacity=0.95, stroke_color="#5B78B8", stroke_width=2.0
            ).move_to(np.array([cx, 0.44, 0.0]))
            ilbl = Text(f"[{i}]", font="Consolas", font_size=11, color="#9AA8C8").move_to(np.array([cx, -0.10, 0.0]))
            vlbl = Text(str(val), font_size=20, color=WHITE, weight=BOLD).move_to(cell.get_center())
            lin_cells.append(cell)
            lin_idxs.append(ilbl)
            lin_vals.append(vlbl)

        lin_f = make_radial_badge("F", "#4ECDC4").move_to(np.array([lin_xs[0], 1.12, 0.0]))
        lin_r = make_radial_badge("R", "#FFD166").move_to(np.array([lin_xs[4], -0.46, 0.0]))
        lin_note = Text("Initially full: front = 0, rear = 4", font_size=15, color="#EAEAF2").move_to(np.array([lin_center[0], -1.38, 0.0]))
        lin_note_box = SurroundingRectangle(lin_note, color="#4B5A87", buff=0.14, corner_radius=0.08)

        # Build Mini Circular Ring cq[0..4] (initially matching state after 2 dequeues: 30, 40, 50)
        mini_center = np.array([cir_center[0], 0.22, 0.0])
        mini_r = 0.96
        mini_sw, mini_sh = 0.72, 0.48
        mini_track = Circle(radius=mini_r, color="#253560", stroke_width=2.8).move_to(mini_center)
        mini_hub = Circle(radius=0.22, color="#33487D", fill_color="#101930", fill_opacity=0.9, stroke_width=1.4).move_to(mini_center)
        mini_hub_lbl = Text("% 5", font="Consolas", font_size=11, color="#7CE0F7", weight=BOLD).move_to(mini_center)
        mini_cells: list[RoundedRectangle] = []
        mini_idxs: list[Text] = []
        mini_centers: list[np.ndarray] = []
        for i in range(5):
            ang = slot_angle(i)
            pos = mini_center + np.array([mini_r * np.cos(ang), mini_r * np.sin(ang), 0.0])
            mini_centers.append(pos)
            filled = i >= 2
            mc = RoundedRectangle(
                width=mini_sw,
                height=mini_sh,
                corner_radius=0.08,
                fill_color="#16325C" if filled else "#10182C",
                fill_opacity=0.95,
                stroke_color="#38BDF8" if filled else "#455B8F",
                stroke_width=2.0,
            ).move_to(pos)
            mi = Text(f"[{i}]", font="Consolas", font_size=9, color="#8D9EC4").move_to(pos + np.array([0.0, -0.14, 0.0]))
            mini_cells.append(mc)
            mini_idxs.append(mi)
        mini_vals = VGroup(
            Text("30", font_size=15, color=WHITE, weight=BOLD).move_to(mini_centers[2] + np.array([0.0, 0.07, 0.0])),
            Text("40", font_size=15, color=WHITE, weight=BOLD).move_to(mini_centers[3] + np.array([0.0, 0.07, 0.0])),
            Text("50", font_size=15, color=WHITE, weight=BOLD).move_to(mini_centers[4] + np.array([0.0, 0.07, 0.0])),
        )
        mini_f = make_radial_badge("F", "#4ECDC4").scale(0.86).move_to(mini_center + np.array([0.46 * np.cos(slot_angle(2)), 0.46 * np.sin(slot_angle(2)), 0.0]))
        mini_r_badge = make_radial_badge("R", "#FFD166").scale(0.86).move_to(outer_badge_point(4, mini_center, mini_r, mini_sw, mini_sh, gap=0.08))
        cir_note = Text("Same state: slots [0], [1] are free", font_size=15, color="#B8D4F8").move_to(np.array([cir_center[0], -1.56, 0.0]))
        cir_note_box = SurroundingRectangle(cir_note, color="#4ECDC4", buff=0.14, corner_radius=0.08)

        takeaway_txt = Text(
            "Linear Queue: rear == MAX - 1 blocks empty front slots   |   Circular Queue: (rear + 1) % MAX reuses freed slots!",
            font_size=15,
            color="#EAEAF2",
        ).move_to(np.array([0.0, -2.56, 0.0]))
        takeaway_pill = RoundedRectangle(
            width=12.6, height=0.50, corner_radius=0.10, fill_color="#111A30", fill_opacity=0.95, stroke_color="#58C4DD", stroke_width=1.5
        ).move_to(takeaway_txt.get_center())

        self.play(
            FadeIn(lin_card),
            FadeIn(lin_hdr),
            FadeIn(lin_hdr_lbl),
            FadeIn(cir_card),
            FadeIn(cir_hdr),
            FadeIn(cir_hdr_lbl),
            FadeIn(vs_circle),
            FadeIn(vs_txt),
            LaggedStart(*[FadeIn(c) for c in lin_cells], lag_ratio=0.06),
            *[FadeIn(x) for x in lin_idxs + lin_vals],
            FadeIn(lin_f),
            FadeIn(lin_r),
            FadeIn(lin_note_box),
            FadeIn(lin_note),
            Create(mini_track),
            FadeIn(mini_hub),
            FadeIn(mini_hub_lbl),
            *[FadeIn(m) for m in mini_cells + mini_idxs],
            FadeIn(mini_vals),
            FadeIn(mini_f),
            FadeIn(mini_r_badge),
            FadeIn(cir_note_box),
            FadeIn(cir_note),
            FadeIn(takeaway_pill),
            FadeIn(takeaway_txt),
            run_time=1.4,
        )
        wait_until(t0 + 5.2)

        # Dequeue 10 and 20 in Linear Queue -> [0] and [1] become WASTED!
        wasted_badge = Text("FREE (Wasted!)", font_size=14, color="#FFB74D", weight=BOLD).move_to(np.array([(lin_xs[0] + lin_xs[1]) / 2.0, 1.12, 0.0]))
        n_lin_1 = Text("front = 2, rear = 4 -> 2 slots empty!", font_size=15, color="#FFB74D").move_to(lin_note.get_center())
        nb_lin_1 = SurroundingRectangle(n_lin_1, color="#FFB74D", buff=0.14, corner_radius=0.08)
        self.play(
            FadeOut(lin_vals[0], scale=0.5),
            FadeOut(lin_vals[1], scale=0.5),
            lin_cells[0].animate.set_fill("#261A18", opacity=0.92).set_stroke("#FFB74D", width=2.2),
            lin_cells[1].animate.set_fill("#261A18", opacity=0.92).set_stroke("#FFB74D", width=2.2),
            lin_f.animate.move_to(np.array([lin_xs[2], 1.12, 0.0])),
            FadeIn(wasted_badge, shift=UP * 0.1),
            Transform(lin_note, n_lin_1),
            Transform(lin_note_box, nb_lin_1),
            run_time=1.5,
        )
        wait_until(t0 + 11.2)

        # Try enqueue(60) in Linear Queue -> FALSE OVERFLOW!
        try60 = Text("enqueue(60)?", font_size=14, color="#FF6B6B", weight=BOLD).move_to(np.array([lin_xs[4] - 0.15, 1.14, 0.0]))
        n_lin_2 = Text("rear == MAX - 1 -> FALSE OVERFLOW! (40% Wasted)", font_size=15, color="#FF6B6B", weight=BOLD).move_to(lin_note.get_center())
        nb_lin_2 = SurroundingRectangle(n_lin_2, color="#FF6B6B", buff=0.14, corner_radius=0.08)
        self.play(
            FadeIn(try60, shift=DOWN * 0.15),
            Flash(lin_r.get_center(), color="#FF6B6B", line_length=0.22),
            Flash(lin_cells[0].get_center(), color="#FFB74D", line_length=0.16),
            Flash(lin_cells[1].get_center(), color="#FFB74D", line_length=0.16),
            Transform(lin_note, n_lin_2),
            Transform(lin_note_box, nb_lin_2),
            run_time=1.6,
        )
        wait_until(t0 + 17.5)

        # Now Circular Queue enqueue(60) -> Wraps smoothly from [4] to [0]!
        wrap_cmp_arc = Arc(
            radius=mini_r,
            start_angle=slot_angle(4),
            angle=-(2.0 * PI / 5.0),
            arc_center=mini_center,
            color="#FFD166",
            stroke_width=6.0,
        ).set_z_index(6)
        mini_v60 = Text("60", font_size=15, color="#FFE082", weight=BOLD).move_to(mini_centers[0] + np.array([0.0, 0.07, 0.0]))
        n_cir_2 = Text("(4 + 1) % 5 = 0 -> Wraps to [0]! 0% Wasted", font_size=15, color="#C3E88D", weight=BOLD).move_to(cir_note.get_center())
        nb_cir_2 = SurroundingRectangle(n_cir_2, color="#C3E88D", buff=0.14, corner_radius=0.08)
        self.play(
            Create(wrap_cmp_arc),
            mini_r_badge.animate.move_to(outer_badge_point(0, mini_center, mini_r, mini_sw, mini_sh, gap=0.08)),
            mini_cells[0].animate.set_fill("#26345C", opacity=0.95).set_stroke("#FFD166", width=2.4),
            FadeIn(mini_v60, scale=0.7),
            Transform(cir_note, n_cir_2),
            Transform(cir_note_box, nb_cir_2),
            run_time=1.8,
        )
        self.play(FadeOut(wrap_cmp_arc), Indicate(takeaway_pill, color="#7CE0F7"), run_time=1.0)
        wait_until(t_end)

        comp_stage = VGroup(
            lin_card,
            lin_hdr,
            lin_hdr_lbl,
            cir_card,
            cir_hdr,
            cir_hdr_lbl,
            vs_circle,
            vs_txt,
            *lin_cells,
            *lin_idxs,
            *lin_vals[2:],
            lin_f,
            lin_r,
            wasted_badge,
            try60,
            lin_note_box,
            lin_note,
            mini_track,
            mini_hub,
            mini_hub_lbl,
            *mini_cells,
            *mini_idxs,
            mini_vals,
            mini_v60,
            mini_f,
            mini_r_badge,
            cir_note_box,
            cir_note,
            takeaway_pill,
            takeaway_txt,
        )
        self.play(FadeOut(comp_stage), FadeIn(live_stage), run_time=0.75)

        # --- Segment 2 (12.46s): Case 0 — Empty Underflow (front == -1) ---
        t0, t_end = start_voice("seg_02_empty_init")
        set_status("Possibility 1: Empty Underflow (front == -1)", color="#FF6B6B")
        self.play(Indicate(front_badge, color="#4ECDC4"), Indicate(rear_badge, color="#FFD166"), run_time=0.9)
        wait_until(t0 + 4.8)

        move_hl(code_hl, 13, 17, color="#FF6B6B")
        set_trace('dequeue() -> front == -1 -> "Underflow" (return -1)', color="#FF6B6B")
        self.play(Flash(front_badge.get_center(), color="#FF6B6B", line_length=0.20), run_time=0.8)
        wait_until(t_end)

        # --- Segment 3 (16.92s): First Element (10) & Fill Ring 20, 30, 40, 50 ---
        t0, t_end = start_voice("seg_03_enqueue_fill")
        set_status("Possibility 2: First Insert & Fill Ring (0 -> 4)", color="#C3E88D")
        move_hl(code_hl, 7, 8, color="#4ECDC4")
        v10 = set_slot_value(0, 10)
        self.play(
            front_badge.animate.move_to(ring_point(INNER_PTR_R, slot_angle(0))),
            rear_badge.animate.move_to(outer_badge_point(0)),
            slots[0].animate.set_fill("#16325C", opacity=0.95).set_stroke("#38BDF8", width=2.4),
            FadeIn(v10, scale=0.7),
            run_time=1.2,
        )
        update_vars(0, 0, 1)
        set_trace("enqueue(10): front = rear = 0 -> cq[0] = 10", color="#C3E88D")
        wait_until(t0 + 5.8)

        move_hl(code_hl, 9, 11, color="#FFD166")
        for idx, val in enumerate((20, 30, 40, 50), start=1):
            v = set_slot_value(idx, val)
            self.play(
                rear_badge.animate.move_to(outer_badge_point(idx)),
                slots[idx].animate.set_fill("#16325C", opacity=0.95).set_stroke("#38BDF8", width=2.4),
                FadeIn(v, scale=0.7),
                run_time=0.95,
            )
            update_vars(0, idx, idx + 1)
        set_trace("enqueue 20..50 -> rear = (rear + 1) % 5 = 4", color="#FFD166")
        wait_until(t_end)

        # --- Segment 4 (12.38s): Possibility 3 — Straight Full Overflow ((4+1)%5 == 0) ---
        t0, t_end = start_voice("seg_04_full_normal")
        set_status("Possibility 3: Straight Full Overflow ((4+1)%5 == 0 == front)", color="#FF6B6B")
        move_hl(code_hl, 3, 6, color="#FF6B6B")
        set_trace("enqueue(60): (4 + 1) % 5 == 0 (front) -> Overflow!", color="#FF6B6B")
        self.play(
            Flash(slots[0].get_center(), color="#FF6B6B", line_length=0.22),
            Indicate(front_badge, color="#FF6B6B"),
            Indicate(rear_badge, color="#FF6B6B"),
            run_time=1.3,
        )
        wait_until(t_end)

        # --- Segment 5 (16.25s): Possibility 4 — Dequeue 2 & Wrap-Around Enqueue 60, 70 ---
        t0, t_end = start_voice("seg_05_wrap_enqueue")
        set_status("Possibility 4: Free 2 Front Slots & Modulo Wrap-Around Enqueue!", color="#4ECDC4")
        move_hl(code_hl, 21, 23, color="#4ECDC4")
        for idx, val in ((0, 10), (1, 20)):
            next_idx = idx + 1
            self.play(
                Flash(slot_centers[idx], color="#4ECDC4", line_length=0.18),
                FadeOut(val_mobs[idx], scale=0.5),
                slots[idx].animate.set_fill("#10182C", opacity=0.95).set_stroke("#455B8F", width=2.2),
                front_badge.animate.move_to(ring_point(INNER_PTR_R, slot_angle(next_idx))),
                run_time=1.1,
            )
            update_vars(next_idx, 4, 4 - idx)
        set_trace("Dequeued 10, 20 -> front = 2 (slots [0], [1] free!)", color="#4ECDC4")
        wait_until(t0 + 7.2)

        # Wrap rear smoothly 4 -> 0 -> 1 with glowing modulo arc!
        move_hl(code_hl, 10, 11, color="#FFD166")
        v60 = set_slot_value(0, 60, color="#FFE082")
        set_trace("enqueue(60): rear = (4 + 1) % 5 = 0 -> Wraps to [0]!", color="#FFD166")
        wrap_rear_arc = Arc(
            radius=RING_R,
            start_angle=slot_angle(4),
            angle=-(2.0 * PI / MAX_CAP),
            arc_center=RING_CENTER,
            color="#FFD166",
            stroke_width=7.0,
        ).set_z_index(2)
        self.play(
            Create(wrap_rear_arc),
            rear_badge.animate.move_to(outer_badge_point(0)),
            Flash(slot_centers[0], color="#FFD166", line_length=0.22),
            slots[0].animate.set_fill("#26345C", opacity=0.95).set_stroke("#FFD166", width=2.6),
            FadeIn(v60, scale=0.7),
            run_time=1.5,
        )
        self.play(FadeOut(wrap_rear_arc), run_time=0.35)
        update_vars(2, 0, 4)
        wait_until(t0 + 11.8)

        v70 = set_slot_value(1, 70, color="#FFE082")
        set_trace("enqueue(70): rear = (0 + 1) % 5 = 1 -> cq[1] = 70!", color="#FFD166")
        self.play(
            rear_badge.animate.move_to(outer_badge_point(1)),
            Flash(slot_centers[1], color="#FFD166", line_length=0.22),
            slots[1].animate.set_fill("#26345C", opacity=0.95).set_stroke("#FFD166", width=2.6),
            FadeIn(v70, scale=0.7),
            run_time=1.3,
        )
        update_vars(2, 1, 5)
        wait_until(t_end)

        # --- Segment 6 (12.55s): Possibility 5 — Wrapped Full Overflow ((1+1)%5 == 2 == front) ---
        t0, t_end = start_voice("seg_06_wrap_overflow")
        set_status("Possibility 5: Wrapped Overflow ((1+1)%5 == 2 == front)", color="#FF6B6B")
        move_hl(code_hl, 3, 6, color="#FF6B6B")
        set_trace("enqueue(80): (1 + 1) % 5 == 2 (front) -> Wrapped Overflow!", color="#FF6B6B")
        self.play(
            Flash(slot_centers[2], color="#FF6B6B", line_length=0.22),
            Indicate(front_badge, color="#FF6B6B"),
            Indicate(rear_badge, color="#FF6B6B"),
            run_time=1.4,
        )
        wait_until(t_end)

        # --- Segment 7 (18.14s): Possibility 6 — Wrap-Around Dequeue (4 -> 0 -> 1) & Reset ---
        t0, t_end = start_voice("seg_07_wrap_dequeue_reset")
        set_status("Possibility 6: Wrap-Around Dequeue (4 -> 0) & Last-Item Reset", color="#4ECDC4")
        move_hl(code_hl, 21, 23, color="#4ECDC4")

        # Dequeue 30 (at 2), 40 (at 3), 50 (at 4 wrapping front 4 -> 0), 60 (at 0 -> 1)
        for cur_i, next_i, used_after in ((2, 3, 4), (3, 4, 3), (4, 0, 2), (0, 1, 1)):
            anims = [
                FadeOut(val_mobs[cur_i], scale=0.5),
                slots[cur_i].animate.set_fill("#10182C", opacity=0.95).set_stroke("#455B8F", width=2.2),
                front_badge.animate.move_to(ring_point(INNER_PTR_R, slot_angle(next_i))),
            ]
            wrap_front_arc = None
            if cur_i == 4:
                wrap_front_arc = Arc(
                    radius=RING_R,
                    start_angle=slot_angle(4),
                    angle=-(2.0 * PI / MAX_CAP),
                    arc_center=RING_CENTER,
                    color="#4ECDC4",
                    stroke_width=7.0,
                ).set_z_index(2)
                anims.append(Create(wrap_front_arc))
            self.play(*anims, run_time=0.95)
            update_vars(next_i, 1, used_after)
            if cur_i == 4:
                set_trace("front = (4 + 1) % 5 = 0 -> Dequeue Wraps Around!", color="#4ECDC4")
                if wrap_front_arc is not None:
                    self.play(FadeOut(wrap_front_arc), run_time=0.3)

        wait_until(t0 + 11.5)
        move_hl(code_hl, 19, 20, color="#FFCB6B")
        set_trace("Only 70 left: front == rear (1) -> Reset both to -1!", color="#FFCB6B")
        self.play(
            FadeOut(val_mobs[1], scale=0.5),
            slots[1].animate.set_fill("#10182C", opacity=0.95).set_stroke("#455B8F", width=2.2),
            front_badge.animate.move_to(f_rest_pos),
            rear_badge.animate.move_to(r_rest_pos),
            run_time=1.3,
        )
        update_vars(-1, -1, 0)
        wait_until(t_end)

        # --- Segment 8 (16.37s): O(1) Complexity & Zero Wasted Slots ---
        t0, t_end = start_voice("seg_08_complexity")
        set_status("Circular Queue: Time O(1)  |  Space O(N)  |  Zero Wasted Slots", color="#7CE0F7")
        self.play(FadeOut(code_hl), run_time=0.4)

        complexity_card = RoundedRectangle(
            width=6.20,
            height=2.25,
            corner_radius=0.14,
            fill_color="#11223D",
            fill_opacity=0.96,
            stroke_color="#58C4DD",
            stroke_width=1.8,
        ).move_to(RING_CENTER)
        comp_rows = VGroup(
            Text("Circular Queue vs Linear Queue", font_size=16, color="#FFD166", weight=BOLD),
            Text("enqueue(): O(1)   |   dequeue(): O(1)   |   Space: O(N)", font_size=13.5, color="#7CE0F7", weight=BOLD),
            Text("Linear Queue: False Overflow when rear == MAX - 1", font_size=13, color="#FF8A8A"),
            Text("Circular Queue: 100% Slot Reuse via (index + 1) % MAX", font_size=13, color="#C3E88D", weight=BOLD),
        ).arrange(DOWN, buff=0.18).move_to(complexity_card.get_center())

        self.play(
            FadeOut(VGroup(ring_track, core_hub, core_lbl, dir_arrows, *slots, *slot_idx_lbls, front_badge, rear_badge, legend_txt)),
            FadeIn(complexity_card),
            FadeIn(comp_rows),
            run_time=1.0,
        )
        set_trace("100% Slot Reuse! Visit www.codernaccotax.co.in", color=GREEN_C)
        wait_until(t0 + 9.0)

        self.play(
            Indicate(brand_ur, scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(trace_box, color=GREEN_C, time_width=1.0),
            run_time=1.3,
        )
        wait_until(t_end)
        self.wait(1.0)

        root_srt = Path(__file__).resolve().parent / "08_circular_queue_c_bengali.srt"
        write_cq_srt(self.voice_spans, root_srt)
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
        CircularQueueCBengali().render()
