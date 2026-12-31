"""English Graph Mastery Part 13 (4K): Minimum Spanning Tree & Kruskal's Algorithm (Union-Find)."""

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
    "seg_02_cut_sort",
    "seg_03_dsu_cycle",
    "seg_04_finish",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 13: Kruskal's Minimum Spanning Tree.", 0.000, 12.500),
        ("A Spanning Tree connects all V vertices with V - 1 edges and zero cycles at minimum cost.", 12.500, 26.088),
    ],
    "seg_02_cut_sort": [
        ("Edge-Centric Greedy: Sort all E edges ascending in O(E log E) time!", 0.000, 14.000),
        ("Sorted edges: (A-B:1), (S-B:2), (C-D:2), (D-T:3), (S-A:4), (A-C:5)...", 14.000, 29.496),
    ],
    "seg_03_dsu_cycle": [
        ("DSU Cycle Guard: Accept A-B, S-B, C-D, D-T into set1 & set2 when findRoot(u) != findRoot(v).", 0.000, 16.000),
        ("S-A (w=4) has findRoot(S) == findRoot(A) == set1 -> Cycle Detected -> REJECT!", 16.000, 31.920),
    ],
    "seg_04_finish": [
        ("Accept A-C (w=5): set1 & set2 unite, reaching V - 1 = 5 edges and Min Cost = 13!", 0.000, 30.336),
    ],
    "seg_05_summary_qr": [
        ("Recap: Sort O(E log E) + DSU Cycle Check + Stop at V - 1 edges = Kruskal's MST!", 0.000, 13.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Kruskal vs Prim Lab!", 13.000, 25.608),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Kruskal MST (Edge Sort + DSU) O(E log E):", "#82AAFF"),
    ("qsort(edges, E, sizeof(Edge), cmpByWeight);", "#FFD166"),
    ("int cost = 0, used = 0;", "#C3E88D"),
    ("for (int i = 0; i < E && used < V-1; i++) {", "#7CE0F7"),
    ("    int u = edges[i].u, v = edges[i].v;", "#EAEAF2"),
    ("    if (findRoot(u) != findRoot(v)) { // Safe!", "#34D399"),
    ("        unite(u, v);", "#34D399"),
    ("        cost += edges[i].w; used++;", "#C3E88D"),
    ("    } else {", "#FF6B6B"),
    ("        // Cycle Detected -> Reject Edge!", "#FF6B6B"),
    ("    }", "#FF6B6B"),
    ("} // Stops at V - 1 edges! Handles w < 0!", "#C792EA"),
]

MST_NODES = {
    "S": (-0.85, 0.00),
    "A": (-0.25, 0.62),
    "B": (-0.25, -0.62),
    "C": (0.35, 0.62),
    "D": (0.35, -0.62),
    "T": (0.88, 0.00),
}

MST_EDGES = [
    ("S", "A", "4"), ("S", "B", "2"), ("A", "B", "1"),
    ("A", "C", "5"), ("B", "C", "8"), ("B", "D", "10"),
    ("C", "D", "2"), ("C", "T", "6"), ("D", "T", "3"),
]


class GM13KruskalMSTDSUEnglish(Scene):
    """4K English Graph Mastery Part 13: Kruskal MST & Union-Find."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_13_kruskal_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 13: Kruskal's MST",
            "Edge-Centric Greedy Sort + Disjoint Set Union Cycle Guard",
            "C Kruskal + Union-Find O(E lg E)",
            "Live MST Graph & DSU Sets",
            "Sorted: (A-B:1),(S-B:2),(C-D:2),(D-T:3),(S-A:4),(A-C:5)",
            "Target Edges: V - 1 = 5 | Current Cost: 0",
            "Undirected Spanning Tree: Connect all V vertices without cycles!",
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

        gm = build_graph_mobjects(MST_NODES, MST_EDGES, directed=False, radius=0.24)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 13: Minimum Spanning Tree (V Vertices, V - 1 Edges)", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(0, "#82AAFF"), run_time=0.8)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Sort Edges ===
        t0, t_end = ui["start_voice"]("seg_02_cut_sort")
        ui["set_status"]("Step 1: Sort All E Edges Ascending in O(E log E)", "#FFD166")
        self.play(move_hl(1, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 13.0)
        apply_graph_state(self, gm, edge_states={"A-B": "active", "S-B": "active", "C-D": "active", "D-T": "active"}, run_time=0.8)
        ui["wait_until"](t_end)

        # === SEGMENT 3: DSU Accept First 4 + Reject S-A Cycle! ===
        t0, t_end = ui["start_voice"]("seg_03_dsu_cycle")
        ui["set_status"]("Union-Find Guard: Accept 4 Safe Edges -> Check S-A(4)", "#34D399")
        self.play(move_hl(5, "#34D399"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"S": "done", "A": "done", "B": "done", "C": "frontier", "D": "frontier", "T": "frontier"},
            edge_states={"A-B": "tree", "S-B": "tree", "C-D": "tree", "D-T": "tree"},
            badges={"S": ("set1", "#34D399"), "A": ("set1", "#34D399"), "B": ("set1", "#34D399"), "C": ("set2", "#22D3EE"), "D": ("set2", "#22D3EE"), "T": ("set2", "#22D3EE")},
            run_time=0.9,
        )
        ui["set_mode_vars"]("Safe Edges: A-B(1), S-B(2), C-D(2), D-T(3)", "#34D399", "Used: 4/5 | Running Cost = 1+2+2+3 = 8")
        ui["wait_until"](t0 + 16.0)
        ui["set_status"]("REJECT Cycle S-A(4): findRoot(S) == findRoot(A) == set1!", "#FF6B6B")
        self.play(move_hl(9, "#FF6B6B"), run_time=0.4)
        apply_graph_state(self, gm, edge_states={"S-A": "conflict"}, run_time=0.6)
        ui["set_mode_vars"]("REJECT S-A (w=4): Same Root (set1)!", "#FF6B6B", "Adding S-A forms cycle S-B-A -> Rejected!")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Accept A-C (5) -> MST Complete (Cost 13) ===
        t0, t_end = ui["start_voice"]("seg_04_finish")
        ui["set_status"]("Accept A-C(5): 5th Edge Reaches V - 1! Total MST Cost = 13", "#34D399")
        self.play(move_hl(11, "#C792EA"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"S": "done", "A": "done", "B": "done", "C": "done", "D": "done", "T": "done"},
            edge_states={"A-C": "tree", "S-A": "rejected", "B-C": "rejected", "B-D": "rejected", "C-T": "rejected"},
            badges={"S": ("MST", "#34D399"), "A": ("MST", "#34D399"), "B": ("MST", "#34D399"), "C": ("MST", "#34D399"), "D": ("MST", "#34D399"), "T": ("MST", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("MST Complete: Used = 5 = V - 1 | Cost = 13!", "#34D399", "Works seamlessly even with negative edge weights!")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 13 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 12.0)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t8.png",
            "Study Kruskal's MST Online",
            "Kruskal's MST & DSU",
            "• Sort all E edges ascending: O(E log E)\n"
            "• Accept edge if findRoot(u) != findRoot(v)\n"
            "• Stop cleanly at V - 1 spanning edges\n"
            "• Handles negative edge weights safely!",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/8",
            "Scan QR or visit codernaccotax.co.in for Kruskal vs Prim Lab!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "13_kruskal_mst_dsu_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM13KruskalMSTDSUEnglish().render()
