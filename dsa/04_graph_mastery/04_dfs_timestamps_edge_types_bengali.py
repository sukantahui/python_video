"""Bengali Graph Mastery Part 04 (4K): Depth-First Search (DFS), Timestamps & 4 Edge Types."""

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
    "seg_02_timestamps",
    "seg_03_back_forward",
    "seg_04_cross_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Graph Mastery Part 4: DFS Traversal!", 0.000, 8.600),
        ("Recursion / LIFO Stack দিয়ে DFS এক পথে গভীরে গিয়ে dead-end পেলে backtrack করে!", 8.600, 17.500),
    ],
    "seg_02_timestamps": [
        ("প্রতিটি vertex-এ থাকে Entry time (tin) এবং Exit time (tout) | Active = GRAY, Done = BLACK!", 0.000, 15.200),
    ],
    "seg_03_back_forward": [
        ("C -> A active GRAY ancestor-এ গেলে Back Edge (Cycle!) | A -> C finished descendant = Forward Edge!", 0.000, 16.000),
    ],
    "seg_04_cross_complexity": [
        ("আলাদা সাব-ট্রি D থেকে finished BLACK node C-তে যাওয়া edge হলো Cross Edge!", 0.000, 8.200),
        ("Time Complexity = O(V + E), Recursion Call Stack Space = O(V)!", 8.200, 15.000),
    ],
    "seg_05_summary_qr": [
        ("Tree, Back, Forward ও Cross Edge — এর মধ্যে শুধু Back Edge-ই Cycle প্রমাণ করে!", 0.000, 8.000),
        ("পূর্ণাঙ্গ C Code ও DFS Visualizer পেতে QR Scan বা codernaccotax.co.in দেখুন!", 8.000, 15.800),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// DFS Discovery/Finish Timestamps & Colors", "#82AAFF"),
    ("color[u] = GRAY; tin[u] = ++timer; // Enter", "#FFD166"),
    ("for (each neighbor v of u) {", "#7CE0F7"),
    ("    if (color[v] == WHITE) dfs(v); // Tree Edge", "#34D399"),
    ("    else if (color[v] == GRAY)  // Back Edge!", "#FF6B6B"),
    ("        printf(\"CYCLE DETECTED\\n\");", "#FF6B6B"),
    ("    else if (tin[u] < tin[v])   // Forward!", "#22D3EE"),
    ("        printf(\"Forward Edge\\n\");", "#22D3EE"),
    ("    else                        // Cross!", "#C792EA"),
    ("        printf(\"Cross Edge\\n\");", "#C792EA"),
    ("}", "#7CE0F7"),
    ("color[u] = BLACK; tout[u] = ++timer; // Exit", "#34D399"),
]

DFS_NODES = {
    "A": (-0.75, 0.56),
    "B": (-0.42, -0.58),
    "C": (0.22, 0.00),
    "D": (0.78, 0.56),
}

DFS_EDGES = [
    ("A", "B", None, 0.0, "A-B"),
    ("B", "C", None, 0.0, "B-C"),
    ("C", "A", None, 0.42, "C-A"),
    ("A", "C", None, 0.42, "A-C"),
    ("D", "C", None, 0.0, "D-C"),
]


class GM04DFSTimestampsEdgeTypesBengali(Scene):
    """4K Bengali Graph Mastery Part 04: DFS, Timestamps & Edge Types."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_04_dfs", SEGMENT_IDS)
        # Update SEGMENT_CUES end timestamps dynamically to exact clip durations
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                last = cues[-1]
                cues[-1] = (last[0], last[1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 04: DFS & Edge Types",
            "LIFO Call Stack, Entry/Exit Timestamps & 4 Edge Classifications",
            "C 3-Color DFS & Timestamps",
            "Live DFS Call Stack & Edge Types",
            "Call Stack: [ ] | Color: WHITE",
            "Colors: WHITE(0), GRAY(1), BLACK(2)",
            "Only a Back Edge to an active GRAY ancestor proves a directed cycle!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.78, font_size=10.3, row_step=0.34)
        code_hl = RoundedRectangle(width=5.82, height=0.28, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.28, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(DFS_NODES, DFS_EDGES, directed=True, radius=0.26)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 4: Depth-First Search (Deep Plunge + Backtrack)", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#FFD166"), run_time=0.8)
        apply_graph_state(
            self, gm,
            node_states={"A": "active", "B": "active", "C": "active"},
            edge_states={"A-B": "tree", "B-C": "tree"},
            badges={"A": ("t=1", "#FFD166"), "B": ("t=2", "#FFD166"), "C": ("t=3", "#FFD166")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Call Stack: [ A -> B -> C ]", "#FFD166", "Tree Edges: A->B, B->C (Depth First!)")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Timestamps (tin / tout) ===
        t0, t_end = ui["start_voice"]("seg_02_timestamps")
        ui["set_status"]("Discovery (tin) & Finish (tout) Timestamps", "#C3E88D")
        self.play(move_hl(11, "#34D399"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "active", "B": "done", "C": "done"},
            badges={"A": ("1/..", "#FFD166"), "B": ("2/5", "#34D399"), "C": ("3/4", "#34D399")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("tin/tout: C=[3/4], B=[2/5], A=[1/6]", "#34D399", "Subtree finishes strictly BEFORE parent!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Back Edge vs Forward Edge ===
        t0, t_end = ui["start_voice"]("seg_03_back_forward")
        ui["set_status"]("Back Edge C->A (Cycle!) vs Forward Edge A->C", "#FF6B6B")
        self.play(move_hl(4, "#FF6B6B"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "conflict", "C": "done"},
            edge_states={"C-A": "conflict", "A-C": "relaxed"},
            badges={"A": ("1/6", "#34D399"), "B": ("2/5", "#34D399"), "C": ("3/4", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("C->A: Back Edge (GRAY!) | A->C: Forward", "#FF6B6B", "Only Back Edge proves a Directed Cycle!")
        ui["set_trace"]("tin[A] < tin[C] & finished C: A->C is Forward Edge (NO Cycle)!", "#22D3EE")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Cross Edge & Complexity ===
        t0, t_end = ui["start_voice"]("seg_04_cross_complexity")
        ui["set_status"]("Cross Edge D->C (Separate Subtree) | O(V+E)", "#C792EA")
        self.play(move_hl(8, "#C792EA"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "B": "done", "C": "done", "D": "done"},
            edge_states={"D-C": "active"},
            badges={"D": ("7/8", "#C792EA")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("D[7/8] -> C[3/4]: Cross Edge (BLACK!)", "#C792EA", "Time: O(V + E) | Call Stack Space: O(V)")
        ui["set_trace"]("Cross Edge enters an already-finished independent BLACK tree!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 04 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 7.5)

        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t3.png",
            "Study DFS & Edge Types Online",
            "DFS Timestamps & Edge Rules",
            "• Tree Edge: Visits WHITE node\n"
            "• Back Edge: Hits active GRAY (Cycle!)\n"
            "• Forward: Ancestor -> finished desc.\n"
            "• Cross: Unrelated finished subtree",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/3",
            "Scan QR or visit codernaccotax.co.in for interactive DFS Trace Studio!",
            fade_out_mobs=[gm["group"], code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "04_dfs_timestamps_edge_types_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM04DFSTimestampsEdgeTypesBengali().render()
