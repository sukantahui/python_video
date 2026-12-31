"""English Graph Mastery Part 16 (4K): Strongly Connected Components (Kosaraju & Tarjan) & Condensation DAG."""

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
    "seg_02_kosaraju_transpose",
    "seg_03_extract_tarjan",
    "seg_04_condensation_dag",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 16: Strongly Connected Components.", 0.000, 14.000),
        ("Mutual Reachability: u and v share an SCC iff BOTH u~>v and v~>u paths exist!", 14.000, 29.280),
    ],
    "seg_02_kosaraju_transpose": [
        ("Kosaraju Pass 1 pushes nodes by finish time; Step 2 reverses all edges to G^T!", 0.000, 13.000),
        ("Notice bridge 0->3 flips to 3->0 in G^T, trapping finish-stack root 0!", 13.000, 24.888),
    ],
    "seg_03_extract_tarjan": [
        ("Pass 2 on G^T isolates SCC#1 {0,1,2}, SCC#2 {3}, and SCC#3 {4} cleanly!", 0.000, 15.000),
        ("Tarjan One-Pass Guard: Ignore visited cross-edges unless inStack[v] == true!", 15.000, 30.264),
    ],
    "seg_04_condensation_dag": [
        ("Theorem: Collapsing each SCC into a super-node ALWAYS creates a Cycle-Free DAG | O(V+E)!", 0.000, 21.408),
    ],
    "seg_05_summary_qr": [
        ("Recap: Kosaraju Stack + G^T, Tarjan inStack[v] Guard, & Acyclic Condensation DAG!", 0.000, 13.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the interactive SCC Lab!", 13.000, 26.544),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Kosaraju Two-Pass SCC O(V + E):", "#82AAFF"),
    ("void dfs1(int u) { // Pass 1 on G", "#7CE0F7"),
    ("    vis[u]=1; for(v:adj[u]) if(!vis[v]) dfs1(v);", "#EAEAF2"),
    ("    finStack[++top] = u; // Push post-order!", "#FFD166"),
    ("}", "#7CE0F7"),
    ("// Step 2: Reverse ALL edges -> Graph G^T", "#C3E88D"),
    ("while (top >= 0) { // Pass 2 on G^T!", "#4ECDC4"),
    ("    int u = finStack[top--];", "#EAEAF2"),
    ("    if (!vis[u]) { scc++; dfsT(u); } // 1 SCC!", "#34D399"),
    ("}", "#4ECDC4"),
    ("// Tarjan Single-Pass Rule:", "#C792EA"),
    ("if (vis[v] && inStack[v]) // Ignore Cross-SCC!", "#FF6B6B"),
    ("    low[u] = min(low[u], tin[v]);", "#C792EA"),
]

SCC_NODES = {
    "0": (-0.82, 0.00),
    "1": (-0.25, 0.60),
    "2": (-0.25, -0.60),
    "3": (0.35, 0.00),
    "4": (0.85, 0.00),
}

EDGES_G = [("0", "2"), ("2", "1"), ("1", "0"), ("0", "3"), ("3", "4")]
EDGES_GT = [("2", "0"), ("1", "2"), ("0", "1"), ("3", "0"), ("4", "3")]


class GM16SCCKosarajuTarjanEnglish(Scene):
    """4K English Graph Mastery Part 16: Strongly Connected Components."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_16_scc_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 16: SCC (Kosaraju & Tarjan)",
            "Mutual Reachability, Transpose G^T, inStack & Condensation DAG",
            "C Kosaraju & Tarjan O(V+E)",
            "Live SCC Discovery & Transpose G^T",
            "Pass 1: Original Digraph G",
            "Mutual Cycle: {0, 1, 2} | Bridges: 0->3->4",
            "Two vertices belong to 1 SCC iff BOTH u~>v and v~>u paths exist!",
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

        gm_g = build_graph_mobjects(SCC_NODES, EDGES_G, directed=True, radius=0.25)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 16: Strongly Connected Components (Directed Graphs)", "#7CE0F7")
        self.play(FadeIn(gm_g["group"]), move_hl(0, "#82AAFF"), run_time=0.8)
        ui["wait_until"](t0 + 14.0)
        apply_graph_state(self, gm_g, node_states={"0": "done", "1": "done", "2": "done"}, edge_states={"0-2": "tree", "2-1": "tree", "1-0": "tree", "0-3": "conflict", "3-4": "conflict"}, run_time=0.8)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Pass 1 Finish Stack & Transpose G^T ===
        t0, t_end = ui["start_voice"]("seg_02_kosaraju_transpose")
        ui["set_status"]("Pass 1 Finish Stack + Reverse ALL Edges -> Transpose G^T!", "#FFD166")
        self.play(move_hl(3, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 10.0)
        gm_gt = build_graph_mobjects(SCC_NODES, EDGES_GT, directed=True, radius=0.25)
        self.play(FadeOut(gm_g["group"]), FadeIn(gm_gt["group"]), move_hl(5, "#C3E88D"), run_time=0.8)
        apply_graph_state(
            self, gm_gt,
            node_states={"0": "frontier", "1": "frontier", "2": "frontier", "3": "active", "4": "idle"},
            edge_states={"2-0": "tree", "1-2": "tree", "0-1": "tree", "3-0": "conflict", "4-3": "rejected"},
            badges={"0": ("top!", "#FFD166"), "3": ("blocked", "#FB7185")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("Bridge 0->3 flipped to 3->0 in G^T!", "#FFD166", "Finish Stack Top = 0 cannot escape {0,1,2}!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Extract SCCs & Tarjan inStack Rule ===
        t0, t_end = ui["start_voice"]("seg_03_extract_tarjan")
        ui["set_status"]("Pass 2 Isolates 3 SCCs: {0,1,2}, {3}, {4}", "#34D399")
        self.play(move_hl(8, "#34D399"), run_time=0.4)
        apply_graph_state(
            self, gm_gt,
            node_states={"0": "done", "1": "done", "2": "done", "3": "active", "4": "teamB"},
            badges={"0": ("SCC#1", "#34D399"), "1": ("SCC#1", "#34D399"), "2": ("SCC#1", "#34D399"), "3": ("SCC#2", "#FFD166"), "4": ("SCC#3", "#A78BFA")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("SCCs: #1={0,1,2}, #2={3}, #3={4}", "#34D399", "Each Pass-2 DFS root unlocks one full SCC!")
        ui["wait_until"](t0 + 16.0)
        ui["set_status"]("Tarjan Single-Pass Rule: Check vis[v] && inStack[v]!", "#FF6B6B")
        self.play(move_hl(11, "#FF6B6B"), run_time=0.4)
        ui["set_trace"]("Tarjan ignores visited cross-edges when inStack[v] == 0!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Condensation DAG ===
        t0, t_end = ui["start_voice"]("seg_04_condensation_dag")
        ui["set_status"]("Condensation Graph: Collapsing SCCs ALWAYS Yields a DAG!", "#C792EA")
        dag_nodes = {"S1": (-0.70, 0.00, "C1"), "S2": (0.00, 0.00, "C2"), "S3": (0.70, 0.00, "C3")}
        gm_dag = build_graph_mobjects(dag_nodes, [("S1", "S2"), ("S2", "S3")], directed=True, radius=0.28)
        gt_badges = list(gm_gt["badges"].values())
        self.play(FadeOut(gm_gt["group"]), *[FadeOut(b) for b in gt_badges], FadeIn(gm_dag["group"]), run_time=0.7)
        apply_graph_state(
            self, gm_dag,
            node_states={"S1": "done", "S2": "active", "S3": "teamB"},
            edge_states={"S1-S2": "relaxed", "S2-S3": "relaxed"},
            badges={"S1": ("{0,1,2}", "#34D399"), "S2": ("{3}", "#FFD166"), "S3": ("{4}", "#A78BFA")},
            run_time=0.6,
        )
        ui["set_trace"]("Condensation DAG: Zero cycles remain | Total Time = O(V + E)!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 16 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 12.5)

        dag_badges = list(gm_dag["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t13.png",
            "Study SCC (Kosaraju & Tarjan) Online",
            "SCC & Condensation DAG",
            "• Kosaraju: DFS stack + G^T 2-Pass\n"
            "• Tarjan: 1 Pass + inStack[v] guard\n"
            "• Condensation graph is ALWAYS a DAG\n"
            "• Linear Complexity: O(V + E)",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/13",
            "Scan QR or visit codernaccotax.co.in for interactive SCC Lab!",
            fade_out_mobs=[gm_dag["group"], *dag_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "16_scc_kosaraju_tarjan_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM16SCCKosarajuTarjanEnglish().render()
