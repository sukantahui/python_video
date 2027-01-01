"""English Graph Mastery Part 18 (4K): Network Max-Flow (Edmonds-Karp), Min-Cut & Exam Decision Matrix."""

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
    "seg_02_residual_bfs",
    "seg_03_min_cut",
    "seg_04_decision_matrix",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 18 Finale: Network Max-Flow & Min-Cut.", 0.000, 12.000),
        ("Flow Rules: 0 <= flow <= capacity, and Flow_in == Flow_out at intermediate vertices.", 12.000, 25.416),
    ],
    "seg_02_residual_bfs": [
        ("Edmonds-Karp BFS pushes +12 on S->1->3->T and adds +12 reverse residual r[v][u]!", 0.000, 27.696),
    ],
    "seg_03_min_cut": [
        ("Augment +4 (S->2->4->T) and +7 (S->2->4->3->T): Max-Flow = 23 in O(V * E^2)!", 0.000, 18.000),
        ("Max-Flow == Min-Cut Theorem: Cut edges (1->3:12) + (4->3:7) + (4->T:4) = 23!", 18.000, 38.616),
    ],
    "seg_04_decision_matrix": [
        ("Exam Decision Matrix: Unwtd->BFS | >=0->Dijkstra | <0->Bellman/DAG | All->Floyd.", 0.000, 16.000),
        ("Spanning Tree -> Kruskal/Prim | Cycle/Bridge -> DFS/Tarjan | Throughput -> Max-Flow!", 16.000, 31.032),
    ],
    "seg_05_summary_qr": [
        ("Graph Mastery 18-Part Series Complete! Reverse residuals + Max-Flow == Min-Cut.", 0.000, 14.000),
        ("Scan QR or visit codernaccotax.co.in for ALL 16 Graph Chapters & Interactive Labs!", 14.000, 28.032),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Edmonds-Karp Max-Flow (BFS) O(V * E^2):", "#82AAFF"),
    ("while (bfsResidual(rG, s, t, parent)) {", "#7CE0F7"),
    ("    int bn = findMinResidualCap(rG, s, t);", "#FFD166"),
    ("    for (v = t; v != s; v = parent[v]) {", "#EAEAF2"),
    ("        rG[u][v] -= bn; // Subtract Forward", "#34D399"),
    ("        rG[v][u] += bn; // ADD Reverse Cancel!", "#FF6B6B"),
    ("    } maxFlow += bn;", "#C3E88D"),
    ("} // Max-Flow == Saturated S-T Min-Cut!", "#4ECDC4"),
    ("// --- MASTER GRAPH DECISION MATRIX ---", "#FFD166"),
    ("// Unweighted Min Hops -> BFS O(V+E)", "#7CE0F7"),
    ("// Shortest w>=0 -> Dijkstra | w<0 -> Bellman", "#34D399"),
    ("// All-Pairs -> Floyd O(V^3) | MST -> Krusk/Prim", "#C792EA"),
]

FLOW_NODES = {
    "S": (-0.86, 0.00),
    "1": (-0.30, 0.58),
    "2": (-0.30, -0.58),
    "3": (0.30, 0.58),
    "4": (0.30, -0.58),
    "T": (0.86, 0.00),
}

FLOW_EDGES = [
    ("S", "1", "0/16"), ("S", "2", "0/13"),
    ("1", "3", "0/12"), ("2", "1", "0/4"),
    ("2", "4", "0/14"), ("4", "3", "0/7"),
    ("3", "T", "0/20"), ("4", "T", "0/4"),
]


class GM18MaxFlowMinCutDecisionEnglish(Scene):
    """4K English Graph Mastery Part 18: Network Max-Flow, Min-Cut & Decision Matrix."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_18_maxflow_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 18: Max-Flow & Decision Matrix",
            "Edmonds-Karp O(V E^2), Residual Edges, Min-Cut & Series Finale",
            "C Edmonds-Karp + Cheat Sheet",
            "Live S -> T Flow & Min-Cut Canvas",
            "Flow: 0 | Augment via BFS Paths",
            "Rules: Flow <= Cap & Flow_in == Flow_out",
            "Backward residual edge lets later paths refund suboptimal flow!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.80, font_size=9.1, row_step=0.335)
        code_hl = RoundedRectangle(width=5.82, height=0.27, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.27, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(FLOW_NODES, FLOW_EDGES, directed=True, radius=0.24)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 18: Network Max-Flow from Source S to Sink T", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#7CE0F7"), run_time=0.8)
        ui["wait_until"](t0 + 11.0)
        apply_graph_state(self, gm, node_states={"S": "active", "T": "frontier"}, badges={"S": ("Src", "#FFD166"), "T": ("Max=0", "#22D3EE")}, run_time=0.7)
        ui["wait_until"](t_end)

        # === SEGMENT 2: BFS Augmenting Paths + Backward Residual ===
        t0, t_end = ui["start_voice"]("seg_02_residual_bfs")
        ui["set_status"]("Pass 1: S->1->3->T (+12) & Reverse Residual Cancellation Edge!", "#34D399")
        self.play(move_hl(5, "#FF6B6B"), run_time=0.4)
        ui["wait_until"](t0 + 9.0)
        apply_graph_state(
            self, gm,
            node_states={"S": "done", "1": "done", "3": "done", "T": "done"},
            edge_states={"S-1": "relaxed", "1-3": "relaxed", "3-T": "relaxed"},
            edge_weights={"S-1": "12/16", "1-3": "12/12", "3-T": "12/20"},
            badges={"T": ("Flow=12", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Pass 1 Bottleneck = +12 | Reverse r[v][u] += 12", "#34D399", "Backward residual edges let later paths refund flow!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Min-Cut Theorem (Total = 23) ===
        t0, t_end = ui["start_voice"]("seg_03_min_cut")
        ui["set_status"]("Passes 2 & 3 (+4, +7) -> Max-Flow == Min-Cut = 23!", "#FF6B6B")
        self.play(move_hl(7, "#4ECDC4"), run_time=0.4)
        ui["wait_until"](t0 + 13.0)
        apply_graph_state(
            self, gm,
            node_states={"S": "teamA", "1": "teamA", "2": "teamA", "4": "teamA", "3": "conflict", "T": "conflict"},
            edge_states={"S-2": "relaxed", "2-4": "relaxed", "1-3": "conflict", "4-3": "conflict", "4-T": "conflict"},
            edge_weights={"S-2": "11/13", "2-4": "11/14", "1-3": "12/12", "4-3": "7/7", "3-T": "19/20", "4-T": "4/4"},
            badges={"S": ("CutS", "#38BDF8"), "1": ("CutS", "#38BDF8"), "2": ("CutS", "#38BDF8"), "4": ("CutS", "#38BDF8"), "3": ("CutT", "#FB7185"), "T": ("Max=23", "#FB7185")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("Saturated Min-Cut: 1->3(12) + 4->3(7) + 4->T(4) = 23!", "#FF6B6B", "Complexity: O(V * E^2) via Shortest-Hop BFS")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Complete Graph Decision Matrix ===
        t0, t_end = ui["start_voice"]("seg_04_decision_matrix")
        ui["set_status"]("18-Part Decision Matrix: Pick Optimal Algo by Constraints!", "#FFD166")
        self.play(move_hl(10, "#34D399"), run_time=0.4)
        ui["set_mode_vars"]("Unwtd->BFS | >=0->Dijkstra | <0->Bellman | DAG->Topo", "#FFD166", "AllPairs->Floyd | MST->Kruskal/Prim | Flow->EdmondsKarp")
        ui["wait_until"](t0 + 17.0)
        self.play(move_hl(11, "#C792EA"), run_time=0.4)
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery Complete! Full Notes & Visualizer QR", "#FFD166")
        ui["wait_until"](t0 + 13.0)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t15.png",
            "Study Max-Flow & Decision Matrix",
            "Graph Mastery Finale (1-18)",
            "• Max-Flow: Edmonds-Karp BFS O(VE^2)\n"
            "• Reverse residual r[v][u] refunds flow\n"
            "• Max-Flow == Saturated S-T Min-Cut\n"
            "• 16 Interactive Chapters + C Code!",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/15",
            "Scan QR or visit codernaccotax.co.in for ALL 16 Graph Chapters!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "18_max_flow_min_cut_decision_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM18MaxFlowMinCutDecisionEnglish().render()
