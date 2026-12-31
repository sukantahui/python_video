"""Shared Graph, Graphical LIFO Stack Strip & Timeline Runner for GM04 DFS (BN & EN)."""

from __future__ import annotations

from pathlib import Path
import numpy as np
from manim import *

from common.digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)
from common.graph_common import (
    apply_graph_state,
    make_edge_mobject,
    make_node_mobject,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro_concept",
    "seg_02_init_push_a",
    "seg_03_push_b_c",
    "seg_04_back_edge_pop_c",
    "seg_05_pop_b_forward_edge_pop_a",
    "seg_06_cross_edge_d",
    "seg_07_edge_rules_parenthesis",
    "seg_08_complexity_qr",
]

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// DFS Call Stack, Timestamps & 4 Edge Types", "#82AAFF"),
    ("color[u] = GRAY; tin[u] = ++timer; // PUSH Stack", "#FFD166"),
    ("for (each neighbor v of u) {", "#7CE0F7"),
    ("    if (color[v] == WHITE)         // Tree Edge", "#34D399"),
    ("        dfs(v);", "#34D399"),
    ("    else if (color[v] == GRAY)     // Back Edge!", "#FB7185"),
    ("        printf(\"CYCLE DETECTED\\n\");", "#FB7185"),
    ("    else if (tin[u] < tin[v])      // Forward!", "#22D3EE"),
    ("        printf(\"Forward Edge\\n\");", "#22D3EE"),
    ("    else                           // Cross!", "#FFD166"),
    ("        printf(\"Cross Edge\\n\");", "#FFD166"),
    ("}", "#7CE0F7"),
    ("color[u] = BLACK; tout[u] = ++timer; // POP Stack", "#34D399"),
]

DFS_VERTICES = ["A", "B", "C", "D"]

DFS_ABS_NODES = {
    "A": (1.52, 1.38),
    "B": (3.00, 1.72),
    "C": (4.36, 1.15),
    "D": (5.68, 1.66),
}

DFS_ABS_EDGES = [
    ("A", "B", 0.0, "A-B"),
    ("B", "C", 0.0, "B-C"),
    ("A", "C", 0.0, "A-C"),
    ("C", "A", -0.62, "C-A"),
    ("D", "C", 0.0, "D-C"),
]


def build_dfs_abs_graph(radius: float = 0.20) -> dict:
    """Build directed DFS graph in upper half of right panel leaving space for Stack & Table."""
    pos_map = {nid: np.array([x, y, 0.0]) for nid, (x, y) in DFS_ABS_NODES.items()}
    label_map = {nid: nid for nid in DFS_ABS_NODES}
    node_mobs = {nid: make_node_mobject(nid, pos_map[nid], state="idle", radius=radius) for nid in DFS_ABS_NODES}
    edge_mobs = {}
    edge_meta = {}
    root = VGroup()
    for u, v, curve, eid in DFS_ABS_EDGES:
        mob = make_edge_mobject(pos_map[u], pos_map[v], directed=True, curve=curve, radius=radius)
        edge_mobs[eid] = mob
        edge_meta[eid] = {"u": u, "v": v, "weight": None, "curve": curve, "directed": True, "radius": radius}
        root.add(mob)
    for nid in DFS_ABS_NODES:
        root.add(node_mobs[nid])
    return {
        "group": root,
        "pos": pos_map,
        "labels": label_map,
        "nodes": node_mobs,
        "edges": edge_mobs,
        "edge_meta": edge_meta,
        "badges": {},
        "radius": radius,
    }


def make_stack_order_strip(
    stack: list[str],
    action_tag: str,
    action_col: str,
    order_str: str,
) -> VGroup:
    """Render a graphical LIFO Call Stack array with TOP^ pointer, PUSH/POP badge & DFS Order."""
    grp = VGroup()
    grp.add(
        Text("Stack", font="Consolas", font_size=9.5, color="#FFD166", weight=BOLD).move_to(
            np.array([0.74, 0.34, 0.0])
        )
    )
    slot_xs = [1.34, 1.82, 2.30, 2.78]
    top_idx = len(stack) - 1

    for i, x in enumerate(slot_xs):
        if i <= top_idx:
            is_top = i == top_idx
            fill_c = "#451A03" if is_top else "#291808"
            stroke_c = "#FFD166" if is_top else "#D97706"
            txt_c = "#FEF3C7"
            val = stack[i]
            sw = 2.2 if is_top else 1.5
        else:
            fill_c, stroke_c, txt_c, val, sw = ("#090D18", "#253358", "#334155", "-", 1.1)

        cell = RoundedRectangle(
            width=0.41,
            height=0.31,
            corner_radius=0.06,
            fill_color=fill_c,
            fill_opacity=0.96,
            stroke_color=stroke_c,
            stroke_width=sw,
        ).move_to(np.array([x, 0.34, 0.0]))
        lbl = Text(val, font="Consolas", font_size=10.5, color=txt_c, weight=BOLD).move_to(cell.get_center())
        grp.add(cell, lbl)

    if top_idx >= 0:
        tx = slot_xs[min(top_idx, 3)]
        grp.add(
            Text("TOP^", font="Consolas", font_size=8.6, color="#FFD166", weight=BOLD).move_to(
                np.array([tx, 0.10, 0.0])
            )
        )
    else:
        grp.add(
            Text("Empty (TOP=-1)", font="Consolas", font_size=8.2, color="#94A3B8", weight=BOLD).move_to(
                np.array([1.92, 0.10, 0.0])
            )
        )

    act_pill = RoundedRectangle(
        width=0.88,
        height=0.30,
        corner_radius=0.06,
        fill_color="#0F172A",
        fill_opacity=0.96,
        stroke_color=action_col,
        stroke_width=1.4,
    ).move_to(np.array([3.58, 0.34, 0.0]))
    act_lbl = Text(action_tag, font="Consolas", font_size=9.2, color=action_col, weight=BOLD).move_to(
        act_pill.get_center()
    )
    grp.add(act_pill, act_lbl)

    ob = RoundedRectangle(
        width=2.34,
        height=0.32,
        corner_radius=0.07,
        fill_color="#0F172A",
        fill_opacity=0.96,
        stroke_color="#34D399",
        stroke_width=1.5,
    ).move_to(np.array([5.46, 0.34, 0.0]))
    ot = Text(f"Order: {order_str}", font="Consolas", font_size=10.0, color="#34D399", weight=BOLD).move_to(
        ob.get_center()
    )
    grp.add(ob, ot)
    return grp.set_z_index(8)


def make_dfs_state_table(
    colors: dict[str, str],
    tin: dict[str, str],
    tout: dict[str, str],
    timer_val: str,
) -> VGroup:
    """Build live Vertex/color/tin/tout whiteboard table inside y in [-0.79, -0.05]."""
    rows = [
        ("Array", DFS_VERTICES + ["timer"], "#9FB3E8", "#172445"),
        ("color[]", [colors[k] for k in DFS_VERTICES] + [f"t={timer_val}"], "#FFD166", "#0B1325"),
        ("tin[]", [tin[k] for k in DFS_VERTICES] + ["Entry"], "#22D3EE", "#0B1325"),
        ("tout[]", [tout[k] for k in DFS_VERTICES] + ["Exit"], "#34D399", "#0B1325"),
    ]
    grp = VGroup()
    xs = [1.14, 2.18, 3.16, 4.14, 5.12, 6.14]
    ys = [-0.14, -0.33, -0.52, -0.71]
    for r_idx, ((lbl, vals, col, bgc), y) in enumerate(zip(rows, ys)):
        bg = RoundedRectangle(
            width=6.36,
            height=0.175,
            corner_radius=0.04,
            fill_color=bgc,
            fill_opacity=0.95,
            stroke_color="#253358" if r_idx > 0 else "#3B4F82",
            stroke_width=1.0,
        ).move_to(np.array([RIGHT_X, y, 0.0]))
        grp.add(bg)
        grp.add(Text(lbl, font="Consolas", font_size=9.4, color=col, weight=BOLD).move_to(np.array([xs[0], y, 0.0])).set_z_index(2))
        for x, val in zip(xs[1:], vals):
            vcol = col
            if r_idx == 1:
                if val == "WHITE":
                    vcol = "#94A3B8"
                elif val == "GRAY":
                    vcol = "#FBBF24"
                elif val == "BLACK":
                    vcol = "#34D399"
            elif r_idx in (2, 3) and val == "-":
                vcol = "#64748B"
            grp.add(Text(val, font="Consolas", font_size=9.3, color=vcol, weight=BOLD).move_to(np.array([x, y, 0.0])).set_z_index(2))
    return grp.set_z_index(8)


def play_gm04_dfs_lesson(
    scene: Scene,
    root_dir: Path,
    audio_subdir: str,
    srt_stem: str,
    segment_cues: dict[str, list[tuple[str, float, float]]],
    cfg: dict,
) -> None:
    """Play the full 8-segment step-by-step DFS + Graphical Call Stack lesson."""
    clip_map = load_audio_clips(root_dir / "media" / "audio" / audio_subdir, SEGMENT_IDS)
    for sid in SEGMENT_IDS:
        cues = segment_cues[sid]
        if cues:
            last = cues[-1]
            cues[-1] = (last[0], last[1], clip_map[sid][1])

    ui = setup_scene_chrome(
        scene,
        root_dir,
        cfg["title"],
        cfg["subtitle"],
        cfg["left_hdr"],
        cfg["right_hdr"],
        cfg["init_mode"],
        cfg["init_vars"],
        cfg["init_trace"],
        segment_cues,
        clip_map,
    )
    code_grp, line_ys = make_aligned_code_block(
        CODE_REF_LINES,
        center_x=LEFT_X,
        top_y=1.82,
        font_size=9.5,
        row_step=0.305,
    )
    code_hl = (
        RoundedRectangle(
            width=5.82,
            height=0.25,
            corner_radius=0.05,
            fill_color=YELLOW,
            fill_opacity=0.14,
            stroke_color=YELLOW,
            stroke_width=2.0,
        )
        .move_to(np.array([LEFT_X, line_ys[0], 0.0]))
        .set_z_index(4)
    )
    scene.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
    scene.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
    scene.add(code_grp, code_hl)

    def move_hl(line_idx: int, col: str = YELLOW):
        return Transform(
            code_hl,
            RoundedRectangle(
                width=5.82,
                height=0.25,
                corner_radius=0.05,
                fill_color=col,
                fill_opacity=0.14,
                stroke_color=col,
                stroke_width=2.0,
            )
            .move_to(np.array([LEFT_X, line_ys[line_idx], 0.0]))
            .set_z_index(4),
        )

    gm = build_dfs_abs_graph(radius=0.20)
    colors = {k: "WHITE" for k in DFS_VERTICES}
    tin = {k: "-" for k in DFS_VERTICES}
    tout = {k: "-" for k in DFS_VERTICES}
    stack: list[str] = []
    strip = make_stack_order_strip(stack, "IDLE", "#94A3B8", "[ ]")
    tbl = make_dfs_state_table(colors, tin, tout, "0")

    def update_board(action_tag: str, action_col: str, order_str: str, timer_val: str, rt: float = 0.45):
        nonlocal strip, tbl
        new_strip = make_stack_order_strip(stack, action_tag, action_col, order_str)
        new_tbl = make_dfs_state_table(colors, tin, tout, timer_val)
        scene.play(Transform(strip, new_strip), Transform(tbl, new_tbl), run_time=rt)

    # === SEGMENT 1: Intro, LIFO Stack & 3 Colors ===
    t0, t_end = ui["start_voice"]("seg_01_intro_concept")
    dur1 = clip_map["seg_01_intro_concept"][1]
    ui["set_status"](cfg["s1_status"], "#7CE0F7")
    scene.play(FadeIn(gm["group"]), FadeIn(strip), FadeIn(tbl), move_hl(0, "#82AAFF"), run_time=0.9)
    ui["wait_until"](t0 + min(19.0, dur1 * 0.60))
    apply_graph_state(
        scene,
        gm,
        node_states={"A": "active", "B": "done", "C": "idle", "D": "idle"},
        badges={"A": ("GRAY", "#FBBF24"), "B": ("BLACK", "#34D399"), "C": ("WHITE", "#94A3B8"), "D": ("WHITE", "#94A3B8")},
        run_time=0.7,
    )
    ui["set_mode_vars"]("Colors: WHITE (Unvisited) | GRAY (On Stack) | BLACK (Done)", "#FFD166", cfg["s1_vars"])
    ui["wait_until"](t_end)

    # === SEGMENT 2: Step 1 Init & PUSH A (t=1) ===
    t0, t_end = ui["start_voice"]("seg_02_init_push_a")
    dur2 = clip_map["seg_02_init_push_a"][1]
    ui["set_status"](cfg["s2_status"], "#C3E88D")
    apply_graph_state(
        scene,
        gm,
        node_states={k: "idle" for k in DFS_VERTICES},
        badges={k: ("-/-", "#64748B") for k in DFS_VERTICES},
        run_time=0.5,
    )
    ui["wait_until"](t0 + min(10.5, dur2 * 0.44))
    stack.append("A")
    colors["A"] = "GRAY"; tin["A"] = "1"
    scene.play(move_hl(1, "#FFD166"), run_time=0.4)
    apply_graph_state(scene, gm, node_states={"A": "active"}, badges={"A": ("1/..", "#FBBF24")}, run_time=0.5)
    update_board("PUSH A", "#FFD166", "[ A ]", "1")
    ui["set_mode_vars"]("PUSH A -> Stack: [ A ] | color[A]=GRAY, tin[A]=1", "#FFD166", "TOP = A | timer = 1 | Order: [ A ]")
    ui["wait_until"](t_end)

    # === SEGMENT 3: Step 2 PUSH B (A->B Tree) & PUSH C (B->C Tree) ===
    t0, t_end = ui["start_voice"]("seg_03_push_b_c")
    dur3 = clip_map["seg_03_push_b_c"][1]
    ui["set_status"](cfg["s3_status"], "#34D399")
    ui["wait_until"](t0 + min(6.0, dur3 * 0.18))
    stack.append("B")
    colors["B"] = "GRAY"; tin["B"] = "2"
    scene.play(move_hl(3, "#34D399"), run_time=0.4)
    apply_graph_state(
        scene, gm,
        node_states={"B": "active"},
        edge_states={"A-B": "tree"},
        badges={"B": ("2/..", "#FBBF24")},
        run_time=0.5,
    )
    update_board("PUSH B", "#34D399", "[ A, B ]", "2")
    ui["set_mode_vars"]("A->B Tree Edge! PUSH B -> Stack: [ A, B ] (tin[B]=2)", "#34D399", "TOP = B | Plunging deep...")

    ui["wait_until"](t0 + min(16.5, dur3 * 0.52))
    stack.append("C")
    colors["C"] = "GRAY"; tin["C"] = "3"
    scene.play(move_hl(3, "#34D399"), run_time=0.4)
    apply_graph_state(
        scene, gm,
        node_states={"C": "active"},
        edge_states={"B-C": "tree"},
        badges={"C": ("3/..", "#FBBF24")},
        run_time=0.5,
    )
    update_board("PUSH C", "#34D399", "[ A, B, C ]", "3")
    ui["set_mode_vars"]("B->C Tree Edge! PUSH C -> Stack: [ A, B, C ] (All GRAY!)", "#FFD166", "TOP = C | tin[C] = 3 | Order: A, B, C")
    ui["wait_until"](t_end)

    # === SEGMENT 4: Step 3 Back Edge C->A (Cycle!) & POP C ===
    t0, t_end = ui["start_voice"]("seg_04_back_edge_pop_c")
    dur4 = clip_map["seg_04_back_edge_pop_c"][1]
    ui["set_status"](cfg["s4_status"], "#FB7185")
    ui["wait_until"](t0 + min(5.5, dur4 * 0.18))
    scene.play(move_hl(5, "#FB7185"), run_time=0.4)
    apply_graph_state(
        scene, gm,
        node_states={"A": "conflict", "C": "active"},
        edge_states={"C-A": "conflict"},
        run_time=0.6,
    )
    ui["set_mode_vars"]("C->A hits GRAY A on Stack -> BACK EDGE (CYCLE!)", "#FB7185", cfg["s4_trace"])

    ui["wait_until"](t0 + min(19.5, dur4 * 0.62))
    stack.pop()
    colors["C"] = "BLACK"; tout["C"] = "4"
    scene.play(move_hl(12, "#34D399"), run_time=0.4)
    apply_graph_state(
        scene, gm,
        node_states={"A": "active", "C": "done"},
        badges={"C": ("3/4", "#34D399")},
        run_time=0.5,
    )
    update_board("POP C", "#FB7185", "[ A, B, C ]", "4")
    ui["set_mode_vars"]("POP C -> color[C]=BLACK, tout[C]=4 | Stack: [ A, B ]", "#34D399", "Backtrack to TOP = B")
    ui["wait_until"](t_end)

    # === SEGMENT 5: Step 4 POP B, Forward Edge A->C & POP A ===
    t0, t_end = ui["start_voice"]("seg_05_pop_b_forward_edge_pop_a")
    dur5 = clip_map["seg_05_pop_b_forward_edge_pop_a"][1]
    ui["set_status"](cfg["s5_status"], "#22D3EE")
    ui["wait_until"](t0 + min(4.5, dur5 * 0.11))
    stack.pop()
    colors["B"] = "BLACK"; tout["B"] = "5"
    scene.play(move_hl(12, "#34D399"), run_time=0.4)
    apply_graph_state(scene, gm, node_states={"B": "done"}, badges={"B": ("2/5", "#34D399")}, run_time=0.5)
    update_board("POP B", "#FB7185", "[ A, B, C ]", "5")
    ui["set_mode_vars"]("POP B -> color[B]=BLACK, tout[B]=5 | Stack: [ A ]", "#34D399", "Backtrack to TOP = A")

    ui["wait_until"](t0 + min(17.0, dur5 * 0.42))
    scene.play(move_hl(7, "#22D3EE"), run_time=0.4)
    apply_graph_state(scene, gm, edge_states={"A-C": "relaxed"}, run_time=0.55)
    ui["set_mode_vars"]("A->C: C is BLACK & tin[A]=1 < tin[C]=3 -> FORWARD EDGE!", "#22D3EE", cfg["s5_trace"])

    ui["wait_until"](t0 + min(31.0, dur5 * 0.75))
    stack.pop()
    colors["A"] = "BLACK"; tout["A"] = "6"
    scene.play(move_hl(12, "#34D399"), run_time=0.4)
    apply_graph_state(scene, gm, node_states={"A": "done"}, badges={"A": ("1/6", "#34D399")}, run_time=0.5)
    update_board("POP A", "#FB7185", "[ A, B, C ]", "6")
    ui["set_mode_vars"]("POP A -> color[A]=BLACK, tout[A]=6 | Stack: Empty!", "#34D399", "Component 1 Complete! Outer loop checks D...")
    ui["wait_until"](t_end)

    # === SEGMENT 6: Step 5 PUSH D, Cross Edge D->C & POP D ===
    t0, t_end = ui["start_voice"]("seg_06_cross_edge_d")
    dur6 = clip_map["seg_06_cross_edge_d"][1]
    ui["set_status"](cfg["s6_status"], "#FFD166")
    ui["wait_until"](t0 + min(5.5, dur6 * 0.14))
    stack.append("D")
    colors["D"] = "GRAY"; tin["D"] = "7"
    scene.play(move_hl(1, "#FFD166"), run_time=0.4)
    apply_graph_state(scene, gm, node_states={"D": "active"}, badges={"D": ("7/..", "#FBBF24")}, run_time=0.5)
    update_board("PUSH D", "#FFD166", "A, B, C, D", "7")
    ui["set_mode_vars"]("PUSH D -> Stack: [ D ] | color[D]=GRAY, tin[D]=7", "#FFD166", "Order: A, B, C, D | Inspecting D->C...")

    ui["wait_until"](t0 + min(17.5, dur6 * 0.44))
    scene.play(move_hl(9, "#FFD166"), run_time=0.4)
    apply_graph_state(scene, gm, edge_states={"D-C": "active"}, run_time=0.55)
    ui["set_mode_vars"]("D->C: C is BLACK & tin[D]=7 > tin[C]=3 -> CROSS EDGE!", "#FFD166", cfg["s6_trace"])

    ui["wait_until"](t0 + min(30.0, dur6 * 0.74))
    stack.pop()
    colors["D"] = "BLACK"; tout["D"] = "8"
    scene.play(move_hl(12, "#34D399"), run_time=0.4)
    apply_graph_state(scene, gm, node_states={"D": "done"}, badges={"D": ("7/8", "#34D399")}, run_time=0.5)
    update_board("POP D", "#FB7185", "A, B, C, D", "8")
    ui["set_mode_vars"]("POP D -> color[D]=BLACK, tout[D]=8 | Stack: Empty!", "#34D399", "All 4 Vertices Finished! Timer = 8")
    ui["wait_until"](t_end)

    # === SEGMENT 7: Parenthesis Theorem & All 4 Edge Classification Rules ===
    t0, t_end = ui["start_voice"]("seg_07_edge_rules_parenthesis")
    dur7 = clip_map["seg_07_edge_rules_parenthesis"][1]
    ui["set_status"](cfg["s7_status"], "#C792EA")
    scene.play(move_hl(5, "#FB7185"), run_time=0.4)
    ui["wait_until"](t0 + min(8.0, dur7 * 0.22))
    apply_graph_state(
        scene, gm,
        node_states={k: "done" for k in DFS_VERTICES},
        edge_states={"A-B": "tree", "B-C": "tree", "C-A": "conflict", "A-C": "relaxed", "D-C": "active"},
        badges={"A": ("1/6", "#34D399"), "B": ("2/5", "#34D399"), "C": ("3/4", "#34D399"), "D": ("7/8", "#FFD166")},
        run_time=0.6,
    )
    ui["set_mode_vars"]("Nested: C[3,4] in B[2,5] in A[1,6] | Disjoint: D[7,8]", "#C792EA", cfg["s7_trace"])
    ui["wait_until"](t_end)

    # === SEGMENT 8: Complexity O(V+E) & Summary QR ===
    t0, t_end = ui["start_voice"]("seg_08_complexity_qr")
    dur8 = clip_map["seg_08_complexity_qr"][1]
    ui["set_status"](cfg["s8_status"], "#7CE0F7")
    ui["set_mode_vars"]("Time Complexity: O(V + E) | Call Stack Space: O(V)", "#7CE0F7", cfg["s8_trace"])
    ui["wait_until"](t0 + min(15.0, dur8 * 0.54))

    fade_mobs = [gm["group"], *list(gm["badges"].values()), strip, tbl, code_hl]
    show_graph_qr_card(
        scene,
        ui,
        root_dir / "assets" / "qr_graph_mastery_t3.png",
        cfg["qr_hdr"],
        cfg["qr_title"],
        cfg["qr_bullets"],
        "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/3",
        cfg["qr_trace"],
        fade_out_mobs=fade_mobs,
    )
    ui["wait_until"](t_end + 0.8)

    export_srt_copies(scene, root_dir, srt_stem, ui["voice_spans"], segment_cues)
