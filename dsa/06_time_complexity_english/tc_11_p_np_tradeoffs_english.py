"""English Complexity Series Part 11 (4K): P, NP, NP-Complete, Pseudo-Polynomial O(n*W) & Time-Space Tradeoffs."""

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
    "seg_01_p_vs_np_intro",
    "seg_02_np_npc",
    "seg_03_pseudo_polynomial",
    "seg_04_time_space_tradeoff",
    "seg_05_pnp_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_p_vs_np_intro": [
        ("Welcome to Coder & AccoTax! Complexity Part 11: P, NP, NP-Complete & Tradeoffs!", 0.000, 12.000),
        ("Class P: Problems solvable fast in Polynomial Time (Sort, BFS, Dijkstra)!", 12.000, 22.488),
    ],
    "seg_02_np_npc": [
        ("Class NP: Solutions are hard to find, yet easy to verify in Poly Time!", 0.000, 9.000),
        ("NP-Complete (Sudoku, TSP, 3-SAT): Hardest in NP — if 1 is P, then P = NP!", 9.000, 25.944),
    ],
    "seg_03_pseudo_polynomial": [
        ("Interview Trap: 0/1 Knapsack DP = O(n * W) is Pseudo-Polynomial Time!", 0.000, 10.000),
        ("W=10^9 needs only b=30 bits, yet loop runs 10^9 steps => O(n * 2^b)!", 10.000, 31.152),
    ],
    "seg_04_time_space_tradeoff": [
        ("Time-Space Tradeoff: Extra O(N) Hash / Memo turns Fib 2^N -> Linear O(N)!", 0.000, 16.000),
        ("Rolling 2-Row DP array cuts Knapsack memory from N*W down to 2*W!", 16.000, 24.816),
    ],
    "seg_05_pnp_summary_qr": [
        ("Summary: P = Solve | NP = Verify | O(n*W) = Pseudo-Poly | Time<->Space!", 0.000, 13.500),
        ("Scan QR or visit codernaccotax.co.in for the Advanced Complexity Guide!", 13.500, 21.816),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Class P (Polynomial Solvable) -> Fast:", "#C3E88D"),
    ("sort(a, a+n); dijkstra(G); // O(N log N), O(E log V)", "#C3E88D"),
    ("// 2. Class NP (Polynomial Verifiable):", "#7CE0F7"),
    ("bool verify_sudoku(grid);  // Verify in O(1) / Poly!", "#7CE0F7"),
    ("// 3. NP-Complete (Hardest in NP: TSP, SAT, 3-SAT)", "#FF6B6B"),
    ("// 4. Pseudo-Polynomial Trap (0/1 Knapsack DP):", "#FFD166"),
    ("for (i=1..n) for (w=1..W)  // Looks Poly O(n*W)...", "#FFD166"),
    ("// W = 10^9 needs b = log2(W) = 30 bits => O(n*2^b)!", "#FF6B6B"),
    ("// 5. Time vs Space Tradeoffs in Real Code:", "#C792EA"),
    ("// Extra O(N) Space -> Faster Time:", "#82AAFF"),
    ("unordered_map<int,int> seen; // O(N) -> O(1) lookup", "#C3E88D"),
    ("int memo[N];                 // Fib 2^N -> O(N)!", "#C3E88D"),
    ("// Less Space -> Rolling DP / 2-Pointer:", "#4ECDC4"),
    ("int dp[2][W+1];              // Space N*W -> 2*W!", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Class / Topic", "Solvable?", "Verifiable?", "Example", "Complexity"],
    ["Class P", "Poly Time", "Poly Time", "Sort / BFS", "O(N^k)"],
    ["Class NP", "Unknown(Exp)", "Poly Time", "Sudoku Check", "Verify Poly"],
    ["NP-Complete", "Hardest NP", "Poly Time", "TSP / 3-SAT", "Exp Best"],
    ["NP-Hard", ">= NPC Hard", "Not always NP", "Halting Prob", "Undecidable"],
    ["0/1 Knapsack", "Value W loop", "b = log2(W)", "O(n * W)", "Pseudo-Poly"],
    ["Hash / Memo", "Add O(N) RAM", "Save Time!", "TwoSum/FibDP", "O(1) / O(N)"],
    ["Rolling Array", "Reuse 2 Rows", "Keep Time", "DP Space Cut", "O(W) Space"],
    ["Tradeoff Law", "More RAM", "Less CPU", "Cache / Index", "Optimize!"],
]


class TC11PNPTradeoffsEnglish(Scene):
    """4K English Complexity Part 11: P, NP, NP-Complete & Tradeoffs."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_11_p_np_tradeoffs_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 11: P, NP & Tradeoffs",
            "Class P vs NP vs NP-Complete, Pseudo-Polynomial O(n*W) & Time-Space Tradeoffs",
            "Complexity Classes & Knapsack Code",
            "P / NP / Tradeoff Classification Matrix",
            "1. Class P: Polynomial-Time Solvable Problems",
            "P subset NP | Sorting, Shortest Path, MST run in O(N^k)",
            "Understand tractability, NP-Completeness, & Pseudo-Polynomial traps!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="P!=NP?", formula="P = Solve | NP = Verify | O(n*W) = Pseudo-Poly"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Bit-size b = log2(W) => W = 2^b makes O(n*W) exponential in bits!", color="#82AAFF"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#82AAFF", fill_opacity=0.18, stroke_color="#82AAFF", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "O(n * W) Knapsack fails when W = 10^9 because W is a number,\nNOT bit-length! Trade extra O(N) RAM for speed or roll arrays!",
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
            col_widths=[1.08, 1.06, 1.12, 1.10, 1.06],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.4,
        )

        # === SEGMENT 1: Class P Intro ===
        t0, t_end = ui["start_voice"]("seg_01_p_vs_np_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )
        ui["wait_until"](t0 + 12.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 2), color="#C3E88D")
        self.play(Create(r_box), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: NP & NP-Complete ===
        t0, t_end = ui["start_voice"]("seg_02_np_npc")
        ui["set_status"]("NP (Poly Verifiable) & NP-Complete (Hardest NP Problems)", "#FF6B6B")
        b2 = make_range_box(cells, ("A", 3), ("E", 5), color="#FF6B6B")
        sync_step(
            4, "#FF6B6B", "NP-C", "NP: Fast Check | NP-C: 1 in P => ALL NP in P!",
            "Sudoku, Traveling Salesman, SAT: easy to verify, hard to solve!",
            "2. Class NP & NP-Complete Reductions",
            "Verify proposed solution in O(N^k) vs solving in O(2^N)!",
            "NP-Complete links thousands of hard problems; if 1 is P, P == NP!",
            cells_specs=[((c, 4), v, "#FF6B6B", "#301218", "#FF6B6B", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("NP-Complete", "Hardest NP", "Poly Time", "TSP / 3-SAT", "Exp Best"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Pseudo-Polynomial Knapsack ===
        t0, t_end = ui["start_voice"]("seg_03_pseudo_polynomial")
        ui["set_status"]("0/1 Knapsack O(n*W) Trap: Pseudo-Polynomial Complexity", "#FFD166")
        b3 = make_range_box(cells, ("A", 6), ("E", 6), color="#FFD166")
        sync_step(
            7, "#FFD166", "Pseudo", "W=10^9 (30 bits), DP runs 10^9 => O(n * 2^b)!",
            "True polynomial scales in bit-length b = log2(W), NOT value W!",
            "3. Pseudo-Polynomial Trap: 0/1 Knapsack O(n*W)",
            "Fast when W <= 10^4; Exponential relative to input bits when W=10^9!",
            "O(n*W) depends on numeric value W, making it Pseudo-Polynomial!",
            cells_specs=[((c, 6), v, "#FFD166", "#2A220A", "#FFD166", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("0/1 Knapsack", "Value W loop", "b = log2(W)", "O(n * W)", "Pseudo-Poly"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Time vs Space Tradeoffs ===
        t0, t_end = ui["start_voice"]("seg_04_time_space_tradeoff")
        ui["set_status"]("Engineering Tradeoffs: Extra RAM -> Speed | Rolling -> Save RAM", "#C792EA")
        b4 = make_range_box(cells, ("A", 7), ("E", 9), color="#C792EA")
        sync_step(
            11, "#C792EA", "Trade", "Memo adds O(N) -> Fast | Rolling DP -> O(W) RAM",
            "Choose speed (Hash/Memo) vs memory conservation (Rolling/2-Ptr)!",
            "4. Time vs Space Tradeoffs in System Design",
            "Fib: O(2^N) -> O(N) with memo | DP space: O(N*W) -> O(W) rolling!",
            "Extra memory buys massive speed; rolling arrays slash RAM usage!",
            cells_specs=[((c, 7), v, "#C3E88D", "#142A24", "#C3E88D", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Hash / Memo", "Add O(N) RAM", "Save Time!", "TwoSum/FibDP", "O(1) / O(N)"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_pnp_summary_qr")
        ui["set_status"]("Part 11 Complete & Advanced Complexity Study Guide", "#4ECDC4")
        sync_step(
            13, "#4ECDC4", "Class", "P(Solve) | NP(Verify) | O(n*W) | Time <-> Space",
            "Always match data structure & algorithm to CPU vs RAM budgets!",
            "5. Complexity Classes & Tradeoffs Mastered!",
            "Grand Finale Next Part 12: 10 Tricky Snippets Solved Live!",
            "Classify P/NP, spot Pseudo-Poly traps, & balance Time vs Space!",
        )

        ui["wait_until"](t0 + 13.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_11_p_np_tradeoffs.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR NOTES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 11: P, NP & Tradeoffs", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• P = Poly Solve | NP = Poly Verify\n"
            "• NP-Complete = Hardest in NP\n"
            "• O(n*W) = Pseudo-Polynomial\n"
            "• Hash/Memo <-> Rolling Space Cuts",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_006_complexity-classes-and-performance-tradeoffs/10",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study P, NP & Tradeoffs Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Complexity Classes!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_11_p_np_tradeoffs_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC11PNPTradeoffsEnglish().render()
