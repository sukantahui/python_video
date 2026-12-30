"""Thorough Bengali-narrated tutorial explaining the BST node deletion algorithm.

Split-screen 4K (2160p60) instructional video combining:
  - Left IDE panel: Complete recursive ``deleteNode(root, key)`` and
    ``minNode(curr)`` algorithm with a synchronized live line-highlight bar.
  - Right tree panel: Live Binary Search Tree traversal, pointer tracing,
    Call Stack / Rule badge, complexity summary, and sorted Inorder verification.
  - Brand identity: Coder & AccoTax Fibonacci logo, diagonal watermark, and
    ``www.codernaccotax.co.in`` badge.
  - Bottom subtitle bar: Time-synced Bengali captions in ``Nirmala UI`` plus
    matching UTF-8 ``.srt`` export.

Usage:
    manim --disable_caching -p bst_delete_algorithm_bengali.py BSTDeleteAlgorithmBengali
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
from bst_delete import BSTNode, assign_inorder_positions, build_sample_bst, make_edge
from bst_delete_bengali import SUBTITLE_Y, format_srt_timestamp, make_brand_logo, make_subtitle_pill
from bst_voiceover import get_wav_duration

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

TREE_NODE_RADIUS = 0.24
RIGHT_TREE_X_OFFSET = 3.35
RIGHT_TREE_TOP_Y = 1.86
RIGHT_TREE_LEVEL_DY = 0.86
RIGHT_TREE_MAX_W = 5.80

CODE_CARD_CENTER = np.array([-3.65, -0.08, 0.0])
RIGHT_CARD_CENTER = np.array([3.35, -0.08, 0.0])
TRACE_Y = -2.32

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_search",
    "seg_03_leaf",
    "seg_04_single",
    "seg_05_succ_find",
    "seg_06_succ_replace",
    "seg_07_complexity",
]

# Each entry: (display_code_with_leading_spaces, syntax_color)
ALGORITHM_LINES: list[tuple[str, str]] = [
    ("def deleteNode(root, key):", "#82AAFF"),
    ("    if root is None:", "#C792EA"),
    ("        return None", "#F78C6C"),
    ("    if key < root.val:", "#C792EA"),
    ("        root.left = deleteNode(root.left, key)", "#E2E8F0"),
    ("    elif key > root.val:", "#C792EA"),
    ("        root.right = deleteNode(root.right, key)", "#E2E8F0"),
    ("    else:", "#C792EA"),
    ("        if root.left is None:", "#89DDFF"),
    ("            return root.right  # 0 or 1 child", "#C3E88D"),
    ("        if root.right is None:", "#89DDFF"),
    ("            return root.left   # 1 left child", "#C3E88D"),
    ("        succ = minNode(root.right)", "#FFCB6B"),
    ("        root.val = succ.val", "#FFCB6B"),
    ("        root.right = deleteNode(root.right, succ.val)", "#E2E8F0"),
    ("    return root", "#F78C6C"),
    ("", "#E2E8F0"),
    ("def minNode(curr):", "#82AAFF"),
    ("    while curr.left:", "#C792EA"),
    ("        curr = curr.left", "#E2E8F0"),
    ("    return curr", "#F78C6C"),
]

SEGMENT_CUES: dict[str, list[str]] = {
    "seg_01_intro": [
        "কোডার অ্যান্ড অ্যাকোট্যাক্স-এ স্বাগতম।",
        "আজ আমরা বাইনারি সার্চ ট্রি থেকে নোড ডিলিট করার সম্পূর্ণ অ্যালগরিদম শিখবো।",
        "মূল ফাংশন ডিলিট-নোডের প্যারামিটার হলো রুট এবং কী;",
        "আর রুট নাল হলে নাল রিটার্ন হয়।",
    ],
    "seg_02_search": [
        "প্রথম ধাপ হলো টার্গেট কী খুঁজে বের করা।",
        "যদি কী রুটের মানের চেয়ে ছোট হয়, তবে বাঁদিকের সাবট্রিতে রিকার্সন চলে।",
        "আর কী বড় হলে ডানদিকের সাবট্রিতে খোঁজা হয়,",
        "যতক্ষণ না টার্গেট নোড পাওয়া যায়।",
    ],
    "seg_03_leaf": [
        "যখন কী রুটের সমান হয়, তখন তিনটি কেস পরীক্ষা করা হয়।",
        "কেস ওয়ান, লিফ নোড যেমন ২৫: এর লেফট ও রাইট দুটিই নাল।",
        "তাই রুট ডট রাইট অর্থাৎ নাল রিটার্ন করলেই",
        "প্যারেন্ট ২০ থেকে ২৫ নিরাপদে মুছে যায়।",
    ],
    "seg_04_single": [
        "কেস টু, একটি চাইল্ড যুক্ত নোড যেমন ৮০:",
        "এখানে রুট ডট লেফট নাল, তাই ফাংশন রাইট চাইল্ড ৯০-কে",
        "রিটার্ন করে ৭০-এর সাথে যুক্ত করে।",
        "উল্টো দিকে কেবল লেফট চাইল্ড থাকলে রুট ডট লেফট রিটার্ন হয়।",
    ],
    "seg_05_succ_find": [
        "কেস থ্রি হলো সবচেয়ে গুরুত্বপূর্ণ, যখন দুটি চাইল্ডই থাকে—যেমন নোড ৫০।",
        "তখন মিন-নোড হেল্পার ফাংশন ব্যবহার করে ডান সাবট্রি ৭০ থেকে",
        "বাঁদিকে এগোতে এগোতে সবচেয়ে ছোট নোড সাকসেসর ৬০ খুঁজে বের করা হয়।",
    ],
    "seg_06_succ_replace": [
        "এরপর সাকসেসর ৬০-এর মান টার্গেট ৫০-এ কপি করা হয়।",
        "তারপর রাইট সাবট্রি থেকে পুরোনো ৬০ মুছতে ডিলিট-নোড রিকার্সিভলি কল করা হয়,",
        "যা কেস টু-এর নিয়মে ৬৫-কে ৭০-এর বাঁদিকে প্রমোট করে। সবশেষে রুট রিটার্ন হয়।",
    ],
    "seg_07_complexity": [
        "অ্যালগরিদমটির টাইম কমপ্লেক্সিটি অর্ডার অফ এইচ,",
        "অর্থাৎ ব্যালেন্সড ট্রিতে লগ এন এবং স্কিউড ট্রিতে অর্ডার অফ এন;",
        "রিকার্সন স্ট্যাকের জন্য স্পেসও অর্ডার অফ এইচ।",
        "আরও শিখতে ভিজিট করুন www.codernaccotax.co.in। ধন্যবাদ!",
    ],
}


def load_algorithm_clips(audio_dir: Path) -> dict[str, tuple[Path, float]]:
    """Load all 7 Bengali algorithm WAV clips and return {seg_id: (path, duration_s)}."""
    clips: dict[str, tuple[Path, float]] = {}
    for seg_id in SEGMENT_IDS:
        wav_path = audio_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            raise FileNotFoundError(f"Missing voiceover clip: {wav_path}")
        clips[seg_id] = (wav_path, get_wav_duration(wav_path))
    return clips


def write_algorithm_srt(voice_spans: list[tuple[str, float, float]], srt_path: Path) -> Path:
    """Write a phrase-timed UTF-8 Bengali SRT file from recorded voice spans."""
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


def make_compact_node(value: int, pos: np.ndarray) -> VGroup:
    """Create a scaled BST circle + label sized for the split-screen tree pane."""
    circle = Circle(
        radius=TREE_NODE_RADIUS,
        color=BLUE_C,
        fill_color=BLUE_E,
        fill_opacity=0.88,
        stroke_width=2.5,
    )
    label = Text(str(value), font_size=18, color=WHITE)
    return VGroup(circle, label).move_to(pos)


def make_compact_edge(parent_pos: np.ndarray, child_pos: np.ndarray) -> Line:
    """Create an edge trimmed cleanly to the compact node rims."""
    vec = child_pos - parent_pos
    unit = vec / np.linalg.norm(vec)
    return Line(
        parent_pos + unit * TREE_NODE_RADIUS,
        child_pos - unit * TREE_NODE_RADIUS,
        color=GREY_B,
        stroke_width=2.2,
    )


def make_compact_null(parent_pos: np.ndarray, offset: np.ndarray) -> VGroup:
    """Create a small dashed NULL child indicator for the right-hand tree."""
    target_pos = parent_pos + offset
    vec = target_pos - parent_pos
    unit = vec / np.linalg.norm(vec)
    stub = DashedLine(
        parent_pos + unit * (TREE_NODE_RADIUS + 0.03),
        target_pos - unit * 0.16,
        color=GREY_B,
        stroke_width=1.8,
    )
    lbl = Text("NULL", font_size=12, color=GREY_B).move_to(target_pos)
    return VGroup(stub, lbl)


def build_code_panel() -> tuple[VGroup, list[Text], list[float]]:
    """Build the dark IDE code card and individual syntax-colored lines."""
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
    header_lbl = Text("bst_delete.py  —  Recursive Algorithm", font_size=14, color="#9FB3E8", weight=BOLD)
    header_lbl.move_to(header_bar.get_center()).set_z_index(2)

    code_lines_mobs: list[Text] = []
    row_ys: list[float] = []
    left_x = card.get_left()[0] + 0.28
    top_y = header_bar.get_bottom()[1] - 0.24
    row_step = 0.225
    indent_step = 0.088

    lines_grp = VGroup()
    for idx, (raw, col) in enumerate(ALGORITHM_LINES):
        y = top_y - idx * row_step
        row_ys.append(y)
        stripped = raw.lstrip(" ")
        spaces = len(raw) - len(stripped)
        if not stripped:
            spacer = Text(" ", font="Consolas", font_size=13, color=col).set_opacity(0.0)
            spacer.move_to(np.array([left_x, y, 0.0]))
            code_lines_mobs.append(spacer)
            continue
        t = Text(stripped, font="Consolas", font_size=13, color=col)
        t.move_to(np.array([left_x + spaces * indent_step + t.width / 2.0, y, 0.0]))
        t.set_z_index(2)
        code_lines_mobs.append(t)
        lines_grp.add(t)

    panel = VGroup(card, header_bar, header_lbl, lines_grp)
    return panel, code_lines_mobs, row_ys


def make_line_highlight(row_ys: list[float], start_idx: int, end_idx: int, color: str = "#FFD166") -> RoundedRectangle:
    """Create a translucent highlight bar spanning lines start_idx..end_idx inside the code panel."""
    y_top = row_ys[start_idx] + 0.105
    y_bot = row_ys[end_idx] - 0.105
    box = RoundedRectangle(
        width=5.96,
        height=y_top - y_bot,
        corner_radius=0.06,
        fill_color=color,
        fill_opacity=0.16,
        stroke_color=color,
        stroke_width=1.6,
    ).move_to(np.array([CODE_CARD_CENTER[0], (y_top + y_bot) / 2.0, 0.0]))
    box.set_z_index(1)
    return box


class BSTDeleteAlgorithmBengali(Scene):
    """Split-screen Bengali tutorial walking line-by-line through deleteNode(root, key)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_algorithm_clips(root_dir / "media" / "audio" / "bst_algorithm_bengali")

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

        title = Text("BST Node Deletion Algorithm", font_size=30, color="#F2F2F8", weight=BOLD).to_edge(UP, buff=0.16)
        status = Text("Recursive Algorithm + Dry Run", font_size=21, color="#B1AFCB").next_to(title, DOWN, buff=0.10)
        self.add(bg_mark, logo_badge, brand_ur)

        # --- Left IDE Code Card ---
        code_panel, code_mobs, row_ys = build_code_panel()

        # --- Right BST Card + Rescaled Coordinates ---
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
        ).move_to(np.array([RIGHT_CARD_CENTER[0], right_card.get_top()[1] - 0.19, 0.0]))
        right_hdr_lbl = Text("Binary Search Tree — Live Execution", font_size=14, color="#9FB3E8", weight=BOLD)
        right_hdr_lbl.move_to(right_hdr.get_center()).set_z_index(2)

        bst_root = build_sample_bst()
        nodes = assign_inorder_positions(bst_root)
        # Re-map full-screen coordinates tightly into the right-hand card
        scale_x = RIGHT_TREE_MAX_W / 12.2
        for node in nodes.values():
            assert node.pos is not None
            nx = RIGHT_TREE_X_OFFSET + node.pos[0] * scale_x
            ny = RIGHT_TREE_TOP_Y - node.depth * RIGHT_TREE_LEVEL_DY
            node.pos = np.array([nx, ny, 0.0])

        all_edges = VGroup()
        all_nodes = VGroup()

        def build_tree_visuals(node: BSTNode | None) -> None:
            if node is None or node.pos is None:
                return
            node.mobject = make_compact_node(node.value, node.pos)
            all_nodes.add(node.mobject)
            for child in (node.left, node.right):
                if child is not None and child.pos is not None:
                    edge = make_compact_edge(node.pos, child.pos)
                    child.parent_edge = edge
                    all_edges.add(edge)
                    build_tree_visuals(child)

        build_tree_visuals(bst_root)

        trace_text = Text("Call: deleteNode(root, key)", font_size=17, color="#EAEAF2").move_to(
            np.array([RIGHT_TREE_X_OFFSET, TRACE_Y, 0.0])
        )
        trace_box = SurroundingRectangle(trace_text, color="#3D4C7A", buff=0.13, corner_radius=0.08)

        # --- Bottom Bengali SRT Subtitle Host ---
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
            self.play(Transform(status, new_s), run_time=0.45)

        def set_trace(msg: str, color: str = "#EAEAF2") -> None:
            nt = Text(msg, font_size=17, color=color).move_to(np.array([RIGHT_TREE_X_OFFSET, TRACE_Y, 0.0]))
            nb = SurroundingRectangle(nt, color=color, buff=0.13, corner_radius=0.08)
            self.play(Transform(trace_text, nt), Transform(trace_box, nb), run_time=0.45)

        def move_hl(hl: RoundedRectangle, start_i: int, end_i: int, color: str = "#FFD166") -> None:
            target_hl = make_line_highlight(row_ys, start_i, end_i, color=color)
            self.play(Transform(hl, target_hl), run_time=0.55)

        # --- Segment 1 (16.13s): Intro, panels appear, signature & base case ---
        t0, t_end = start_voice("seg_01_intro")
        self.play(
            FadeIn(title, shift=DOWN * 0.12),
            FadeIn(status),
            FadeIn(code_panel),
            FadeIn(right_card),
            FadeIn(right_hdr),
            FadeIn(right_hdr_lbl),
            run_time=1.2,
        )
        self.play(
            LaggedStart(*[Create(e) for e in all_edges], lag_ratio=0.06),
            LaggedStart(*[FadeIn(n, scale=0.7) for n in all_nodes], lag_ratio=0.06),
            FadeIn(trace_box),
            FadeIn(trace_text),
            run_time=2.8,
        )
        wait_until(t0 + 8.0)

        code_hl = make_line_highlight(row_ys, 0, 0, color="#82AAFF")
        self.play(Create(code_hl), run_time=0.6)
        set_trace("Signature: deleteNode(root, key)", color="#82AAFF")
        wait_until(t0 + 11.8)

        move_hl(code_hl, 1, 2, color="#C792EA")
        set_trace("Base Case: if root is None -> return None", color="#C792EA")
        wait_until(t_end)

        # --- Segment 2 (14.02s): Recursive BST Search for target 25 ---
        t0, t_end = start_voice("seg_02_search")
        set_status("Step 1: Search Target Node Recursively (key = 25)", color="#FFD166")
        ptr = Circle(radius=TREE_NODE_RADIUS + 0.07, color="#FFD166", stroke_width=3.2).move_to(nodes[50].pos)
        self.play(Create(ptr), run_time=0.5)

        move_hl(code_hl, 3, 4, color="#FFD166")
        set_trace("25 < 50 -> recurse deleteNode(root.left, 25)", color="#FFD166")
        wait_until(t0 + 3.6)

        self.play(ptr.animate.move_to(nodes[30].pos), run_time=1.0)
        self.play(Indicate(code_hl, color="#FFD166"), run_time=0.6)
        set_trace("25 < 30 -> recurse deleteNode(root.left, 25)", color="#FFD166")
        self.play(ptr.animate.move_to(nodes[20].pos), run_time=1.0)
        wait_until(t0 + 7.6)

        move_hl(code_hl, 5, 6, color="#4ECDC4")
        set_trace("25 > 20 -> recurse deleteNode(root.right, 25)", color="#4ECDC4")
        self.play(ptr.animate.move_to(nodes[25].pos), run_time=1.1)
        self.play(
            nodes[25].mobject[0].animate.set_stroke("#FF6B6B", width=4.5).set_fill("#8B1E24", opacity=0.9),
            Flash(nodes[25].pos, color="#FF6B6B", line_length=0.18),
            run_time=0.7,
        )
        wait_until(t_end)

        # --- Segment 3 (15.48s): Case 1 — Leaf Node (25) ---
        t0, t_end = start_voice("seg_03_leaf")
        set_status("Case 1 (0 Children): Delete Leaf Node 25", color="#FF6B6B")
        move_hl(code_hl, 7, 9, color="#89DDFF")
        set_trace("Match! 25.left is None & 25.right is None", color="#89DDFF")

        n25_l = make_compact_null(nodes[25].pos, np.array([-0.40, -0.48, 0.0]))
        n25_r = make_compact_null(nodes[25].pos, np.array([0.40, -0.48, 0.0]))
        self.play(FadeIn(n25_l), FadeIn(n25_r), run_time=1.1)
        wait_until(t0 + 7.6)

        move_hl(code_hl, 9, 9, color="#C3E88D")
        set_trace("return root.right (None) -> 20.right = None", color="#C3E88D")
        parent_20_null = make_compact_null(
            nodes[20].pos,
            0.62 * (nodes[25].pos - nodes[20].pos),
        )
        self.play(
            FadeOut(n25_l),
            FadeOut(n25_r),
            FadeOut(ptr),
            Flash(nodes[25].pos, color="#FF6B6B", line_length=0.18),
            FadeOut(nodes[25].mobject, scale=0.4),
            FadeOut(nodes[25].parent_edge),
            run_time=1.2,
        )
        self.play(
            FadeIn(parent_20_null),
            nodes[20].mobject[0].animate.set_stroke(GREEN_C, width=4),
            run_time=0.8,
        )
        wait_until(t_end - 0.8)
        self.play(
            FadeOut(parent_20_null),
            nodes[20].mobject[0].animate.set_stroke(BLUE_C, width=2.5),
            run_time=0.5,
        )

        # --- Segment 4 (15.53s): Case 2 — Single Child Node (80) ---
        t0, t_end = start_voice("seg_04_single")
        set_status("Case 2 (1 Child): Delete 80 & Promote Child 90", color="#4ECDC4")
        move_hl(code_hl, 5, 6, color="#FFD166")
        set_trace("Search key = 80: 80 > 50 -> 80 > 70 -> Found 80", color="#FFD166")

        ptr = Circle(radius=TREE_NODE_RADIUS + 0.07, color="#FFD166", stroke_width=3.2).move_to(nodes[50].pos)
        self.play(Create(ptr), run_time=0.4)
        self.play(ptr.animate.move_to(nodes[70].pos), run_time=0.6)
        self.play(ptr.animate.move_to(nodes[80].pos), run_time=0.6)
        self.play(
            nodes[80].mobject[0].animate.set_stroke("#FF6B6B", width=4.5).set_fill("#8B1E24", opacity=0.9),
            Flash(nodes[80].pos, color="#FF6B6B", line_length=0.18),
            run_time=0.6,
        )

        move_hl(code_hl, 8, 9, color="#89DDFF")
        n80_l = make_compact_null(nodes[80].pos, np.array([-0.40, -0.48, 0.0]))
        self.play(
            FadeIn(n80_l),
            nodes[90].mobject[0].animate.set_stroke("#4ECDC4", width=4.5),
            nodes[90].parent_edge.animate.set_stroke("#4ECDC4", width=3.6),
            run_time=0.9,
        )
        wait_until(t0 + 6.4)

        new_edge_70_90 = make_compact_edge(nodes[70].pos, nodes[80].pos)
        set_trace("80.left is None -> return 90 to 70.right", color="#C3E88D")
        self.play(
            FadeOut(n80_l),
            FadeOut(ptr),
            FadeOut(nodes[80].mobject, scale=0.4),
            FadeOut(nodes[80].parent_edge),
            FadeOut(nodes[90].parent_edge),
            run_time=1.0,
        )
        self.play(
            nodes[90].mobject.animate.move_to(nodes[80].pos),
            Create(new_edge_70_90),
            run_time=1.1,
        )
        self.play(
            nodes[90].mobject[0].animate.set_stroke(BLUE_C, width=2.5),
            Flash(nodes[80].pos, color=GREEN_C, line_length=0.18),
            run_time=0.6,
        )
        wait_until(t0 + 11.2)

        # Highlight symmetric elif/if right is None branch
        move_hl(code_hl, 10, 11, color="#89DDFF")
        set_trace("Symmetric: if root.right is None -> return root.left", color="#89DDFF")
        wait_until(t_end)

        # --- Segment 5 (16.82s): Case 3 — Two Children (50), Finding minNode(root.right) ---
        t0, t_end = start_voice("seg_05_succ_find")
        set_status("Case 3 (2 Children): Find Successor via minNode(root.right)", color="#FFCB6B")
        self.play(
            nodes[50].mobject[0].animate.set_stroke("#FF6B6B", width=4.5).set_fill("#8B1E24", opacity=0.9),
            Flash(nodes[50].pos, color="#FF6B6B", line_length=0.18),
            nodes[30].mobject[0].animate.set_stroke(TEAL_C, width=3.5),
            nodes[70].mobject[0].animate.set_stroke(PURPLE_B, width=3.5),
            run_time=1.0,
        )
        wait_until(t0 + 5.0)

        move_hl(code_hl, 12, 12, color="#FFCB6B")
        set_trace("Call: succ = minNode(root.right)  [start at 70]", color="#FFCB6B")
        wait_until(t0 + 7.4)

        move_hl(code_hl, 17, 20, color="#FFCB6B")
        ptr = Circle(radius=TREE_NODE_RADIUS + 0.07, color="#FFCB6B", stroke_width=3.2).move_to(nodes[50].pos)
        self.play(Create(ptr), run_time=0.4)
        self.play(
            ptr.animate.move_to(nodes[70].pos),
            nodes[70].parent_edge.animate.set_stroke("#FFCB6B", width=3.6),
            run_time=1.1,
        )
        wait_until(t0 + 11.2)

        set_trace("while curr.left: curr = curr.left -> Found 60!", color="#FFCB6B")
        self.play(
            ptr.animate.move_to(nodes[60].pos),
            nodes[60].parent_edge.animate.set_stroke("#FFCB6B", width=3.6),
            run_time=1.2,
        )
        self.play(
            nodes[60].mobject[0].animate.set_stroke("#FFCB6B", width=4.5).set_fill("#7A5C00", opacity=0.9),
            Flash(nodes[60].pos, color="#FFCB6B", line_length=0.18),
            run_time=0.7,
        )
        wait_until(t_end)

        # --- Segment 6 (17.16s): Case 3 — Copy 60 & Recursively Delete Old 60 + return root ---
        t0, t_end = start_voice("seg_06_succ_replace")
        set_status("Case 3: Copy 60 -> root, then Recursively Delete Old 60", color=GREEN_C)
        move_hl(code_hl, 13, 13, color="#FFCB6B")
        set_trace("root.val = succ.val  (50 becomes 60)", color="#FFCB6B")

        moving_lbl = nodes[60].mobject[1].copy()
        new_50_lbl = Text("60", font_size=18, color=WHITE).move_to(nodes[50].pos)
        self.play(
            FadeOut(nodes[50].mobject[1]),
            Transform(moving_lbl, new_50_lbl, path_arc=PI / 3),
            run_time=1.6,
        )
        nodes[50].mobject.remove(nodes[50].mobject[1])
        nodes[50].mobject.add(moving_lbl)
        self.play(
            nodes[50].mobject[0].animate.set_stroke(GREEN_C, width=4).set_fill(BLUE_E, opacity=0.88),
            Flash(nodes[50].pos, color=GREEN_C, line_length=0.18),
            FadeOut(ptr),
            nodes[30].mobject[0].animate.set_stroke(BLUE_C, width=2.5),
            nodes[70].mobject[0].animate.set_stroke(BLUE_C, width=2.5),
            nodes[70].parent_edge.animate.set_stroke(GREY_B, width=2.2),
            run_time=0.8,
        )
        wait_until(t0 + 5.2)

        move_hl(code_hl, 14, 14, color="#C3E88D")
        set_trace("root.right = deleteNode(70, 60) -> promotes 65 via Case 2", color="#C3E88D")
        new_edge_70_65 = make_compact_edge(nodes[70].pos, nodes[60].pos)
        self.play(
            Flash(nodes[60].pos, color="#FF6B6B", line_length=0.18),
            FadeOut(nodes[60].mobject, scale=0.45),
            FadeOut(nodes[60].parent_edge),
            FadeOut(nodes[65].parent_edge),
            run_time=1.1,
        )
        self.play(
            nodes[65].mobject.animate.move_to(nodes[60].pos),
            Create(new_edge_70_65),
            run_time=1.2,
        )
        self.play(Flash(nodes[60].pos, color=GREEN_C, line_length=0.18), run_time=0.5)
        wait_until(t0 + 13.0)

        move_hl(code_hl, 15, 15, color="#F78C6C")
        set_trace("return root (60) — Valid BST Structure Preserved!", color=GREEN_C)
        self.play(nodes[50].mobject[0].animate.set_stroke(BLUE_C, width=2.5), run_time=0.5)
        wait_until(t_end)

        # --- Segment 7 (19.85s): Complexity Summary, Inorder Wave & Website CTA ---
        t0, t_end = start_voice("seg_07_complexity")
        set_status("Complexity: Time O(h)  |  Space O(h) Recursion Stack", color="#7CE0F7")
        self.play(FadeOut(code_hl), run_time=0.5)

        complexity_card = RoundedRectangle(
            width=6.30,
            height=0.56,
            corner_radius=0.10,
            fill_color="#11223D",
            fill_opacity=0.92,
            stroke_color="#58C4DD",
            stroke_width=1.6,
        ).move_to(np.array([RIGHT_TREE_X_OFFSET, -1.58, 0.0]))
        comp_txt = Text(
            "Time: O(h) [O(log n) avg, O(n) worst]  |  Space: O(h)",
            font_size=13,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(complexity_card.get_center())
        set_trace("Inorder: 10, 20, 30, 35, 40, 60, 65, 70, 90", color=GREEN_C)
        self.play(FadeIn(complexity_card), FadeIn(comp_txt), run_time=1.0)
        wait_until(t0 + 4.0)

        inorder_vals = [10, 20, 30, 35, 40, 60, 65, 70, 90]
        for val in inorder_vals:
            mob = nodes[50].mobject if val == 60 else nodes[val].mobject
            self.play(
                Indicate(mob, scale_factor=1.22, color=GREEN_C),
                mob[0].animate.set_stroke(GREEN_C, width=4),
                run_time=0.45,
            )
            self.play(mob[0].animate.set_stroke(BLUE_C, width=2.5), run_time=0.32)

        wait_until(t0 + 13.5)
        self.play(
            Indicate(brand_ur, scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(trace_box, color=GREEN_C, time_width=1.0),
            run_time=1.4,
        )
        wait_until(t_end)
        self.wait(1.0)

        root_srt = Path(__file__).resolve().parent / "04_bst_delete_algorithm_bengali.srt"
        write_algorithm_srt(self.voice_spans, root_srt)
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
        scene = BSTDeleteAlgorithmBengali()
        scene.render()
        movie_path = Path(scene.renderer.file_writer.movie_file_path)
        srt_path = movie_path.with_suffix(".srt")
        write_algorithm_srt(scene.voice_spans, srt_path)
        shutil.copy2(srt_path, Path(__file__).resolve().parent / "04_bst_delete_algorithm_bengali.srt")
