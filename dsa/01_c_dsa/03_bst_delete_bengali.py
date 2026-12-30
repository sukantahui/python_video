"""Bengali-narrated Manim animation demonstrating all 3 BST deletion cases.

Uses pre-generated AI Awaaz Bengali audio clips (``Sukanta Hui Bengali new``)
from ``media/audio/bst_voiceover_bengali/`` and synchronizes rich visual
animations tightly with every spoken Bengali phrase:
  - Case 1: Deleting a leaf node (25) with 0 children.
  - Case 2: Deleting a single-child node (80) with 1 right child (90).
  - Case 3: Deleting a node (50) whose left and right children have subtrees.
"""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from fractions import Fraction
from pathlib import Path
import shutil
import warnings
import av
from manim import *

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True
from bst_delete import (
    BSTNode,
    NODE_RADIUS,
    assign_inorder_positions,
    build_sample_bst,
    make_edge,
    make_node_mobject,
)
from bst_voiceover import get_wav_duration

SEGMENT_IDS = [
    "seg_00_intro_three",
    "seg_01a_leaf_inspect",
    "seg_01b_leaf_to_single",
    "seg_01c_single_inspect",
    "seg_01d_single_remove",
    "seg_02_target",
    "seg_03_rule",
    "seg_04_child65",
    "seg_05_copy",
    "seg_06_relink",
    "seg_07_verify_all_three",
]

SEGMENT_CUES: dict[str, list[str]] = {
    "seg_00_intro_three": [
        "কোডার অ্যান্ড অ্যাকোট্যাক্স-এ স্বাগতম।",
        "আজ আমরা বাইনারি সার্চ ট্রি থেকে নোড ডিলিট করার তিনটি কেসই শিখবো:",
        "প্রথমে লিফ নোড ডিলিট, তারপর একটি চাইল্ড যুক্ত নোড ডিলিট,",
        "এবং সবশেষে দুটি চাইল্ড ও সাবট্রি যুক্ত নোড ডিলিট করা।",
    ],
    "seg_01a_leaf_inspect": [
        "প্রথমে কেস ওয়ান, লিফ নোড ডিলিশন।",
        "ধরুন আমরা নোড ২৫ ডিলিট করতে চাই।",
        "লক্ষ্য করুন, ২৫ একটি লিফ নোড,",
        "অর্থাৎ এর বাঁদিকে কোনো চাইল্ড নেই এবং ডানদিকেও কোনো চাইল্ড নেই।",
    ],
    "seg_01b_leaf_to_single": [
        "যেহেতু ২৫-এর কোনো সন্তান নেই, তাই কোনো নোড সরানোর দরকার নেই।",
        "শুধু প্যারেন্ট নোড ২০-এর ডানদিকের লিংকটি নাল করে ২৫-কে সরাসরি মুছে দিলেই",
        "বাইনারি সার্চ ট্রির নিয়ম সম্পূর্ণ অটুট থাকে।",
        "এবার চলুন কেস টু, অর্থাৎ একটি চাইল্ড থাকলে কীভাবে ডিলিট করতে হয় তা দেখি।",
    ],
    "seg_01c_single_inspect": [
        "এবার কেস টু, সিঙ্গল চাইল্ড নোড ডিলিশন।",
        "ধরুন আমরা নোড ৮০ ডিলিট করতে চাই।",
        "লক্ষ্য করুন, ৮০-এর বাঁদিকে কোনো চাইল্ড নেই, অর্থাৎ বাম দিক নাল,",
        "কিন্তু ডানদিকে একটি মাত্র চাইল্ড ৯০ আছে।",
    ],
    "seg_01d_single_remove": [
        "নিয়মটি খুবই সহজ: ৮০-কে সরাসরি মুছে দিয়ে,",
        "তার একমাত্র চাইল্ড ৯০-কে উপরে তুলে",
        "প্যারেন্ট নোড ৭০-এর ডানদিকের চাইল্ড হিসেবে যুক্ত করুন।",
        "দেখুন, বাইনারি সার্চ ট্রির নিয়ম সম্পূর্ণ ঠিক আছে।",
        "এবার চলুন সবচেয়ে গুরুত্বপূর্ণ তৃতীয় কেসটি দেখি।",
    ],
    "seg_02_target": [
        "ধরুন আমরা নোড ৫০ ডিলিট করতে চাই।",
        "লক্ষ্য করুন, ৫০-এর বাঁদিকে ৩০ এবং ডানদিকে ৭০ দিয়ে তৈরি দুটি সাবট্রি আছে,",
        "যাদের আরও চাইল্ড ও গ্র্যান্ডচাইল্ড রয়েছে।",
        "আমরা ৫০-কে সরাসরি মুছে ফেলতে পারি না,",
        "কারণ বাইনারি সার্চ ট্রির নিয়ম অনুযায়ী",
        "বাঁদিকের সব মান রুটের চেয়ে ছোট এবং ডানদিকের সব মান বড় হতে হয়।",
    ],
    "seg_03_rule": [
        "দুই চাইল্ড থাকলে ডিলিট করার নিয়মটি হলো:",
        "টার্গেট নোডটিকে তার ইনঅর্ডার সাকসেসর",
        "অর্থাৎ ডান সাবট্রির সবচেয়ে ছোট মান দিয়ে বদলে দিতে হবে।",
        "এটি খুঁজতে প্রথমে ডানদিকে ৭০-এ যান,",
        "তারপর যতদূর সম্ভব বাঁদিকে গিয়ে ৬০-এ পৌঁছান।",
    ],
    "seg_04_child65": [
        "দেখুন, ৬০-এর বাঁদিকে কোনো চাইল্ড নেই,",
        "তাই এটি ৫০-এর চেয়ে বড় সবচেয়ে ছোট মান।",
        "তবে ৬০-এর ডানদিকে ৬৫ আছে, যাকে আমাদের ট্রির সাথে যুক্ত রাখতে হবে।",
    ],
    "seg_05_copy": [
        "প্রথমে সাকসেসরের মান ৬০-কে কপি করে টার্গেট নোড ৫০-এর জায়গায় বসান।",
        "যেহেতু ৬০ বাঁদিকের সব মানের চেয়ে বড় এবং ডানদিকের বাকি সব মানের চেয়ে ছোট,",
        "তাই বাইনারি সার্চ ট্রির নিয়ম অটুট থাকে।",
    ],
    "seg_06_relink": [
        "এরপর পুরোনো ৬০ নোডটি মুছে ফেলুন,",
        "এবং তার ডান চাইল্ড ৬৫-কে উপরে তুলে",
        "৭০-এর নতুন বাঁদিকের চাইল্ড হিসেবে যুক্ত করুন।",
    ],
    "seg_07_verify_all_three": [
        "সবশেষে ইনঅর্ডার ট্রাভার্সাল পরীক্ষা করুন:",
        "১০, ২০, ৩০, ৩৫, ৪০, ৬০, ৬৫, ৭০, এবং ৯০।",
        "প্রতিটি মান ছোট থেকে বড় ক্রমে সাজানো আছে,",
        "যা প্রমাণ করে বাইনারি সার্চ ট্রি-টি সম্পূর্ণ সঠিক। দেখার জন্য ধন্যবাদ!",
    ],
}

TREE_TOP_Y = 2.08
TREE_LEVEL_DY = 1.05
RULE_Y = -2.42
SUBTITLE_Y = -3.40


def format_srt_timestamp(seconds: float) -> str:
    """Format seconds as HH:MM:SS,mmm for SRT subtitles."""
    ms_total = max(0, int(round(seconds * 1000)))
    hours, rem = divmod(ms_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def build_bengali_srt(voice_spans: list[tuple[str, float, float]], srt_path: Path) -> Path:
    """Write a phrase-timed UTF-8 Bengali SRT file from recorded voice spans."""
    blocks: list[str] = []
    cue_idx = 1
    for seg_id, t_start, dur in voice_spans:
        phrases = SEGMENT_CUES[seg_id]
        weights = [max(1, len(p.replace(" ", ""))) for p in phrases]
        total_w = sum(weights)
        cursor = t_start
        for i, (phrase, w) in enumerate(zip(phrases, weights)):
            if i == len(phrases) - 1:
                cue_end = t_start + dur
            else:
                cue_end = cursor + dur * (w / total_w)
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


def embed_srt_in_mp4(mp4_path: Path, srt_path: Path, language: str = "ben") -> Path:
    """Mux an SRT file as a toggleable mov_text track into an existing MP4 without re-encoding."""
    tmp_path = mp4_path.with_suffix(".subtmp.mp4")
    src = av.open(str(mp4_path))
    sub_in = av.open(str(srt_path))
    in_sub_stream = sub_in.streams.subtitles[0]
    in_sub_stream.codec_context.open()

    out = av.open(str(tmp_path), "w")
    stream_map: dict[int, av.stream.Stream] = {}
    for s in src.streams:
        if s.type in ("video", "audio"):
            stream_map[s.index] = out.add_stream_from_template(template=s)

    out_sub = out.add_stream("mov_text")
    out_sub.time_base = Fraction(1, 1000)
    out_sub.metadata["language"] = language
    out_sub.codec_context.subtitle_header = in_sub_stream.codec_context.subtitle_header

    for pkt in src.demux():
        if pkt.dts is None or pkt.stream.index not in stream_map:
            continue
        pkt.stream = stream_map[pkt.stream.index]
        out.mux(pkt)

    for spkt in sub_in.demux(in_sub_stream):
        sub_set = in_sub_stream.codec_context.decode2(spkt)
        if not sub_set:
            continue
        enc_pkt = out_sub.codec_context.encode_subtitle(sub_set)
        enc_pkt.stream = out_sub
        enc_pkt.pts = spkt.pts
        enc_pkt.dts = spkt.dts
        enc_pkt.duration = spkt.duration
        out.mux(enc_pkt)

    out.close()
    sub_in.close()
    src.close()
    shutil.move(str(tmp_path), str(mp4_path))
    return mp4_path


def load_bengali_clips(audio_dir: Path) -> dict[str, tuple[Path, float]]:
    """Load all Bengali WAV clips and return {segment_id: (path, duration_s)}."""
    clips: dict[str, tuple[Path, float]] = {}
    for seg_id in SEGMENT_IDS:
        wav_path = audio_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            raise FileNotFoundError(
                f"Missing Bengali voiceover clip: {wav_path}. "
                "Generate the clips via AI Awaaz first."
            )
        clips[seg_id] = (wav_path, get_wav_duration(wav_path))
    return clips


def make_watermark() -> VGroup:
    """Create a subtle background diagonal watermark and top-right brand label."""
    bg_mark = (
        Text("Coder & AccoTax", font_size=64, color=WHITE, weight=BOLD)
        .set_opacity(0.055)
        .rotate(22 * DEGREES)
        .move_to(ORIGIN)
    )
    bg_mark.set_z_index(-1)

    corner_mark = (
        Text("Coder & AccoTax", font_size=18, color="#EAEAF2")
        .set_opacity(0.65)
        .to_corner(UR, buff=0.22)
    )
    corner_mark.set_z_index(10)
    return VGroup(bg_mark, corner_mark)


def make_brand_logo(logo_path: Path) -> ImageMobject:
    """Place the Coder & AccoTax circular logo cleanly in the top-left corner."""
    logo = ImageMobject(str(logo_path))
    logo.height = 0.78
    logo.to_corner(UL, buff=0.20)
    logo.set_z_index(10)
    return logo


def make_rule_banner(msg: str, color: str, box_color: str | None = None) -> tuple[Text, SurroundingRectangle]:
    """Build a crisp centered rule banner above the bottom subtitle zone."""
    txt = Text(msg, font_size=21, color=color).move_to([0.0, RULE_Y, 0.0])
    box = SurroundingRectangle(txt, color=box_color or color, buff=0.15, corner_radius=0.1)
    return txt, box


def make_subtitle_pill(phrase: str) -> VGroup:
    """Create a dark-backed Bengali subtitle pill pinned in the bottom subtitle band."""
    txt = Text(phrase, font="Nirmala UI", font_size=22, color=WHITE)
    bg = RoundedRectangle(
        width=txt.width + 0.56,
        height=txt.height + 0.26,
        corner_radius=0.12,
        fill_color="#10121C",
        fill_opacity=0.88,
        stroke_color="#48506E",
        stroke_width=1.4,
    )
    return VGroup(bg, txt.move_to(bg.get_center())).move_to([0.0, SUBTITLE_Y, 0.0]).set_z_index(20)


def make_null_indicator(parent_pos: np.ndarray, target_pos: np.ndarray, label_size: int = 15) -> VGroup:
    """Return a dashed child pointer ending at a compact NULL label."""
    direction = target_pos - parent_pos
    unit = direction / np.linalg.norm(direction)
    stub = DashedLine(
        parent_pos + unit * (NODE_RADIUS + 0.04),
        target_pos - unit * 0.20,
        color=GREY_B,
        stroke_width=2.0,
    )
    label = Text("NULL", font_size=label_size, color=GREY_B).move_to(target_pos)
    return VGroup(stub, label)


class BSTDeleteTwoChildrenBengali(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_bengali_clips(root_dir / "media" / "audio" / "bst_voiceover_bengali")

        bst_root = build_sample_bst()
        nodes = assign_inorder_positions(bst_root)
        # Shift & tighten tree vertically so rule banner and bottom SRT bar never overlap
        for node in nodes.values():
            assert node.pos is not None
            node.pos = np.array([node.pos[0], TREE_TOP_Y - node.depth * TREE_LEVEL_DY, 0.0])

        title = Text("BST Deletion: All 3 Cases (0, 1 & 2 Children)", font_size=30, color=WHITE)
        title.to_edge(UP, buff=0.20)
        status = Text("Initial Binary Search Tree", font_size=23, color="#B1AFCB")
        status.next_to(title, DOWN, buff=0.12)

        watermark = make_watermark()
        logo_badge = make_brand_logo(root_dir / "assets" / "coder_accotax_logo.png")
        self.add(watermark, logo_badge)

        all_edges = VGroup()
        all_nodes = VGroup()

        def create_visuals(node: BSTNode | None) -> None:
            if node is None or node.pos is None:
                return
            node.mobject = make_node_mobject(node.value, node.pos)
            all_nodes.add(node.mobject)
            for child in (node.left, node.right):
                if child is not None and child.pos is not None:
                    edge = make_edge(node.pos, child.pos)
                    child.parent_edge = edge
                    all_edges.add(edge)
                    create_visuals(child)

        create_visuals(bst_root)

        self.voice_spans: list[tuple[str, float, float]] = []
        live_cues: list[tuple[float, float, VGroup]] = []
        active_cue_idx = [-1]
        subtitle_host = VGroup().set_z_index(20)
        self.add(subtitle_host)

        def update_subtitle(mob: VMobject) -> None:
            t = self.renderer.time
            found_idx = -1
            for idx, (c_start, c_end, _) in enumerate(live_cues):
                if c_start <= t <= c_end:
                    found_idx = idx
                    break
            if found_idx != active_cue_idx[0]:
                active_cue_idx[0] = found_idx
                if found_idx >= 0:
                    mob.become(live_cues[found_idx][2])
                else:
                    mob.become(VGroup())

        subtitle_host.add_updater(update_subtitle)

        def start_voice(seg_id: str) -> tuple[float, float]:
            """Attach segment audio, schedule live Bengali captions & SRT span, return (start, end)."""
            wav_path, dur = clip_map[seg_id]
            t0 = self.renderer.time
            self.add_sound(str(wav_path))
            self.voice_spans.append((seg_id, t0, dur))
            phrases = SEGMENT_CUES[seg_id]
            weights = [max(1, len(p.replace(" ", ""))) for p in phrases]
            total_w = sum(weights)
            cursor = t0
            for i, (phrase, w) in enumerate(zip(phrases, weights)):
                c_end = t0 + dur if i == len(phrases) - 1 else cursor + dur * (w / total_w)
                live_cues.append((cursor, c_end, make_subtitle_pill(phrase)))
                cursor = c_end
            return t0, t0 + dur + 0.45

        def wait_until(target_t: float) -> None:
            """Wait until the scene clock reaches target_t."""
            rem = target_t - self.renderer.time
            if rem > 0.04:
                self.wait(rem)

        def set_status(msg: str, color: str = YELLOW, run_time: float = 0.5) -> None:
            new_s = Text(msg, font_size=23, color=color).next_to(title, DOWN, buff=0.12)
            self.play(Transform(status, new_s), run_time=run_time)

        # --- Segment 0 (15.98s): Welcome, lagged tree growth, all 3 cases preview ---
        t0, t_end = start_voice("seg_00_intro_three")
        self.play(FadeIn(title, shift=DOWN * 0.15), FadeIn(status), run_time=1.0)
        self.play(
            LaggedStart(*[Create(e) for e in all_edges], lag_ratio=0.08),
            LaggedStart(*[FadeIn(n, scale=0.6) for n in all_nodes], lag_ratio=0.08),
            run_time=3.6,
        )
        wait_until(t0 + 6.4)

        # Preview Case 1 (leaf 25), Case 2 (single-child 80), and Case 3 (two-children 50)
        self.play(
            Indicate(nodes[25].mobject, scale_factor=1.22, color="#4ECDC4"),
            nodes[25].mobject[0].animate.set_stroke("#4ECDC4", width=5),
            run_time=1.1,
        )
        self.play(nodes[25].mobject[0].animate.set_stroke(BLUE_C, width=3), run_time=0.4)
        wait_until(t0 + 9.2)
        self.play(
            Indicate(nodes[80].mobject, scale_factor=1.20, color=PURPLE_B),
            Indicate(nodes[90].mobject, scale_factor=1.14, color=PURPLE_B),
            run_time=1.3,
        )
        wait_until(t0 + 12.2)
        self.play(
            Indicate(nodes[50].mobject, scale_factor=1.18, color="#FFD166"),
            Indicate(nodes[30].mobject, scale_factor=1.12, color="#FFD166"),
            Indicate(nodes[70].mobject, scale_factor=1.12, color="#FFD166"),
            run_time=1.5,
        )
        wait_until(t_end)

        # --- Segment 1a (13.80s): Case 1 — Leaf node 25 & NULL child checks ---
        t0, t_end = start_voice("seg_01a_leaf_inspect")
        leaf_25 = nodes[25]
        parent_20 = nodes[20]
        assert leaf_25.pos is not None
        assert parent_20.pos is not None
        assert leaf_25.parent_edge is not None

        set_status("Case 1: Leaf Node Deletion — Target node 25 (no children)", color="#FF6B6B")
        self.play(
            leaf_25.mobject[0].animate.set_stroke("#FF6B6B", width=6).set_fill("#8B1E24", opacity=0.9),
            Flash(leaf_25.pos, color="#FF6B6B", line_length=0.25),
            run_time=1.1,
        )
        wait_until(t0 + 5.2)

        leaf_rule, leaf_rule_box = make_rule_banner(
            "Leaf Node Check: Left Child = NULL, Right Child = NULL",
            "#4ECDC4",
        )

        leaf_left_null_grp = make_null_indicator(leaf_25.pos, leaf_25.pos + np.array([-0.52, -0.58, 0.0]))
        leaf_right_null_grp = make_null_indicator(leaf_25.pos, leaf_25.pos + np.array([0.52, -0.58, 0.0]))

        self.play(
            FadeIn(leaf_rule_box),
            Write(leaf_rule),
            Create(leaf_left_null_grp[0]),
            FadeIn(leaf_left_null_grp[1]),
            run_time=1.6,
        )
        wait_until(t0 + 9.8)
        self.play(
            Create(leaf_right_null_grp[0]),
            FadeIn(leaf_right_null_grp[1]),
            run_time=1.3,
        )
        wait_until(t_end)

        # --- Segment 1b (20.64s): Remove leaf 25 directly & set 20.right = NULL ---
        t0, t_end = start_voice("seg_01b_leaf_to_single")
        set_status("Case 1: Set parent 20.right = NULL and delete leaf 25", color=GREEN_C)

        leaf_rule2, leaf_rule2_box = make_rule_banner(
            "Leaf Deletion Rule: Unlink parent (20.right = NULL) & remove 25",
            GREEN_C,
        )
        self.play(
            Transform(leaf_rule, leaf_rule2),
            Transform(leaf_rule_box, leaf_rule2_box),
            parent_20.mobject[0].animate.set_stroke("#FFD166", width=5),
            leaf_25.parent_edge.animate.set_stroke("#FF6B6B", width=4.5),
            FadeOut(leaf_left_null_grp),
            FadeOut(leaf_right_null_grp),
            run_time=1.5,
        )
        wait_until(t0 + 5.6)

        parent_null_grp = make_null_indicator(
            parent_20.pos,
            parent_20.pos + 0.62 * (leaf_25.pos - parent_20.pos),
            label_size=16,
        )

        self.play(
            Flash(leaf_25.pos, color="#FF6B6B", line_length=0.25),
            FadeOut(leaf_25.mobject, scale=0.4),
            FadeOut(leaf_25.parent_edge),
            run_time=1.4,
        )
        self.play(
            Create(parent_null_grp[0]),
            FadeIn(parent_null_grp[1], scale=0.85),
            parent_20.mobject[0].animate.set_stroke(GREEN_C, width=4.5),
            Flash(parent_20.pos, color=GREEN_C, line_length=0.22),
            run_time=1.2,
        )
        wait_until(t0 + 13.5)

        self.play(
            FadeOut(parent_null_grp),
            FadeOut(leaf_rule),
            FadeOut(leaf_rule_box),
            parent_20.mobject[0].animate.set_stroke(BLUE_C, width=3),
            run_time=0.9,
        )
        wait_until(t_end)

        # --- Segment 1c (13.51s): Case 2 — Single-child node 80 (left=NULL, right=90) ---
        t0, t_end = start_voice("seg_01c_single_inspect")
        parent_70 = nodes[70]
        single_80 = nodes[80]
        child_90 = nodes[90]
        assert parent_70.pos is not None
        assert single_80.pos is not None
        assert child_90.pos is not None
        assert single_80.parent_edge is not None
        assert child_90.parent_edge is not None

        set_status("Case 2: Single Child Deletion — Target node 80 (only child 90)", color="#FF6B6B")
        self.play(
            single_80.mobject[0].animate.set_stroke("#FF6B6B", width=6).set_fill("#8B1E24", opacity=0.9),
            Flash(single_80.pos, color="#FF6B6B", line_length=0.25),
            run_time=1.1,
        )
        wait_until(t0 + 5.2)

        single_rule, single_rule_box = make_rule_banner(
            "Single Child Check: Left = NULL, Right = 90",
            "#4ECDC4",
        )

        single_left_null_grp = make_null_indicator(single_80.pos, single_80.pos + np.array([-0.52, -0.58, 0.0]))
        self.play(
            FadeIn(single_rule_box),
            Write(single_rule),
            Create(single_left_null_grp[0]),
            FadeIn(single_left_null_grp[1]),
            run_time=1.5,
        )
        wait_until(t0 + 9.2)

        self.play(
            child_90.mobject[0].animate.set_stroke("#4ECDC4", width=5),
            child_90.parent_edge.animate.set_stroke("#4ECDC4", width=4.5),
            Indicate(child_90.mobject, scale_factor=1.18, color="#4ECDC4"),
            run_time=1.5,
        )
        wait_until(t_end)

        # --- Segment 1d (17.86s): Remove 80 & promote its single child 90 to 70.right ---
        t0, t_end = start_voice("seg_01d_single_remove")
        set_status("Case 2: Promote child 90 to parent 70.right and delete 80", color=GREEN_C)

        single_rule2, single_rule2_box = make_rule_banner(
            "Single Child Rule: Bypass node 80 (70.right = 90)",
            GREEN_C,
        )

        new_edge_70_to_90 = make_edge(parent_70.pos, single_80.pos)
        self.play(
            Transform(single_rule, single_rule2),
            Transform(single_rule_box, single_rule2_box),
            parent_70.mobject[0].animate.set_stroke("#FFD166", width=5),
            single_80.parent_edge.animate.set_stroke("#FF6B6B", width=4.5),
            FadeOut(single_left_null_grp),
            run_time=1.4,
        )
        wait_until(t0 + 4.4)

        self.play(
            Flash(single_80.pos, color="#FF6B6B", line_length=0.25),
            FadeOut(single_80.mobject, scale=0.45),
            FadeOut(single_80.parent_edge),
            FadeOut(child_90.parent_edge),
            run_time=1.4,
        )
        self.play(
            child_90.mobject.animate.move_to(single_80.pos),
            Create(new_edge_70_to_90),
            run_time=1.6,
        )
        self.play(
            Flash(single_80.pos, color=GREEN_C, line_length=0.22),
            parent_70.mobject[0].animate.set_stroke(GREEN_C, width=4.5),
            child_90.mobject[0].animate.set_stroke(GREEN_C, width=4.5),
            run_time=0.8,
        )
        wait_until(t0 + 12.2)

        self.play(
            FadeOut(single_rule),
            FadeOut(single_rule_box),
            parent_70.mobject[0].animate.set_stroke(BLUE_C, width=3),
            child_90.mobject[0].animate.set_stroke(BLUE_C, width=3),
            run_time=0.8,
        )
        wait_until(t_end)

        # --- Segment 2 (22.18s): Case 3 — Target 50, dashed subtree frames, wiggle warning, BST rule ---
        t0, t_end = start_voice("seg_02_target")
        target = nodes[50]
        left_subtree_vals = [30, 20, 40, 10, 35]
        right_subtree_vals = [70, 60, 65, 90]

        set_status("Case 3: Delete node 50 (children 30 & 70 also have children)", color="#FF6B6B")
        self.play(
            target.mobject[0].animate.set_stroke("#FF6B6B", width=6).set_fill("#8B1E24", opacity=0.9),
            Flash(target.pos, color="#FF6B6B", line_length=0.25),
            run_time=1.0,
        )
        wait_until(t0 + 3.4)

        left_group = VGroup(*[nodes[v].mobject for v in left_subtree_vals])
        right_group = VGroup(*[nodes[v].mobject for v in right_subtree_vals])

        left_box = DashedVMobject(
            SurroundingRectangle(left_group, color=TEAL_C, buff=0.22, corner_radius=0.12),
            num_dashes=36,
        )
        left_tag = Text("Left Subtree (< 50)", font_size=18, color=TEAL_C).next_to(left_box, DOWN, buff=0.12)
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(TEAL_C, width=5) for v in left_subtree_vals],
            Create(left_box),
            FadeIn(left_tag, shift=UP * 0.1),
            run_time=1.8,
        )
        wait_until(t0 + 6.6)

        right_box = DashedVMobject(
            SurroundingRectangle(right_group, color=PURPLE_B, buff=0.22, corner_radius=0.12),
            num_dashes=36,
        )
        right_tag = Text("Right Subtree (> 50)", font_size=18, color=PURPLE_B).next_to(right_box, DOWN, buff=0.12)
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(PURPLE_B, width=5) for v in right_subtree_vals],
            Create(right_box),
            FadeIn(right_tag, shift=UP * 0.1),
            run_time=1.8,
        )
        wait_until(t0 + 10.5)

        # Visual cue: cannot simply delete root 50 directly
        self.play(Wiggle(target.mobject, scale_value=1.18, rotation_angle=0.04 * TAU), run_time=0.9)
        wait_until(t0 + 13.2)

        rule_text, rule_box = make_rule_banner(
            "BST Rule: Left Subtree < Node < Right Subtree",
            "#EAEAF2",
            box_color=GREY_C,
        )
        self.play(FadeIn(rule_box), Write(rule_text), run_time=2.0)
        wait_until(t_end)

        self.play(
            FadeOut(left_box),
            FadeOut(left_tag),
            FadeOut(right_box),
            FadeOut(right_tag),
            *[nodes[v].mobject[0].animate.set_stroke(BLUE_C, width=3) for v in left_subtree_vals + right_subtree_vals],
            run_time=0.6,
        )

        # --- Segment 3 (17.04s): Inorder Successor rule -> trace 50 -> 70 -> 60 ---
        t0, t_end = start_voice("seg_03_rule")
        set_status("Rule: Replace with Inorder Successor (right once -> leftmost)", color="#FFD166")
        rule2, rule2_box = make_rule_banner(
            "Inorder Successor = Smallest value in right subtree",
            "#FFD166",
        )
        self.play(Transform(rule_text, rule2), Transform(rule_box, rule2_box), run_time=1.0)

        pointer = Circle(radius=NODE_RADIUS + 0.09, color="#FFD166", stroke_width=4).move_to(target.pos)
        self.play(Create(pointer), run_time=0.6)
        wait_until(t0 + 9.0)

        node_70 = nodes[70]
        successor = nodes[60]
        child_65 = nodes[65]
        assert node_70.parent_edge is not None
        assert successor.parent_edge is not None

        self.play(
            pointer.animate.move_to(node_70.pos),
            node_70.parent_edge.animate.set_stroke("#FFD166", width=4.5),
            run_time=1.5,
        )
        wait_until(t0 + 12.2)
        self.play(
            pointer.animate.move_to(successor.pos),
            successor.parent_edge.animate.set_stroke("#FFD166", width=4.5),
            run_time=1.5,
        )
        self.play(
            successor.mobject[0].animate.set_stroke("#FFD166", width=5).set_fill("#7A5C00", opacity=0.9),
            Flash(successor.pos, color="#FFD166", line_length=0.25),
            run_time=0.9,
        )
        wait_until(t_end)

        # --- Segment 4 (11.23s): Empty left slot (NULL) on 60 & highlight right child 65 ---
        t0, t_end = start_voice("seg_04_child65")
        set_status("Successor 60 has no left child, but has right child 65", color="#4ECDC4")
        rule3, rule3_box = make_rule_banner(
            "Keep successor's right child (65) attached when moving 60",
            "#4ECDC4",
        )
        self.play(Transform(rule_text, rule3), Transform(rule_box, rule3_box), run_time=0.8)

        # Show temporary empty left slot under 60
        null_pos = successor.pos + np.array([-0.75, -0.82, 0.0])
        null_edge = DashedLine(
            successor.pos + np.array([-0.22, -0.26, 0.0]),
            null_pos + np.array([0.16, 0.18, 0.0]),
            color=GREY_B,
            stroke_width=2.0,
        )
        null_label = Text("NULL", font_size=16, color=GREY_B).move_to(null_pos)
        self.play(Create(null_edge), FadeIn(null_label), run_time=1.2)
        wait_until(t0 + 5.2)

        assert child_65.parent_edge is not None
        self.play(
            child_65.mobject[0].animate.set_stroke("#4ECDC4", width=6),
            child_65.parent_edge.animate.set_stroke("#4ECDC4", width=4.5),
            Indicate(child_65.mobject, scale_factor=1.18, color="#4ECDC4"),
            run_time=1.6,
        )
        self.play(FadeOut(null_edge), FadeOut(null_label), run_time=0.5)
        wait_until(t_end)

        # --- Segment 5 (15.05s): Curved copy of 60 into node 50 & subtree validity badges ---
        t0, t_end = start_voice("seg_05_copy")
        set_status("Step 2: Copy successor 60 into target node 50", color=GREEN_C)

        moving_label = successor.mobject[1].copy()
        target_label_new = Text("60", font_size=24, color=WHITE).move_to(target.pos)
        self.play(
            FadeOut(target.mobject[1]),
            Transform(moving_label, target_label_new, path_arc=PI / 3),
            run_time=2.0,
        )
        target.mobject.remove(target.mobject[1])
        target.mobject.add(moving_label)
        self.play(
            target.mobject[0].animate.set_stroke(GREEN_C, width=5).set_fill(BLUE_E, opacity=0.88),
            Flash(target.pos, color=GREEN_C, line_length=0.25),
            FadeOut(pointer),
            node_70.parent_edge.animate.set_stroke(GREY_B, width=2.6),
            run_time=0.9,
        )
        wait_until(t0 + 6.5)

        lt_badge = Text("< 60", font_size=20, color=TEAL_C).next_to(nodes[30].mobject, UP, buff=0.18)
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(TEAL_C, width=4) for v in left_subtree_vals],
            FadeIn(lt_badge, shift=DOWN * 0.1),
            run_time=1.3,
        )
        wait_until(t0 + 9.2)

        gt_badge = Text("> 60", font_size=20, color=GREEN_C).next_to(nodes[70].mobject, UP, buff=0.18)
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(GREEN_C, width=4) for v in right_subtree_vals],
            FadeIn(gt_badge, shift=DOWN * 0.1),
            run_time=1.3,
        )
        wait_until(t_end)
        self.play(FadeOut(lt_badge), FadeOut(gt_badge), run_time=0.4)

        # --- Segment 6 (9.31s): Remove old 60 & promote 65 up to 70.left ---
        t0, t_end = start_voice("seg_06_relink")
        set_status("Step 3: Remove old 60 and promote 65 to 70.left", color="#FFD166")
        assert successor.pos is not None
        assert node_70.pos is not None

        new_edge_70_to_65 = make_edge(node_70.pos, successor.pos)
        self.play(
            Flash(successor.pos, color="#FF6B6B", line_length=0.22),
            FadeOut(successor.mobject, scale=0.5),
            FadeOut(successor.parent_edge),
            FadeOut(child_65.parent_edge),
            run_time=1.4,
        )
        wait_until(t0 + 3.6)

        self.play(
            child_65.mobject.animate.move_to(successor.pos),
            Create(new_edge_70_to_65),
            run_time=1.6,
        )
        self.play(
            Flash(successor.pos, color=GREEN_C, line_length=0.22),
            *[nodes[v].mobject[0].animate.set_stroke(BLUE_C, width=3) for v in left_subtree_vals + [50, 70, 65, 90]],
            run_time=0.6,
        )
        wait_until(t_end)

        # --- Segment 7 (20.35s): Sorted Inorder Traversal wave (without 25 & 80) & final circumscribe ---
        t0, t_end = start_voice("seg_07_verify_all_three")
        set_status("Deletion Complete — Valid BST Preserved!", color=GREEN_C)

        inorder_vals = [10, 20, 30, 35, 40, 60, 65, 70, 90]
        inorder_text, inorder_box = make_rule_banner(
            "Inorder: 10, 20, 30, 35, 40, 60, 65, 70, 90",
            GREEN_C,
            box_color=GREEN_D,
        )

        self.play(
            Transform(rule_text, inorder_text),
            Transform(rule_box, inorder_box),
            run_time=1.0,
        )
        wait_until(t0 + 3.0)

        # Indicate and glow each node in sorted order as numbers are spoken (~3s - 12.2s)
        for val in inorder_vals:
            mob = target.mobject if val == 60 else nodes[val].mobject
            self.play(
                Indicate(mob, scale_factor=1.22, color=GREEN_C),
                mob[0].animate.set_stroke(GREEN_C, width=5),
                run_time=0.45,
            )
            self.play(mob[0].animate.set_stroke(BLUE_C, width=3), run_time=0.33)

        self.play(Circumscribe(rule_box, color=GREEN_C, time_width=1.2), run_time=1.3)
        wait_until(t_end)
        self.wait(1.2)


if __name__ == "__main__":
    with tempconfig(
        {
            "quality": "fourk_quality",
            "disable_caching": True,
            "disable_caching_warning": True,
            "preview": True,
        }
    ):
        scene = BSTDeleteTwoChildrenBengali()
        scene.render()
        movie_path = Path(scene.renderer.file_writer.movie_file_path)
        srt_path = movie_path.with_suffix(".srt")
        build_bengali_srt(scene.voice_spans, srt_path)
        shutil.copy2(srt_path, Path(__file__).resolve().parent / "03_bst_delete_bengali.srt")
