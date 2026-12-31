"""English Graph Mastery Part 11 (4K): Bellman-Ford Algorithm & Negative Weight Cycle Detection."""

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
    "seg_02_v_minus_1",
    "seg_03_trace",
    "seg_04_pass_v_cycle",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 11: Bellman-Ford Algorithm.", 0.000, 8.200),
        ("Handles negative weights safely & detects negative cycles!", 8.200, 16.608),
    ],
    "seg_02_v_minus_1": [
        ("Rule 1: Relax ALL E edges across (V - 1) full passes with dist[u] != INF!", 0.000, 20.520),
    ],
    "seg_03_trace": [
        ("S->A(5), S->B(2), A->B(-4): Bellman-Ford finds exact dist[B] = 5 - 4 = 1!", 0.000, 20.760),
    ],
    "seg_04_pass_v_cycle": [
        ("Rule 2: Extra V-th Pass detects Negative Cycle (2 + 1 - 6 = -3) | Time: O(V * E)!", 0.000, 21.936),
    ],
    "seg_05_summary_qr": [
        ("Recap: V - 1 Relaxation Passes + V-th Pass Negative Cycle Alarm in O(V * E).", 0.000, 10.500),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Bellman-Ford Lab!", 10.500, 21.192),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Bellman-Ford SSSP & Neg Cycle O(V * E)", "#82AAFF"),
    ("for (i=0..V-1) dist[i] = INF; dist[src] = 0;", "#C3E88D"),
    ("// Pass 1 .. V-1: Relax ALL E Edges!", "#FFD166"),
    ("for (int pass = 1; pass <= V - 1; pass++) {", "#7CE0F7"),
    ("    for (Edge e : edges) {", "#EAEAF2"),
    ("        if (dist[e.u]!=INF && dist[e.u]+e.w < dist[e.v])", "#34D399"),
    ("            dist[e.v] = dist[e.u] + e.w;", "#34D399"),
    ("    }", "#EAEAF2"),
    ("}", "#7CE0F7"),
    ("// Extra V-th Pass: Negative Cycle Check!", "#FF6B6B"),
    ("for (Edge e : edges) {", "#FF6B6B"),
    ("    if (dist[e.u]!=INF && dist[e.u]+e.w < dist[e.v])", "#FF6B6B"),
    ("        return NEGATIVE_CYCLE_FOUND;", "#FF6B6B"),
    ("}", "#FF6B6B"),
]


class GM11BellmanFordNegCycleEnglish(Scene):
    """4K English Graph Mastery Part 11: Bellman-Ford & Negative Cycle Detection."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_11_bellman_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 11: Bellman-Ford Algorithm",
            "V - 1 Edge Passes, Negative Weights & Pass-V Cycle Check",
            "C Bellman-Ford Edge List O(V*E)",
            "Live Negative-Weight & Cycle Canvas",
            "Pass 0: dist = [0, INF, INF]",
            "Supports negative edges (w < 0) in Directed Graphs!",
            "If Pass V still decreases any distance -> Negative Cycle!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.2, row_step=0.305)
        code_hl = RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        bf_nodes = {"S": (-0.80, 0.00), "A": (0.20, 0.62), "B": (0.20, -0.62)}
        gm = build_graph_mobjects(bf_nodes, [("S", "A", "5"), ("S", "B", "2"), ("A", "B", "-4")], directed=True, radius=0.26)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 11: Handling Negative Weights Safely", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(1, "#C3E88D"), run_time=0.8)
        apply_graph_state(self, gm, node_states={"S": "active"}, badges={"S": ("0", "#FFD166"), "A": ("INF", "#9FB3E8"), "B": ("INF", "#9FB3E8")}, run_time=0.6)
        ui["wait_until"](t_end)

        # === SEGMENT 2: V - 1 Passes Rule ===
        t0, t_end = ui["start_voice"]("seg_02_v_minus_1")
        ui["set_status"]("Rule 1: Relax All E Edges Across (V - 1) Full Passes", "#FFD166")
        self.play(move_hl(3, "#7CE0F7"), run_time=0.4)
        ui["wait_until"](t0 + 7.5)
        apply_graph_state(self, gm, node_states={"S": "done", "A": "frontier", "B": "frontier"}, edge_states={"S-A": "relaxed", "S-B": "relaxed"}, badges={"A": ("5", "#22D3EE"), "B": ("2", "#22D3EE")}, run_time=0.7)
        ui["set_mode_vars"]("Pass 1: S->A(5), S->B(2)", "#22D3EE", "Simple path <= V-1 edges -> guaranteed optimal!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Negative Edge Update A->B (-4) ===
        t0, t_end = ui["start_voice"]("seg_03_trace")
        ui["set_status"]("Edge A->B (-4): Lowers dist[B] from 2 to 5 - 4 = 1!", "#34D399")
        self.play(move_hl(6, "#34D399"), run_time=0.4)
        ui["wait_until"](t0 + 6.5)
        apply_graph_state(self, gm, node_states={"S": "done", "A": "done", "B": "done"}, edge_states={"S-A": "tree", "A-B": "tree", "S-B": "rejected"}, badges={"A": ("5", "#34D399"), "B": ("1!", "#34D399")}, run_time=0.8)
        ui["set_mode_vars"]("Exact Optimal: dist[B] = 1 via S->A->B", "#34D399", "Beats Dijkstra's wrong greedy lock dist[B]=2!")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Negative Cycle Trap (Pass V!) ===
        t0, t_end = ui["start_voice"]("seg_04_pass_v_cycle")
        ui["set_status"]("Pass V Check: Detecting Negative-Weight Cycles (O(V * E))", "#FF6B6B")
        cyc_nodes = {"S": (-0.85, 0.00), "A": (-0.05, 0.58), "B": (0.72, 0.58), "C": (0.35, -0.58)}
        gm_c = build_graph_mobjects(cyc_nodes, [("S", "A", "4"), ("A", "B", "2"), ("B", "C", "1"), ("C", "A", "-6")], directed=True, radius=0.25)
        fade_gm_badges = [FadeOut(b) for b in gm["badges"].values()]
        self.play(FadeOut(gm["group"]), *fade_gm_badges, FadeIn(gm_c["group"]), move_hl(12, "#FF6B6B"), run_time=0.7)
        ui["wait_until"](t0 + 6.0)
        apply_graph_state(self, gm_c, node_states={"A": "conflict", "B": "conflict", "C": "conflict"}, edge_states={"A-B": "conflict", "B-C": "conflict", "C-A": "conflict"}, badges={"A": ("-INF!", "#FB7185"), "B": ("Loop", "#FB7185"), "C": ("sum=-3", "#FB7185")}, run_time=0.8)
        ui["set_mode_vars"]("Loop Sum = 2 + 1 - 6 = -3 < 0!", "#FF6B6B", "Pass V relaxed again => NEGATIVE CYCLE FOUND!")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 11 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 10.0)

        fade_c_badges = list(gm_c["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t6.png",
            "Study Bellman-Ford Online",
            "Bellman-Ford & Neg Cycles",
            "• Relax all E edges for V - 1 passes\n"
            "• Guard: check dist[u] != INF first!\n"
            "• Pass V relaxes => Negative Cycle\n"
            "• Time: O(V * E), Space: O(V)",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/6",
            "Scan QR or visit codernaccotax.co.in for Bellman-Ford Lab!",
            fade_out_mobs=[gm_c["group"], *fade_c_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "11_bellman_ford_neg_cycle_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM11BellmanFordNegCycleEnglish().render()