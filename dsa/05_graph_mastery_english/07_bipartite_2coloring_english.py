"""English Graph Mastery Part 07 (4K): Bipartite Graph 2-Coloring & Odd-Cycle Conflict."""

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
    "seg_02_even_cycle",
    "seg_03_odd_conflict",
    "seg_04_components_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 7: Bipartite Graph 2-Coloring.", 0.000, 9.800),
        ("Divide vertices into Team Blue (0) & Team Violet (1) with zero same-color edges!", 9.800, 19.656),
    ],
    "seg_02_even_cycle": [
        ("Even Cycle (Square C4): Blue-Violet-Blue-Violet alternates cleanly -> Valid Bipartite!", 0.000, 21.936),
    ],
    "seg_03_odd_conflict": [
        ("Odd Cycle (Pentagon C5): Edge C-D forces SAME COLOR (0 == 0) collision -> NOT Bipartite!", 0.000, 24.984),
    ],
    "seg_04_components_complexity": [
        ("Check all disconnected components via outer loop | Every Tree is Bipartite | O(V+E)!", 0.000, 18.888),
    ],
    "seg_05_summary_qr": [
        ("Recap: Even Cycles pass 2-coloring | Any Odd Cycle fails with a conflict!", 0.000, 8.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Interactive Bipartite Lab!", 8.000, 15.696),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Bipartite 2-Coloring via BFS (-1 Uncolored):", "#82AAFF"),
    ("for (int i = 0; i < V; i++) if (color[i] == -1) {", "#C3E88D"),
    ("    color[i] = 0; push(q, i); // Team Blue (0)", "#7CE0F7"),
    ("    while (!empty(q)) {", "#EAEAF2"),
    ("        int u = pop(q);", "#EAEAF2"),
    ("        for (int v : adj[u]) {", "#7CE0F7"),
    ("            if (color[v] == -1) {", "#34D399"),
    ("                color[v] = 1 - color[u]; push(q, v);", "#FFD166"),
    ("            } else if (color[v] == color[u]) {", "#FF6B6B"),
    ("                return false; // ODD CYCLE CONFLICT!", "#FF6B6B"),
    ("            }", "#FF6B6B"),
    ("        }", "#7CE0F7"),
    ("    }", "#EAEAF2"),
    ("} return true; // No Odd Cycles -> Bipartite!", "#34D399"),
]


class GM07Bipartite2ColoringEnglish(Scene):
    """4K English Graph Mastery Part 07: Bipartite 2-Coloring & Odd-Cycle Conflict."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_07_bipartite_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 07: Bipartite 2-Coloring",
            "2-Team Coloring Rule, Even Cycles vs Odd-Cycle Collisions",
            "C Bipartite BFS Check",
            "Live 2-Coloring Conflict Lab",
            "Colors: Team Blue(0) vs Team Violet(1)",
            "Rule: Adjacent endpoints MUST have opposite colors!",
            "Even cycles ARE Bipartite; ANY odd cycle forces a same-color collision!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.5, row_step=0.31)
        code_hl = RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        c4_nodes = {"A": (-0.55, 0.55), "B": (0.55, 0.55), "C": (0.55, -0.55), "D": (-0.55, -0.55)}
        gm_c4 = build_graph_mobjects(c4_nodes, [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")], directed=False, radius=0.26)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 7: Bipartite Graph = Valid 2-Color Partition", "#7CE0F7")
        self.play(FadeIn(gm_c4["group"]), move_hl(2, "#7CE0F7"), run_time=0.8)
        ui["wait_until"](t0 + 9.0)
        apply_graph_state(self, gm_c4, node_states={"A": "teamA"}, badges={"A": ("0:Blue", "#38BDF8")}, run_time=0.6)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Even Cycle C4 (Bipartite!) ===
        t0, t_end = ui["start_voice"]("seg_02_even_cycle")
        ui["set_status"]("Even Cycle (Square C4) Alternating 2-Coloring Succeeds!", "#34D399")
        self.play(move_hl(7, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 6.5)
        apply_graph_state(
            self, gm_c4,
            node_states={"A": "teamA", "B": "teamB", "C": "teamA", "D": "teamB"},
            edge_states={"A-B": "tree", "B-C": "tree", "C-D": "tree", "D-A": "tree"},
            badges={"A": ("0:Blue", "#38BDF8"), "B": ("1:Viol", "#A78BFA"), "C": ("0:Blue", "#38BDF8"), "D": ("1:Viol", "#A78BFA")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Square C4: Cyclic YET Bipartite!", "#34D399", "Teams: {A, C} vs {B, D} -> Zero Conflicts!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Odd Cycle C5 Collision ===
        t0, t_end = ui["start_voice"]("seg_03_odd_conflict")
        ui["set_status"]("Odd Cycle (Pentagon C5) Same-Color Collision -> FALSE!", "#FF6B6B")
        c5_nodes = {
            "A": (0.00, 0.72),
            "B": (0.68, 0.16),
            "C": (0.42, -0.62),
            "D": (-0.42, -0.62),
            "E": (-0.68, 0.16),
        }
        gm_c5 = build_graph_mobjects(c5_nodes, [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "A")], directed=False, radius=0.25)
        fade_c4_badges = [FadeOut(b) for b in gm_c4["badges"].values()]
        self.play(FadeOut(gm_c4["group"]), *fade_c4_badges, FadeIn(gm_c5["group"]), move_hl(9, "#FF6B6B"), run_time=0.7)
        ui["wait_until"](t0 + 8.5)
        apply_graph_state(
            self, gm_c5,
            node_states={"A": "teamA", "B": "teamB", "E": "teamB", "C": "conflict", "D": "conflict"},
            edge_states={"A-B": "tree", "E-A": "tree", "B-C": "relaxed", "D-E": "relaxed", "C-D": "conflict"},
            badges={"A": ("0", "#38BDF8"), "B": ("1", "#A78BFA"), "E": ("1", "#A78BFA"), "C": ("0!!", "#FB7185"), "D": ("0!!", "#FB7185")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("CONFLICT at Edge C-D: Both have color[0]!", "#FF6B6B", "Odd Cycle Length = 5 => NOT Bipartite!")
        ui["set_trace"]("Odd cycle forces two neighbors to share the same color!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 4: All Components + Trees + O(V+E) ===
        t0, t_end = ui["start_voice"]("seg_04_components_complexity")
        ui["set_status"]("Check Every Disconnected Component | All Trees = Bipartite", "#4ECDC4")
        self.play(move_hl(1, "#C3E88D"), run_time=0.4)
        ui["set_mode_vars"]("Outer loop checks ALL islands in O(V+E)", "#4ECDC4", "Zero odd cycles in Trees => Always Bipartite!")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 07 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 7.5)

        fade_c5_badges = list(gm_c5["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t4.png",
            "Study Bipartite 2-Coloring Online",
            "Bipartite & Odd-Cycle Rule",
            "• 2-Color BFS: color[v] = 1 - color[u]\n"
            "• Even Cycle (C4, C6): Bipartite YES\n"
            "• Odd Cycle (C3, C5): Bipartite NO!\n"
            "• Check all components in O(V + E)",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/4",
            "Scan QR or visit codernaccotax.co.in for interactive Bipartite Lab!",
            fade_out_mobs=[gm_c5["group"], *fade_c5_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "07_bipartite_2coloring_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM07Bipartite2ColoringEnglish().render()