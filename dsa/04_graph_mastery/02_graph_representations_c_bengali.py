"""Bengali Graph Mastery Part 02 (4K): Graph Memory Representations in C (Matrix, List, Edge List)."""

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
    GRAPH_CANVAS_X,
    apply_graph_state,
    build_graph_mobjects,
    make_grid_mobject,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_adj_matrix",
    "seg_03_adj_list",
    "seg_04_edge_list",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Graph Mastery Part 2: C-তে Graph Memory Representation!", 0.000, 8.600),
        ("4 vertex-এর Graph store করার 3 পদ্ধতি: Adjacency Matrix, Adjacency List ও Edge List!", 8.600, 16.968),
    ],
    "seg_02_adj_matrix": [
        ("Adjacency Matrix: V x V 2D Array! Edge থাকলে 1, না থাকলে 0 | Edge check O(1)!", 0.000, 10.200),
        ("Space লাগে O(V^2) — Sparse Graph-এ (V=10k -> 400MB!) প্রচুর memory নষ্ট হয়!", 10.200, 19.440),
    ],
    "seg_03_adj_list": [
        ("Adjacency List: প্রতিটি vertex-এর Linked List-এ শুধু actual neighbors থাকে!", 0.000, 9.800),
        ("Space মাত্র O(V + E) — তাই BFS, DFS ও Dijkstra-র জন্য Fastest ও Best Choice!", 9.800, 18.912),
    ],
    "seg_04_edge_list": [
        ("Edge List: struct Edge {u, v, w}-এর flat array! Space মাত্র O(E)!", 0.000, 8.600),
        ("সব edge weight-এ sort করার দরকার হলে Kruskal ও Bellman-Ford-এ এটিই Best!", 8.600, 16.344),
    ],
    "seg_05_summary_qr": [
        ("Dense -> Matrix | BFS/DFS/Dijkstra -> Adj List | Kruskal/Bellman -> Edge List!", 0.000, 8.200),
        ("পূর্ণাঙ্গ C Code ও Visual Lab পেতে QR Scan বা codernaccotax.co.in দেখুন!", 8.200, 15.408),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Adjacency Matrix: O(1) check, O(V^2) space", "#82AAFF"),
    ("int adjMat[V][V] = {0}; adjMat[u][v] = 1;", "#FFD166"),
    ("// 2. Adjacency List Node: O(V + E) space", "#4ECDC4"),
    ("typedef struct Node {", "#C3E88D"),
    ("    int dest, weight; struct Node *next;", "#C3E88D"),
    ("} Node;  Node *head[V]; // Array of lists", "#C3E88D"),
    ("// 3. Add Edge u -> v to Adj List: O(1)", "#7CE0F7"),
    ("n->dest = v; n->next = head[u]; head[u] = n;", "#7CE0F7"),
    ("// 4. Edge List Struct: O(E) space", "#C792EA"),
    ("typedef struct { int u, v, w; } Edge;", "#C792EA"),
    ("Edge edges[E]; // Sort directly with qsort()!", "#FFD166"),
    ("// Pick Adj List for BFS/DFS/Dijkstra!", "#34D399"),
]

SMALL_GRAPH_NODES = {
    "0": (-0.62, 0.56),
    "1": (0.62, 0.56),
    "2": (-0.62, -0.35),
    "3": (0.62, -0.35),
}


def make_list_diagram() -> VGroup:
    """Build clean Adjacency List memory rows on the right side of the canvas."""
    rows = [
        ("head[0]", "[1(5)] -> [2(3)] -> NULL", "#22D3EE"),
        ("head[1]", "[0(5)] -> [3(2)] -> NULL", "#34D399"),
        ("head[2]", "[0(3)] -> [3(4)] -> NULL", "#FFD166"),
        ("head[3]", "[1(2)] -> [2(4)] -> NULL", "#C792EA"),
    ]
    grp = VGroup()
    for i, (hdr, chain, col) in enumerate(rows):
        y = 1.48 - i * 0.52
        b1 = RoundedRectangle(width=1.08, height=0.38, corner_radius=0.06, fill_color="#111D38", fill_opacity=0.96, stroke_color=col, stroke_width=1.6).move_to(np.array([RIGHT_X + 0.20, y, 0.0]))
        t1 = Text(hdr, font="Consolas", font_size=10.0, color=col, weight=BOLD).move_to(b1.get_center())
        b2 = RoundedRectangle(width=2.55, height=0.38, corner_radius=0.06, fill_color="#090D18", fill_opacity=0.96, stroke_color="#3B4F82", stroke_width=1.3).move_to(np.array([RIGHT_X + 2.08, y, 0.0]))
        t2 = Text(chain, font="Consolas", font_size=9.2, color="#EAEAF2").move_to(b2.get_center())
        grp.add(b1, t1, b2, t2)
    return grp


def make_edge_list_diagram() -> VGroup:
    """Build flat Edge List struct array visualization."""
    rows = [
        ("Idx", "u", "v", "w", "#9FB3E8", "#172445"),
        ("[0]", "0", "1", "5", "#22D3EE", "#0F162A"),
        ("[1]", "0", "2", "3", "#34D399", "#0F162A"),
        ("[2]", "1", "3", "2", "#FFD166", "#0F162A"),
        ("[3]", "2", "3", "4", "#C792EA", "#0F162A"),
    ]
    grp = VGroup()
    xs = [RIGHT_X + 0.10, RIGHT_X + 0.90, RIGHT_X + 1.70, RIGHT_X + 2.50]
    for r, (c0, c1, c2, c3, fg, bgc) in enumerate(rows):
        y = 1.62 - r * 0.44
        bg = RoundedRectangle(width=3.20, height=0.36, corner_radius=0.06, fill_color=bgc, fill_opacity=0.96, stroke_color=fg if r > 0 else "#3B4F82", stroke_width=1.3).move_to(np.array([RIGHT_X + 1.30, y, 0.0]))
        grp.add(bg)
        for x, val in zip(xs, (c0, c1, c2, c3)):
            grp.add(Text(val, font="Consolas", font_size=11.0, color=fg if val == c0 else "#F8FAFC", weight=BOLD).move_to(np.array([x, y, 0.0])))
    return grp


class GM02RepresentationsCBengali(Scene):
    """4K Bengali Graph Mastery Part 02: Graph Memory Representations in C."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_02_representations", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 02: Memory Representations",
            "Adjacency Matrix O(V^2), List O(V+E) & Edge List O(E)",
            "C Data Structures",
            "Live Graph -> Memory Layout",
            "Mode: Weighted Graph G=(4, 4)",
            "Compare Matrix vs List vs Edge List",
            "Exact same 4-node graph stored in 3 C memory layouts!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.78, font_size=10.5, row_step=0.35)
        code_hl = RoundedRectangle(width=5.82, height=0.29, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.29, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        # Compact Graph placed cleanly on left side of Right Pane so memory structure sits side-by-side!
        left_sub_nodes = {
            "0": (-0.98, 0.48),
            "1": (-0.42, 0.48),
            "2": (-0.98, -0.35),
            "3": (-0.42, -0.35),
        }
        edges_spec = [("0", "1", "5"), ("0", "2", "3"), ("1", "3", "2"), ("2", "3", "4")]

        # === SEGMENT 1: Introduce Graph + 3 Representations ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("How C Stores Connections for V=4 Vertices, E=4 Edges", "#7CE0F7")
        gm_full = build_graph_mobjects(SMALL_GRAPH_NODES, edges_spec, directed=False, radius=0.26)
        self.play(FadeIn(gm_full["group"]), run_time=0.8)
        apply_graph_state(
            self, gm_full,
            node_states={"0": "active", "1": "frontier", "2": "frontier", "3": "done"},
            edge_states={"0-1": "active", "0-2": "relaxed", "1-3": "tree", "2-3": "relaxed"},
            run_time=0.7,
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Adjacency Matrix (Graph Left-Half + Matrix Right-Half) ===
        t0, t_end = ui["start_voice"]("seg_02_adj_matrix")
        ui["set_status"]("Method 1: Adjacency Matrix int adj[V][V]", "#FFD166")
        gm = build_graph_mobjects(left_sub_nodes, edges_spec, directed=False, radius=0.22)
        mat_data = [
            ["M", "0", "1", "2", "3"],
            ["0", "0", "5", "3", "0"],
            ["1", "5", "0", "0", "2"],
            ["2", "3", "0", "0", "4"],
            ["3", "0", "2", "4", "0"],
        ]
        mat_colors = {
            (0, c): ("#172445", "#3B4F82") for c in range(5)
        } | {(r, 0): ("#172445", "#3B4F82") for r in range(5)} | {
            (1, 2): ("#451A03", "#FBBF24"), (2, 1): ("#451A03", "#FBBF24"),
            (1, 3): ("#083344", "#22D3EE"), (3, 1): ("#083344", "#22D3EE"),
            (2, 4): ("#064E3B", "#34D399"), (4, 2): ("#064E3B", "#34D399"),
            (3, 4): ("#083344", "#22D3EE"), (4, 3): ("#083344", "#22D3EE"),
        }
        mat_grp, _ = make_grid_mobject(mat_data, cell_colors=mat_colors, cell_size=0.45, center=np.array([RIGHT_X + 1.48, 0.72, 0.0]))
        self.play(FadeOut(gm_full["group"]), FadeIn(gm["group"]), FadeIn(mat_grp), move_hl(1, "#FFD166"), run_time=0.8)
        ui["set_mode_vars"]("Adjacency Matrix: 4x4 = 16 Cells", "#FFD166", "Lookup adj[u][v]: O(1) | Neighbor scan: O(V)")
        ui["set_trace"]("Fast O(1) edge check, but O(V^2) space wastes RAM on sparse graphs!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Adjacency List ===
        t0, t_end = ui["start_voice"]("seg_03_adj_list")
        ui["set_status"]("Method 2: Adjacency List (head[V] Linked Lists)", "#4ECDC4")
        list_grp = make_list_diagram()
        self.play(FadeOut(mat_grp), FadeIn(list_grp), move_hl(5, "#4ECDC4"), run_time=0.7)
        apply_graph_state(
            self, gm,
            node_states={"0": "frontier", "1": "done", "2": "active", "3": "teamB"},
            edge_states={"0-1": "relaxed", "0-2": "relaxed", "1-3": "tree", "2-3": "active"},
            run_time=0.5,
        )
        ui["set_mode_vars"]("Adjacency List: O(V + E) Space!", "#4ECDC4", "Zero wasted empty slots | Scan = O(deg(u))")
        ui["set_trace"]("Best representation for BFS, DFS, Topological Sort & Dijkstra!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Edge List ===
        t0, t_end = ui["start_voice"]("seg_04_edge_list")
        ui["set_status"]("Method 3: Edge List Struct Array (u, v, weight)", "#C792EA")
        elist_grp = make_edge_list_diagram()
        self.play(FadeOut(list_grp), FadeIn(elist_grp), move_hl(9, "#C792EA"), run_time=0.7)
        ui["set_mode_vars"]("Edge List: Exact Size = E = 4 Structs", "#C792EA", "Sort easily with qsort() for Kruskal MST!")
        ui["set_trace"]("Compact O(E) array — standard choice for Kruskal & Bellman-Ford!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 02 Summary & Notes QR", "#FFD166")
        self.play(move_hl(11, "#34D399"), run_time=0.4)
        ui["wait_until"](t0 + 8.2)

        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t1.png",
            "Study C Graph Representations Online",
            "Matrix vs List vs Edge List",
            "• Adj Matrix: O(V^2) space, O(1) lookup\n"
            "• Adj List: O(V+E) space, BFS/DFS/Dijk\n"
            "• Edge List: O(E) space, Kruskal/Bellman\n"
            "• Sparse graphs MUST use Adj List!",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/1",
            "Scan QR or visit codernaccotax.co.in for interactive Matrix/List C Code!",
            fade_out_mobs=[gm["group"], elist_grp, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "02_graph_representations_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM02RepresentationsCBengali().render()
