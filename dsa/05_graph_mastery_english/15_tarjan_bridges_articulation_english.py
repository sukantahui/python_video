"""English Graph Mastery Part 15 (4K): Tarjan's Bridges (Cut Edges) & Articulation Points."""

from pathlib import Path
import sys
import numpy as np
from manim import *

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from common.digital_logic_common import (
    LEFT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)
from common.graph_common import (
    apply_graph_state,
    build_graph_mobjects,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_tin_low",
    "seg_03_formulas",
    "seg_04_root_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 15: Tarjan's Bridges & Articulation Points.", 0.000, 12.500),
        ("A Bridge (Cut Edge) or Articulation Point (Cut Vertex) splits the network if removed.", 12.500, 26.016),
    ],
    "seg_02_tin_low": [
        ("Track entry tin[u] and low-link low[u]: earliest back-edge ancestor (skip parent edge!).", 0.000, 16.000),
        ("Triangle 0-1-2 back-edge 2--0 pulls low[2] = tin[0] = 1 -> protected by a cycle!", 16.000, 29.736),
    ],
    "seg_03_formulas": [
        ("BRIDGE: low[v] > tin[u] (strict >) -> Edge 1--3 has low[3]=4 > tin[1]=2!", 0.000, 20.000),
        ("ARTICULATION POINT (non-root): low[v] >= tin[u] -> Cut Vertices 1 and 3!", 20.000, 38.352),
    ],
    "seg_04_root_complexity": [
        ("Root Exception (parent == -1): Cut Vertex iff root has > 1 independent DFS children!", 0.000, 15.000),
        ("Tarjan computes all Bridges and Articulation Points in single DFS O(V + E) time.", 15.000, 27.120),
    ],
    "seg_05_summary_qr": [
        ("Recap: Bridge > vs AP >= (Root: children > 1) in linear O(V + E) DFS.", 0.000, 12.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the interactive Tarjan Lab!", 12.000, 22.584),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Tarjan Bridges & Articulation Points O(V+E)", "#82AAFF"),
    ("void dfs(int u, int parent) {", "#7CE0F7"),
    ("  tin[u] = low[u] = ++timer; int ch = 0;", "#FFD166"),
    ("  for (int v : adj[u]) if (v != parent) {", "#EAEAF2"),
    ("    if (vis[v]) low[u] = min(low[u], tin[v]);", "#22D3EE"),
    ("    else { ch++; dfs(v, u);", "#34D399"),
    ("      low[u] = min(low[u], low[v]);", "#C3E88D"),
    ("      if (low[v] > tin[u]) // BRIDGE (u--v)!", "#FF6B6B"),
    ("        printf(\"Bridge %d-%d\\n\", u, v);", "#FF6B6B"),
    ("      if (parent!=-1 && low[v]>=tin[u]) isAP[u]=1;", "#FFD166"),
    ("    }", "#EAEAF2"),
    ("  }", "#7CE0F7"),
    ("  if (parent == -1 && ch > 1) isAP[u] = 1;", "#C792EA"),
    ("}", "#7CE0F7"),
]

TJ_NODES = {
    "0": (-0.82, 0.56),
    "1": (-0.28, 0.00),
    "2": (-0.82, -0.56),
    "3": (0.28, 0.00),
    "4": (0.78, 0.56),
    "5": (0.78, -0.56),
}

TJ_EDGES = [
    ("0", "1"), ("1", "2"), ("2", "0"),
    ("1", "3"),
    ("3", "4"), ("4", "5"), ("5", "3"),
]


class GM15TarjanBridgesArticulationEnglish(Scene):
    """4K English Graph Mastery Part 15: Tarjan's Bridges & Articulation Points."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_15_tarjan_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 15: Tarjan Bridges & APs",
            "Discovery tin[], Low-Link low[], Bridge > vs Articulation >=",
            "C Tarjan Low-Link DFS O(V+E)",
            "Live Single Point of Failure Canvas",
            "Bridges: low[v] > tin[u] | APs: low[v] >= tin[u]",
            "Bowtie Network: Triangles 0-1-2 & 3-4-5",
            "Edge 1--3 has NO bypass cycle; Vertices 1 & 3 are Cut Vertices!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.0, row_step=0.305)
        code_hl = RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(TJ_NODES, TJ_EDGES, directed=False, radius=0.24)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 15: Finding Cut Edges (Bridges) & Cut Vertices (APs)", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#7CE0F7"), run_time=0.8)
        ui["wait_until"](t_end)

        # === SEGMENT 2: tin / low timestamps & back-edge 2--0 ===
        t0, t_end = ui["start_voice"]("seg_02_tin_low")
        ui["set_status"]("Triangle Back-Edge 2--0 Pulls low[2] = tin[0] = 1 (Safe!)", "#22D3EE")
        self.play(move_hl(4, "#22D3EE"), run_time=0.4)
        ui["wait_until"](t0 + 15.0)
        apply_graph_state(
            self, gm,
            node_states={"0": "done", "1": "active", "2": "done"},
            edge_states={"0-1": "tree", "1-2": "tree", "2-0": "relaxed"},
            badges={"0": ("1/1", "#34D399"), "1": ("2/1", "#FFD166"), "2": ("3/1", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Triangle 0-1-2: low=1 <= tin=2 (Zero Bridges!)", "#22D3EE", "Back-edge 5--3 protects Triangle 3-4-5 identically!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Bridge 1--3 & APs 1, 3 ===
        t0, t_end = ui["start_voice"]("seg_03_formulas")
        ui["set_status"]("low[3]=4 > tin[1]=2 => BRIDGE 1--3! | APs: Node 1 & Node 3", "#FF6B6B")
        self.play(move_hl(7, "#FF6B6B"), run_time=0.4)
        ui["wait_until"](t0 + 14.0)
        apply_graph_state(
            self, gm,
            node_states={"1": "conflict", "3": "conflict", "4": "done", "5": "done"},
            edge_states={"1-3": "conflict", "3-4": "tree", "4-5": "tree", "5-3": "relaxed"},
            badges={"1": ("AP 2/1", "#FB7185"), "3": ("AP 4/4", "#FB7185"), "4": ("5/4", "#34D399"), "5": ("6/4", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("BRIDGE: 1--3 (low[3]=4 > tin[1]=2)", "#FF6B6B", "Articulation Points (low[v] >= tin[u]): 1 and 3!")
        ui["wait_until"](t0 + 22.0)
        self.play(move_hl(9, "#FFD166"), run_time=0.4)
        ui["wait_until"](t_end)

        # === SEGMENT 4: Root Special Case & O(V+E) ===
        t0, t_end = ui["start_voice"]("seg_04_root_complexity")
        ui["set_status"]("Root Rule: children > 1 | Single Pass Time = O(V + E)", "#C792EA")
        self.play(move_hl(12, "#C792EA"), run_time=0.4)
        ui["set_trace"]("Root (parent==-1) skips >= rule; needs >= 2 DFS subtrees!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 15 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 10.5)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t12.png",
            "Study Tarjan Bridges & APs Online",
            "Tarjan Low-Link Rules",
            "• Back-edge: low[u] = min(low[u], tin[v])\n"
            "• Bridge: low[v] > tin[u] (strict >)\n"
            "• Cut Vertex: low[v] >= tin[u] (non-root)\n"
            "• Root AP: children > 1 | Time O(V+E)",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/12",
            "Scan QR or visit codernaccotax.co.in for interactive Tarjan Lab!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "15_tarjan_bridges_articulation_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM15TarjanBridgesArticulationEnglish().render()
