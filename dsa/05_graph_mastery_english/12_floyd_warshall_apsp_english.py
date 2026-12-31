"""English Graph Mastery Part 12 (4K): Floyd-Warshall All-Pairs Shortest Paths & Diagonal Rule."""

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
    make_grid_mobject,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_pivot_k",
    "seg_03_outer_k_rule",
    "seg_04_diag_neg_cycle",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 12: Floyd-Warshall All-Pairs Shortest Path.", 0.000, 10.500),
        ("Computes shortest paths between ALL vertex pairs (i, j) in one V x V matrix!", 10.500, 21.480),
    ],
    "seg_02_pivot_k": [
        ("DP Formula: dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]) via pivot k!", 0.000, 22.488),
    ],
    "seg_03_outer_k_rule": [
        ("CRITICAL RULE: Pivot loop k MUST stay OUTERMOST (for k -> for i -> for j)!", 0.000, 19.992),
    ],
    "seg_04_diag_neg_cycle": [
        ("Negative Cycle Check: Main diagonal dist[i][i] < 0 | Time: O(V^3), Space: O(V^2)!", 0.000, 22.536),
    ],
    "seg_05_summary_qr": [
        ("Recap: Pivot k Outermost + d[i][k]+d[k][j] + Diagonal Negative Cycle Check in O(V^3).", 0.000, 10.200),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Pivot Matrix Lab!", 10.200, 19.344),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Floyd-Warshall All-Pairs Shortest Path O(V^3)", "#82AAFF"),
    ("for (int k = 0; k < V; k++) { // k MUST BE OUTER!", "#FFD166"),
    ("  for (int i = 0; i < V; i++) {", "#7CE0F7"),
    ("    for (int j = 0; j < V; j++) {", "#7CE0F7"),
    ("      if (d[i][k] < INF && d[k][j] < INF)", "#C3E88D"),
    ("        d[i][j] = min(d[i][j], d[i][k] + d[k][j]);", "#34D399"),
    ("    }", "#7CE0F7"),
    ("  }", "#7CE0F7"),
    ("}", "#FFD166"),
    ("// Check Negative Cycle on Main Diagonal:", "#FF6B6B"),
    ("for (int i = 0; i < V; i++)", "#FF6B6B"),
    ("  if (d[i][i] < 0) printf(\"NEG CYCLE!\\n\");", "#FF6B6B"),
]

FW_NODES = {
    "0": (-0.98, 0.50),
    "1": (-0.42, 0.50),
    "2": (-0.42, -0.38),
    "3": (-0.98, -0.38),
}
FW_EDGES = [
    ("0", "1", "5"),
    ("0", "3", "10"),
    ("1", "2", "3"),
    ("2", "3", "1"),
    ("3", "0", "2"),
]


class GM12FloydWarshallAPSPEnglish(Scene):
    """4K English Graph Mastery Part 12: Floyd-Warshall All-Pairs Shortest Paths."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_12_floyd_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 12: Floyd-Warshall APSP",
            "All-Pairs DP Matrix, Outer Pivot k Rule & Diagonal Neg Cycle",
            "C Floyd-Warshall O(V^3) DP",
            "Live Graph + 4x4 Distance Matrix",
            "Pivot k = Init (Direct Edges Only)",
            "dist[0][3]: Direct = 10 | INF = Unreachable",
            "Every pivot k progressively unlocks {0..k} intermediate stops!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.80, font_size=9.2, row_step=0.335)
        code_hl = RoundedRectangle(width=5.82, height=0.27, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.27, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(FW_NODES, FW_EDGES, directed=True, radius=0.22)
        m_init = [
            ["D", "0", "1", "2", "3"],
            ["0", "0", "5", "∞", "10"],
            ["1", "∞", "0", "3", "∞"],
            ["2", "∞", "∞", "0", "1"],
            ["3", "2", "∞", "∞", "0"],
        ]
        hdr_c = {(0, c): ("#172445", "#3B4F82") for c in range(5)} | {(r, 0): ("#172445", "#3B4F82") for r in range(5)}
        diag_c = {(i, i): ("#064E3B", "#34D399") for i in range(1, 5)}
        mat_grp, _ = make_grid_mobject(m_init, cell_colors=hdr_c | diag_c, cell_size=0.45, center=np.array([RIGHT_X + 1.48, 0.72, 0.0]))

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 12: Floyd-Warshall All-Pairs Shortest Path DP", "#7CE0F7")
        self.play(FadeIn(gm["group"]), FadeIn(mat_grp), run_time=0.8)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Pivot k = 1, 2 Updates ===
        t0, t_end = ui["start_voice"]("seg_02_pivot_k")
        ui["set_status"]("Unlock Pivot k=1 & k=2 -> Shortcut 0->1->2->3 = 9 (< 10!)", "#22D3EE")
        self.play(move_hl(5, "#34D399"), run_time=0.4)
        ui["wait_until"](t0 + 7.5)
        apply_graph_state(self, gm, node_states={"1": "active", "2": "active", "0": "done", "3": "done"}, edge_states={"0-1": "relaxed", "1-2": "relaxed", "2-3": "relaxed", "0-3": "rejected"}, run_time=0.7)
        m_k2 = [
            ["D", "0", "1", "2", "3"],
            ["0", "0", "5", "8", "9"],
            ["1", "6", "0", "3", "4"],
            ["2", "3", "8", "0", "1"],
            ["3", "2", "7", "10", "0"],
        ]
        k2_c = hdr_c | diag_c | {(1, 3): ("#083344", "#22D3EE"), (1, 4): ("#451A03", "#FBBF24"), (2, 4): ("#083344", "#22D3EE")}
        mat_k2, _ = make_grid_mobject(m_k2, cell_colors=k2_c, cell_size=0.45, center=np.array([RIGHT_X + 1.48, 0.72, 0.0]))
        self.play(Transform(mat_grp, mat_k2), run_time=0.7)
        ui["set_mode_vars"]("Pivot k=1 -> d[0][2]=8 | k=2 -> d[0][3]=9!", "#22D3EE", "5 + 3 + 1 = 9 beats direct edge 0->3 (10)!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Outer k Rule ===
        t0, t_end = ui["start_voice"]("seg_03_outer_k_rule")
        ui["set_status"]("RULE: Pivot k Loop MUST Be Outermost (for k -> for i -> for j)", "#FFD166")
        self.play(move_hl(1, "#FFD166"), run_time=0.4)
        ui["set_trace"]("Inner subproblems over {0..k-1} MUST settle before using k!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Main Diagonal Neg Cycle & O(V^3) ===
        t0, t_end = ui["start_voice"]("seg_04_diag_neg_cycle")
        ui["set_status"]("Check Diagonal dist[i][i] < 0 -> Negative Cycle! O(V^3)", "#FF6B6B")
        self.play(move_hl(11, "#FF6B6B"), run_time=0.4)
        ui["set_mode_vars"]("Time: O(V^3) | Space: O(V^2)", "#FF6B6B", "Main diagonal stays 0 unless Negative Cycle exists!")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 12 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 9.0)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t7.png",
            "Study Floyd-Warshall Online",
            "Floyd-Warshall APSP",
            "• DP: d[i][j] = min(d[i][j], d[i][k]+d[k][j])\n"
            "• CRITICAL: k loop MUST be outermost!\n"
            "• Diag d[i][i] < 0 => Negative Cycle\n"
            "• Complexity: O(V^3) Time, O(V^2) Space",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/7",
            "Scan QR or visit codernaccotax.co.in for Pivot k Matrix Lab!",
            fade_out_mobs=[gm["group"], *fade_badges, mat_grp, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "12_floyd_warshall_apsp_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM12FloydWarshallAPSPEnglish().render()