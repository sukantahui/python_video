"""English Graph Mastery Part 17 (4K): Eulerian Paths & Circuits (Hierholzer) vs Hamiltonian Paths."""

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
    "seg_02_parity_rules",
    "seg_03_hierholzer",
    "seg_04_hamiltonian_trap",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 17: Eulerian vs Hamiltonian.", 0.000, 12.000),
        ("Eulerian = Every EDGE once (vertices may repeat) | Hamiltonian = Every VERTEX once.", 12.000, 24.504),
    ],
    "seg_02_parity_rules": [
        ("Undirected Euler: 0 Odd Nodes -> Circuit | 2 Odd Nodes -> Open Path | >2 Odd -> IMPOSSIBLE!", 0.000, 30.144),
    ],
    "seg_03_hierholzer": [
        ("Hierholzer's Algorithm O(V + E): Walk & delete edges, stack when stuck & splice sub-loops!", 0.000, 28.488),
    ],
    "seg_04_hamiltonian_trap": [
        ("Directed Euler: inDeg == outDeg (O(V+E)) | Hamiltonian Path / Cycle = NP-Complete!", 0.000, 26.040),
    ],
    "seg_05_summary_qr": [
        ("Recap: Euler Parity + Hierholzer O(V+E) vs Hamiltonian Backtrack / Bitmask DP.", 0.000, 12.500),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Parity + Hierholzer Lab!", 12.500, 24.024),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Hierholzer's Eulerian Circuit O(V + E):", "#82AAFF"),
    ("// Rule: 0 odd deg -> Circuit; 2 odd -> Path", "#FFD166"),
    ("stack[0] = start; top = 0; cLen = 0;", "#C3E88D"),
    ("while (top >= 0) {", "#7CE0F7"),
    ("    int u = stack[top];", "#EAEAF2"),
    ("    if (hasUnusedEdge(u, &v)) {", "#34D399"),
    ("        removeEdge(u, v); // Delete immediately!", "#FFD166"),
    ("        stack[++top] = v;", "#34D399"),
    ("    } else {", "#C792EA"),
    ("        circuit[cLen++] = stack[top--]; // Stuck!", "#C792EA"),
    ("    }", "#C792EA"),
    ("} // Reverse circuit[] = Exact Euler Trail!", "#4ECDC4"),
    ("// Hamiltonian Path (Vertices) = NP-Complete!", "#FF6B6B"),
]

EU_NODES = {
    "0": (-0.82, 0.56),
    "1": (0.00, 0.00),
    "2": (-0.82, -0.56),
    "3": (0.82, 0.56),
    "4": (0.82, -0.56),
}

EU_EDGES = [
    ("0", "1"), ("1", "2"), ("2", "0"),
    ("1", "3"), ("3", "4"), ("4", "1"),
]


class GM17EulerianVsHamiltonianEnglish(Scene):
    """4K English Graph Mastery Part 17: Eulerian vs Hamiltonian Paths."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_17_eulerian_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 17: Eulerian vs Hamiltonian",
            "Degree Parity, Hierholzer O(V+E) Splicing & NP-Complete Contrast",
            "C Hierholzer Euler Circuit",
            "Live Degree Parity & Circuit Canvas",
            "Euler: Every EDGE Once | Hamilton: Every VERTEX Once",
            "Check Odd-Degree Vertex Count!",
            "Nodes CAN repeat in Euler; Edges CANNOT repeat!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.1, row_step=0.31)
        code_hl = RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.25, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(EU_NODES, EU_EDGES, directed=False, radius=0.25)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 17: Eulerian (Edges Once) vs Hamiltonian (Vertices Once)", "#7CE0F7")
        self.play(FadeIn(gm["group"]), move_hl(0, "#82AAFF"), run_time=0.8)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Degree Parity Rules ===
        t0, t_end = ui["start_voice"]("seg_02_parity_rules")
        ui["set_status"]("All Degrees Even (2, 4, 2, 2, 2) => 0 Odd Nodes => Circuit!", "#34D399")
        self.play(move_hl(1, "#FFD166"), run_time=0.4)
        ui["wait_until"](t0 + 8.0)
        apply_graph_state(
            self, gm,
            node_states={"0": "done", "1": "done", "2": "done", "3": "done", "4": "done"},
            badges={"0": ("deg=2", "#34D399"), "1": ("deg=4", "#34D399"), "2": ("deg=2", "#34D399"), "3": ("deg=2", "#34D399"), "4": ("deg=2", "#34D399")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Odd Vertices = 0 (Circuit) | 2 (Open Path) | >2 (Impossible)", "#34D399", "Konigsberg Bridges: 4 odd nodes => Impossible!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Hierholzer Sub-loop Splicing ===
        t0, t_end = ui["start_voice"]("seg_03_hierholzer")
        ui["set_status"]("Hierholzer Splicing: 0 -> 1 -> 3 -> 4 -> 1 -> 2 -> 0", "#22D3EE")
        self.play(move_hl(9, "#C792EA"), run_time=0.4)
        ui["wait_until"](t0 + 12.0)
        apply_graph_state(
            self, gm,
            node_states={"1": "active"},
            edge_states={"0-1": "tree", "1-2": "tree", "2-0": "tree", "1-3": "relaxed", "3-4": "relaxed", "4-1": "relaxed"},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Circuit: 0 -> 1 -> 3 -> 4 -> 1 -> 2 -> 0", "#22D3EE", "Vertex 1 visited twice, ALL 6 EDGES exactly ONCE!")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Directed Euler & Hamiltonian NP-Complete ===
        t0, t_end = ui["start_voice"]("seg_04_hamiltonian_trap")
        ui["set_status"]("Euler = Polynomial O(V+E) | Hamiltonian = NP-Complete!", "#FF6B6B")
        self.play(move_hl(12, "#FF6B6B"), run_time=0.4)
        ui["set_trace"]("Directed: inDeg==outDeg | Hamiltonian: Bitmask DP / Backtrack!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 17 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 11.5)

        fade_badges = list(gm["badges"].values())
        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t14.png",
            "Study Eulerian vs Hamiltonian Online",
            "Eulerian vs Hamiltonian",
            "• Euler: Every EDGE once (O(V + E))\n"
            "• Odd degrees: 0=Circuit, 2=Path\n"
            "• Hierholzer splices stuck sub-loops\n"
            "• Hamilton: Every VERTEX (NP-Complete)",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/14",
            "Scan QR or visit codernaccotax.co.in for Parity & Hierholzer Lab!",
            fade_out_mobs=[gm["group"], *fade_badges, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "17_eulerian_vs_hamiltonian_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM17EulerianVsHamiltonianEnglish().render()
