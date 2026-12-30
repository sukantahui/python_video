"""Bengali Graph Mastery Part 03 (4K): Complete Step-by-Step BFS & Unweighted Shortest Path."""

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
    NODE_STYLES,
    apply_graph_state,
    build_graph_mobjects,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro_concept",
    "seg_02_init_src",
    "seg_03_pop_a",
    "seg_04_pop_b",
    "seg_05_pop_c_why_mark_enqueue",
    "seg_06_pop_def_finish",
    "seg_07_shortest_path_proof",
    "seg_08_complexity_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_concept": [
        ("Coder & AccoTax-এ স্বাগতম! আজ সহজ করে ধাপে ধাপে শিখবো Graph Mastery Part 3: BFS Traversal!", 0.000, 11.400),
        ("পুকুরের ঢেউয়ের মতো Source থেকে 1-hop, 2-hop, 3-hop Level-by-Level খোঁজে FIFO Queue দিয়ে!", 11.400, 32.256),
    ],
    "seg_02_init_src": [
        ("Step 1 (Init): visited[]=0, dist[]=INF, parent[]=-1 | সব vertex unvisited!", 0.000, 11.800),
        ("Source A: visited[A]=1, dist[A]=0 করে Queue-তে Push করলাম -> Queue: [ A ]!", 11.800, 24.696),
    ],
    "seg_03_pop_a": [
        ("Step 2: Front থেকে A Pop -> Order: [ A ]! এবার A-এর neighbors B ও C দেখি।", 0.000, 16.500),
        ("B: vis=1, dist=0+1=1, par=A, Enqueue | C: vis=1, dist=1, par=A, Enqueue -> Queue: [ B, C ]!", 16.500, 35.424),
    ],
    "seg_04_pop_b": [
        ("Step 3: B Pop -> Order: [ A, B ] | B-এর neighbor A already visited -> Skip!", 0.000, 15.200),
        ("D: vis=1, dist=1+1=2, par=B | E: vis=1, dist=2, par=B -> Queue: [ C, D, E ]!", 15.200, 35.424),
    ],
    "seg_05_pop_c_why_mark_enqueue": [
        ("Step 4: C Pop -> Order: [ A, B, C ]! C দেখে A (visited) এবং E (already vis=1 -> Skip!).", 0.000, 22.000),
        ("কেন Enqueue-তে mark? নাহলে Pop-এর আগে C আবার E-কে ঢুকিয়ে Duplicate Explosion ঘটাতো!", 22.000, 38.472),
    ],
    "seg_06_pop_def_finish": [
        ("Step 5: D Pop -> Order: [A,B,C,D] | Neighbor F: vis=1, dist=3, par=D, Queue: [E, F].", 0.000, 15.800),
        ("Step 6 & 7: E Pop (সব neighbor visited), তারপর F Pop -> Queue: [ ], Order: A B C D E F!", 15.800, 36.888),
    ],
    "seg_07_shortest_path_proof": [
        ("Level-order Queue হওয়ায় Unweighted Graph-এ প্রথম পৌঁছানোই Shortest Hop Path!", 0.000, 16.200),
        ("Parent Backtrack (F <- D <- B <- A): Shortest Path A -> B -> D -> F = ঠিক 3 Hops!", 16.200, 30.096),
    ],
    "seg_08_complexity_qr": [
        ("Complexity: প্রতি Vertex একবার Queue-তে (V), প্রতি Edge <= 2 বার (2E) => Time O(V+E), Space O(V)!", 0.000, 21.800),
        ("সম্পূর্ণ C Code ও Interactive BFS Lab পেতে QR Scan বা codernaccotax.co.in দেখুন!", 21.800, 32.760),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// BFS Level-Order & Shortest Path (Unweighted)", "#82AAFF"),
    ("for(i=0;i<V;i++){ vis[i]=0; dist[i]=-1; par[i]=-1; }", "#9FB3E8"),
    ("vis[src] = 1; dist[src] = 0;       // Init Source", "#C3E88D"),
    ("queue[rear++] = src;               // Enqueue Source", "#FFD166"),
    ("while (front < rear) {             // FIFO Loop", "#7CE0F7"),
    ("    int u = queue[front++];        // Pop Front", "#EAEAF2"),
    ("    for (each neighbor v of u) {", "#7CE0F7"),
    ("        if (!vis[v]) {", "#4ECDC4"),
    ("            vis[v] = 1;            // Mark ON ENQUEUE!", "#FF6B6B"),
    ("            dist[v] = dist[u] + 1; // Wave + 1 hop", "#C3E88D"),
    ("            par[v] = u;            // Track parent", "#7CE0F7"),
    ("            queue[rear++] = v;     // Push to Rear", "#FFD166"),
    ("        }", "#7CE0F7"),
    ("    }", "#7CE0F7"),
    ("} // Time: O(V + E) | Space: O(V)", "#C792EA"),
]

# Right-pane absolute coordinates calibrated to fit graph + queue + state table cleanly
ABS_NODES = {
    "A": (1.45, 1.33),
    "B": (2.78, 1.74),
    "C": (2.78, 0.92),
    "D": (4.38, 1.74),
    "E": (4.38, 0.92),
    "F": (5.72, 1.33),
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

VERTICES = ["A", "B", "C", "D", "E", "F"]


def build_abs_graph(edges_spec: list[tuple[str, str]], radius: float = 0.21) -> dict:
    """Build BFS graph in upper half of right panel leaving room for Queue & State Table."""
    from common.graph_common import make_edge_mobject, make_node_mobject

    pos_map = {nid: np.array([x, y, 0.0]) for nid, (x, y) in ABS_NODES.items()}
    label_map = {nid: nid for nid in ABS_NODES}
    node_mobs = {nid: make_node_mobject(nid, pos_map[nid], state="idle", radius=radius) for nid in ABS_NODES}
    edge_mobs = {}
    edge_meta = {}
    root = VGroup()
    for u, v in edges_spec:
        eid = f"{u}-{v}"
        mob = make_edge_mobject(pos_map[u], pos_map[v], directed=False, radius=radius)
        edge_mobs[eid] = mob
        edge_meta[eid] = {"u": u, "v": v, "weight": None, "curve": 0.0, "directed": False, "radius": radius}
        root.add(mob)
    for nid in ABS_NODES:
        root.add(node_mobs[nid])
    return {
        "group": root,
        "pos": pos_map,
        "labels": label_map,
        "nodes": node_mobs,
        "edges": edge_mobs,
        "edge_meta": edge_meta,
        "badges": {},
        "radius": radius,
    }


def make_queue_order_strip(q_hist: list[str], front_idx: int, o_str: str) -> VGroup:
    """Render a graphical FIFO Queue array with Front/Rear pointers alongside Traversal Order."""
    grp = VGroup()
    grp.add(Text("Queue", font="Consolas", font_size=9.5, color="#22D3EE", weight=BOLD).move_to(np.array([0.72, 0.34, 0.0])))
    slot_xs = [1.30, 1.74, 2.18, 2.62, 3.06, 3.50]
    rear_idx = len(q_hist)

    for i, x in enumerate(slot_xs):
        if i < front_idx and i < rear_idx:
            # Already dequeued slot
            fill_c, stroke_c, txt_c, val = ("#0F172A", "#334155", "#64748B", q_hist[i])
        elif front_idx <= i < rear_idx:
            # Currently active inside FIFO Queue
            fill_c, stroke_c, txt_c, val = ("#083344", "#22D3EE", "#ECFEFF", q_hist[i])
        else:
            # Empty unused slot
            fill_c, stroke_c, txt_c, val = ("#090D18", "#253358", "#334155", "-")

        cell = RoundedRectangle(
            width=0.38,
            height=0.30,
            corner_radius=0.06,
            fill_color=fill_c,
            fill_opacity=0.96,
            stroke_color=stroke_c,
            stroke_width=1.6 if (front_idx <= i < rear_idx) else 1.1,
        ).move_to(np.array([x, 0.34, 0.0]))
        lbl = Text(val, font="Consolas", font_size=10.5, color=txt_c, weight=BOLD).move_to(cell.get_center())
        grp.add(cell, lbl)

    ptr_xs = slot_xs + [3.92]
    fx = ptr_xs[min(front_idx, 6)]
    rx = ptr_xs[min(rear_idx, 6)]
    if front_idx == rear_idx:
        grp.add(Text("F=R (Empty)" if front_idx > 0 else "F=R", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(np.array([min(fx, 3.60), 0.10, 0.0])))
    else:
        grp.add(Text("F^", font="Consolas", font_size=8.8, color="#FFD166", weight=BOLD).move_to(np.array([fx, 0.10, 0.0])))
        grp.add(Text("R^", font="Consolas", font_size=8.8, color="#34D399", weight=BOLD).move_to(np.array([rx, 0.10, 0.0])))

    ob = RoundedRectangle(width=2.66, height=0.32, corner_radius=0.07, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#34D399", stroke_width=1.5).move_to(np.array([5.50, 0.34, 0.0]))
    ot = Text(f"Order: {o_str}", font="Consolas", font_size=10.2, color="#34D399", weight=BOLD).move_to(ob.get_center())
    grp.add(ob, ot)
    return grp.set_z_index(8)


def make_state_table(vis: dict[str, str], dist: dict[str, str], par: dict[str, str]) -> VGroup:
    """Build live Vertex/vis/dist/parent teacher whiteboard table inside y in [-0.79, -0.05]."""
    rows = [
        ("Array", VERTICES, "#9FB3E8", "#172445"),
        ("vis[]", [vis[k] for k in VERTICES], "#7CE0F7", "#0B1325"),
        ("dist[]", [dist[k] for k in VERTICES], "#FFD166", "#0B1325"),
        ("par[]", [par[k] for k in VERTICES], "#C792EA", "#0B1325"),
    ]
    grp = VGroup()
    xs = [1.20, 2.08, 2.92, 3.76, 4.60, 5.44, 6.28]
    ys = [-0.14, -0.33, -0.52, -0.71]
    for r_idx, ((lbl, vals, col, bgc), y) in enumerate(zip(rows, ys)):
        bg = RoundedRectangle(
            width=6.36,
            height=0.175,
            corner_radius=0.04,
            fill_color=bgc,
            fill_opacity=0.95,
            stroke_color="#253358" if r_idx > 0 else "#3B4F82",
            stroke_width=1.0,
        ).move_to(np.array([RIGHT_X, y, 0.0]))
        grp.add(bg)
        grp.add(Text(lbl, font="Consolas", font_size=9.5, color=col, weight=BOLD).move_to(np.array([xs[0], y, 0.0])).set_z_index(2))
        for x, val in zip(xs[1:], vals):
            vcol = col
            if r_idx == 1:
                vcol = "#34D399" if val == "1" else "#64748B"
            elif r_idx == 2 and val == "INF":
                vcol = "#64748B"
            elif r_idx == 3 and val == "-1":
                vcol = "#64748B"
            grp.add(Text(val, font="Consolas", font_size=9.5, color=vcol, weight=BOLD).move_to(np.array([x, y, 0.0])).set_z_index(2))
    return grp.set_z_index(8)


class GM03BFSShortestUnweightedBengali(Scene):
    """4K Bengali Graph Mastery Part 03: Detailed Teacher-Grade BFS & Shortest Path."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_03_bfs", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 03: Breadth-First Search",
            "Step-by-Step Teacher Trace: Queue, Visited-on-Enqueue & Shortest Path",
            "C Complete BFS With Parent[]",
            "Live BFS Wave, Queue & Array Trace",
            "Step 0: Initialize vis=0, dist=INF, par=-1",
            "Queue: FIFO | Level-by-Level Ripple",
            "Every vertex and edge step traced like a classroom whiteboard!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.84, font_size=9.2, row_step=0.285)
        code_hl = RoundedRectangle(width=5.82, height=0.24, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.24, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_abs_graph(BFS_EDGES, radius=0.19)
        vis = {k: "0" for k in VERTICES}
        dist = {k: "INF" for k in VERTICES}
        par = {k: "-1" for k in VERTICES}
        q_hist: list[str] = []
        strip = make_queue_order_strip(q_hist, 0, "[ ]")
        tbl = make_state_table(vis, dist, par)

        def update_board(front_idx: int, o_str: str, rt: float = 0.45):
            nonlocal strip, tbl
            new_strip = make_queue_order_strip(q_hist, front_idx, o_str)
            new_tbl = make_state_table(vis, dist, par)
            self.play(Transform(strip, new_strip), Transform(tbl, new_tbl), run_time=rt)

        # === SEGMENT 1: Intro & Pond Ripple Analogy ===
        t0, t_end = ui["start_voice"]("seg_01_intro_concept")
        ui["set_status"]("Part 3: BFS — Level-by-Level Pond Ripple via FIFO Queue", "#7CE0F7")
        self.play(FadeIn(gm["group"]), FadeIn(strip), FadeIn(tbl), move_hl(0, "#82AAFF"), run_time=0.9)
        ui["wait_until"](t0 + 13.5)
        apply_graph_state(
            self, gm,
            node_states={"A": "active", "B": "frontier", "C": "frontier"},
            badges={"A": ("L0", "#FFD166"), "B": ("L1", "#22D3EE"), "C": ("L1", "#22D3EE"), "D": ("L2", "#A78BFA"), "E": ("L2", "#A78BFA"), "F": ("L3", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Wave Levels: L0={A} -> L1={B,C} -> L2={D,E} -> L3={F}", "#7CE0F7", "FIFO Queue ensures Level k finishes before k+1!")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Step 1 Initialize & Enqueue Source A ===
        t0, t_end = ui["start_voice"]("seg_02_init_src")
        ui["set_status"]("Step 1: Initialize Arrays -> Mark & Enqueue Source A", "#C3E88D")
        self.play(move_hl(1, "#9FB3E8"), run_time=0.4)
        apply_graph_state(
            self, gm,
            node_states={k: "idle" for k in VERTICES},
            badges={k: ("d=-1", "#64748B") for k in VERTICES},
            run_time=0.5,
        )
        ui["wait_until"](t0 + 11.8)
        vis["A"] = "1"; dist["A"] = "0"; par["A"] = "-"
        q_hist.append("A")
        self.play(move_hl(3, "#FFD166"), run_time=0.4)
        apply_graph_state(self, gm, node_states={"A": "frontier"}, badges={"A": ("d=0", "#22D3EE")}, run_time=0.5)
        update_board(0, "[ ]")
        ui["set_mode_vars"]("Source A Ready: vis[A]=1, dist[A]=0, par[A]=-", "#C3E88D", "Queue Front -> [ A ] <- Rear")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Step 2 Pop A, Discover B and C ===
        t0, t_end = ui["start_voice"]("seg_03_pop_a")
        ui["set_status"]("Step 2: Pop A -> Inspect Neighbors B & C -> Enqueue Both", "#22D3EE")
        self.play(move_hl(5, "#EAEAF2"), run_time=0.4)
        apply_graph_state(self, gm, node_states={"A": "active"}, run_time=0.4)
        update_board(1, "[ A ]")
        ui["set_mode_vars"]("Popped u = A | Checking neighbors: B, C", "#FFD166", "Order so far: [ A ]")

        ui["wait_until"](t0 + 14.5)
        vis["B"] = "1"; dist["B"] = "1"; par["B"] = "A"
        q_hist.append("B")
        self.play(move_hl(8, "#FF6B6B"), run_time=0.35)
        apply_graph_state(
            self, gm,
            node_states={"B": "frontier"},
            edge_states={"A-B": "tree"},
            badges={"B": ("d=1", "#22D3EE")},
            run_time=0.5,
        )
        update_board(1, "[ A ]")

        ui["wait_until"](t0 + 25.0)
        vis["C"] = "1"; dist["C"] = "1"; par["C"] = "A"
        q_hist.append("C")
        self.play(move_hl(11, "#FFD166"), run_time=0.35)
        apply_graph_state(
            self, gm,
            node_states={"A": "done", "C": "frontier"},
            edge_states={"A-C": "tree"},
            badges={"A": ("d=0", "#34D399"), "C": ("d=1", "#22D3EE")},
            run_time=0.5,
        )
        update_board(1, "[ A ]")
        ui["set_mode_vars"]("A Done! Neighbors B & C marked ON ENQUEUE", "#22D3EE", "Queue: [ B, C ] | Order: [ A ]")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Step 3 Pop B, Skip A, Discover D and E ===
        t0, t_end = ui["start_voice"]("seg_04_pop_b")
        ui["set_status"]("Step 3: Pop B -> Skip A (visited) -> Enqueue D & E", "#FFD166")
        self.play(move_hl(5, "#EAEAF2"), run_time=0.35)
        apply_graph_state(self, gm, node_states={"B": "active"}, run_time=0.4)
        update_board(2, "[ A, B ]")

        ui["wait_until"](t0 + 11.5)
        ui["set_trace"]("B checks neighbor A: vis[A]==1 already -> SKIP A!", "#9FB3E8")

        ui["wait_until"](t0 + 15.2)
        vis["D"] = "1"; dist["D"] = "2"; par["D"] = "B"
        q_hist.append("D")
        self.play(move_hl(9, "#C3E88D"), run_time=0.35)
        apply_graph_state(
            self, gm,
            node_states={"D": "frontier"},
            edge_states={"B-D": "tree"},
            badges={"D": ("d=2", "#22D3EE")},
            run_time=0.5,
        )
        update_board(2, "[ A, B ]")

        ui["wait_until"](t0 + 24.5)
        vis["E"] = "1"; dist["E"] = "2"; par["E"] = "B"
        q_hist.append("E")
        self.play(move_hl(8, "#FF6B6B"), run_time=0.35)
        apply_graph_state(
            self, gm,
            node_states={"B": "done", "E": "frontier"},
            edge_states={"B-E": "tree"},
            badges={"B": ("d=1", "#34D399"), "E": ("d=2", "#22D3EE")},
            run_time=0.5,
        )
        update_board(2, "[ A, B ]")
        ui["set_mode_vars"]("B Done! D & E marked vis=1, dist=2, par=B", "#FFD166", "Queue: [ C, D, E ] | Order: [ A, B ]")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Step 4 Pop C -> Why Mark on Enqueue Prevents Duplicate E ===
        t0, t_end = ui["start_voice"]("seg_05_pop_c_why_mark_enqueue")
        ui["set_status"]("Step 4: Pop C -> Why Marking ON ENQUEUE Saves Us!", "#FF6B6B")
        self.play(move_hl(7, "#4ECDC4"), run_time=0.4)
        apply_graph_state(self, gm, node_states={"C": "active"}, run_time=0.4)
        update_board(3, "[ A, B, C ]")

        ui["wait_until"](t0 + 13.0)
        apply_graph_state(
            self, gm,
            node_states={"C": "done"},
            edge_states={"C-E": "rejected"},
            badges={"C": ("d=1", "#34D399"), "E": ("vis=1!", "#FB7185")},
            run_time=0.6,
        )
        ui["set_mode_vars"]("C sees vis[E]==1 (set by B!) -> SKIP E cleanly!", "#FF6B6B", "Queue stays [ D, E ] (NO duplicate E!)")
        ui["set_trace"]("TRAP: Marking on POP lets C enqueue E a 2nd time -> Queue explosion!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 6: Step 5 Pop D (-> F), Step 6 Pop E, Step 7 Pop F ===
        t0, t_end = ui["start_voice"]("seg_06_pop_def_finish")
        ui["set_status"]("Steps 5-7: Pop D (Enqueue F) -> Pop E -> Pop F (Done!)", "#34D399")
        # Step 5: Pop D -> Discover F
        self.play(move_hl(9, "#C3E88D"), run_time=0.35)
        apply_graph_state(self, gm, node_states={"D": "active"}, run_time=0.35)
        vis["F"] = "1"; dist["F"] = "3"; par["F"] = "D"
        q_hist.append("F")
        apply_graph_state(
            self, gm,
            node_states={"D": "done", "F": "frontier"},
            edge_states={"D-F": "tree"},
            badges={"D": ("d=2", "#34D399"), "E": ("d=2", "#22D3EE"), "F": ("d=3", "#22D3EE")},
            run_time=0.5,
        )
        update_board(4, "A,B,C,D")
        ui["set_mode_vars"]("Pop D -> Enqueue F (dist=3, par=D)", "#34D399", "Queue: [ E, F ] | Order: A, B, C, D")

        # Step 6: Pop E (all neighbors visited)
        ui["wait_until"](t0 + 15.8)
        apply_graph_state(
            self, gm,
            node_states={"E": "done"},
            edge_states={"E-F": "rejected"},
            badges={"E": ("d=2", "#34D399")},
            run_time=0.5,
        )
        update_board(5, "A,B,C,D,E")
        ui["set_mode_vars"]("Pop E -> Neighbors B, C, F Already Visited", "#7CE0F7", "Queue: [ F ] | Order: A, B, C, D, E")

        # Step 7: Pop F (Queue Empty!)
        ui["wait_until"](t0 + 27.2)
        apply_graph_state(self, gm, node_states={"F": "done"}, badges={"F": ("d=3!", "#34D399")}, run_time=0.5)
        update_board(6, "A,B,C,D,E,F")
        ui["set_mode_vars"]("BFS Complete! Queue Empty [ ]", "#34D399", "Final Order: A, B, C, D, E, F")
        ui["wait_until"](t_end)

        # === SEGMENT 7: Why BFS Guarantees Shortest Path & Parent Backtrack ===
        t0, t_end = ui["start_voice"]("seg_07_shortest_path_proof")
        ui["set_status"]("Shortest Path Proof & Parent[] Backtrack: F <- D <- B <- A", "#FFD166")
        self.play(move_hl(10, "#7CE0F7"), run_time=0.4)
        ui["wait_until"](t0 + 16.0)
        apply_graph_state(
            self, gm,
            node_states={"A": "active", "B": "active", "C": "idle", "D": "active", "E": "idle", "F": "active"},
            edge_states={"A-B": "active", "B-D": "active", "D-F": "active", "A-C": "rejected", "B-E": "rejected", "C-E": "rejected", "E-F": "rejected"},
            badges={"A": ("0", "#FFD166"), "B": ("1<-A", "#FFD166"), "D": ("2<-B", "#FFD166"), "F": ("3<-D", "#FFD166")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Shortest Path A -> B -> D -> F (3 Hops!)", "#FFD166", "Follow par[]: F(D) -> D(B) -> B(A) -> A(-)")
        ui["set_trace"]("Unweighted BFS discovers every vertex at minimum hop distance first!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 8: Complexity O(V+E) & Summary QR ===
        t0, t_end = ui["start_voice"]("seg_08_complexity_qr")
        ui["set_status"]("BFS Time O(V + E), Space O(V) & Notes QR", "#C792EA")
        self.play(move_hl(14, "#C792EA"), run_time=0.4)
        ui["set_mode_vars"]("Time: O(V + E) | Space: O(V)", "#C792EA", "Each vertex queued 1x (V), each edge checked <=2x (2E)")
        ui["wait_until"](t0 + 21.8)

        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t2.png",
            "Study BFS Shortest Path Online",
            "BFS Teacher Summary",
            "• Structure: FIFO Queue + vis, dist, par\n"
            "• Rule: Mark vis[v]=1 ON ENQUEUE\n"
            "• Trace: F <- D <- B <- A = 3 Hops\n"
            "• Complexity: O(V+E) Time, O(V) Space",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/2",
            "Scan QR or visit codernaccotax.co.in for interactive BFS Studio!",
            fade_out_mobs=[gm["group"], strip, tbl, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "03_bfs_shortest_unweighted_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM03BFSShortestUnweightedBengali().render()
