"""English Graph Mastery Part 08 (4K): Topological Sort (Kahn's BFS & DFS Post-Order on DAG)."""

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
    "seg_02_indegree_init",
    "seg_03_kahn_trace",
    "seg_04_cycle_dfs",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 8: Topological Sort (DAG Only).", 0.000, 9.500),
        ("Every directed edge u -> v requires vertex u strictly before v in the schedule!", 9.500, 18.816),
    ],
    "seg_02_indegree_init": [
        ("Kahn's Algorithm: count every vertex's in-degree; push inDeg == 0 nodes [A, B]!", 0.000, 15.816),
    ],
    "seg_03_kahn_trace": [
        ("Pop A & B -> C & D hit in=0 -> Unlock E! Linear Schedule: A -> B -> C -> D -> E | O(V+E)!", 0.000, 20.976),
    ],
    "seg_04_cycle_dfs": [
        ("Cycle Proof: count < V on empty Queue => CYCLE! Alternative: DFS Post-Order Stack!", 0.000, 17.976),
    ],
    "seg_05_summary_qr": [
        ("Recap: DAG Only + Kahn's inDegree == 0 Rule or DFS Post-Order Stack.", 0.000, 9.200),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Interactive DAG Studio!", 9.200, 18.072),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Kahn's Topological Sort (DAG Only) O(V+E):", "#82AAFF"),
    ("for (u..V) for (v : adj[u]) inDeg[v]++;", "#C3E88D"),
    ("for (i=0..V-1) if (inDeg[i]==0) push(q, i);", "#FFD166"),
    ("int count = 0;", "#7CE0F7"),
    ("while (!empty(q)) {", "#EAEAF2"),
    ("    int u = pop(q); order[count++] = u;", "#34D399"),
    ("    for (int v : adj[u]) {", "#7CE0F7"),
    ("        if (--inDeg[v] == 0) push(q, v);", "#FFD166"),
    ("    }", "#7CE0F7"),
    ("}", "#EAEAF2"),
    ("if (count != V) printf(\"CYCLE DETECTED!\\n\");", "#FF6B6B"),
    ("// Alternative: Push on DFS exit, pop stack!", "#C792EA"),
]

DAG_NODES = {
    "A": (-0.82, 0.55),
    "B": (-0.82, -0.55),
    "C": (0.00, 0.55),
    "D": (0.00, -0.55),
    "E": (0.82, 0.00),
}

DAG_EDGES = [
    ("A", "C"), ("A", "D"), ("B", "D"), ("C", "E"), ("D", "E"),
]


class GM08TopologicalSortDAGEnglish(Scene):
    """4K English Graph Mastery Part 08: Topological Sort & DAG."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_08_toposort_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 08: Topological Sort",
            "DAG Prerequisites, Kahn's In-Degree=0 Queue & Cycle Proof",
            "C Kahn's Algorithm (O(V+E))",
            "Live DAG In-Degree & Ready Queue",
            "Ready Queue: [ ] | Order: [ ]",
            "Condition: DAG (Directed + Acyclic)",
            "Every edge u -> v guarantees u finishes strictly before v!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.80, font_size=9.7, row_step=0.34)
        code_hl = RoundedRectangle(width=5.82, height=0.28, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.28, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(DAG_NODES, DAG_EDGES, directed=True, radius=0.26)

        # === SEGMENT 1: DAG Definition ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 8: Topological Ordering on Directed Acyclic Graph (DAG)", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(0, "#82AAFF"), run_time=0.8)
        apply_graph_state(
            self, gm,
            node_states={"A": "idle", "B": "idle", "C": "idle", "D": "idle", "E": "idle"},
            edge_states={"A-C": "relaxed", "A-D": "relaxed", "B-D": "relaxed", "C-E": "relaxed", "D-E": "relaxed"},
            run_time=0.6,
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: In-degree Initialization ===
        t0, t_end = ui["start_voice"]("seg_02_indegree_init")
        ui["set_status"]("Compute inDegree[]: Push Nodes with inDeg == 0 -> [A, B]", "#FFD166")
        self.play(move_hl(2, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 6.5)
        apply_graph_state(
            self, gm,
            node_states={"A": "frontier", "B": "frontier", "C": "idle", "D": "idle", "E": "idle"},
            badges={"A": ("in=0", "#22D3EE"), "B": ("in=0", "#22D3EE"), "C": ("in=1", "#9FB3E8"), "D": ("in=2", "#9FB3E8"), "E": ("in=2", "#9FB3E8")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("Ready Queue (in=0): [ A, B ]", "#22D3EE", "inDeg: A=0, B=0, C=1, D=2, E=2")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Kahn Execution Trace ===
        t0, t_end = ui["start_voice"]("seg_03_kahn_trace")
        ui["set_status"]("Pop A, B -> Unlock C, D -> Unlock E! Order: A->B->C->D->E", "#34D399")
        self.play(move_hl(7, "#FFD166"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "B": "done", "C": "frontier", "D": "frontier"},
            edge_states={"A-C": "tree", "A-D": "tree", "B-D": "tree"},
            badges={"A": ("#1", "#34D399"), "B": ("#2", "#34D399"), "C": ("in=0", "#22D3EE"), "D": ("in=0", "#22D3EE"), "E": ("in=2", "#9FB3E8")},
            run_time=0.8,
        )
        ui["wait_until"](t0 + 9.5)
        apply_graph_state(
            self, gm,
            node_states={"C": "done", "D": "done", "E": "done"},
            edge_states={"C-E": "tree", "D-E": "tree"},
            badges={"C": ("#3", "#34D399"), "D": ("#4", "#34D399"), "E": ("#5", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Schedule: A -> B -> C -> D -> E", "#34D399", "count == V (5) | Complexity: O(V + E)")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Cycle Detection Proof & DFS ===
        t0, t_end = ui["start_voice"]("seg_04_cycle_dfs")
        ui["set_status"]("Kahn Cycle Proof: If count < V when Queue Empties -> CYCLE!", "#FF6B6B")
        self.play(move_hl(10, "#FF6B6B"), run_time=0.4)
        ui["set_trace"]("Nodes stuck inside a cycle stay at inDeg >= 1 forever!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 08 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 9.0)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t5.png",
            "Study Topological Sort Online",
            "DAG & Topological Sort",
            "• Strict precondition: DAG ONLY\n"
            "• Kahn BFS: Enqueue when inDeg == 0\n"
            "• Cycle trap: count < V on Queue empty\n"
            "• Alternative: DFS Post-Order Stack",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/5",
            "Scan QR or visit codernaccotax.co.in for Kahn's DAG Studio!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "08_topological_sort_dag_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM08TopologicalSortDAGEnglish().render()