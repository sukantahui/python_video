"""Bengali Graph Mastery Part 03 (4K): Breadth-First Search (BFS) & Unweighted Shortest Path."""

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
    "seg_02_enqueue_rule",
    "seg_03_dup_bug",
    "seg_04_levels_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Graph Mastery Part 3: BFS Traversal!", 0.000, 9.000),
        ("FIFO Queue ব্যবহার করে BFS পুকুরের ঢেউয়ের মতো Graph-কে level-by-level ঘুরে!", 9.000, 18.456),
    ],
    "seg_02_enqueue_rule": [
        ("CRITICAL RULE: Queue-তে Enqueue করার সাথে সাথেই visited[v] = 1 mark করতে হবে!", 0.000, 7.600),
        ("Source A pop -> B ও C marked & queued at Distance = 1 hop!", 7.600, 14.160),
    ],
    "seg_03_dup_bug": [
        ("B pop -> D ও E Enqueue & marked | এরপর C pop হয়ে E দেখলে already visited পায়!", 0.000, 8.200),
        ("আগেই Enqueue-তে mark করায় E দুবার Queue-তে ঢুকে duplicate explosion ঘটায় না!", 8.200, 15.192),
    ],
    "seg_04_levels_complexity": [
        ("D/E থেকে F আবিষ্কৃত হলো Distance = 3 hops! Unweighted Graph-এ প্রথম পথই Shortest!", 0.000, 8.800),
        ("Adj List Time Complexity = O(V + E), Queue Space = O(V)!", 8.800, 16.104),
    ],
    "seg_05_summary_qr": [
        ("Queue + Enqueue-Visited Rule + Unweighted Shortest Path = BFS Mastery!", 0.000, 7.800),
        ("পূর্ণাঙ্গ C Code ও BFS Visualizer পেতে QR Scan বা codernaccotax.co.in দেখুন!", 7.800, 15.168),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// BFS Level-Order & Unweighted Shortest Path", "#82AAFF"),
    ("visited[src] = 1; dist[src] = 0;", "#C3E88D"),
    ("queue[rear++] = src; // Mark ON ENQUEUE!", "#FFD166"),
    ("while (front < rear) {", "#7CE0F7"),
    ("    int u = queue[front++];", "#EAEAF2"),
    ("    for (each neighbor v of u) {", "#7CE0F7"),
    ("        if (!visited[v]) {", "#4ECDC4"),
    ("            visited[v] = 1; // NEVER wait to pop!", "#FF6B6B"),
    ("            dist[v] = dist[u] + 1;", "#C3E88D"),
    ("            queue[rear++] = v;", "#FFD166"),
    ("        }", "#7CE0F7"),
    ("    }", "#7CE0F7"),
    ("} // Time: O(V + E) | Space: O(V)", "#C792EA"),
]

BFS_NODES = {
    "A": (-0.85, 0.00),
    "B": (-0.28, 0.65),
    "C": (-0.28, -0.65),
    "D": (0.35, 0.65),
    "E": (0.35, -0.65),
    "F": (0.88, 0.00),
}

BFS_EDGES = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("B", "E"),
    ("C", "E"),
    ("D", "F"),
    ("E", "F"),
]


class GM03BFSShortestUnweightedBengali(Scene):
    """4K Bengali Graph Mastery Part 03: BFS & Enqueue-Visited Invariant."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_03_bfs", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 03: Breadth-First Search",
            "FIFO Queue Waves, Mark-On-Enqueue & Unweighted Shortest Path",
            "C BFS Queue Implementation",
            "Live BFS Wave & Level Canvas",
            "Queue: [ ] | Order: [ ]",
            "L0: A | Unvisited: B, C, D, E, F",
            "Unweighted BFS explores all k-hop nodes strictly before k+1!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=10.2, row_step=0.32)
        code_hl = RoundedRectangle(width=5.82, height=0.27, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.27, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(BFS_NODES, BFS_EDGES, directed=False, radius=0.25)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 3: Breadth-First Search (FIFO Queue Ripple)", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#C3E88D"), run_time=0.8)
        apply_graph_state(
            self, gm,
            node_states={"A": "active"},
            badges={"A": ("d=0", "#FFD166")},
            run_time=0.6,
        )
        ui["set_mode_vars"]("Queue: [ A ]", "#FFD166", "vis[A]=1 | dist[A]=0 (Root Wave)")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Mark on Enqueue Rule ===
        t0, t_end = ui["start_voice"]("seg_02_enqueue_rule")
        ui["set_status"]("Rule: Mark visited[v] = 1 ON ENQUEUE (A -> B, C)", "#4ECDC4")
        self.play(move_hl(7, "#FF6B6B"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "B": "frontier", "C": "frontier"},
            edge_states={"A-B": "tree", "A-C": "tree"},
            badges={"A": ("d=0", "#34D399"), "B": ("d=1", "#22D3EE"), "C": ("d=1", "#22D3EE")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("Queue: [ B, C ] | Order: A", "#22D3EE", "Both B & C marked visited BEFORE popping!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Prevent Duplicate E ===
        t0, t_end = ui["start_voice"]("seg_03_dup_bug")
        ui["set_status"]("Pop B -> Mark D, E | Pop C -> Skips Already-Visited E!", "#FFD166")
        self.play(move_hl(6, "#4ECDC4"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "B": "done", "C": "active", "D": "frontier", "E": "frontier"},
            edge_states={"A-B": "tree", "A-C": "tree", "B-D": "tree", "B-E": "tree", "C-E": "rejected"},
            badges={"D": ("d=2", "#22D3EE"), "E": ("d=2", "#22D3EE")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Queue: [ D, E ] | Order: A, B, C", "#FFD166", "Edge C-E skipped! Zero duplicates pushed!")
        ui["set_trace"]("If we waited until pop, C would push E a 2nd time!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Level 3 Target F & Complexity ===
        t0, t_end = ui["start_voice"]("seg_04_levels_complexity")
        ui["set_status"]("Pop D -> Discover F (d=3) | Exact Time: O(V + E)", "#34D399")
        self.play(move_hl(12, "#C792EA"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "B": "done", "C": "done", "D": "done", "E": "done", "F": "done"},
            edge_states={"D-F": "tree", "E-F": "rejected"},
            badges={"F": ("d=3!", "#34D399")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("Queue: [ ] | Order: A, B, C, D, E, F", "#34D399", "Shortest Unweighted Hops A -> F = 3 Edges")
        ui["set_trace"]("Each vertex & edge processed once => O(V + E) Time, O(V) Space!", "#34D399")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 03 Summary & Notes QR", "#FFD166")
        self.play(move_hl(2, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 7.8)

        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t2.png",
            "Study BFS Shortest Path Online",
            "BFS Traversal & Enqueue Rule",
            "• Structure: FIFO Queue + visited[]\n"
            "• Rule: Mark visited ON ENQUEUE\n"
            "• Finds min hops (Unweighted only)\n"
            "• Complexity: O(V+E) Time, O(V) Space",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/2",
            "Scan QR or visit codernaccotax.co.in for interactive BFS Studio!",
            fade_out_mobs=[gm["group"], code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "03_bfs_shortest_unweighted_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM03BFSShortestUnweightedBengali().render()
