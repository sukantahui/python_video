"""English Graph Mastery Part 14 (4K): Prim's MST (Cut Property, Min-Heap & Prim vs Dijkstra)."""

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
    "seg_02_cut_heap",
    "seg_03_vs_dijkstra",
    "seg_04_dense_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 14: Prim's MST & the Cut Property.", 0.000, 12.000),
        ("Vertex-Centric Expansion: Start from root S (key[S]=0) and grow ONE connected tree!", 12.000, 24.672),
    ],
    "seg_02_cut_heap": [
        ("Cut Property: The minimum edge crossing the MST cut is guaranteed safe!", 0.000, 15.000),
        ("Expand tree {S}: S->B (w=2), B->A (w=1, beats S-A=4), then A->C (w=5)!", 15.000, 30.792),
    ],
    "seg_03_vs_dijkstra": [
        ("EXAM TRAP: Dijkstra compares dist[u] + w < dist[v] (cumulative path cost from start).", 0.000, 15.000),
        ("Prim checks ONLY single edge w < key[v]! Finish via C-D(2), D-T(3) -> MST Cost = 13!", 15.000, 30.984),
    ],
    "seg_04_dense_complexity": [
        ("Sparse Graph (Adj List + Min-Heap): Prim runs in O((V + E) log V) time.", 0.000, 14.000),
        ("Dense Graph (Adj Matrix array scan): Prim hits O(V^2) with ZERO sorting!", 14.000, 27.648),
    ],
    "seg_05_summary_qr": [
        ("Recap: Cut Property + w < key[v] + Sparse O((V+E)logV) vs Dense O(V^2).", 0.000, 14.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Prim vs Dijkstra Lab!", 14.000, 27.288),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Prim's MST (Cut Property + Min-Heap):", "#82AAFF"),
    ("key[src] = 0; push(pq, {0, src}); // Start node", "#C3E88D"),
    ("while (!empty(pq)) {", "#7CE0F7"),
    ("    int u = popMin(pq).v;", "#EAEAF2"),
    ("    if (inMST[u]) continue; inMST[u] = true;", "#4ECDC4"),
    ("    for (auto [v, w] : adj[u]) {", "#7CE0F7"),
    ("        // CRITICAL CONTRAST vs DIJKSTRA:", "#FFD166"),
    ("        // Prim checks ONLY w < key[v] (NOT dist+w!)", "#FF6B6B"),
    ("        if (!inMST[v] && w < key[v]) {", "#34D399"),
    ("            key[v] = w; push(pq, {key[v], v});", "#34D399"),
    ("        }", "#7CE0F7"),
    ("    }", "#7CE0F7"),
    ("} // Heap: O((V+E)lgV) | Matrix Dense: O(V^2)", "#C792EA"),
]

PRIM_NODES = {
    "S": (-0.85, 0.00),
    "A": (-0.25, 0.62),
    "B": (-0.25, -0.62),
    "C": (0.35, 0.62),
    "D": (0.35, -0.62),
    "T": (0.88, 0.00),
}

PRIM_EDGES = [
    ("S", "A", "4"), ("S", "B", "2"), ("A", "B", "1"),
    ("A", "C", "5"), ("B", "C", "8"), ("B", "D", "10"),
    ("C", "D", "2"), ("C", "T", "6"), ("D", "T", "3"),
]


class GM14PrimMSTCutPropertyEnglish(Scene):
    """4K English Graph Mastery Part 14: Prim's MST & Cut Property."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_14_prim_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 14: Prim's MST",
            "Cut Property Tree Expansion & Prim vs Dijkstra Contrast",
            "C Prim's Cut Min-Heap",
            "Live Single-Tree Growth Canvas",
            "Tree = { S } | Crossing Min-Cut",
            "key[S] = 0 | Others = INF",
            "Grows ONE connected component from S across cheapest cut edge!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.1, row_step=0.315)
        code_hl = RoundedRectangle(width=5.82, height=0.26, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.26, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(PRIM_NODES, PRIM_EDGES, directed=False, radius=0.24)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 14: Prim Grows ONE Connected MST Tree from Root S", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#C3E88D"), run_time=0.8)
        ui["wait_until"](t0 + 13.0)
        apply_graph_state(self, gm, node_states={"S": "active"}, badges={"S": ("0*", "#FFD166")}, run_time=0.7)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Cut Property Steps ===
        t0, t_end = ui["start_voice"]("seg_02_cut_heap")
        ui["set_status"]("Cut Property: S->B(2), B->A(1), A->C(5) Enter Tree", "#4ECDC4")
        self.play(move_hl(8, "#34D399"), run_time=0.4)
        ui["wait_until"](t0 + 13.0)
        apply_graph_state(
            self, gm,
            node_states={"S": "done", "B": "done", "A": "done", "C": "frontier"},
            edge_states={"S-B": "tree", "A-B": "tree", "A-C": "active", "S-A": "rejected"},
            badges={"S": ("0", "#34D399"), "B": ("k=2", "#34D399"), "A": ("k=1", "#34D399"), "C": ("k=5", "#22D3EE")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("Tree = {S, B, A} -> Cheapest Cut: A-C (w=5)", "#4ECDC4", "Min edge crossing cut is guaranteed MST-safe!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Prim vs Dijkstra Exam Contrast ===
        t0, t_end = ui["start_voice"]("seg_03_vs_dijkstra")
        ui["set_status"]("EXAM TRAP: Prim Checks w < key[v] (NOT Dijkstra's dist[u]+w!)", "#FF6B6B")
        self.play(move_hl(7, "#FF6B6B"), run_time=0.4)
        ui["wait_until"](t0 + 15.0)
        apply_graph_state(
            self, gm,
            node_states={"C": "done", "D": "done", "T": "done"},
            edge_states={"A-C": "tree", "C-D": "tree", "D-T": "tree", "B-C": "rejected", "B-D": "rejected", "C-T": "rejected"},
            badges={"C": ("k=5", "#34D399"), "D": ("k=2", "#34D399"), "T": ("k=3", "#34D399")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("MST Tree Total Cost = 2 + 1 + 5 + 2 + 3 = 13!", "#34D399", "S->B->A has path cost 3, yet Prim checks ONLY w=1!")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Complexity Sparse vs Dense ===
        t0, t_end = ui["start_voice"]("seg_04_dense_complexity")
        ui["set_status"]("Sparse Heap O((V+E) log V) vs Dense Matrix Prim O(V^2)", "#C792EA")
        self.play(move_hl(12, "#C792EA"), run_time=0.4)
        ui["set_trace"]("Dense E ~ V^2: Array-scan Prim O(V^2) beats Kruskal sorting!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 14 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 12.5)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t8.png",
            "Study Prim's MST Online",
            "Prim's MST & Cut Property",
            "• Vertex-centric single tree growth\n"
            "• Check ONLY w < key[v] (NOT dist+w)\n"
            "• Heap: O((V+E)logV) | Dense: O(V^2)\n"
            "• Allows negative edge weights!",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/8",
            "Scan QR or visit codernaccotax.co.in for Prim vs Dijkstra Lab!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "14_prim_mst_cut_property_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM14PrimMSTCutPropertyEnglish().render()
