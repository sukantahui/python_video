"""Bengali DSA Tutorial (4K): Strongly Connected Components (Kosaraju & Tarjan) and Network Max Flow (Edmonds-Karp)."""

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
    "seg_01_scc_kosaraju",
    "seg_02_tarjan_scc",
    "seg_03_maxflow_ford",
    "seg_04_mincut_example",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_scc_kosaraju": [
        ("Coder & AccoTax-এ স্বাগতম! Final Chapter: SCC (Kosaraju/Tarjan) ও Max Flow!", 0.000, 23.303),
        ("Kosaraju 2-DFS: Finish Stack on G -> DFS on G^T => {0,1,2}, {3}, {4} (3 SCCs)!", 23.303, 39.144),
    ],
    "seg_02_tarjan_scc": [
        ("Tarjan's Single-DFS SCC: Track disc[u] & low[u] (no transpose graph needed)!", 0.000, 15.198),
        ("When low[u] == disc[u], pop stack up to u => Complete SCC | Time O(V + E)!", 15.198, 27.312),
    ],
    "seg_03_maxflow_ford": [
        ("Max Flow (Edmonds-Karp): BFS finds augmenting path S->T in Residual Graph!", 0.000, 14.789),
        ("Send bottleneck f: forward -= f, reverse += f (allows cancel/reroute) O(VE^2)!", 14.789, 30.240),
    ],
    "seg_04_mincut_example": [
        ("Trace: S->A(10), S->B(5), A->B(15), A->T(5), B->T(10) | S-A-T=5, S-B-T=5!", 0.000, 23.818),
        ("S-A-B-T=+5 => Total Max Flow = 5+5+5 = 15 == Min S-T Cut (10 + 5 = 15)!", 23.818, 36.264),
    ],
    "seg_05_summary_qr": [
        ("অভিনন্দন! 18-chapter DSA Course সম্পন্ন! Kosaraju/Tarjan O(V+E), MaxFlow=MinCut!", 0.000, 13.164),
        ("সব 18 Chapters-এর Code & Notes পেতে QR Scan বা codernaccotax.co.in দেখুন!", 13.164, 22.800),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Kosaraju SCC (2-DFS on G & G^T) O(V + E):", "#82AAFF"),
    ("dfs1(u) -> push finish stack | dfs2(u) on G^T!", "#C3E88D"),
    ("// 5 nodes => {0,1,2}, {3}, {4} => 3 SCCs!", "#7CE0F7"),
    ("// 2. Tarjan Single-Pass SCC (disc / low):", "#FFD166"),
    ("disc[u] = low[u] = ++tm; push(st, u);", "#C3E88D"),
    ("low[u] = min(low[u], tree? low[v] : disc[v]);", "#4ECDC4"),
    ("if (low[u] == disc[u]) popUntil(st, u); // SCC!", "#82AAFF"),
    ("// 3. Edmonds-Karp Max Flow (BFS Residual):", "#C792EA"),
    ("while (f = bfsAugment(S, T, parent)) {", "#C792EA"),
    ("  maxFlow += f; // Time O(V * E^2)", "#FFD166"),
    ("  cap[u][v] -= f; // Forward capacity down", "#FF6B6B"),
    ("  cap[v][u] += f; // Reverse edge allows reroute", "#C3E88D"),
    ("}", "#4ECDC4"),
    ("// Max-Flow (5+5+5=15) == Min S-T Cut (10+5=15)!", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algo", "Core Trick", "Dry-Run Trace", "Result", "Time"],
    ["Kosaraju", "Stack + G^T", "{0,1,2},{3},{4}", "3 SCCs", "O(V + E)"],
    ["Tarjan", "disc & low", "No G^T needed!", "low==disc", "O(V + E)"],
    ["Residual", "fwd-=f, rev+=f", "Cancel/Reroute", "Augment", "O(E)"],
    ["EdmKarp", "BFS S -> T", "Bottleneck f", "Shortest", "O(V*E^2)"],
    ["Path 1", "S -> A -> T", "min(10, 5) = 5", "Flow = 5", "Trace"],
    ["Path 2", "S -> B -> T", "min(5, 10) = 5", "Flow=10", "Trace"],
    ["Path 3", "S->A->B->T", "min(5,15,5)=5", "Max = 15", "Saturated"],
    ["Theorem", "Max == MinCut", "Cut S-A(10)+B(5)", "15 == 15", "Capstone"],
]


class DSASccMaxflowBengali(Scene):
    """4K Bengali DSA Tutorial: SCC (Kosaraju & Tarjan) & Network Max Flow."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "18_dsa_scc_maxflow_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "SCC (Kosaraju/Tarjan) & Max Flow",
            "Directed Graph SCCs, Residual Graph Augmenting Paths & Min-Cut",
            "C/C++ SCC & Residual Flow Code",
            "SCC Components & Flow Trace Matrix",
            "1. Kosaraju 2-DFS SCC: Finish Stack + Transpose G^T",
            "5 Vertices: Cycle {0,1,2}, {3}, {4} => 3 SCCs in O(V+E)",
            "Kosaraju finds all SCCs cleanly in 2 DFS passes (O(V+E))!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="SCC", formula="FinishStack + G^T => {0,1,2}, {3}, {4}"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Kosaraju/Tarjan O(V+E) | Edmonds-Karp O(VE^2) | Max=MinCut", color="#C3E88D"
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
            "Kosaraju (2-DFS G & G^T) vs Tarjan (1-DFS disc == low) => Both O(V+E)\nEdmonds-Karp BFS Residual (fwd-=f, rev+=f) => Max Flow 15 == Min Cut 15!",
            font="Consolas",
            font_size=6.6,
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
            col_widths=[1.00, 1.18, 1.38, 0.92, 0.94],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Kosaraju SCC (41.489s) ===
        t0, t_end = ui["start_voice"]("seg_01_scc_kosaraju")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 23.303)
        r_box = make_range_box(cells, ("A", 2), ("E", 2), color="#C3E88D")
        sync_step(
            2, "#C3E88D", "Kosa", "SCCs Found: {0, 1, 2}, {3}, {4} => 3 SCCs!",
            "Finish time stack on G -> Pop & DFS on G^T => O(V + E)",
            "1. Kosaraju Result: 3 SCCs ({0,1,2}, {3}, {4})",
            "Transpose G^T traps each SCC inside its sink component!",
            "Finish stack + Transpose Graph G^T => 3 SCCs (O(V+E))!",
            cells_specs=[((c, 2), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Kosaraju", "Stack + G^T", "{0,1,2},{3},{4}", "3 SCCs", "O(V + E)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Tarjan Single-Pass SCC (28.071s) ===
        t0, t_end = ui["start_voice"]("seg_02_tarjan_scc")
        ui["set_status"]("Tarjan Single-Pass SCC (disc & low) O(V + E)", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 3), ("E", 3), color="#7CE0F7")
        sync_step(
            6, "#7CE0F7", "Tarjan", "low[u] == disc[u] => Pop stack up to u (1 DFS!)",
            "No transpose graph G^T required -> Single pass O(V + E)",
            "2. Tarjan SCC: low[u] == disc[u] Head Detection",
            "Track discovery time & earliest back-edge ancestor low[u]",
            "Tarjan pops SCC head whenever low[u] == disc[u] in 1 DFS!",
            cells_specs=[((c, 3), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Tarjan", "disc & low", "No G^T needed!", "low==disc", "O(V + E)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Edmonds-Karp Max Flow (31.080s) ===
        t0, t_end = ui["start_voice"]("seg_03_maxflow_ford")
        ui["set_status"]("Ford-Fulkerson / Edmonds-Karp Residual Graph Flow", "#C792EA")

        b3 = make_range_box(cells, ("A", 4), ("E", 5), color="#C792EA")
        sync_step(
            11, "#C792EA", "Resid", "cap[u][v] -= f (fwd), cap[v][u] += f (reverse!)",
            "Reverse residual edge allows flow cancel & reroute! O(VE^2)",
            "3. Edmonds-Karp BFS & Residual Rerouting",
            "Find shortest augmenting path S->T in Residual Graph!",
            "Forward -= f & Reverse += f lets Residual Graph reroute flow!",
            cells_specs=[((c, 4), v, "#C792EA", "#231538", "#C792EA", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Residual", "fwd-=f, rev+=f", "Cancel/Reroute", "Augment", "O(E)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Max-Flow Min-Cut Trace (37.271s) ===
        t0, t_end = ui["start_voice"]("seg_04_mincut_example")
        ui["set_status"]("Live Trace: Max Flow (15) == Min S-T Cut (15)", "#FFD166")

        b4 = make_range_box(cells, ("A", 6), ("E", 9), color="#FFD166")
        sync_step(
            13, "#FFD166", "Flow15", "S-A-T(5) + S-B-T(5) + S-A-B-T(5) => MaxFlow = 15",
            "S->A (10) & S->B (5) saturated => Min S-T Cut = 15!",
            "4. Max-Flow Min-Cut Theorem: 15 == 15!",
            "3 augmenting paths: 5 + 5 + 5 = 15 (Saturated Cut)",
            "Max Flow (5+5+5 = 15) == Min Cut (10+5 = 15)!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Theorem", "Max == MinCut", "Cut S-A(10)+B(5)", "15 == 15", "Capstone"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Capstone Finale & QR (23.433s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Course Complete (18 / 18) & Study QR Code", "#4ECDC4")

        sync_step(
            0, "#4ECDC4", "18/18!", "Congratulations! Complete 18-Chapter DSA Course!",
            "Kosaraju/Tarjan O(V+E) | Edmonds-Karp O(VE^2) | Min-Cut",
            "5. Complete DSA Course Mastery (18/18 Done!)",
            "All 18 DSA Chapters Complete — Keep Practicing CnatCode!",
            "Congratulations! All 18 DSA Chapters Complete — Happy Coding!",
        )

        ui["wait_until"](t0 + 13.164)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_scc_maxflow_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR SCC & FLOW", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("SCC & Network Max Flow", font_size=11.4, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Kosaraju 2-DFS & Transpose G^T\n"
            "• Tarjan 1-Pass (disc == low)\n"
            "• Edmonds-Karp BFS Residual Flow\n"
            "• Max-Flow == Min-Cut (18/18 Done)",
            font="Consolas",
            font_size=6.3,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/007_003_strongly-connected-components-and-network-flows/7",
            font="Consolas",
            font_size=3.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Complete DSA Notes Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for all 18 DSA Chapters!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "18_dsa_scc_maxflow_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSASccMaxflowBengali().render()
