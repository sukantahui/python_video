"""English Graph Mastery Part 06 (4K): Cycle Detection Rules (Undirected Parent vs 3-Color Directed DFS)."""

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
    "seg_02_undirected_rule",
    "seg_03_diamond_trap",
    "seg_04_3color_cycle",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 6: Cycle Detection Rules.", 0.000, 8.200),
        ("Undirected and directed graphs follow two completely different cycle detection rules!", 8.200, 16.392),
    ],
    "seg_02_undirected_rule": [
        ("Undirected Rule: skip immediate parent, hit any other visited node v != parent => CYCLE!", 0.000, 22.104),
    ],
    "seg_03_diamond_trap": [
        ("Directed Diamond DAG Trap: C sees D is BLACK (already finished) -> NO Cycle!", 0.000, 24.240),
    ],
    "seg_04_3color_cycle": [
        ("Directed 3-Color DFS (WHITE/GRAY/BLACK): Hitting active GRAY ancestor = Back Edge Cycle | O(V+E)!", 0.000, 18.744),
    ],
    "seg_05_summary_qr": [
        ("Recap: Undirected -> v != parent | Directed -> color[v] == GRAY.", 0.000, 10.500),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Interactive Cycle Lab!", 10.500, 20.664),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Undirected Cycle DFS (Skip Parent):", "#82AAFF"),
    ("bool dfsUndir(int u, int parent) {", "#7CE0F7"),
    ("    vis[u] = true;", "#C3E88D"),
    ("    for (v in adj[u]) {", "#EAEAF2"),
    ("        if (!vis[v]) { if (dfsUndir(v, u)) return true; }", "#C3E88D"),
    ("        else if (v != parent) return true; // CYCLE!", "#FF6B6B"),
    ("    } return false;", "#7CE0F7"),
    ("}", "#7CE0F7"),
    ("// 2. Directed 3-Color Cycle (WHITE/GRAY/BLACK):", "#FFD166"),
    ("bool dfsDir(int u) {", "#C792EA"),
    ("    col[u] = GRAY; // Active on Call Stack", "#FFD166"),
    ("    for (v in adj[u]) {", "#EAEAF2"),
    ("        if (col[v] == GRAY) return true; // CYCLE!", "#FF6B6B"),
    ("        if (col[v] == WHITE && dfsDir(v)) return true;", "#34D399"),
    ("    } col[u] = BLACK; return false; // Done!", "#34D399"),
    ("}", "#C792EA"),
]


class GM06CycleDetectionRulesEnglish(Scene):
    """4K English Graph Mastery Part 06: Cycle Detection Rules."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_06_cycles_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                last = cues[-1]
                cues[-1] = (last[0], last[1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 06: Cycle Detection Rules",
            "Undirected Parent Rule vs Directed 3-Color DFS (White/Gray/Black)",
            "C Undirected vs Directed Cycle",
            "Live Cycle Proof Canvas",
            "Undirected vs Directed Rules",
            "Triangle 0-1-2 vs Diamond DAG",
            "Cycle rules differ strictly between Undirected & Directed graphs!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.84, font_size=8.8, row_step=0.275)
        code_hl = RoundedRectangle(width=5.82, height=0.23, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.23, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        undir_nodes = {"0": (-0.60, 0.50), "1": (0.60, 0.50), "2": (0.00, -0.58)}
        gm_u = build_graph_mobjects(undir_nodes, [("0", "1"), ("1", "2"), ("2", "0")], directed=False, radius=0.26)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 6: Why Undirected & Directed Cycle Rules Differ", "#7CE0F7")
        self.play(FadeIn(gm_u["group"]), move_hl(1, "#7CE0F7"), run_time=0.8)
        ui["wait_until"](t0 + 6.5)
        apply_graph_state(self, gm_u, node_states={"0": "active", "1": "frontier"}, edge_states={"0-1": "tree"}, badges={"0": ("root", "#FFD166"), "1": ("par=0", "#22D3EE")}, run_time=0.6)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Undirected Parent Rule ===
        t0, t_end = ui["start_voice"]("seg_02_undirected_rule")
        ui["set_status"]("Undirected: Skip Immediate Parent, Hit Other Visited = CYCLE!", "#FF6B6B")
        self.play(move_hl(5, "#FF6B6B"), run_time=0.4)
        ui["wait_until"](t0 + 8.0)
        apply_graph_state(
            self, gm_u,
            node_states={"0": "conflict", "1": "done", "2": "conflict"},
            edge_states={"0-1": "tree", "1-2": "tree", "2-0": "conflict"},
            badges={"2": ("par=1", "#22D3EE"), "0": ("0 != 1!", "#FB7185")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("Edge 2-0: 0 is Visited & 0 != parent(1)", "#FF6B6B", "TRUE CYCLE PROVED!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Diamond DAG Trap ===
        t0, t_end = ui["start_voice"]("seg_03_diamond_trap")
        ui["set_status"]("Directed Diamond DAG Trap: BLACK Neighbor != Cycle!", "#4ECDC4")
        dag_nodes = {"A": (-0.75, 0.00), "B": (0.00, 0.62), "C": (0.00, -0.62), "D": (0.75, 0.00)}
        gm_d = build_graph_mobjects(dag_nodes, [("A", "B"), ("B", "D"), ("A", "C"), ("C", "D")], directed=True, radius=0.25)
        fade_u_badges = [FadeOut(b) for b in gm_u["badges"].values()]
        self.play(FadeOut(gm_u["group"]), *fade_u_badges, FadeIn(gm_d["group"]), move_hl(14, "#34D399"), run_time=0.7)
        ui["wait_until"](t0 + 6.0)
        apply_graph_state(
            self, gm_d,
            node_states={"A": "active", "B": "done", "C": "active", "D": "done"},
            edge_states={"A-B": "tree", "B-D": "tree", "A-C": "tree", "C-D": "relaxed"},
            badges={"A": ("GRAY", "#FFD166"), "B": ("BLACK", "#34D399"), "C": ("GRAY", "#FFD166"), "D": ("BLACK", "#34D399")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("C sees D is BLACK (Finished Earlier!)", "#4ECDC4", "NO CYCLE — Valid Diamond DAG!")
        ui["set_trace"]("A simple visited[] array would falsely call Diamond DAG a cycle!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Directed 3-Color Back Edge (GRAY Hit!) ===
        t0, t_end = ui["start_voice"]("seg_04_3color_cycle")
        ui["set_status"]("3-Color Rule: Hitting Active GRAY Ancestor = Directed Cycle!", "#FF6B6B")
        gm_c = build_graph_mobjects(dag_nodes, [("A", "B"), ("B", "D"), ("D", "A", None, 0.35, "D-A"), ("A", "C"), ("C", "D")], directed=True, radius=0.25)
        fade_d_badges = [FadeOut(b) for b in gm_d["badges"].values()]
        self.play(FadeOut(gm_d["group"]), *fade_d_badges, FadeIn(gm_c["group"]), move_hl(12, "#FF6B6B"), run_time=0.6)
        ui["wait_until"](t0 + 5.0)
        apply_graph_state(
            self, gm_c,
            node_states={"A": "conflict", "B": "active", "D": "conflict", "C": "idle"},
            edge_states={"A-B": "tree", "B-D": "tree", "D-A": "conflict"},
            badges={"A": ("GRAY!", "#FB7185"), "B": ("GRAY", "#FFD166"), "D": ("GRAY!", "#FB7185")},
            run_time=0.7,
        )
        ui["set_mode_vars"]("D sees A is GRAY on Active Stack!", "#FF6B6B", "DIRECTED CYCLE DETECTED | O(V + E)")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 06 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 9.5)

        fade_c_badges = list(gm_c["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t4.png",
            "Study Cycle Detection Rules Online",
            "Cycle Detection Rules",
            "• Undirected: if(vis[v] && v != parent)\n"
            "• Directed: Needs WHITE/GRAY/BLACK\n"
            "• GRAY hit = Back-Edge = Cycle!\n"
            "• BLACK hit = Cross/Forward = Safe",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/4",
            "Scan QR or visit codernaccotax.co.in for interactive Cycle Lab!",
            fade_out_mobs=[gm_c["group"], *fade_c_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "06_cycle_detection_rules_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM06CycleDetectionRulesEnglish().render()