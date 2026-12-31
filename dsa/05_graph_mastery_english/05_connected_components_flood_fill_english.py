"""English Graph Mastery Part 05 (4K): Connected Components, Flood Fill & Implicit Grid Graphs."""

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
    GRAPH_CANVAS_Y,
    apply_graph_state,
    build_graph_mobjects,
    make_grid_mobject,
    show_graph_qr_card,
)

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_outer_loop",
    "seg_03_grid_graph",
    "seg_04_dirs_complexity",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 5: Connected Components & Flood Fill.", 0.000, 9.500),
        ("In a disconnected graph, running dfs(0) alone leaves other islands completely unvisited!", 9.500, 19.536),
    ],
    "seg_02_outer_loop": [
        ("Outer Driver Loop: for(i=0..V-1) if(!visited[i]) { comp++; dfs(i); } catches ALL islands!", 0.000, 23.064),
    ],
    "seg_03_grid_graph": [
        ("2D Grid Problem (Number of Islands): no Adj Matrix — every cell (r, c) IS a vertex!", 0.000, 20.616),
    ],
    "seg_04_dirs_complexity": [
        ("4-Dir offsets dr={-1,1,0,0}, dc={0,0,-1,1} Flood Fill each island in O(R * C) Time & Space!", 0.000, 25.608),
    ],
    "seg_05_summary_qr": [
        ("Recap: Outer Driver Loop for components + (dr, dc) Grid Flood Fill in O(R * C) linear time!", 0.000, 11.500),
        ("Scan QR or visit codernaccotax.co.in for complete C Code & the Interactive Flood Fill Lab!", 11.500, 21.216),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Disconnected Graph Outer Driver Loop:", "#82AAFF"),
    ("int comp = 0;", "#C3E88D"),
    ("for (int i = 0; i < V; i++) {", "#FFD166"),
    ("    if (!visited[i]) { comp++; dfs(i); }", "#7CE0F7"),
    ("}", "#FFD166"),
    ("// 2. Implicit Grid 4-Dir Flood Fill O(R*C):", "#4ECDC4"),
    ("int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};", "#C3E88D"),
    ("void flood(int r, int c) {", "#EAEAF2"),
    ("    grid[r][c] = 0; // Paint visited water!", "#FF6B6B"),
    ("    for (int d = 0; d < 4; d++) {", "#7CE0F7"),
    ("        int nr = r + dr[d], nc = c + dc[d];", "#FFD166"),
    ("        if (valid(nr,nc) && grid[nr][nc]==1) flood(nr,nc);", "#C3E88D"),
    ("    }", "#7CE0F7"),
    ("}", "#EAEAF2"),
]

DISC_NODES = {
    "0": (-0.82, 0.48),
    "1": (-0.28, 0.68),
    "2": (-0.38, -0.42),
    "3": (0.35, 0.50),
    "4": (0.85, 0.00),
    "5": (0.35, -0.52),
}

DISC_EDGES = [
    ("0", "1"), ("1", "2"), ("0", "2"),
    ("3", "4"), ("4", "5"),
]

ISLAND_GRID = [
    [1, 1, 0, 0, 1],
    [1, 0, 0, 1, 1],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 1],
]


class GM05ConnectedComponentsFloodFillEnglish(Scene):
    """4K English Graph Mastery Part 05: Connected Components & Flood Fill Grids."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "gm_05_components_en", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                last = cues[-1]
                cues[-1] = (last[0], last[1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Graph Mastery 05: Components & Flood Fill",
            "Outer Driver Loops, Disconnected Islands & Implicit (dr, dc) Grids",
            "C Components & Grid Flood Fill",
            "Live Disconnected Graph -> 2D Grid",
            "Components: 0 | Single dfs(0) Trap!",
            "Disconnected Graph: {0,1,2} & {3,4,5}",
            "Single dfs(0) visits ONLY Component 1 — outer loop catches ALL!",
            SEGMENT_CUES,
            clip_map,
        )
        code_grp, line_ys = make_aligned_code_block(CODE_REF_LINES, center_x=LEFT_X, top_y=1.82, font_size=9.7, row_step=0.31)
        code_hl = RoundedRectangle(width=5.82, height=0.26, corner_radius=0.05, fill_color=YELLOW, fill_opacity=0.14, stroke_color=YELLOW, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[0], 0.0])).set_z_index(4)
        self.add(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])
        self.add(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_text"], ui["trace_box"])
        self.add(code_grp, code_hl)

        def move_hl(line_idx: int, col: str = YELLOW):
            return Transform(
                code_hl,
                RoundedRectangle(width=5.82, height=0.26, corner_radius=0.05, fill_color=col, fill_opacity=0.14, stroke_color=col, stroke_width=2.0).move_to(np.array([LEFT_X, line_ys[line_idx], 0.0])).set_z_index(4),
            )

        gm = build_graph_mobjects(DISC_NODES, DISC_EDGES, directed=False, radius=0.25)

        # === SEGMENT 1: Disconnected Graph Single DFS misses Island 2 ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        ui["set_status"]("Part 5: Why Single dfs(0) Misses Disconnected Islands", "#FF6B6B")
        self.play(FadeIn(gm["group"]), move_hl(0, "#82AAFF"), run_time=0.8)
        ui["wait_until"](t0 + 7.5)
        apply_graph_state(
            self, gm,
            node_states={"0": "done", "1": "done", "2": "done", "3": "conflict", "4": "conflict", "5": "conflict"},
            edge_states={"0-1": "tree", "1-2": "tree", "0-2": "tree", "3-4": "rejected", "4-5": "rejected"},
            badges={"0": ("C#1", "#34D399"), "1": ("C#1", "#34D399"), "2": ("C#1", "#34D399"), "3": ("MISSED", "#FB7185"), "4": ("MISSED", "#FB7185"), "5": ("MISSED", "#FB7185")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Component #1 Visited | Component #2 MISSED!", "#FF6B6B", "Single dfs(0) cannot jump disconnected gaps")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Outer Loop catches Island #2 ===
        t0, t_end = ui["start_voice"]("seg_02_outer_loop")
        ui["set_status"]("Outer Loop for(i=0..V-1) Paints Component #2!", "#4ECDC4")
        self.play(move_hl(3, "#7CE0F7"), run_time=0.4)
        ui["wait_until"](t0 + 8.0)
        apply_graph_state(
            self, gm,
            node_states={"3": "frontier", "4": "frontier", "5": "frontier"},
            edge_states={"3-4": "relaxed", "4-5": "relaxed"},
            badges={"3": ("C#2", "#22D3EE"), "4": ("C#2", "#22D3EE"), "5": ("C#2", "#22D3EE")},
            run_time=0.8,
        )
        ui["set_mode_vars"]("Total Connected Components = 2!", "#4ECDC4", "Outer loop restarted DFS cleanly at vertex 3")
        ui["wait_until"](t_end)

        # === SEGMENT 3: 2D Implicit Grid Graph ===
        t0, t_end = ui["start_voice"]("seg_03_grid_graph")
        ui["set_status"]("Implicit Grid-as-a-Graph: Each (r, c) Cell IS a Vertex!", "#FFD166")
        raw_colors = {
            (r, c): ("#10192E", "#334155") if ISLAND_GRID[r][c] == 0 else ("#451A03", "#FBBF24")
            for r in range(4) for c in range(5)
        }
        grid_grp, _ = make_grid_mobject(ISLAND_GRID, cell_colors=raw_colors, cell_size=0.48, center=np.array([GRAPH_CANVAS_X, GRAPH_CANVAS_Y, 0.0]))
        badge_fade = [FadeOut(b) for b in gm["badges"].values()]
        self.play(FadeOut(gm["group"]), *badge_fade, FadeIn(grid_grp), move_hl(6, "#C3E88D"), run_time=0.8)
        ui["set_mode_vars"]("4x5 Land/Water Grid (20 Implicit Nodes)", "#FFD166", "Zero Adj Matrix! Space O(1) per neighbor step")
        ui["set_trace"]("4-Way Neighbor offsets compute adjacent cells on the fly!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Flood Fill Coloring & O(R*C) ===
        t0, t_end = ui["start_voice"]("seg_04_dirs_complexity")
        ui["set_status"]("4-Directional Flood Fill Finds 4 Separate Islands!", "#34D399")
        painted_colors = {
            (0, 0): ("#083344", "#22D3EE"), (0, 1): ("#083344", "#22D3EE"), (1, 0): ("#083344", "#22D3EE"),
            (0, 4): ("#064E3B", "#34D399"), (1, 3): ("#064E3B", "#34D399"), (1, 4): ("#064E3B", "#34D399"),
            (2, 2): ("#4C1D95", "#A78BFA"),
            (3, 3): ("#7F1D1D", "#FB7185"), (3, 4): ("#7F1D1D", "#FB7185"),
        }
        painted_grid, _ = make_grid_mobject(ISLAND_GRID, cell_colors=painted_colors, cell_size=0.48, center=np.array([GRAPH_CANVAS_X, GRAPH_CANVAS_Y, 0.0]))
        ui["wait_until"](t0 + 6.5)
        self.play(Transform(grid_grp, painted_grid), move_hl(11, "#C3E88D"), run_time=0.8)
        ui["set_mode_vars"]("4-Way Flood Fill: 4 Islands Discovered!", "#34D399", "Time & Space Complexity = O(R * C)")
        ui["set_trace"]("Use Queue BFS for huge grids in C to avoid recursion Stack Overflow!", "#34D399")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Graph Mastery 05 Summary & Notes QR", "#FFD166")
        ui["wait_until"](t0 + 10.5)

        show_graph_qr_card(
            self,
            ui,
            root_dir / "assets" / "qr_graph_mastery_t10.png",
            "Study Flood Fill & Components Online",
            "Components & Implicit Grids",
            "• Outer Driver: for(i=0..V-1) if(!vis)\n"
            "• Grid-as-Graph: (dr, dc) offsets\n"
            "• 4-Way vs 8-Way connectivity rules\n"
            "• Multi-Source BFS: Push all at t=0",
            "codernaccotax.co.in/dsa/topic/002_004_graphs-complete-guide-and-algorithms/10",
            "Scan QR or visit codernaccotax.co.in for interactive Island Grid Lab!",
            fade_out_mobs=[grid_grp, code_hl],
        )
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "05_connected_components_flood_fill_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM05ConnectedComponentsFloodFillEnglish().render()