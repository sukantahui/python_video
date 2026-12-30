"""English Graph Mastery Part 01 (4K): Graph Foundations, Types & Handshaking Lemma."""

from pathlib import Path
import sys
import numpy as np
from manim import *

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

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
    build_graph_mobjects,
    gpos,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_dir_weight",
    "seg_03_degree_handshake",
    "seg_04_special_types",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Today: Graph Mastery Part 1 — Foundations & Types.", 0.000, 9.800),
        ("Graph G = (V, E): V is the set of Vertices (Nodes), E is the set of connecting Edges.", 9.800, 23.256),
    ],
    "seg_02_dir_weight": [
        ("Undirected edges work both ways; Directed (Digraph) edges have arrows from u to v!", 0.000, 12.600),
        ("When edges carry cost or distance values, it is called a Weighted Graph.", 12.600, 20.664),
    ],
    "seg_03_degree_handshake": [
        ("The number of edges touching a vertex is its Degree! Handshaking: sum(deg) = 2 * |E|.", 0.000, 8.200),
        ("In any Undirected Graph, the sum of all vertex degrees is ALWAYS an Even Number!", 8.200, 18.360),
    ],
    "seg_04_special_types": [
        ("Simple Graphs have no self-loops or parallel edges! Complete K4 has V(V-1)/2 = 6 edges.", 0.000, 18.500),
        ("A Connected Acyclic Graph is a Tree, which always has exactly V - 1 edges.", 18.500, 26.328),
    ],
    "seg_05_summary_qr": [
        ("Summary: G=(V,E), Directed vs Undirected, Weighted Edges & Handshaking Lemma!", 0.000, 10.500),
        ("Scan QR or visit codernaccotax.co.in for complete C Code & Interactive Graph Notes!", 10.500, 20.568),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Formal Graph Definition G = (V, E):", "#82AAFF"),
    ("int V = 4, E = 4; // Nodes & Connecting Links", "#C3E88D"),
    ("// 2. Directed vs Undirected & Weighted:", "#7CE0F7"),
    ("adj[u][v] = w;   // Directed u -> v (cost w)", "#FFD166"),
    ("adj[v][u] = w;   // Add symmetric -> Undirected", "#FFD166"),
    ("// 3. Degree & Handshaking Lemma:", "#C792EA"),
    ("// Undirected: Sum(deg[v]) == 2 * E (ALWAYS EVEN!)", "#C3E88D"),
    ("// Directed: Sum(in[v]) == Sum(out[v]) == E", "#7CE0F7"),
    ("// 4. Edge Count Bounds (Simple Graph):", "#4ECDC4"),
    ("// Complete Graph K_V: Max E = V*(V - 1) / 2", "#FFD166"),
    ("// Tree (Connected Acyclic): Exact E = V - 1", "#C3E88D"),
    ("// Self-Loop u->u or Multi-Edge -> Non-Simple!", "#FF6B6B"),
]

BASE_NODES = {
    "A": (-0.62, 0.52),
    "B": (0.62, 0.52),
    "C": (0.62, -0.52),
    "D": (-0.62, -0.52),
}


class GM01FoundationsTypesEnglish(Scene):
    """4K English Graph Mastery Part 01: Foundations, Types & Handshaking Lemma."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_01_foundations_en", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 01: Foundations & Types",
            "Formal G=(V,E), Directed/Weighted, Handshaking & Trees",
            "C Rules & Graph Bounds",
            "Live Interactive Graph Canvas",
            "Mode: Graph Anatomy | G = (V, E)",
            "|V| = 4 Vertices | |E| = 4 Edges",
            "Every concept demonstrated visually on live vertices & edges!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(
            CODE_REF_LINES,
            center_x=LEFT_X,
            top_y=1.78,
            font_size=10.5,
            row_step=0.35,
        )
        code_hl = RoundedRectangle(
            width=5.82,
            height=0.29,
            corner_radius=0.05,
            fill_color=YELLOW,
            fill_opacity=0.14,
            stroke_color=YELLOW,
            stroke_width=2.0,
        ).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(
                    width=5.82,
                    height=0.29,
                    corner_radius=0.05,
                    fill_color=col,
                    fill_opacity=0.14,
                    stroke_color=col,
                    stroke_width=2.0,
                ).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        # === SEGMENT 1: Formal Definition G = (V, E) ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 1: Graph G = (V, E) -> Vertices & Edges", "#7CE0F7")

        gm = build_graph_mobjects(
            BASE_NODES,
            [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")],
            directed=False,
        )
        self.play(FadeIn(gm["group"]), move_hl(1, "#C3E88D"), run_time=0.8)
        apply_graph_state(
            self, gm,
            node_states={"A": "active", "B": "active", "C": "active", "D": "active"},
            badges={"A": ("Vertex", "#7CE0F7"), "B": ("Vertex", "#7CE0F7"), "C": ("Vertex", "#7CE0F7"), "D": ("Vertex", "#7CE0F7")},
            run_time=0.6,
        )
        ui["wait_until"](t0 + 9.8)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "B": "done", "C": "done", "D": "done"},
            edge_states={"A-B": "active", "B-C": "active", "C-D": "active", "D-A": "active"},
            badges={"A": ("V1", "#34D399"), "B": ("V2", "#34D399"), "C": ("V3", "#34D399"), "D": ("V4", "#34D399")},
            run_time=0.7,
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Directed vs Undirected & Weighted ===
        t0, t_end = ui["start_voice"]("seg_02_dir_weight")
        ui["set_status"]("Directed (Digraph) vs Undirected & Weighted Edges", "#FFD166")
        gm_dir = build_graph_mobjects(
            BASE_NODES,
            [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")],
            directed=True,
        )
        self.play(FadeOut(gm["group"]), FadeIn(gm_dir["group"]), move_hl(3, "#FFD166"), run_time=0.7)
        apply_graph_state(
            self, gm_dir,
            node_states={"A": "frontier", "B": "frontier", "C": "frontier", "D": "frontier"},
            edge_states={"A-B": "relaxed", "B-C": "relaxed", "C-D": "relaxed", "D-A": "relaxed"},
            run_time=0.6,
        )
        ui["set_mode_vars"]("Mode: Directed Graph (One-Way Arrows)", "#FFD166", "Edges: A->B, B->C, C->D, D->A")

        ui["wait_until"](t0 + 12.6)
        gm_wtd = build_graph_mobjects(
            BASE_NODES,
            [("A", "B", "4"), ("B", "C", "7"), ("C", "D", "2"), ("D", "A", "5")],
            directed=True,
        )
        self.play(FadeOut(gm_dir["group"]), FadeIn(gm_wtd["group"]), move_hl(4, "#FFD166"), run_time=0.6)
        apply_graph_state(
            self, gm_wtd,
            node_states={"A": "done", "B": "done", "C": "done", "D": "done"},
            edge_states={"A-B": "active", "B-C": "active", "C-D": "active", "D-A": "active"},
            run_time=0.5,
        )
        ui["set_trace"]("Weighted Graph: Edges carry cost, time, or distance weights!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Degree & Handshaking Lemma ===
        t0, t_end = ui["start_voice"]("seg_03_degree_handshake")
        ui["set_status"]("Degree & Handshaking Lemma: Sum(deg) = 2|E|", "#C3E88D")
        gm_deg = build_graph_mobjects(
            BASE_NODES,
            [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")],
            directed=False,
        )
        self.play(FadeOut(gm_wtd["group"]), FadeIn(gm_deg["group"]), move_hl(6, "#C3E88D"), run_time=0.7)
        apply_graph_state(
            self, gm_deg,
            node_states={"A": "active", "B": "frontier", "C": "active", "D": "frontier"},
            edge_states={"A-B": "tree", "B-C": "tree", "C-D": "tree", "D-A": "tree", "A-C": "relaxed"},
            badges={"A": ("deg=3", "#FFD166"), "B": ("deg=2", "#22D3EE"), "C": ("deg=3", "#FFD166"), "D": ("deg=2", "#22D3EE")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("Sum(deg) = 3 + 2 + 3 + 2 = 10", "#C3E88D", "|E| = 5 Edges => 2 * 5 = 10 (EVEN!)")
        ui["set_trace"]("Handshaking Proof: Every edge adds +1 to BOTH endpoints!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Simple, Self-Loop, Complete K4 & Tree ===
        t0, t_end = ui["start_voice"]("seg_04_special_types")
        ui["set_status"]("Self-Loop, Complete Graph K4 vs Acyclic Tree", "#4ECDC4")
        gm_k4 = build_graph_mobjects(
            BASE_NODES,
            [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C"), ("B", "D")],
            directed=False,
        )
        self.play(FadeOut(gm_deg["group"]), FadeIn(gm_k4["group"]), move_hl(9, "#FFD166"), run_time=0.7)
        apply_graph_state(
            self, gm_k4,
            node_states={"A": "active", "B": "active", "C": "active", "D": "active"},
            edge_states={"A-B": "relaxed", "B-C": "relaxed", "C-D": "relaxed", "D-A": "relaxed", "A-C": "active", "B-D": "active"},
            badges={"A": ("K4:3", "#FFD166"), "B": ("K4:3", "#FFD166"), "C": ("K4:3", "#FFD166"), "D": ("K4:3", "#FFD166")},
            run_time=0.6,
        )
        ui["set_mode_vars"]("Complete K4: V*(V-1)/2 = 4*3/2 = 6 Edges", "#FFD166", "Every pair connected directly!")

        ui["wait_until"](t0 + 18.5)
        gm_tree = build_graph_mobjects(
            BASE_NODES,
            [("A", "B"), ("A", "D"), ("B", "C")],
            directed=False,
        )
        self.play(FadeOut(gm_k4["group"]), FadeIn(gm_tree["group"]), move_hl(10, "#C3E88D"), run_time=0.7)
        apply_graph_state(
            self, gm_tree,
            node_states={"A": "done", "B": "done", "C": "done", "D": "done"},
            edge_states={"A-B": "tree", "A-D": "tree", "B-C": "tree"},
            badges={"A": ("Tree", "#34D399"), "B": ("Tree", "#34D399"), "C": ("Leaf", "#34D399"), "D": ("Leaf", "#34D399")},
            run_time=0.6,
        )
        ui["set_mode_vars"]("Acyclic Tree: V=4 Nodes, E = V-1 = 3 Edges", "#34D399", "Zero Cycles + Fully Connected!")
        ui["set_trace"]("Removing any edge splits the Tree; adding any edge creates a Cycle!", "#34D399")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 01 Summary & Notes QR", "#FFD166")
        self.play(move_hl(6, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 10.5)

        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t0.png",
            "Study Graph Foundations Online",
            "Graph Foundations & 20 Types",
            "• G = (V, E): Vertices & Edges\n"
            "• Handshaking: Sum(deg) = 2|E|\n"
            "• Simple Complete K_V: V(V-1)/2\n"
            "• Tree (Acyclic Connected): V-1 edges",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/0",
            "Scan QR or visit codernaccotax.co.in for interactive Graph SVG Lab!",
            fade_out_mobs=[gm_tree["group"], code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "01_graph_foundations_types_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM01FoundationsTypesEnglish().render()
