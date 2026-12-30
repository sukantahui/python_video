"""Bengali DSA Tutorial (4K): Advanced Graph Algorithms (Topological Sort, Kruskal/Prim MST, Dijkstra, Bellman-Ford & Floyd-Warshall)."""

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
from common.excel_common import (
    make_excel_formula_bar,
    make_excel_sheet,
    make_range_box,
    make_syntax_bar,
)

SEGMENT_IDS = [
    "seg_01_topo_sort",
    "seg_02_kruskal_prim",
    "seg_03_dijkstra",
    "seg_04_bellman_floyd",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_topo_sort": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Advanced Graphs — Topo Sort, MST ও Shortest Paths।", 0.000, 12.146),
        ("Kahn's Topological Sort (DAG Only): Indegree=[0,1,1,2] -> Queue [0] -> Relax 1, 2!", 12.146, 27.706),
        ("Topological Order: 0 -> 1 -> 2 -> 3 | Time Complexity = O(V + E)!", 27.706, 42.576),
    ],
    "seg_02_kruskal_prim": [
        ("Minimum Spanning Tree (MST): V vertices-কে V-1 edges দিয়ে Min Cost-এ connect করা!", 0.000, 10.022),
        ("Kruskal O(E log E): Sort edges + DSU Cycle Check | Prim O(E log V): Min-Heap!", 10.022, 24.665),
        ("4 vertices MST: edges (0-2:1), (1-2:2), (2-3:3) => Total Min Cost = 6!", 24.665, 34.728),
    ],
    "seg_03_dijkstra": [
        ("Dijkstra's Algorithm (Weights >= 0): Source 0 -> dist = [0, INF, INF, INF]!", 0.000, 11.267),
        ("Pop (0,0)->dist=[0,4,1,INF] | Pop (1,2)->Relax 2->1 (1+2=3 < 4!) & 2->3 (=4)!", 11.267, 29.170),
        ("Final Shortest Distances: [0, 3, 1, 4] | Time Complexity = O((V+E) log V)!", 29.170, 36.768),
    ],
    "seg_04_bellman_floyd": [
        ("Negative Edge Weight? Bellman-Ford: Relax E edges V-1 times; V-th pass = Neg Cycle!", 0.000, 13.554),
        ("All-Pairs Shortest Path: Floyd-Warshall dp[i][j] = min(dp[i][j], dp[i][k]+dp[k][j]) O(V^3)!", 13.554, 32.712),
    ],
    "seg_05_summary_qr": [
        ("Summary: Topo(DAG), Kruskal/Prim(MST), Dijkstra(>=0), Bellman(<0), Floyd(All-Pairs)!", 0.000, 14.351),
        ("পূর্ণাঙ্গ C কোড ও Graph Visualizer পেতে QR Scan বা codernaccotax.co.in দেখুন!", 14.351, 23.256),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Kahn's Topological Sort (DAG) O(V + E):", "#82AAFF"),
    ("if (!indeg[u]) push(q, u); // Start 0-indegree", "#C3E88D"),
    ("while (q) { u=pop(q); if (--indeg[v]==0) push(v); }", "#7CE0F7"),
    ("// 2. Kruskal MST: Sort + DSU Cycle Check:", "#FFD166"),
    ("sortEdges(E); if (find(u) != find(v)) unite(u, v);", "#C3E88D"),
    ("// Prim MST: Min-Heap crossing edge O(E log V)", "#4ECDC4"),
    ("// 3. Dijkstra SSSP (Weights >= 0) O((V+E)logV):", "#C792EA"),
    ("dist[src] = 0; push(pq, {0, src});", "#C792EA"),
    ("if (d + w < dist[v]) { dist[v]=d+w; push(pq); }", "#82AAFF"),
    ("// 4. Bellman-Ford (Neg Wts & Cycle) O(V * E):", "#FF6B6B"),
    ("for (i=1..V-1) relaxAllEdges(); // V-th=NegCycle", "#FFD166"),
    ("// 5. Floyd-Warshall (All-Pairs DP) O(V^3):", "#4ECDC4"),
    ("for k.. for i.. for j..", "#C3E88D"),
    ("  dp[i][j] = min(dp[i][j], dp[i][k] + dp[k][j]);", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algo", "Graph Type", "Dry-Run Trace", "Key Note", "Time"],
    ["KahnTopo", "DAG Only", "indeg [0,1,1,2]", "Queue=[0]", "O(V + E)"],
    ["Topo Ord", "DAG Acyc", "0 -> 1 -> 2 -> 3", "u before v", "O(V + E)"],
    ["Kruskal", "Undir Wtd", "Sort + DSU Chk", "0-2,1-2,2-3", "O(E logE)"],
    ["Prim MST", "Undir Wtd", "Min-Heap Cross", "Cost = 6!", "O(E logV)"],
    ["Dijkstra", "Wts >= 0", "dist=[0,4,1,INF]", "Pop (1,2)", "O((V+E)lgV)"],
    ["Dijk End", "Relax 2->1", "1+2=3 < 4 -> 3!", "[0,3,1,4]", "O((V+E)lgV)"],
    ["Bellman", "Neg Wts", "V-1 Passes", "Vth=Cycle", "O(V * E)"],
    ["Floyd DP", "All Pairs", "Via k: ik + kj", "3 Loops", "O(V^3)"],
]


class DSAGraphsAdvBengali(Scene):
    """4K Bengali DSA Tutorial: Advanced Graph Algorithms."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "13_dsa_graphs_adv_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graphs Part 2: Topo, MST & Shortest",
            "Kahn Topological Sort, Kruskal/Prim MST, Dijkstra, Bellman-Ford & Floyd",
            "C/C++ Graph Templates & Relax",
            "Graph Dry-Run & Complexity Matrix",
            "1. Kahn's Topological Sort (DAG Only): Indegree Queue",
            "indeg = [0, 1, 1, 2] -> Queue = [0] -> Order: 0, 1, 2, 3",
            "Kahn Topological Sort starts from zero-indegree DAG vertices!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Topo", formula="DAG Indegree Queue => 0, 1, 2, 3"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Topo(V+E) | MST(E log V) | Dijkstra | Bellman | Floyd", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Non-negative SSSP -> Dijkstra O((V+E)logV) | Negative -> Bellman O(VE)\nAll-Pairs -> Floyd O(V^3) | Min Cost Tree -> Kruskal/Prim MST O(ElogV)",
            font="Consolas",
            font_size=6.7,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def sync_step(line_idx: int, col: str, cell_ref: str, formula: str, syntax: str, mode_txt: str, vars_txt: str, trace_txt: str, cells_specs=None, extra_anims=None, run_time: float = 0.45):
            nt = Text(trace_txt, font_size=15.0, color=col).move_to(ui["trace_text"].get_center())
            nb = SurroundingRectangle(nt, color=col, buff=0.13, corner_radius=0.08)
            anims = [
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                Transform(fbar["name_lbl"], Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(fbar["name_box"].get_center())),
                Transform(fbar["formula_lbl"], Text(formula, font="Consolas", font_size=10.0, color=col, weight=BOLD).move_to(fbar["f_anchor"], aligned_edge=LEFT)),
                fbar["outer"].animate.set_stroke(col),
                Transform(sbar["syn_lbl"], Text(syntax, font="Consolas", font_size=6.7, color=col, weight=BOLD).move_to(sbar["s_anchor"], aligned_edge=LEFT)),
                sbar["outer"].animate.set_stroke(col),
                sbar["tag_box"].animate.set_stroke(col),
                Transform(ui["mode_txt"], Text(mode_txt, font_size=13.5, color=col, weight=BOLD).move_to(ui["mode_pill"].get_center())),
                Transform(ui["vars_txt"], Text(vars_txt, font="Consolas", font_size=12.6, color="#EAEAF2").move_to(ui["vars_pill"].get_center())),
                Transform(ui["trace_text"], nt),
                Transform(ui["trace_box"], nb),
            ]
            if cells_specs:
                for addr, val, tc, fc, sc, fsz in cells_specs:
                    rect, txt, pos = cells[addr]
                    nc = Text(val, font="Consolas", font_size=fsz, color=tc, weight=BOLD).move_to(pos).set_z_index(7)
                    anims.append(rect.animate.set_fill(fc, opacity=0.95).set_stroke(sc, width=2.0))
                    anims.append(Transform(txt, nc))
            if extra_anims:
                anims.extend(extra_anims)
            self.play(*anims, run_time=run_time)

        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D", "E"],
            col_widths=[1.04, 1.02, 1.40, 0.98, 0.98],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Kahn Topo Sort (39.541s) ===
        t0, t_end = ui["start_voice"]("seg_01_topo_sort")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 12.146)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#FFD166")
        sync_step(
            2, "#FFD166", "Topo", "0->1, 0->2, 1->3, 2->3 => Order [0, 1, 2, 3]",
            "Kahn's BFS decrements neighbor indegrees -> O(V + E)",
            "1. Topological Order = [0, 1, 2, 3] (O(V + E))",
            "indeg [0,1,1,2] -> pop 0 push 1,2 -> push 3!",
            "Topological Order: 0, 1, 2, 3 | Time = O(V + E)!",
            cells_specs=[((c, 3), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Topo Ord", "DAG Acyc", "0 -> 1 -> 2 -> 3", "u before v", "O(V + E)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: MST Kruskal & Prim (35.693s) ===
        t0, t_end = ui["start_voice"]("seg_02_kruskal_prim")
        ui["set_status"]("MST (V-1 Edges): Kruskal (DSU) & Prim (Min-Heap)", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 4), ("E", 5), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "MST", "Kruskal O(ElogE) + DSU | Prim O(ElogV) Min-Heap",
            "Pick (0-2:1), (1-2:2), (2-3:3) => Total Min Cost = 6",
            "2. MST Minimum Total Weight = 6 (V-1 = 3 Edges)",
            "Edges: 0-2(1) + 1-2(2) + 2-3(3) = Min Cost 6!",
            "MST picks (0-2:1), (1-2:2), (2-3:3) for Min Cost = 6!",
            cells_specs=[((c, 5), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Prim MST", "Undir Wtd", "Min-Heap Cross", "Cost = 6!", "O(E logV)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Dijkstra (37.789s) ===
        t0, t_end = ui["start_voice"]("seg_03_dijkstra")
        ui["set_status"]("Dijkstra Single-Source Shortest Path (Weights >= 0)", "#C792EA")

        b3 = make_range_box(cells, ("A", 6), ("E", 7), color="#C792EA")
        sync_step(
            8, "#C792EA", "Dijk", "Pop (1,2) -> Relax 2->1: 1+2 = 3 < 4! [0,3,1,4]",
            "Min-Heap greedy relaxation gives O((V + E) log V)",
            "3. Dijkstra Relaxed: dist = [0, 3, 1, 4]",
            "Init [0,INF,INF,INF] -> [0,4,1,INF] -> [0,3,1,4]",
            "Relax 2->1: 1+2 = 3 < 4! Final dist = [0, 3, 1, 4]!",
            cells_specs=[((c, 7), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Dijk End", "Relax 2->1", "1+2=3 < 4 -> 3!", "[0,3,1,4]", "O((V+E)lgV)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Bellman-Ford & Floyd-Warshall (33.621s) ===
        t0, t_end = ui["start_voice"]("seg_04_bellman_floyd")
        ui["set_status"]("Negative Weights (Bellman-Ford) & All-Pairs (Floyd)", "#FF6B6B")

        b4 = make_range_box(cells, ("A", 8), ("E", 8), color="#FF6B6B")
        sync_step(
            10, "#FF6B6B", "Bellmn", "Relax E edges V-1 times -> V-th pass = Neg Cycle",
            "Handles negative weights cleanly in O(V * E) time!",
            "4. Bellman-Ford: Neg Weights & Cycle Detect O(VE)",
            "V-1 passes find shortest path; V-th change = cycle!",
            "Negative weights? Bellman-Ford relaxes V-1 passes in O(V*E)!",
            cells_specs=[((c, 8), v, "#FF6B6B", "#3A151B", "#FF6B6B", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Bellman", "Neg Wts", "V-1 Passes", "Vth=Cycle", "O(V * E)"))],
            extra_anims=[Transform(r_box, b4)],
        )

        ui["wait_until"](t0 + 13.554)
        b5 = make_range_box(cells, ("A", 9), ("E", 9), color="#4ECDC4")
        sync_step(
            13, "#4ECDC4", "Floyd", "dp[i][j] = min(dp[i][j], dp[i][k] + dp[k][j])",
            "All-Pairs Shortest Path DP via k in 0..V-1 => O(V^3)",
            "4. Floyd-Warshall: All-Pairs Shortest Path O(V^3)",
            "3 nested loops (k, i, j) -> Matrix All-Pairs DP!",
            "All-Pairs Shortest Path: Floyd-Warshall DP, O(V^3)!",
            cells_specs=[((c, 9), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Floyd DP", "All Pairs", "Via k: ik + kj", "3 Loops", "O(V^3)"))],
            extra_anims=[Transform(r_box, b5)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR (23.902s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Algorithms Summary & Study QR", "#FFD166")

        sync_step(
            1, "#FFD166", "Recap", "Topo | Kruskal/Prim | Dijkstra | Bellman | Floyd",
            "DAG=Topo | >=0=Dijkstra | <0=Bellman | All=Floyd",
            "5. Advanced Graphs Master Cheat Sheet",
            "Pick algorithm by weights, cycle & single/all pairs!",
            "Choose Graph algorithm by weights, cycles & single/all pairs!",
        )

        ui["wait_until"](t0 + 14.351)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_graphs_adv_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR GRAPH ALGOS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Advanced Graph Algorithms", font_size=11.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Kahn Topo Sort (DAG): O(V + E)\n"
            "• Kruskal & Prim MST: O(E log V)\n"
            "• Dijkstra (W >= 0): O((V+E) log V)\n"
            "• Bellman O(VE) & Floyd O(V^3)",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/007_002_mst-and-shortest-path-algorithms/7",
            font="Consolas",
            font_size=4.0,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study MST & Shortest Paths Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
            FadeIn(notes_card),
            FadeIn(qr_bg),
            FadeIn(qr_img),
            FadeIn(qr_cap),
            FadeIn(notes_hdr),
            FadeIn(notes_pts),
            FadeIn(url_pill),
            FadeIn(url_txt),
            run_time=0.80,
        )
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Graph Visualizer!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "13_dsa_graphs_adv_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSAGraphsAdvBengali().render()
