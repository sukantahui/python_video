"""Bengali C Language tutorial (4K): Graph Representations (Matrix vs List), BFS & DFS Traversals + QR."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import warnings
import av
import numpy as np
from manim import *
from digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_terminology",
    "seg_02_representation",
    "seg_03_bfs_intro_visited",
    "seg_04_bfs_trace",
    "seg_05_dfs_trace",
    "seg_06_notes_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_terminology": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.94),
        ("আজ আমরা C প্রোগ্রামিংয়ে Graph ডেটা স্ট্রাকচার,", 1.94, 4.92),
        ("এর রিপ্রেজেন্টেশন এবং BFS ও DFS ট্রাভার্সাল শিখবো।", 4.92, 9.21),
        ("Tree-তে শুধু নিচে যাওয়া যায় ও কোনো cycle থাকে না;", 9.21, 13.81),
        ("কিন্তু Graph-এ যেকোনো নোড যুক্ত ও cycle থাকতে পারে!", 13.81, 19.23),
        ("Graph-এর node-কে বলে Vertex (V), আর লাইনকে Edge (E)।", 19.23, 24.06),
        ("তীরচিহ্ন থাকলে Directed, না থাকলে Undirected Graph!", 24.06, 28.512),
    ],
    "seg_02_representation": [
        ("মেমোরিতে Graph দুভাবে রাখা হয়। ১) Adjacency Matrix—", 0.00, 4.86),
        ("যা একটি V x V সাইজের 2D array (যুক্ত হলে 1, নাহলে 0)।", 4.86, 11.42),
        ("এখানে Edge lookup O(1) হলেও Space লাগে O(V^2)—", 11.42, 16.54),
        ("তাই Sparse Graph-এ মেমরি নষ্ট হয়!", 16.54, 19.06),
        ("২) Adjacency List—প্রতিটি vertex-এর প্রতিবেশীর linked list,", 19.06, 25.22),
        ("যার Space মাত্র O(V + E)! C কোডে struct দিয়ে বানানো হয়।", 25.22, 32.400),
    ],
    "seg_03_bfs_intro_visited": [
        ("এবার Graph traversal-এর নিয়ম দেখুন।", 0.00, 2.23),
        ("Graph-এ cycle থাকায় বারবার ঘুরে অসীম loop হতে পারে!", 2.23, 7.31),
        ("তাই visited[] array রাখা জরুরি—ঢুকলেই visited = 1 করি।", 7.31, 13.52),
        ("প্রথমে BFS: FIFO Queue ব্যবহার করে লেভেল ধরে ছড়ায়,", 13.52, 19.35),
        ("এবং unweighted graph-এ shortest path খুঁজে দেয়!", 19.35, 24.456),
    ],
    "seg_04_bfs_trace": [
        ("0 থেকে শুরু করে BFS ট্রেস দেখুন!", 0.00, 3.52),
        ("প্রথমে 0-এর visited=1 করে Queue-তে দিলাম।", 3.52, 6.81),
        ("0 বেরিয়ে print হলো, আর প্রতিবেশী 1 ও 2 Queue-তে বসলো।", 6.81, 13.25),
        ("এরপর 1 print হলো; 0 visited, তাই 3 ও 4 Queue-তে গেল!", 13.25, 20.19),
        ("তারপর 2 বেরোলো—0 ও 4 আগেই visited বলে কিছু ঢুকবে না।", 20.19, 25.20),
        ("শেষে 3 ও 4 বেরিয়ে BFS উত্তর হলো: 0, 1, 2, 3, 4!", 25.20, 31.032),
    ],
    "seg_05_dfs_trace": [
        ("এবার DFS—Recursion Stack ব্যবহার করে একদম গভীরে যায়!", 0.00, 7.20),
        ("0 থেকে শুরু: 0 print হয়ে ঢুকলো 1-এ।", 7.20, 10.96),
        ("1 print হয়ে 0 visited থাকায় ঢুকলো 3-এ, তারপর 4-এ।", 10.96, 16.09),
        ("4 থেকে 1 ও 3 visited, তাই অবশিষ্ট 2-এ গেল!", 16.09, 20.34),
        ("2 থেকে 0 ও 4 visited বলে backtrack করে ফিরে আসে!", 20.34, 24.76),
        ("ফলে DFS উত্তর হলো: 0, 1, 3, 4, 2!", 24.76, 31.320),
    ],
    "seg_06_notes_qr": [
        ("তাহলে List ভিত্তিক Graph-এ BFS ও DFS-এর Time O(V + E),", 0.00, 6.70),
        ("আর visited ও Queue/Stack-এর জন্য Space O(V)।", 6.70, 11.83),
        ("C-তে memory leak এড়াতে শেষে প্রতিটি node free করা জরুরি।", 11.83, 16.09),
        ("সম্পূর্ণ C কোড, Topological Sort ও প্রশ্নের জন্য", 16.09, 19.34),
        ("QR কোড স্ক্যান করুন বা ওয়েবসাইট লিংক ভিজিট করুন। ধন্যবাদ!", 19.34, 25.464),
    ],
}

REP_C_LINES: list[tuple[str, str]] = [
    ("typedef struct AdjListNode {", "#82AAFF"),
    ("    int dest;", "#7CE0F7"),
    ("    struct AdjListNode* next;", "#7CE0F7"),
    ("} AdjListNode;", "#82AAFF"),
    ("", "#E2E8F0"),
    ("typedef struct Graph {", "#82AAFF"),
    ("    int V;", "#FFD166"),
    ("    AdjListNode** adjLists;", "#FFD166"),
    ("} Graph;", "#82AAFF"),
    ("", "#E2E8F0"),
    ("void addEdge(Graph* g, int u, int v) {", "#82AAFF"),
    ("    AdjListNode* n = createNode(v);", "#E2E8F0"),
    ("    n->next = g->adjLists[u];", "#C3E88D"),
    ("    g->adjLists[u] = n;", "#C3E88D"),
    ("    // Also add (v -> u) if Undirected", "#6B7C9E"),
    ("}", "#82AAFF"),
]

BFS_C_LINES: list[tuple[str, str]] = [
    ("void BFS(Graph* g, int start) {", "#82AAFF"),
    ("    bool* vis = calloc(g->V, sizeof(bool));", "#7CE0F7"),
    ("    int q[50], f = 0, r = 0;", "#7CE0F7"),
    ("    vis[start] = true; q[r++] = start;", "#C3E88D"),
    ("    while (f < r) {", "#C792EA"),
    ("        int u = q[f++];", "#FFD166"),
    ("        printf(\"%d \", u);", "#C3E88D"),
    ("        AdjListNode* p = g->adjLists[u];", "#E2E8F0"),
    ("        while (p != NULL) {", "#C792EA"),
    ("            int v = p->dest;", "#E2E8F0"),
    ("            if (!vis[v]) {", "#4ECDC4"),
    ("                vis[v] = true; q[r++] = v;", "#4ECDC4"),
    ("            }", "#4ECDC4"),
    ("            p = p->next;", "#E2E8F0"),
    ("        }", "#C792EA"),
    ("    }", "#C792EA"),
    ("    free(vis);", "#FF6B6B"),
    ("}", "#82AAFF"),
]

DFS_C_LINES: list[tuple[str, str]] = [
    ("void DFSRec(Graph* g, int u, bool vis[]) {", "#82AAFF"),
    ("    vis[u] = true;", "#4ECDC4"),
    ("    printf(\"%d \", u);", "#C3E88D"),
    ("    AdjListNode* p = g->adjLists[u];", "#E2E8F0"),
    ("    while (p != NULL) {", "#C792EA"),
    ("        int v = p->dest;", "#E2E8F0"),
    ("        if (!vis[v])", "#FFD166"),
    ("            DFSRec(g, v, vis); // Go deep!", "#FFD166"),
    ("        p = p->next;", "#E2E8F0"),
    ("    }", "#C792EA"),
    ("}", "#82AAFF"),
    ("", "#E2E8F0"),
    ("void DFS(Graph* g, int start) {", "#82AAFF"),
    ("    bool* vis = calloc(g->V, sizeof(bool));", "#7CE0F7"),
    ("    DFSRec(g, start, vis);", "#C3E88D"),
    ("    free(vis);", "#FF6B6B"),
    ("}", "#82AAFF"),
]

NODE_R = 0.24
GRAPH_POS: dict[int, np.ndarray] = {
    0: np.array([RIGHT_X, 1.82, 0.0]),
    1: np.array([RIGHT_X - 1.55, 1.18, 0.0]),
    2: np.array([RIGHT_X + 1.55, 1.18, 0.0]),
    3: np.array([RIGHT_X - 1.55, 0.42, 0.0]),
    4: np.array([RIGHT_X + 1.55, 0.42, 0.0]),
}
GRAPH_EDGES = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4), (3, 4)]


def make_graph_edge(u: int, v: int, col: str = "#3E5485", width: float = 2.4) -> Line:
    """Create edge connecting circle boundaries of vertex u and v."""
    p1, p2 = GRAPH_POS[u], GRAPH_POS[v]
    vec = p2 - p1
    unit = vec / np.linalg.norm(vec)
    return Line(p1 + unit * NODE_R, p2 - unit * NODE_R, color=col, stroke_width=width).set_z_index(2)


def make_vertex_node(idx: int, col: str = "#58C4DD") -> VGroup:
    """Create a dark circular Graph vertex badge."""
    pos = GRAPH_POS[idx]
    circ = Circle(radius=NODE_R, fill_color="#111D38", fill_opacity=0.98, stroke_color=col, stroke_width=2.4).move_to(pos)
    lbl = Text(str(idx), font="Consolas", font_size=15.0, color="#FFFFFF", weight=BOLD).move_to(pos)
    return VGroup(circ, lbl).set_z_index(5)


def make_visited_strip(center_x: float, y: float) -> tuple[VGroup, list[RoundedRectangle], list[Text]]:
    """Build live visited[0..4] array indicator boxes."""
    lbl = Text("visited[]:", font="Consolas", font_size=10.5, color="#4ECDC4", weight=BOLD).move_to(
        np.array([center_x - 2.30, y, 0.0])
    )
    boxes: list[RoundedRectangle] = []
    vals: list[Text] = []
    grp = VGroup(lbl)
    start_x = center_x - 1.15
    for i in range(5):
        bx = RoundedRectangle(
            width=0.64, height=0.34, corner_radius=0.06, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#324370", stroke_width=1.4
        ).move_to(np.array([start_x + i * 0.82, y, 0.0]))
        vt = Text(f"{i}:0", font="Consolas", font_size=11.0, color="#6B7C9E", weight=BOLD).move_to(bx.get_center())
        boxes.append(bx)
        vals.append(vt)
        grp.add(bx, vt)
    return grp.set_z_index(4), boxes, vals


class GraphCBengali(Scene):
    """4K Bengali C tutorial on Graph Representations (Matrix vs List), BFS & DFS Traversals."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "18_graph_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph in C: Representation, BFS & DFS",
            "Vertices, Edges, Adjacency Matrix vs List, Visited[] & Traversals",
            "graph_rep.c — Adjacency List Node & Graph Struct",
            "Tree vs Graph  &  Directed vs Undirected Graph",
            "Vertices (V) = Nodes   |   Edges (E) = Connections",
            "Tree: No Cycles, 1 Root   |   Graph: Cycles Allowed, Any Connection",
            "A Graph generalizes Trees — nodes can connect freely and form cycles!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel ---
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "G = (V, E)  |  Matrix: O(V^2)  |  List + BFS/DFS: O(V + E)",
            font="Consolas",
            font_size=8.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        rep_mobs, rep_ys = make_aligned_code_block(
            REP_C_LINES, LEFT_X, 1.48, row_step=0.20, font_size=8.4, left_pad=2.88, show_line_numbers=True
        )
        bfs_mobs, bfs_ys = make_aligned_code_block(
            BFS_C_LINES, LEFT_X, 1.50, row_step=0.182, font_size=8.1, left_pad=2.90, show_line_numbers=True
        )
        dfs_mobs, dfs_ys = make_aligned_code_block(
            DFS_C_LINES, LEFT_X, 1.48, row_step=0.192, font_size=8.2, left_pad=2.90, show_line_numbers=True
        )

        code_hl = RoundedRectangle(
            width=5.92, height=0.19, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, rep_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Adjacency List: Space O(V + E)  vs  Matrix: O(V^2)\nBFS (Queue) & DFS (Stack): Time O(V + E), Space O(V)",
            font="Consolas",
            font_size=8.7,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl_line(ys: list[float], idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, ys[idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.26,
            )

        def set_right_hdr(text: str, col: str = "#9FB3E8") -> None:
            self.play(
                Transform(
                    ui["right_hdr_lbl"],
                    Text(text, font_size=14, color=col, weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2),
                ),
                run_time=0.35,
            )

        # --- Right Graph Core Objects ---
        edge_lines = VGroup(*[make_graph_edge(u, v) for u, v in GRAPH_EDGES])
        v_nodes: dict[int, VGroup] = {i: make_vertex_node(i) for i in range(5)}
        graph_grp = VGroup(edge_lines, *v_nodes.values())

        # Intro Badges for Stage 1
        cycle_note = RoundedRectangle(
            width=2.60, height=0.36, corner_radius=0.07, fill_color="#111A2E", fill_opacity=0.95, stroke_color="#FFD166", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.14, 0.0]))
        cycle_txt = Text("Cycle: 0-1-4-2-0 & 1-3-4-1", font="Consolas", font_size=9.2, color="#FFD166", weight=BOLD).move_to(cycle_note.get_center())

        dir_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.08, fill_color="#0F172A", fill_opacity=0.95, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.58, 0.0]))
        dir_txt = Text(
            "Undirected: u --- v (2-way)   |   Directed: u --> v (1-way)",
            font="Consolas",
            font_size=9.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(dir_pill.get_center())
        intro_notes = VGroup(cycle_note, cycle_txt, dir_pill, dir_txt)

        # === SEGMENT 1: Intro & Terminology ===
        t0, t_end = ui["start_voice"]("seg_01_terminology")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, rep_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], graph_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(Create(code_hl), FadeIn(cycle_note), FadeIn(cycle_txt), run_time=0.7)
        ui["wait_until"](t0 + 19.0)
        self.play(FadeIn(dir_pill), FadeIn(dir_txt), run_time=0.7)
        ui["wait_until"](t_end)

        # --- Stage 2: Adjacency Matrix vs Adjacency List ---
        mat_card = RoundedRectangle(width=2.84, height=2.30, corner_radius=0.10, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#FF6B6B", stroke_width=1.6).move_to(
            np.array([RIGHT_X - 1.64, 0.72, 0.0])
        )
        mat_hdr = Text("1. Matrix O(V^2)", font="Consolas", font_size=10.5, color="#FF6B6B", weight=BOLD).move_to(np.array([RIGHT_X - 1.64, 1.64, 0.0]))
        mat_body = Text(
            "    0  1  2  3  4\n"
            "0 [ 0  1  1  0  0 ]\n"
            "1 [ 1  0  0  1  1 ]\n"
            "2 [ 1  0  0  0  1 ]\n"
            "3 [ 0  1  0  0  1 ]\n"
            "4 [ 0  1  1  1  0 ]\n"
            "Lookup O(1) | Wastes RAM!",
            font="Consolas",
            font_size=8.6,
            color="#EAEAF2",
            line_spacing=1.22,
        ).move_to(np.array([RIGHT_X - 1.64, 0.62, 0.0]))

        list_card = RoundedRectangle(width=3.24, height=2.30, corner_radius=0.10, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.6).move_to(
            np.array([RIGHT_X + 1.54, 0.72, 0.0])
        )
        list_hdr = Text("2. Adj List O(V + E)", font="Consolas", font_size=10.5, color="#C3E88D", weight=BOLD).move_to(np.array([RIGHT_X + 1.54, 1.64, 0.0]))
        list_body = Text(
            "[0] -> 1 -> 2 -> NULL\n"
            "[1] -> 0 -> 3 -> 4 -> NULL\n"
            "[2] -> 0 -> 4 -> NULL\n"
            "[3] -> 1 -> 4 -> NULL\n"
            "[4] -> 1 -> 2 -> 3 -> NULL\n\n"
            "Optimal for Sparse Graphs!",
            font="Consolas",
            font_size=8.4,
            color="#C3E88D",
            line_spacing=1.20,
        ).move_to(np.array([RIGHT_X + 1.54, 0.62, 0.0]))
        rep_grp = VGroup(mat_card, mat_hdr, mat_body, list_card, list_hdr, list_body)

        # === SEGMENT 2: Adjacency Matrix vs List ===
        t0, t_end = ui["start_voice"]("seg_02_representation")
        ui["set_status"]("Graph Memory: Adjacency Matrix O(V^2) vs Adj List O(V+E)", "#FFD166")
        self.play(FadeOut(graph_grp), FadeOut(intro_notes), run_time=0.45)
        set_right_hdr("Memory Representations: Matrix vs Linked List", "#FFD166")
        self.play(FadeIn(mat_card), FadeIn(mat_hdr), FadeIn(mat_body), run_time=0.75)
        ui["set_mode_vars"]("Adjacency Matrix: V x V 2D Array -> Fast lookup, O(V^2) RAM", "#FF6B6B", "Sparse graphs (few edges) waste huge memory on zeros!")
        ui["wait_until"](t0 + 18.8)
        self.play(FadeIn(list_card), FadeIn(list_hdr), FadeIn(list_body), run_time=0.8)
        hl_line(rep_ys, 7, "#C3E88D")
        ui["set_mode_vars"]("Adjacency List: Array of Linked Lists -> Only O(V + E) RAM!", "#C3E88D", "C struct: AdjListNode* adjLists[V]  (Best for Sparse!)")
        ui["set_trace"]("Adjacency List stores ONLY existing edges -> O(V + E) space!", "#C3E88D")
        ui["wait_until"](t_end)

        # --- Stage 3..5: Graph + Visited[] + Queue/Output ---
        vis_grp, vis_boxes, vis_vals = make_visited_strip(RIGHT_X, -0.08)
        aux_pill = RoundedRectangle(width=6.04, height=0.38, corner_radius=0.08, fill_color="#111D38", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.4).move_to(
            np.array([RIGHT_X, -0.54, 0.0])
        )
        aux_txt = Text("BFS Queue: [   ]   |   Output: (empty)", font="Consolas", font_size=10.2, color="#7CE0F7", weight=BOLD).move_to(aux_pill.get_center())
        visit_ring = Circle(radius=NODE_R + 0.07, stroke_color="#FFD166", stroke_width=3.6, fill_opacity=0.0).move_to(GRAPH_POS[0]).set_z_index(12)

        def set_aux(s: str, col: str = "#7CE0F7") -> None:
            nt = Text(s, font="Consolas", font_size=10.2, color=col, weight=BOLD).move_to(aux_pill.get_center())
            self.play(Transform(aux_txt, nt), aux_pill.animate.set_stroke(col), run_time=0.28)

        def mark_visited(u: int, col: str = "#C3E88D", code_ys: list[float] = bfs_ys, ln: int = 3) -> None:
            bx = vis_boxes[u]
            vt = vis_vals[u]
            self.play(
                visit_ring.animate.move_to(GRAPH_POS[u]).set_stroke(col),
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[ln], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                v_nodes[u][0].animate.set_fill(col, opacity=0.28).set_stroke(col, width=3.0),
                bx.animate.set_fill(col, opacity=0.22).set_stroke(col, width=2.2),
                Transform(vt, Text(f"{u}:1", font="Consolas", font_size=11.0, color="#FFFFFF", weight=BOLD).move_to(bx.get_center())),
                run_time=0.45,
            )

        def reset_graph_and_vis() -> None:
            anims = [
                v_nodes[i][0].animate.set_fill("#111D38", opacity=0.98).set_stroke("#58C4DD", width=2.4)
                for i in range(5)
            ]
            for i, (bx, vt) in enumerate(zip(vis_boxes, vis_vals)):
                anims.append(bx.animate.set_fill("#0F172A", opacity=0.96).set_stroke("#324370", width=1.4))
                anims.append(Transform(vt, Text(f"{i}:0", font="Consolas", font_size=11.0, color="#6B7C9E", weight=BOLD).move_to(bx.get_center())))
            self.play(*anims, run_time=0.45)

        # === SEGMENT 3: Visited[] & BFS Intro ===
        t0, t_end = ui["start_voice"]("seg_03_bfs_intro_visited")
        ui["set_status"]("Traversals: Why visited[] Matters & BFS Intro (Queue)", "#4ECDC4")
        self.play(
            FadeOut(rep_grp),
            FadeOut(rep_mobs),
            Transform(ui["left_hdr_lbl"], Text("bfs.c — Breadth-First Search (Queue)", font_size=14, color="#4ECDC4", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeIn(bfs_mobs),
            code_hl.animate.stretch_to_fit_height(0.18).move_to(np.array([LEFT_X, bfs_ys[1], 0.0])).set_stroke("#4ECDC4").set_fill("#4ECDC4", opacity=0.18),
            run_time=0.55,
        )
        set_right_hdr("BFS Traversal (FIFO Queue + visited[])", "#4ECDC4")
        self.play(FadeIn(graph_grp), FadeIn(vis_grp), FadeIn(aux_pill), FadeIn(aux_txt), Create(visit_ring), run_time=0.7)
        ui["set_mode_vars"]("Cycle Protection: visited[v] = 1 avoids infinite loops!", "#FF6B6B", "visited[0..4] = [0, 0, 0, 0, 0]")
        ui["set_trace"]("Mark visited[u]=1 as soon as u is discovered!", "#4ECDC4")
        ui["wait_until"](t0 + 13.4)
        self.play(Circumscribe(aux_pill, color="#4ECDC4"), run_time=0.9)
        ui["set_mode_vars"]("BFS uses FIFO Queue -> Level-by-Level & Shortest Path!", "#4ECDC4", "Start at 0 -> Level 1 {1, 2} -> Level 2 {3, 4}")
        ui["wait_until"](t_end)

        # === SEGMENT 4: BFS Live Trace (0 -> 1 -> 2 -> 3 -> 4) ===
        t0, t_end = ui["start_voice"]("seg_04_bfs_trace")
        ui["set_status"]("BFS Live Trace from Vertex 0: Level by Level", "#C3E88D")

        # Enqueue 0
        ui["wait_until"](t0 + 3.4)
        mark_visited(0, "#7CE0F7", bfs_ys, 3)
        set_aux("BFS Queue: [ 0 ]   |   Output: (empty)", "#7CE0F7")

        # Dequeue 0 -> print 0, enqueue 1 & 2
        ui["wait_until"](t0 + 6.7)
        hl_line(bfs_ys, 6, "#C3E88D")
        mark_visited(1, "#4ECDC4", bfs_ys, 11)
        mark_visited(2, "#4ECDC4", bfs_ys, 11)
        set_aux("BFS Queue: [ 1, 2 ]   |   Output: 0", "#C3E88D")
        ui["set_mode_vars"]("Dequeued 0 -> printed 0, enqueued unvisited 1 & 2", "#C3E88D", "visited: [1, 1, 1, 0, 0]   |   Queue: [1, 2]")

        # Dequeue 1 -> print 1; 0 visited, enqueue 3 & 4
        ui["wait_until"](t0 + 13.1)
        hl_line(bfs_ys, 6, "#C3E88D")
        mark_visited(3, "#C3E88D", bfs_ys, 11)
        mark_visited(4, "#C3E88D", bfs_ys, 11)
        set_aux("BFS Queue: [ 2, 3, 4 ]   |   Output: 0  1", "#C3E88D")
        ui["set_mode_vars"]("Dequeued 1 -> 0 visited! Enqueued new 3 & 4", "#C3E88D", "visited: [1, 1, 1, 1, 1]   |   Queue: [2, 3, 4]")

        # Dequeue 2 -> neighbors 0, 4 already visited!
        ui["wait_until"](t0 + 20.0)
        self.play(visit_ring.animate.move_to(GRAPH_POS[2]).set_stroke("#FFD166"), hl_line(bfs_ys, 10, "#FFD166") if False else code_hl.animate.move_to(np.array([LEFT_X, bfs_ys[10], 0.0])), run_time=0.4)
        set_aux("BFS Queue: [ 3, 4 ]   |   Output: 0  1  2", "#FFD166")
        ui["set_trace"]("Vertex 2 neighbors (0, 4) already visited -> skipped!", "#FFD166")

        # Dequeue 3 & 4 -> Final BFS Output: 0 1 2 3 4
        ui["wait_until"](t0 + 25.0)
        self.play(visit_ring.animate.move_to(GRAPH_POS[3]).set_stroke("#C3E88D"), run_time=0.35)
        self.play(visit_ring.animate.move_to(GRAPH_POS[4]).set_stroke("#C3E88D"), run_time=0.35)
        set_aux("BFS Queue: [ empty ]   |   Output: 0  1  2  3  4", "#C3E88D")
        ui["set_mode_vars"]("BFS Complete! Output: 0, 1, 2, 3, 4", "#C3E88D", "Visited all 5 vertices level-by-level via Queue!")
        ui["set_trace"]("BFS Result: 0  1  2  3  4  (Shortest unweighted levels!)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: DFS Live Trace (0 -> 1 -> 3 -> 4 -> 2) ===
        t0, t_end = ui["start_voice"]("seg_05_dfs_trace")
        reset_graph_and_vis()
        ui["set_status"]("DFS Live Trace from Vertex 0: Go Deep & Backtrack", "#C792EA")
        self.play(
            FadeOut(bfs_mobs),
            Transform(ui["left_hdr_lbl"], Text("dfs.c — Depth-First Search (Recursion)", font_size=14, color="#C792EA", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeIn(dfs_mobs),
            code_hl.animate.stretch_to_fit_height(0.19).move_to(np.array([LEFT_X, dfs_ys[0], 0.0])).set_stroke("#C792EA").set_fill("#C792EA", opacity=0.18),
            run_time=0.55,
        )
        set_right_hdr("DFS Traversal (Recursion Stack + Backtrack)", "#C792EA")
        set_aux("DFS Stack: [ ]   |   Output: (empty)", "#C792EA")
        ui["set_mode_vars"]("DFS explores as deep as possible before backtracking!", "#C792EA", "Recursion Stack tracks active path")
        ui["set_trace"]("DFS Recursion / Stack -> Go Deep then Backtrack!", "#C792EA")

        # 0 -> 1
        ui["wait_until"](t0 + 7.1)
        mark_visited(0, "#C792EA", dfs_ys, 2)
        mark_visited(1, "#C792EA", dfs_ys, 7)
        set_aux("DFS Stack: [ 0, 1 ]   |   Output: 0  1", "#C792EA")

        # 1 -> 3 -> 4
        ui["wait_until"](t0 + 10.8)
        mark_visited(3, "#C792EA", dfs_ys, 7)
        mark_visited(4, "#C792EA", dfs_ys, 7)
        set_aux("DFS Stack: [ 0, 1, 3, 4 ]   |   Output: 0  1  3  4", "#C792EA")
        ui["set_mode_vars"]("Went deep: 0 -> 1 -> 3 -> 4!", "#C792EA", "At 4: neighbors 1 & 3 visited -> visit 2 next!")

        # 4 -> 2
        ui["wait_until"](t0 + 16.0)
        mark_visited(2, "#FFD166", dfs_ys, 7)
        set_aux("DFS Stack: [ 0,1,3,4,2 ]   |   Output: 0  1  3  4  2", "#FFD166")

        # Backtrack 2 -> 4 -> 3 -> 1 -> 0
        ui["wait_until"](t0 + 20.2)
        self.play(visit_ring.animate.move_to(GRAPH_POS[0]).set_stroke("#C3E88D"), run_time=0.8)
        set_aux("DFS Done (Backtracked!)   |   Output: 0  1  3  4  2", "#C3E88D")
        ui["set_mode_vars"]("DFS Complete! Output: 0, 1, 3, 4, 2", "#C3E88D", "Compare: BFS = [0,1,2,3,4]  |  DFS = [0,1,3,4,2]")
        ui["set_trace"]("DFS Result: 0  1  3  4  2  (Backtracks when dead-end!)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 6: Complexity, Memory Cleanup & QR Reference ===
        t0, t_end = ui["start_voice"]("seg_06_notes_qr")
        ui["set_status"]("Complexity O(V + E) & Full Website Notes + QR", "#7CE0F7")
        set_right_hdr("Study Complete C Code, Kahn's Sort & Quiz Online", "#7CE0F7")

        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(3)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(5)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_graph_notes.png")).set_z_index(6)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR GRAPH NOTES", font="Consolas", font_size=8.4, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(5)

        notes_hdr = Text("DSA in C: Graphs, BFS, DFS & Topo", font_size=14.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(5)
        notes_pts = Text(
            "• Adjacency Matrix vs List in C\n"
            "• BFS, DFS & Kahn Topological Sort\n"
            "• freeGraph() Memory Leak Prevention\n"
            "• Time O(V + E)  |  Space O(V)",
            font="Consolas",
            font_size=8.6,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(5)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(5)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/007_001_graph-representations-and-traversals/0",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(6)

        self.play(
            FadeOut(VGroup(graph_grp, visit_ring, vis_grp, aux_pill, aux_txt, code_hl)),
            FadeIn(notes_card),
            FadeIn(qr_bg),
            FadeIn(qr_img),
            FadeIn(qr_cap),
            FadeIn(notes_hdr),
            FadeIn(notes_pts),
            FadeIn(url_pill),
            FadeIn(url_txt),
            run_time=1.0,
        )
        ui["set_mode_vars"]("Adjacency List BFS & DFS: Time O(V + E), Space O(V)", "#C3E88D", "Always free() all AdjListNodes, adjLists[], visited[], queue[]")
        ui["set_trace"]("Scan QR or visit link above for full C code & 25+ MCQs!", "#FFD166")
        ui["wait_until"](t0 + 16.0)
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.2)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "18_graph_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        GraphCBengali().render()
