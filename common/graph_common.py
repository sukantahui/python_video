"""Reusable Manim graph primitives, audio decoder, and QR card helpers for the Graph Mastery series."""

from __future__ import annotations

from pathlib import Path
import sys
import wave

import av
import numpy as np
import qrcode
from PIL import Image
from manim import *

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.digital_logic_common import RIGHT_X


GRAPH_CANVAS_X = RIGHT_X
GRAPH_CANVAS_Y = 0.68
GRAPH_HALF_W = 2.42
GRAPH_HALF_H = 1.06

NODE_STYLES: dict[str, tuple[str, str, str]] = {
    # state: (fill_color, stroke_color, text_color)
    "idle": ("#10192E", "#5A6E9C", "#E2E8F0"),
    "frontier": ("#083344", "#22D3EE", "#CFFAFE"),
    "active": ("#451A03", "#FBBF24", "#FEF3C7"),
    "done": ("#064E3B", "#34D399", "#D1FAE5"),
    "conflict": ("#7F1D1D", "#FB7185", "#FFE4E6"),
    "teamA": ("#0C4A6E", "#38BDF8", "#E0F2FE"),
    "teamB": ("#4C1D95", "#A78BFA", "#EDE9FE"),
    "rejected": ("#0A0F1D", "#3B4A6B", "#64748B"),
}

EDGE_STYLES: dict[str, tuple[str, float, float]] = {
    # state: (stroke_color, stroke_width, opacity)
    "idle": ("#52648E", 2.4, 0.88),
    "active": ("#FFD166", 4.2, 1.00),
    "tree": ("#34D399", 4.6, 1.00),
    "relaxed": ("#22D3EE", 4.2, 1.00),
    "rejected": ("#475569", 1.8, 0.40),
    "conflict": ("#FB7185", 4.6, 1.00),
}


def gpos(nx: float, ny: float) -> np.ndarray:
    """Map normalized coordinates [-1..1] inside the right Graph Pane safely."""
    return np.array([GRAPH_CANVAS_X + nx * GRAPH_HALF_W, GRAPH_CANVAS_Y + ny * GRAPH_HALF_H, 0.0])


def decode_mp3_to_wav(mp3_path: Path, wav_path: Path, target_peak: float = 0.58) -> float:
    """Decode MP3 audio cleanly to 48 kHz stereo PCM WAV without frame-pad buzz."""
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    rate = 48000
    resampler = av.AudioResampler(format="s16", layout="stereo", rate=rate)
    chunks: list[bytes] = []
    with av.open(str(mp3_path)) as container:
        for frame in container.decode(audio=0):
            for out in resampler.resample(frame):
                chunks.append(bytes(out.planes[0])[: out.samples * 4])
        for out in resampler.resample(None):
            chunks.append(bytes(out.planes[0])[: out.samples * 4])
    pcm = b"".join(chunks)
    arr = np.frombuffer(pcm, dtype=np.int16).reshape(-1, 2).astype(np.float64)
    if len(arr):
        arr -= np.mean(arr, axis=0, keepdims=True)
        peak = float(np.max(np.abs(arr)))
        if peak > 100.0:
            gain = min(4.0, (target_peak * 32767.0) / peak)
            arr *= gain
        fade = min(240, len(arr) // 4)
        if fade > 0:
            ramp = 0.5 * (1.0 - np.cos(np.pi * np.arange(fade) / fade))[:, None]
            arr[:fade] *= ramp
            arr[-fade:] *= ramp[::-1]
    out_pcm = np.clip(np.round(arr), -32767, 32767).astype(np.int16).tobytes()
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(out_pcm)
    return len(out_pcm) / (rate * 4)


def make_qr_png(url: str, out_path: Path) -> Path:
    """Generate a crisp 450x450 black-on-white QR code image if missing or updated."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=12,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("1")
    img = img.resize((450, 450), Image.Resampling.NEAREST)
    img.save(str(out_path))
    return out_path


def make_node_mobject(label: str, pos: np.ndarray, state: str = "idle", radius: float = 0.27) -> VGroup:
    """Build a crisp vertex circle with centered label."""
    fill_c, stroke_c, txt_c = NODE_STYLES[state]
    circ = Circle(
        radius=radius,
        fill_color=fill_c,
        fill_opacity=0.98,
        stroke_color=stroke_c,
        stroke_width=2.8,
    ).move_to(pos).set_z_index(6)
    txt = Text(label, font="Consolas", font_size=14.5, color=txt_c, weight=BOLD).move_to(pos).set_z_index(7)
    return VGroup(circ, txt)


def make_node_badge(text: str, pos: np.ndarray, color: str = "#7CE0F7", offset_y: float = 0.41) -> VGroup:
    """Build a compact floating status badge (dist, indeg, tin/low, SCC) above a vertex."""
    lbl = Text(text, font="Consolas", font_size=9.5, color=color, weight=BOLD)
    bg = RoundedRectangle(
        width=max(lbl.width + 0.16, 0.56),
        height=0.24,
        corner_radius=0.06,
        fill_color="#050914",
        fill_opacity=0.96,
        stroke_color=color,
        stroke_width=1.2,
    ).move_to(pos + np.array([0.0, offset_y, 0.0])).set_z_index(8)
    lbl.move_to(bg.get_center()).set_z_index(9)
    return VGroup(bg, lbl)


def make_edge_mobject(
    u_pos: np.ndarray,
    v_pos: np.ndarray,
    directed: bool = False,
    weight: str | None = None,
    curve: float = 0.0,
    state: str = "idle",
    radius: float = 0.27,
) -> VGroup:
    """Build an undirected/directed edge (straight, curved, or self-loop) with optional weight badge."""
    stroke_c, stroke_w, opacity = EDGE_STYLES[state]
    grp = VGroup()

    if np.allclose(u_pos, v_pos):
        loop = Arc(
            radius=0.23,
            start_angle=-0.25 * PI,
            angle=1.5 * PI,
            color=stroke_c,
            stroke_width=stroke_w,
            stroke_opacity=opacity,
        ).move_to(u_pos + np.array([0.0, radius + 0.16, 0.0])).set_z_index(3)
        grp.add(loop)
        mid = loop.get_top() + np.array([0.0, 0.06, 0.0])
    else:
        vec = v_pos - u_pos
        dist = float(np.linalg.norm(vec)) or 1.0
        unit = vec / dist
        trim = radius + 0.03
        p1 = u_pos + unit * trim
        p2 = v_pos - unit * trim

        if abs(curve) > 1e-4:
            if directed:
                edge = CurvedArrow(
                    p1,
                    p2,
                    angle=curve,
                    color=stroke_c,
                    stroke_width=stroke_w,
                    tip_length=0.16,
                )
                edge.set_fill(opacity=0.0)
                edge.tip.set_fill(stroke_c, opacity=opacity)
                edge.set_stroke(stroke_c, width=stroke_w, opacity=opacity)
                edge.set_z_index(3)
            else:
                edge = ArcBetweenPoints(
                    p1, p2, angle=curve, color=stroke_c, stroke_width=stroke_w, stroke_opacity=opacity
                )
                edge.set_fill(opacity=0.0).set_z_index(3)
            mid = edge.point_from_proportion(0.5)
        else:
            if directed:
                edge = Arrow(
                    p1,
                    p2,
                    buff=0.0,
                    color=stroke_c,
                    stroke_width=stroke_w,
                    max_tip_length_to_length_ratio=0.14,
                    tip_length=0.17,
                )
                edge.set_fill(opacity=0.0)
                edge.tip.set_fill(stroke_c, opacity=opacity)
                edge.set_stroke(stroke_c, width=stroke_w, opacity=opacity)
                edge.set_z_index(3)
            else:
                edge = Line(
                    p1,
                    p2,
                    color=stroke_c,
                    stroke_width=stroke_w,
                    stroke_opacity=opacity,
                ).set_z_index(3)
            mid = (u_pos + v_pos) * 0.5
        grp.add(edge)

    if weight is not None:
        w_txt = Text(str(weight), font="Consolas", font_size=10.0, color="#F8FAFC", weight=BOLD)
        w_bg = RoundedRectangle(
            width=max(w_txt.width + 0.16, 0.34),
            height=0.25,
            corner_radius=0.06,
            fill_color="#4C0519" if str(weight).startswith("-") else "#0B1325",
            fill_opacity=0.98,
            stroke_color=stroke_c,
            stroke_width=1.3,
        ).move_to(mid).set_z_index(4)
        w_txt.move_to(w_bg.get_center()).set_z_index(5)
        grp.add(w_bg, w_txt)

    return grp


def build_graph_mobjects(
    nodes_spec: dict[str, tuple[float, float] | tuple[float, float, str]],
    edges_spec: list[tuple],
    directed: bool = False,
    radius: float = 0.27,
) -> dict:
    """Create initial graph VMobjects keyed by vertex ID and edge key."""
    pos_map: dict[str, np.ndarray] = {}
    label_map: dict[str, str] = {}
    node_mobs: dict[str, VGroup] = {}
    edge_mobs: dict[str, VGroup] = {}
    edge_meta: dict[str, dict] = {}
    badge_mobs: dict[str, VGroup] = {}
    root = VGroup()

    for nid, spec in nodes_spec.items():
        nx, ny = spec[0], spec[1]
        lbl = spec[2] if len(spec) > 2 else nid
        pos = gpos(nx, ny)
        pos_map[nid] = pos
        label_map[nid] = lbl
        mob = make_node_mobject(lbl, pos, state="idle", radius=radius)
        node_mobs[nid] = mob

    for e in edges_spec:
        u, v = e[0], e[1]
        weight = e[2] if len(e) > 2 else None
        curve = e[3] if len(e) > 3 else 0.0
        eid = e[4] if len(e) > 4 else f"{u}-{v}"
        mob = make_edge_mobject(pos_map[u], pos_map[v], directed=directed, weight=weight, curve=curve, radius=radius)
        edge_mobs[eid] = mob
        edge_meta[eid] = {"u": u, "v": v, "weight": weight, "curve": curve, "directed": directed, "radius": radius}
        root.add(mob)

    for nid in nodes_spec:
        root.add(node_mobs[nid])

    return {
        "group": root,
        "pos": pos_map,
        "labels": label_map,
        "nodes": node_mobs,
        "edges": edge_mobs,
        "edge_meta": edge_meta,
        "badges": badge_mobs,
        "radius": radius,
    }


def apply_graph_state(
    scene: Scene,
    gm: dict,
    node_states: dict[str, str] | None = None,
    edge_states: dict[str, str] | None = None,
    badges: dict[str, tuple[str, str]] | None = None,
    edge_weights: dict[str, str] | None = None,
    run_time: float = 0.45,
) -> None:
    """Animate node, edge, badge, and edge-weight state transitions smoothly."""
    anims: list = []
    if node_states:
        for nid, st in node_states.items():
            if nid in gm["nodes"]:
                new_node = make_node_mobject(gm["labels"][nid], gm["pos"][nid], state=st, radius=gm["radius"])
                anims.append(Transform(gm["nodes"][nid], new_node))
    if edge_states or edge_weights:
        eids = set(edge_states.keys() if edge_states else ()) | set(edge_weights.keys() if edge_weights else ())
        for eid in eids:
            if eid not in gm["edges"]:
                continue
            meta = gm["edge_meta"][eid]
            st = (edge_states or {}).get(eid, "idle")
            wt = (edge_weights or {}).get(eid, meta["weight"])
            meta["weight"] = wt
            new_edge = make_edge_mobject(
                gm["pos"][meta["u"]],
                gm["pos"][meta["v"]],
                directed=meta["directed"],
                weight=wt,
                curve=meta["curve"],
                state=st,
                radius=meta["radius"],
            )
            anims.append(Transform(gm["edges"][eid], new_edge))
    if badges:
        for nid, (txt, col) in badges.items():
            if nid not in gm["nodes"]:
                continue
            new_badge = make_node_badge(txt, gm["pos"][nid], color=col)
            if nid in gm["badges"]:
                anims.append(Transform(gm["badges"][nid], new_badge))
            else:
                gm["badges"][nid] = new_badge
                gm["group"].add(new_badge)
                anims.append(FadeIn(new_badge))
    if anims:
        scene.play(*anims, run_time=run_time)


def make_grid_mobject(
    grid: list[list[str | int]],
    cell_colors: dict[tuple[int, int], tuple[str, str]] | None = None,
    cell_size: float = 0.48,
    center: np.ndarray | None = None,
) -> tuple[VGroup, dict[tuple[int, int], VGroup]]:
    """Build a centered matrix/grid visual cleanly inside the right Graph Pane."""
    if center is None:
        center = np.array([GRAPH_CANVAS_X, GRAPH_CANVAS_Y, 0.0])
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    cell_map: dict[tuple[int, int], VGroup] = {}
    grp = VGroup()

    total_w = cols * cell_size
    total_h = rows * cell_size
    x0 = center[0] - total_w * 0.5 + cell_size * 0.5
    y0 = center[1] + total_h * 0.5 - cell_size * 0.5

    for r in range(rows):
        for c in range(cols):
            val = str(grid[r][c])
            fill_c, stroke_c = ("#0F172A", "#334155")
            if cell_colors and (r, c) in cell_colors:
                fill_c, stroke_c = cell_colors[(r, c)]
            elif val == "1":
                fill_c, stroke_c = ("#083344", "#22D3EE")
            rect = RoundedRectangle(
                width=cell_size - 0.05,
                height=cell_size - 0.05,
                corner_radius=0.06,
                fill_color=fill_c,
                fill_opacity=0.95,
                stroke_color=stroke_c,
                stroke_width=1.8,
            ).move_to(np.array([x0 + c * cell_size, y0 - r * cell_size, 0.0])).set_z_index(4)
            txt = Text(val, font="Consolas", font_size=12.5, color="#F8FAFC", weight=BOLD).move_to(
                rect.get_center()
            ).set_z_index(5)
            cell = VGroup(rect, txt)
            cell_map[(r, c)] = cell
            grp.add(cell)
    return grp, cell_map


def show_graph_qr_card(
    scene: Scene,
    ui: dict,
    qr_img_path: Path,
    right_hdr_title: str,
    notes_title: str,
    bullet_lines: str,
    url_text: str,
    trace_msg: str,
    fade_out_mobs: list,
) -> VGroup:
    """Animate transition to the uniform Coder & AccoTax QR + Notes ending card."""
    notes_card = RoundedRectangle(
        width=6.32,
        height=2.84,
        corner_radius=0.12,
        fill_color="#111D38",
        fill_opacity=0.96,
        stroke_color="#4ECDC4",
        stroke_width=1.8,
    ).move_to(np.array([RIGHT_X, 0.64, 0.0])).set_z_index(10)

    qr_bg = RoundedRectangle(
        width=1.86,
        height=1.86,
        corner_radius=0.10,
        fill_color="#FFFFFF",
        fill_opacity=1.0,
        stroke_color="#7CE0F7",
        stroke_width=2.0,
    ).move_to(np.array([RIGHT_X - 2.02, 0.96, 0.0])).set_z_index(11)
    qr_img = ImageMobject(str(qr_img_path)).set_z_index(12)
    qr_img.height = 1.68
    qr_img.move_to(qr_bg.get_center())
    qr_cap = Text("SCAN FOR NOTES", font="Consolas", font_size=10.0, color="#FFD166", weight=BOLD).move_to(
        np.array([RIGHT_X - 2.02, -0.10, 0.0])
    ).set_z_index(11)

    notes_hdr = Text(notes_title, font_size=15.0, color="#FFD166", weight=BOLD).move_to(
        np.array([RIGHT_X + 0.98, 1.62, 0.0])
    ).set_z_index(11)
    if notes_hdr.width > 3.95:
        notes_hdr.scale_to_fit_width(3.95)
    notes_pts = Text(
        bullet_lines,
        font="Consolas",
        font_size=10.8,
        color="#EAEAF2",
        line_spacing=1.35,
    ).move_to(np.array([RIGHT_X + 0.98, 0.72, 0.0])).set_z_index(11)
    if notes_pts.width > 4.00:
        notes_pts.scale_to_fit_width(4.00)

    url_pill = RoundedRectangle(
        width=6.04,
        height=0.40,
        corner_radius=0.07,
        fill_color="#0A1224",
        fill_opacity=0.98,
        stroke_color="#7CE0F7",
        stroke_width=1.4,
    ).move_to(np.array([RIGHT_X, -0.52, 0.0])).set_z_index(11)
    url_txt = Text(url_text, font="Consolas", font_size=9.5, color="#7CE0F7", weight=BOLD).move_to(
        url_pill.get_center()
    ).set_z_index(12)
    if url_txt.width > 5.76:
        url_txt.scale_to_fit_width(5.76)

    anims = [
        FadeOut(m) for m in fade_out_mobs if m is not None
    ] + [
        Transform(
            ui["right_hdr_lbl"],
            Text(right_hdr_title, font_size=13.0, color="#7CE0F7", weight=BOLD)
            .move_to(ui["right_hdr"].get_center())
            .set_z_index(2),
        ),
        FadeIn(notes_card),
        FadeIn(qr_bg),
        FadeIn(qr_img),
        FadeIn(qr_cap),
        FadeIn(notes_hdr),
        FadeIn(notes_pts),
        FadeIn(url_pill),
        FadeIn(url_txt),
    ]
    scene.play(*anims, run_time=0.80)
    ui["set_trace"](trace_msg, "#FFD166")
    scene.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
    return VGroup(notes_card, qr_bg, qr_cap, notes_hdr, notes_pts, url_pill, url_txt)
