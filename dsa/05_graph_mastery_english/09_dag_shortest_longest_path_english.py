"""English Graph Mastery Part 09 (4K): Shortest & Longest Path in a DAG in O(V + E)."""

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
    "seg_02_topo_relax",
    "seg_03_longest_path",
    "seg_04_trace_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 9: Shortest & Longest Paths in a DAG.", 0.000, 10.500),
        ("Predecessors finalize before successors, beating Dijkstra & Bellman-Ford in O(V + E)!", 10.500, 21.480),
    ],
    "seg_02_topo_relax": [
        ("Topological Sweep from B: B->D(6)->E(5)->F drops via negative (-1, -2) to Min = 3!", 0.000, 25.200),
    ],
    "seg_03_longest_path": [
        ("Longest Path is NP-Hard in general, yet in a DAG flipping '<' finds Critical Path = 10!", 0.000, 21.072),
    ],
    "seg_04_trace_complexity": [
        ("From B: Shortest B->D->E->F = 3 | Longest Critical B->C->D->F = 10 | Time O(V + E)!", 0.000, 21.384),
    ],
    "seg_05_summary_qr": [
        ("Recap: Sort topologically once, relax forward for Min & Max in linear O(V + E)!", 0.000, 10.200),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Interactive DAG Path Lab!", 10.200, 19.896),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Shortest & Longest Path in a DAG: O(V+E)", "#82AAFF"),
    ("topoSort(order); // Run 1st: A, B, C, D, E, F", "#C3E88D"),
    ("minD[src] = 0; maxD[src] = 0; // Others INF/-INF", "#FFD166"),
    ("for (int i = 0; i < V; i++) {", "#7CE0F7"),
    ("    int u = order[i];", "#EAEAF2"),
    ("    for (Edge e : adj[u]) {", "#7CE0F7"),
    ("        // Shortest Path (Even Negative Weights!)", "#4ECDC4"),
    ("        if (minD[u] + e.w < minD[e.v])", "#22D3EE"),
    ("            minD[e.v] = minD[u] + e.w;", "#22D3EE"),
    ("        // Longest / Critical Path (PERT)", "#FFD166"),
    ("        if (maxD[u] + e.w > maxD[e.v])", "#FFD166"),
    ("            maxD[e.v] = maxD[u] + e.w;", "#FFD166"),
    ("    }", "#7CE0F7"),
    ("} // Total Time: O(V + E) — Beats Bellman-Ford!", "#C792EA"),
]

DAG_NODES = {
    "A": (-0.88, 0.00),
    "B": (-0.42, 0.58),
    "C": (-0.30, -0.58),
    "D": (0.30, 0.58),
    "E": (0.42, -0.58),
    "F": (0.88, 0.00),
}

DAG_EDGES = [
    ("A", "B", "5"), ("A", "C", "3"),
    ("B", "C", "2"), ("B", "D", "6"),
    ("C", "D", "7"), ("C", "E", "4"), ("C", "F", "2", 0.50),
    ("D", "E", "-1"), ("D", "F", "1"),
    ("E", "F", "-2"),
]


class GM09DAGShortestLongestPathEnglish(Scene):
    """4K English Graph Mastery Part 09: Shortest & Longest Path in a DAG."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_09_dag_paths_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 09: DAG Paths in O(V+E)",
            "Topological Relaxation, Negative Weights & PERT Critical Path",
            "C DAG Min & Max Relaxation",
            "Live Weighted DAG (Src = B)",
            "Topo Order: A -> B -> C -> D -> E -> F",
            "Negative Edges Allowed! Zero Cycles!",
            "Predecessors finalize before successors in Topological Order!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.2, row_step=0.305)
        code_hl = RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(DAG_NODES, DAG_EDGES, directed=True, radius=0.24)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 9: Beat Dijkstra & Bellman-Ford on DAGs in O(V+E)!", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#C3E88D"), run_time=0.8)
        ui["wait_until"](t0 + 9.0)
        apply_graph_state(
            self, gm,
            node_states={"B": "active", "A": "rejected"},
            badges={"A": ("skip", "#64748B"), "B": ("Src=0", "#FFD166"), "C": ("INF", "#9FB3E8"), "D": ("INF", "#9FB3E8"), "E": ("INF", "#9FB3E8"), "F": ("INF", "#9FB3E8")},
            run_time=0.7,
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Topological Shortest Path ===
        t0, t_end = ui["start_voice"]("seg_02_topo_relax")
        ui["set_status"]("Shortest Path Sweep with Negative Edges (-1, -2)!", "#22D3EE")
        self.play(move_hl(7, "#22D3EE"), run_time=0.4)
        ui["wait_until"](t0 + 7.5)
        apply_graph_state(
            self, gm,
            node_states={"B": "done", "C": "done", "D": "done", "E": "done", "F": "done"},
            edge_states={"B-C": "relaxed", "B-D": "relaxed", "D-E": "relaxed", "E-F": "relaxed"},
            badges={"B": ("0", "#34D399"), "C": ("2", "#22D3EE"), "D": ("6", "#22D3EE"), "E": ("5", "#22D3EE"), "F": ("3!", "#34D399")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("Min: B->D(6)->E(5: via -1)->F = 3!", "#22D3EE", "5 + (-2) = 3 beats C->F (2+2=4) cleanly!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Longest / Critical Path ===
        t0, t_end = ui["start_voice"]("seg_03_longest_path")
        ui["set_status"]("Longest / PERT Critical Path in DAG (Linear O(V+E)!)", "#FFD166")
        self.play(move_hl(10, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 7.5)
        apply_graph_state(
            self, gm,
            node_states={"B": "active", "C": "active", "D": "active", "F": "active", "E": "done"},
            edge_states={"B-C": "active", "C-D": "active", "D-F": "active", "C-E": "idle", "E-F": "idle", "B-D": "idle", "D-E": "idle"},
            badges={"B": ("0", "#FFD166"), "C": ("2", "#FFD166"), "D": ("9", "#FFD166"), "E": ("8", "#9FB3E8"), "F": ("10!", "#FFD166")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("Critical Path: B->C(2)->D(9)->F = 10!", "#FFD166", "Flip '>' or negate weights (-w) -> O(V+E)")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Side-by-Side Comparison ===
        t0, t_end = ui["start_voice"]("seg_04_trace_complexity")
        ui["set_status"]("Single Pass Result: Min = 3 | Max Critical = 10 | O(V+E)", "#C792EA")
        self.play(move_hl(13, "#C792EA"), run_time=0.4)
        ui["set_mode_vars"]("Shortest = 3 (B-D-E-F) | Longest = 10 (B-C-D-F)", "#C792EA", "Beats O((V+E) log V) Dijkstra & O(VE) Bellman-Ford!")
        ui["set_trace"]("Exact Optimal Min & Max Costs in 1 Linear Topological Pass!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 09 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 9.5)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t11.png",
            "Study DAG Shortest & Longest Online",
            "DAG O(V + E) Path Mastery",
            "• Step 1: Topological Order u -> v\n"
            "• Step 2: Single pass edge relaxation\n"
            "• Handles negative edges safely!\n"
            "• Longest/PERT Critical Path in O(V+E)",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/11",
            "Scan QR or visit codernaccotax.co.in for interactive DAG Path Lab!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "09_dag_shortest_longest_path_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM09DAGShortestLongestPathEnglish().render()