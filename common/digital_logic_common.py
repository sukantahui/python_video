"""Shared Manim UI, logic-gate wire-diagram primitives, and SRT utilities for Digital Logic tutorials."""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import inspect
import shutil
import av
import numpy as np
from manim import *
from bst_delete_algorithm_bengali import CODE_CARD_CENTER, RIGHT_CARD_CENTER, TRACE_Y
from bst_delete_bengali import SUBTITLE_Y, format_srt_timestamp, make_brand_logo, make_subtitle_pill
from bst_voiceover import get_wav_duration

LEFT_X = CODE_CARD_CENTER[0]
RIGHT_X = RIGHT_CARD_CENTER[0]


def load_audio_clips(audio_dir: Path, segment_ids: list[str]) -> dict[str, tuple[Path, float]]:
    """Load pre-generated WAV clips and measure exact durations."""
    clips: dict[str, tuple[Path, float]] = {}
    for seg_id in segment_ids:
        wav_path = audio_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            raise FileNotFoundError(f"Missing voiceover clip: {wav_path}")
        clips[seg_id] = (wav_path, get_wav_duration(wav_path))
    return clips


def resolve_segment_cues(t_start: float, dur: float, items: list) -> list[tuple[str, float, float]]:
    """Resolve cue list entries into absolute (text, start_s, end_s) tuples."""
    if not items:
        return []
    if isinstance(items[0], tuple):
        return [
            (phrase, t_start + rel_s, t_start + (dur if rel_e is None else rel_e))
            for phrase, rel_s, rel_e in items
        ]
    weights = [max(1, len(p.replace(" ", ""))) for p in items]
    total_w = sum(weights)
    cursor = t_start
    resolved: list[tuple[str, float, float]] = []
    for i, (phrase, w) in enumerate(zip(items, weights)):
        cue_end = t_start + dur if i == len(items) - 1 else cursor + dur * (w / total_w)
        resolved.append((phrase, cursor, cue_end))
        cursor = cue_end
    return resolved


def write_segment_srt(
    voice_spans: list[tuple[str, float, float]],
    segment_cues: dict[str, list],
    srt_path: Path,
) -> Path:
    """Export phrase-timed UTF-8 SRT subtitles from recorded voice spans."""
    blocks: list[str] = []
    cue_idx = 1
    for seg_id, t_start, dur in voice_spans:
        for phrase, cs, ce in resolve_segment_cues(t_start, dur, segment_cues[seg_id]):
            blocks.append(
                f"{cue_idx}\n"
                f"{format_srt_timestamp(cs)} --> {format_srt_timestamp(ce)}\n"
                f"{phrase}\n"
            )
            cue_idx += 1
    srt_path.parent.mkdir(parents=True, exist_ok=True)
    srt_path.write_text("\n".join(blocks), encoding="utf-8")
    return srt_path


def export_srt_copies(scene: Scene, root_dir: Path, srt_stem: str, voice_spans: list, segment_cues: dict) -> None:
    """Write root SRT and copy alongside the rendered MP4 output."""
    caller_dir = Path(inspect.stack()[1].filename).resolve().parent
    root_srt = caller_dir / f"{srt_stem}.srt"
    write_segment_srt(voice_spans, segment_cues, root_srt)
    vid_srt = Path(scene.renderer.file_writer.movie_file_path).with_suffix(".srt")
    if vid_srt.parent.exists():
        shutil.copy2(root_srt, vid_srt)


def make_pin_badge(label: str, color: str, width: float = 0.78, height: float = 0.32, font_size: float = 12.8) -> VGroup:
    """Create a pill badge for digital signal pins."""
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.09,
        fill_color="#0F172A",
        fill_opacity=0.96,
        stroke_color=color,
        stroke_width=1.9,
    )
    txt = Text(label, font="Consolas", font_size=font_size, color=color, weight=BOLD).move_to(bg.get_center())
    return VGroup(bg, txt).set_z_index(8)


def make_logic_gate(
    label: str,
    color: str = "#58C4DD",
    fill_color: str = "#111D38",
    width: float = 0.72,
    height: float = 0.52,
    nand: bool = True,
    font_size: float = 11.5,
) -> VGroup:
    """Build an IEEE D-shaped AND/NAND gate symbol centered so inputs enter at x=-width/2."""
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
    lbl = Text(label, font="Consolas", font_size=font_size, color="#EAEAF2", weight=BOLD).move_to(
        np.array([-0.04, 0.0, 0.0])
    )
    parts = [body, lbl]
    if nand:
        bubble = Circle(radius=0.06, color=color, fill_color="#090D18", fill_opacity=1.0, stroke_width=2.0).move_to(
            np.array([hw + 0.06, 0.0, 0.0])
        )
        parts.append(bubble)
    return VGroup(*parts).set_z_index(5)


def make_or_gate(
    label: str,
    color: str = "#58C4DD",
    fill_color: str = "#111D38",
    width: float = 0.92,
    height: float = 0.56,
    font_size: float = 10.5,
) -> VGroup:
    """Build a true concave-back IEEE OR gate symbol centered at ORIGIN."""
    hw, hh = width / 2.0, height / 2.0
    top_curve = CubicBezier(
        np.array([-hw, hh, 0.0]),
        np.array([0.04, hh, 0.0]),
        np.array([hw * 0.58, hh * 0.72, 0.0]),
        np.array([hw, 0.0, 0.0]),
    )
    bot_curve = CubicBezier(
        np.array([hw, 0.0, 0.0]),
        np.array([hw * 0.58, -hh * 0.72, 0.0]),
        np.array([0.04, -hh, 0.0]),
        np.array([-hw, -hh, 0.0]),
    )
    back_concave = ArcBetweenPoints(np.array([-hw, -hh, 0.0]), np.array([-hw, hh, 0.0]), angle=1.85)
    body = VMobject(color=color, fill_color=fill_color, fill_opacity=0.96, stroke_width=2.1)
    body.set_points(np.concatenate([top_curve.points, bot_curve.points, back_concave.points]))

    lines = [ln.strip() for ln in label.split("\n") if ln.strip()]
    lbl = (
        VGroup(*[Text(ln, font="Consolas", font_size=font_size, color="#EAEAF2", weight=BOLD) for ln in lines])
        .arrange(DOWN, buff=0.04)
        .move_to(np.array([0.01, 0.0, 0.0]))
    )
    return VGroup(body, lbl).set_z_index(5)


def make_not_gate(color: str = "#4ECDC4", scale: float = 1.0) -> VGroup:
    """Build an IEEE NOT (Inverter) gate symbol centered near ORIGIN."""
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
    return VGroup(tri, bubble).scale(scale).set_z_index(6)


def make_mini_block_diagram(
    top_pin: str,
    bot_pin: str,
    has_clk: bool = True,
    neg_clk: bool = False,
    active_low_inputs: bool = False,
    accent: str = "#58C4DD",
    caption: str = "Block\nSymbol",
) -> VGroup:
    """Create a compact Flip-Flop or Latch Block Diagram reference symbol."""
    box = RoundedRectangle(
        width=0.98,
        height=0.94,
        corner_radius=0.08,
        fill_color="#111D38",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.8,
    )
    t_lbl = Text(top_pin, font="Consolas", font_size=10.5, color="#C3E88D", weight=BOLD).move_to(
        box.get_left() + np.array([0.18, 0.25, 0.0])
    )
    b_lbl = Text(bot_pin, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(
        box.get_left() + np.array([0.18, -0.25, 0.0])
    )
    q_lbl = Text("Q", font="Consolas", font_size=10.5, color="#4ECDC4", weight=BOLD).move_to(
        box.get_right() + np.array([-0.15, 0.25, 0.0])
    )
    qb_lbl = Text("Q'", font="Consolas", font_size=10.5, color="#9FB3E8", weight=BOLD).move_to(
        box.get_right() + np.array([-0.16, -0.25, 0.0])
    )
    cap = Text(caption, font_size=9.5, color="#8D9EC4", line_spacing=1.0).move_to(
        box.get_bottom() + np.array([0.0, -0.22, 0.0])
    )
    in_stub1 = Line(box.get_left() + np.array([-0.22, 0.25, 0]), box.get_left() + np.array([0, 0.25, 0]), color=accent, stroke_width=1.6)
    in_stub3 = Line(box.get_left() + np.array([-0.22, -0.25, 0]), box.get_left() + np.array([0, -0.25, 0]), color=accent, stroke_width=1.6)
    out_stub1 = Line(box.get_right() + np.array([0, 0.25, 0]), box.get_right() + np.array([0.20, 0.25, 0]), color="#4ECDC4", stroke_width=1.6)
    out_stub2 = Line(box.get_right() + np.array([0, -0.25, 0]), box.get_right() + np.array([0.20, -0.25, 0]), color="#9FB3E8", stroke_width=1.6)
    parts = [box, t_lbl, b_lbl, q_lbl, qb_lbl, in_stub1, in_stub3, out_stub1, out_stub2, cap]

    if active_low_inputs:
        b1 = Circle(radius=0.045, color=accent, fill_color="#090D18", fill_opacity=1.0, stroke_width=1.5).move_to(
            box.get_left() + np.array([-0.045, 0.25, 0])
        )
        b2 = Circle(radius=0.045, color=accent, fill_color="#090D18", fill_opacity=1.0, stroke_width=1.5).move_to(
            box.get_left() + np.array([-0.045, -0.25, 0])
        )
        parts.extend([b1, b2])

    if has_clk:
        clk_tri = Polygon(
            box.get_left() + np.array([0.0, 0.09, 0.0]),
            box.get_left() + np.array([0.14, 0.0, 0.0]),
            box.get_left() + np.array([0.0, -0.09, 0.0]),
            color="#FFD166",
            fill_color="#FFD166",
            fill_opacity=0.4,
            stroke_width=1.4,
        )
        in_stub2 = Line(box.get_left() + np.array([-0.22, 0.0, 0]), box.get_left(), color="#FFD166", stroke_width=1.6)
        parts.extend([clk_tri, in_stub2])
        if neg_clk:
            cb = Circle(radius=0.045, color="#FFD166", fill_color="#090D18", fill_opacity=1.0, stroke_width=1.5).move_to(
                box.get_left() + np.array([-0.045, 0.0, 0])
            )
            parts.append(cb)
    return VGroup(*parts)


def make_table_group(
    rows: list[tuple[str, ...]],
    center_x: float,
    top_y: float,
    col_offsets: list[float] | None = None,
    row_step: float = 0.46,
    font_size: float = 12.6,
    row_height: float = 0.38,
) -> tuple[VGroup, list[float]]:
    """Build a dark truth table and return (group, data_row_ys)."""
    if col_offsets is None:
        if len(rows[0]) == 3:
            col_offsets = [-2.05, -0.95, 1.10]
        else:
            col_offsets = [-2.30, -1.45, -0.65, 1.25]
    col_xs = [center_x + off for off in col_offsets]
    grp = VGroup()
    row_ys: list[float] = []

    hdr_y = top_y
    hdr_bg = RoundedRectangle(
        width=5.72,
        height=row_height,
        corner_radius=0.06,
        fill_color="#172445",
        fill_opacity=0.96,
        stroke_color="#3B4F82",
        stroke_width=1.2,
    ).move_to(np.array([center_x, hdr_y, 0.0]))
    grp.add(hdr_bg)
    for x, htxt in zip(col_xs, rows[0]):
        t = Text(htxt, font="Consolas", font_size=font_size + 0.4, color="#9FB3E8", weight=BOLD)
        t.move_to(np.array([x, hdr_y, 0.0])).set_z_index(2)
        grp.add(t)

    for r_idx, row in enumerate(rows[1:], start=1):
        y = hdr_y - r_idx * row_step
        row_ys.append(y)
        r_bg = RoundedRectangle(
            width=5.72,
            height=row_height,
            corner_radius=0.06,
            fill_color="#0F162A",
            fill_opacity=0.90,
            stroke_color="#253358",
            stroke_width=1.0,
        ).move_to(np.array([center_x, y, 0.0]))
        grp.add(r_bg)
        last_idx = len(row) - 1
        for c_idx, (x, cell_txt) in enumerate(zip(col_xs, row)):
            col = "#EAEAF2"
            if c_idx == 0 and cell_txt in ("↑", "↓", "1", "0", "0->1", "1->0", "High", "Low"):
                col = "#FFD166"
            elif c_idx == last_idx:
                up = cell_txt.upper()
                if "INVALID" in up or "FORBIDDEN" in up or "RACE" in up:
                    col = "#FF6B6B"
                elif "TOGGLE" in up or "SET" in up and "RESET" not in up:
                    col = "#C3E88D"
                elif "RESET" in up or "LOW" in up:
                    col = "#7CE0F7"
                elif "HOLD" in up:
                    col = "#B8C4E0"
            ct = Text(cell_txt, font="Consolas", font_size=font_size, color=col)
            ct.move_to(np.array([x, y, 0.0])).set_z_index(2)
            grp.add(ct)

    return grp, row_ys


def make_aligned_code_block(
    lines: list[tuple[str, str]],
    center_x: float,
    top_y: float,
    row_step: float = 0.175,
    font_size: float = 9.0,
    left_pad: float = 2.86,
    show_line_numbers: bool = True,
) -> tuple[VGroup, list[float]]:
    """Build an IDE-style code listing preserving leading indentation and returning (group, ys)."""
    indent_step = font_size * 0.0095
    num_x = center_x - left_pad + 0.08
    code_origin_x = center_x - left_pad + (0.28 if show_line_numbers else 0.0)
    grp = VGroup()
    ys: list[float] = []

    for idx, (raw, col) in enumerate(lines):
        y = top_y - idx * row_step
        ys.append(y)
        if show_line_numbers:
            ln_txt = Text(f"{idx + 1:02d}", font="Consolas", font_size=max(font_size - 1.2, 6.8), color="#56658A")
            ln_txt.move_to(np.array([num_x, y, 0.0]))
            grp.add(ln_txt)
        spaces = len(raw) - len(raw.lstrip(" "))
        stripped = raw.lstrip(" ")
        if stripped:
            t = Text(stripped, font="Consolas", font_size=font_size, color=col)
            t.move_to(np.array([code_origin_x + spaces * indent_step + t.width / 2.0, y, 0.0]))
            grp.add(t)

    return grp, ys


def make_table_row_hl(center_x: float, y: float, color: str = "#FFD166", height: float = 0.42) -> RoundedRectangle:
    """Create a glowing truth-table row highlight."""
    return RoundedRectangle(
        width=5.78,
        height=height,
        corner_radius=0.07,
        fill_color=color,
        fill_opacity=0.18,
        stroke_color=color,
        stroke_width=2.0,
    ).move_to(np.array([center_x, y, 0.0])).set_z_index(4)


def setup_scene_chrome(
    scene: Scene,
    root_dir: Path,
    title_text: str,
    status_text: str,
    left_hdr_text: str,
    right_hdr_text: str,
    init_mode_text: str,
    init_vars_text: str,
    init_trace_text: str,
    segment_cues: dict[str, list[str]],
    clip_map: dict[str, tuple[Path, float]],
):
    """Build consistent Coder & AccoTax 4K chrome, split panels, subtitles, and helpers."""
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
    brand_ur = (
        VGroup(
            Text("Coder & AccoTax", font_size=16, color="#EAEAF2", weight=BOLD),
            Text("www.codernaccotax.co.in", font_size=13, color="#7CE0F7"),
        )
        .arrange(DOWN, buff=0.05, aligned_edge=RIGHT)
        .to_corner(UR, buff=0.18)
        .set_z_index(10)
    )

    title = Text(title_text, font_size=30, color="#F2F2F8", weight=BOLD).to_edge(UP, buff=0.14)
    title_accent = Line(
        LEFT * 3.3,
        RIGHT * 3.3,
        stroke_width=2.6,
        color=["#4ECDC4", "#7CE0F7", "#FFD166"],
    ).next_to(title, DOWN, buff=0.06)

    status_txt = Text(status_text, font_size=18.5, color="#B8D4F8")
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
    scene.add(bg_mark, logo_badge, brand_ur)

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
    left_hdr_lbl = Text(left_hdr_text, font_size=14, color="#9FB3E8", weight=BOLD).move_to(
        left_hdr.get_center()
    ).set_z_index(2)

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
    right_hdr_lbl = Text(right_hdr_text, font_size=14, color="#9FB3E8", weight=BOLD).move_to(
        right_hdr.get_center()
    ).set_z_index(2)

    mode_pill = RoundedRectangle(
        width=6.04,
        height=0.40,
        corner_radius=0.09,
        fill_color="#111A2E",
        fill_opacity=0.92,
        stroke_color="#3D4C7A",
        stroke_width=1.4,
    ).move_to(np.array([RIGHT_X, -1.06, 0.0]))
    mode_txt = Text(init_mode_text, font_size=13.5, color="#B8D4F8").move_to(mode_pill.get_center())

    vars_pill = RoundedRectangle(
        width=6.04,
        height=0.40,
        corner_radius=0.09,
        fill_color="#111A2E",
        fill_opacity=0.92,
        stroke_color="#3D4C7A",
        stroke_width=1.4,
    ).move_to(np.array([RIGHT_X, -1.66, 0.0]))
    vars_txt = Text(init_vars_text, font="Consolas", font_size=13.0, color="#EAEAF2").move_to(vars_pill.get_center())

    trace_text = Text(init_trace_text, font_size=15.0, color="#EAEAF2").move_to(np.array([RIGHT_X, TRACE_Y, 0.0]))
    trace_box = SurroundingRectangle(trace_text, color="#3D4C7A", buff=0.13, corner_radius=0.08)

    scene.always_update_mobjects = True
    voice_spans: list[tuple[str, float, float]] = []
    live_cues: list[tuple[float, float, VGroup]] = []
    active_cue_idx = [-1]
    subtitle_host = VGroup().set_z_index(20)
    scene.add(subtitle_host)

    def update_subtitle(mob: VMobject, dt: float = 0.0) -> None:
        t = scene.renderer.time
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
        t0 = scene.renderer.time
        scene.add_sound(str(wav_path))
        voice_spans.append((seg_id, t0, dur))
        for phrase, cs, ce in resolve_segment_cues(t0, dur, segment_cues[seg_id]):
            pill = make_subtitle_pill(phrase)
            pill.move_to(np.array([0.0, SUBTITLE_Y, 0.0]))
            live_cues.append((cs, ce, pill))
        return t0, t0 + dur + 0.45

    def wait_until(target_t: float) -> None:
        rem = target_t - scene.renderer.time
        if rem > 0.04:
            scene.wait(rem, frozen_frame=False)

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
        scene.play(Transform(status, VGroup(npill, nt)), run_time=0.4)

    def set_trace(msg: str, color: str = "#EAEAF2") -> None:
        nt = Text(msg, font_size=15.0, color=color).move_to(np.array([RIGHT_X, TRACE_Y, 0.0]))
        nb = SurroundingRectangle(nt, color=color, buff=0.13, corner_radius=0.08)
        scene.play(Transform(trace_text, nt), Transform(trace_box, nb), run_time=0.4)

    def set_mode_vars(mode_str: str, mode_col: str, vars_str: str) -> None:
        nm = Text(mode_str, font_size=13.5, color=mode_col, weight=BOLD).move_to(mode_pill.get_center())
        nv = Text(vars_str, font="Consolas", font_size=13.0, color="#EAEAF2").move_to(vars_pill.get_center())
        scene.play(Transform(mode_txt, nm), Transform(vars_txt, nv), run_time=0.35)

    return {
        "brand_ur": brand_ur,
        "title": title,
        "title_accent": title_accent,
        "status": status,
        "left_card": left_card,
        "left_hdr": left_hdr,
        "left_hdr_lbl": left_hdr_lbl,
        "right_card": right_card,
        "right_hdr": right_hdr,
        "right_hdr_lbl": right_hdr_lbl,
        "mode_pill": mode_pill,
        "mode_txt": mode_txt,
        "vars_pill": vars_pill,
        "vars_txt": vars_txt,
        "trace_text": trace_text,
        "trace_box": trace_box,
        "voice_spans": voice_spans,
        "start_voice": start_voice,
        "wait_until": wait_until,
        "set_status": set_status,
        "set_trace": set_trace,
        "set_mode_vars": set_mode_vars,
    }
