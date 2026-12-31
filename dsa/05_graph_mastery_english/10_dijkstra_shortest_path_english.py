"""English Graph Mastery Part 10 (4K): Dijkstra's Shortest Path Algorithm (Min-Heap & w >= 0 Rule)."""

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
    "seg_02_greedy_heap",
    "seg_03_relaxation",
    "seg_04_neg_warning",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 10: Dijkstra's Shortest Path (w >= 0).", 0.000, 10.500),
        ("Initialize dist[S]=0, others=INF, and push (0, S) into the Min-Heap!", 10.500, 20.976),
    ],
    "seg_02_greedy_heap": [
        ("Min-Heap: Pop S(0) -> Relax A(4) & B(2) -> Greedy picks smallest B(2) next!", 0.000, 19.176),
    ],
    "seg_03_relaxation": [
        ("Edge Relaxation: dist[B]+1 = 3 < 4 => A updates to 3, then A->C locks C = 6!", 0.000, 24.912),
    ],
    "seg_04_neg_warning": [
        ("Negative Weight Trap: Popped nodes lock forever, so w < 0 breaks Dijkstra | O((V+E) log V)!", 0.000, 21.984),
    ],
    "seg_05_summary_qr": [
        ("Recap: Min-Heap + Greedy Relaxation + Non-Negative Weights in O((V + E) log V).", 0.000, 10.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Dijkstra Visualizer!", 10.000, 19.512),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Dijkstra SSSP (ALL Weights >= 0!) O((V+E)lgV)", "#82AAFF"),
    ("dist[src] = 0; push(minHeap, {0, src});", "#C3E88D"),
    ("while (!empty(minHeap)) {", "#7CE0F7"),
    ("    auto [d, u] = popMin(minHeap);", "#EAEAF2"),
    ("    if (d > dist[u]) continue; // Lazy Deletion!", "#C792EA"),
    ("    for (auto [v, w] : adj[u]) {", "#7CE0F7"),
    ("        if (dist[u] + w < dist[v]) { // Relax!", "#FFD166"),
    ("            dist[v] = dist[u] + w;", "#34D399"),
    ("            push(minHeap, {dist[v], v});", "#34D399"),
    ("        }", "#7CE0F7"),
    ("    }", "#7CE0F7"),
    ("} // FAILS if any edge weight w < 0!", "#FF6B6B"),
]

DIJK_NODES = {
    "S": (-0.82, 0.00),
    "A": (-0.15, 0.62),
    "B": (-0.15, -0.62),
    "C": (0.72, 0.00),
}

DIJK_EDGES = [
    ("S", "A", "4"),
    ("S", "B", "2"),
    ("B", "A", "1"),
    ("A", "C", "3"),
    ("B", "C", "7"),
]


class GM10DijkstraShortestPathEnglish(Scene):
    """4K English Graph Mastery Part 10: Dijkstra's Shortest Path."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_10_dijkstra_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 10: Dijkstra's Algorithm",
            "Min-Heap Greedy Relaxation, Lazy Deletion & w >= 0 Invariant",
            "C Dijkstra Min-Heap SSSP",
            "Live Shortest Path Relaxation Canvas",
            "MinHeap: [ (0, S) ]",
            "Rule: ALL Edge Weights MUST satisfy w >= 0!",
            "Once popped from Min-Heap, dist[u] is permanently finalized!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.80, font_size=9.4, row_step=0.34)
        code_hl = RoundedRectangle(width=5.82, height=0.28, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.28, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(DIJK_NODES, DIJK_EDGES, directed=True, radius=0.26)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 10: Dijkstra Greedy Single-Source Shortest Path", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#C3E88D"), run_time=0.8)
        ui["wait_until"](t0 + 9.0)
        apply_graph_state(
            self, gm,
            node_states={"S": "active"},
            badges={"S": ("0", "#FFD166"), "A": ("INF", "#9FB3E8"), "B": ("INF", "#9FB3E8"), "C": ("INF", "#9FB3E8")},
            run_time=0.6,
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Greedy Pop S -> B ===
        t0, t_end = ui["start_voice"]("seg_02_greedy_heap")
        ui["set_status"]("Pop S(0) -> Relax A(4), B(2) -> Min-Heap Pops B(2) Next!", "#22D3EE")
        self.play(move_hl(3, "#EAEAF2"), run_time=0.4)
        ui["wait_until"](t0 + 7.5)
        apply_graph_state(
            self, gm,
            node_states={"S": "done", "A": "frontier", "B": "active"},
            edge_states={"S-A": "relaxed", "S-B": "tree"},
            badges={"S": ("0*", "#34D399"), "A": ("4", "#22D3EE"), "B": ("2*", "#FFD166")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("MinHeap: [ (2,B), (4,A) ] -> Pops B(2)", "#22D3EE", "S=0 locked | dist[A]=4, dist[B]=2")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Edge Relaxation B->A (2+1 = 3 < 4!) & Finish C ===
        t0, t_end = ui["start_voice"]("seg_03_relaxation")
        ui["set_status"]("Relax B->A: 2 + 1 = 3 < 4! Updates A=3 -> Finalizes C=6!", "#34D399")
        self.play(move_hl(6, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 9.0)
        apply_graph_state(
            self, gm,
            node_states={"S": "done", "B": "done", "A": "done", "C": "done"},
            edge_states={"S-B": "tree", "B-A": "tree", "A-C": "tree", "S-A": "rejected", "B-C": "rejected"},
            badges={"A": ("3*", "#34D399"), "B": ("2*", "#34D399"), "C": ("6*", "#34D399")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("Final Dists: S=0, B=2, A=3, C=6", "#34D399", "Path S -> B -> A -> C = 2+1+3 = 6!")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Negative Edge Trap ===
        t0, t_end = ui["start_voice"]("seg_04_neg_warning")
        ui["set_status"]("WARNING: Negative Edge Trap! Locked Nodes Never Re-Open!", "#FF6B6B")
        self.play(move_hl(11, "#FF6B6B"), run_time=0.4)
        ui["set_mode_vars"]("Time Complexity: O((V + E) log V)", "#FF6B6B", "If ANY edge has w < 0 -> Use Bellman-Ford!")
        ui["set_trace"]("Dijkstra locks popped nodes forever — w < 0 breaks greedy assumption!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 10 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 9.5)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t6.png",
            "Study Dijkstra Shortest Path Online",
            "Dijkstra's Shortest Path",
            "• Precondition: ALL weights >= 0!\n"
            "• Relax: if(dist[u]+w < dist[v])\n"
            "• Lazy Deletion: if(d > dist[u]) skip\n"
            "• Time: O((V + E) log V) with Heap",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/6",
            "Scan QR or visit codernaccotax.co.in for Dijkstra Visualizer!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "10_dijkstra_shortest_path_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM10DijkstraShortestPathEnglish().render()