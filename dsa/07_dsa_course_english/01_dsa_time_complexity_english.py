"""English DSA Course Part 1 (4K): Time & Space Complexity Analysis (3-Step Recipe, Loop Patterns, M+N, Recursion Trees, Call Stack & n=1000 Scale)."""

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
    "seg_01_recipe_notations",
    "seg_02_loop_patterns",
    "seg_03_branches_inputs",
    "seg_04_recursion_space",
    "seg_05_scale_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_recipe_notations": [
        ("Welcome to Coder & AccoTax! DSA Course Part 1: Time & Space Complexity.", 0.000, 11.000),
        ("3-Step Recipe: Count Ops, Drop Constants & Lower Terms -> 3n^2+5n+2 = O(n^2)!", 11.000, 26.500),
        ("Worst Case = Big-O (O), Best Case = Omega (Ω), Tight Bound = Theta (Θ)!", 26.500, 35.376),
    ],
    "seg_02_loop_patterns": [
        ("Loop Trick (n = 16): Single Loop 0..n-1 runs 16 times -> Big-O(n)!", 0.000, 16.500),
        ("Halving Loop (i /= 2): 16->8->4->2->1 takes only 4 steps -> O(log n)!", 16.500, 28.500),
        ("Triangle Nested Loop (j = i..n) sums 136 steps -> still O(n^2)!", 28.500, 39.864),
    ],
    "seg_03_branches_inputs": [
        ("Sequential Loops (Distinct M & N inputs) -> O(M) + O(N) = O(M + N)!", 0.000, 16.500),
        ("if-else Branch picks the heavier worst case -> max(O(1), O(n)) = O(n)!", 16.500, 28.824),
    ],
    "seg_04_recursion_space": [
        ("Factorial: n active frames on Call Stack -> Time O(n), Aux Space O(n)!", 0.000, 11.000),
        ("Binary Search = O(log n) | Merge Sort (log n lvls x n work) = O(n log n)!", 11.000, 26.500),
        ("Naive Fibonacci spawns 2 children per node -> Exponential O(2^n)!", 26.500, 36.192),
    ],
    "seg_05_scale_summary_qr": [
        ("n=1000 Scale: O(1)=1 | O(log n)≈10 | O(n)=1000 | O(n log n)≈10k | O(n^2)=1M!", 0.000, 16.500),
        ("Auxiliary Space = Extra Heap Memory + Recursion Call Stack frames!", 16.500, 25.000),
        ("Scan QR or visit codernaccotax.co.in for Notes & Interactive Solver!", 25.000, 34.968),
    ],
}

COMP_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Golden 3-Step Complexity Recipe:", "#82AAFF"),
    ("Count Ops -> Drop Constants -> Drop Lower Terms", "#C3E88D"),
    ("3n^2 + 5n + 2  =>  O(n^2) [Worst] | Ω [Best] | Θ", "#7CE0F7"),
    ("// 2. Loop Patterns in 3 Seconds (n = 16):", "#7CE0F7"),
    ("for(i=0; i<n; i++)         -> 16 ops  -> O(n)", "#C3E88D"),
    ("for(i=n; i>=1; i/=2)       -> 4 ops   -> O(log n)", "#FFD166"),
    ("for(i=0..n) for(j=i..n)    -> 136 ops -> O(n^2)", "#FF6B6B"),
    ("// 3. Sequential Loops & if-else Trap:", "#FFD166"),
    ("Loop(M) + Loop(N)          -> O(M + N) [NOT O(n)!]", "#4ECDC4"),
    ("if(cond) O(1) else O(n)    -> Worst: O(n)", "#C3E88D"),
    ("// 4. Recursion & Call Stack Aux Space:", "#C792EA"),
    ("fact(n): n frames  -> Time O(n), Space O(n)", "#C792EA"),
    ("mergeSort: 2T(n/2)+n -> O(n log n), Aux O(n)", "#82AAFF"),
    ("fib(n): 2 children/node -> Time O(2^n), Spc O(n)", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Pattern", "Code / Rule", "n=16", "Time", "Aux Spc"],
    ["Poly Eq", "3n^2 + 5n + 2", "850", "O(n^2)", "O(1)"],
    ["Single", "for(0..n-1)", "16", "O(n)", "O(1)"],
    ["Halving", "i /= 2 loop", "4", "O(log n)", "O(1)"],
    ["Triangle", "j = i..n", "136", "O(n^2)", "O(1)"],
    ["Two Loops", "LoopM + LoopN", "M+N", "O(M+N)", "O(1)"],
    ["Fact(n)", "T(n-1)+1", "16", "O(n)", "O(n)"],
    ["MergeSort", "2T(n/2)+n", "64", "O(n logn)", "O(n)"],
    ["Fib(n)", "2 children", "65536", "O(2^n)", "O(n)"],
]


class DSATimeComplexityEnglish(Scene):
    """4K English DSA Course Part 1: Time & Space Complexity Analysis."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "01_dsa_time_complexity_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "DSA 01: Time & Space Complexity",
            "3-Step Recipe, Loop Counting, Big-O/Omega/Theta, Recursion & Call Stack",
            "Complexity Rules & Code Patterns",
            "Complexity Matrix (n = 16 -> 1000)",
            "Rule: Count Dominant Ops -> Drop Constants -> Drop Lower Terms!",
            "O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n)",
            "Auxiliary Space = Extra Memory + Recursion Call Stack frames!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Rule", formula="3n^2 + 5n + 2  ==>  O(n^2)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Bounds: Big-O (Worst) | Omega Ω (Best) | Theta Θ (Tight)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            COMP_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Loop Trick: += 1 -> O(n) | *= 2 or /= 2 -> O(log n) | Nested -> O(n^2)\nBranching Calls (2 children per node): Fibonacci -> O(2^n)!",
            font="Consolas",
            font_size=6.9,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def sync_step(line_idx: int, col: str, cell_ref: str, formula: str, syntax: str, mode_txt: str, vars_txt: str, trace_txt: str, cells_specs=None, extra_anims=None, run_time: float = 0.45):
            nt = Text(trace_txt, font_size=15.0, color=col).move_to(ui["trace_text"].get_center())
            nb = SurroundingRectangle(nt, color=col, buff=0.13, corner_radius=0.08)
            anims = [
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                Transform(fbar["name_lbl"], Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(fbar["name_box"].get_center())),
                Transform(fbar["formula_lbl"], Text(formula, font="Consolas", font_size=10.5, color=col, weight=BOLD).move_to(fbar["f_anchor"], aligned_edge=LEFT)),
                fbar["outer"].animate.set_stroke(col),
                Transform(sbar["syn_lbl"], Text(syntax, font="Consolas", font_size=6.7, color=col, weight=BOLD).move_to(sbar["s_anchor"], aligned_edge=LEFT)),
                sbar["outer"].animate.set_stroke(col),
                sbar["tag_box"].animate.set_stroke(col),
                Transform(ui["mode_txt"], Text(mode_txt, font_size=13.5, color=col, weight=BOLD).move_to(ui["mode_pill"].get_center())),
                Transform(ui["vars_txt"], Text(vars_txt, font="Consolas", font_size=13.0, color="#EAEAF2").move_to(ui["vars_pill"].get_center())),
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
            col_widths=[1.16, 1.38, 0.78, 1.05, 1.05],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.9,
        )

        # === SEGMENT 1: 3-Step Recipe & Big-O / Omega / Theta ===
        t0, t_end = ui["start_voice"]("seg_01_recipe_notations")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.5)
        poly_box = make_range_box(cells, ("A", 2), ("E", 2), color="#C3E88D")
        sync_step(
            2, "#C3E88D", "Step3", "3n^2 + 5n + 2 -> Drop 3 & 5n+2 -> O(n^2)",
            "Big-O (O): Upper/Worst | Omega (Ω): Lower/Best | Theta (Θ): Tight",
            "3-Step Recipe: Dominant Ops -> Drop Constants -> Drop Lower",
            "Example: 3n^2 + 5n + 2 simplifies cleanly to Big-O of n^2!",
            "Use Big-O for Worst Case, Omega for Best Case, Theta for Tight!",
            cells_specs=[((c, 2), v, "#C3E88D", "#142A24", "#C3E88D", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Poly Eq", "3n^2 + 5n + 2", "850", "O(n^2)", "O(1)"))],
            extra_anims=[Create(poly_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Loop Patterns (n = 16) ===
        t0, t_end = ui["start_voice"]("seg_02_loop_patterns")
        ui["set_status"]("Loop Patterns at n = 16: O(n), O(log n) & O(n^2)", "#7CE0F7")

        ui["wait_until"](t0 + 8.5)
        b_single = make_range_box(cells, ("A", 3), ("E", 3), color="#C3E88D")
        sync_step(
            4, "#C3E88D", "Loop1", "for(i=0; i<n; i++) -> 16 steps -> O(n)",
            "Linear Loop: i++ visits all 16 elements once -> O(n)",
            "Single Loop (n = 16): Runs 16 iterations -> Big-O of n",
            "Step +1 each iteration means linear growth O(n)",
            "i=0 to n-1 at n=16 takes 16 steps -> O(n)!",
            cells_specs=[((c, 3), v, "#C3E88D", "#142A24", "#C3E88D", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Single", "for(0..n-1)", "16", "O(n)", "O(1)"))],
            extra_anims=[Transform(poly_box, b_single)],
        )

        ui["wait_until"](t0 + 16.5)
        b_half = make_range_box(cells, ("A", 4), ("E", 4), color="#FFD166")
        sync_step(
            5, "#FFD166", "LogN", "i=16 -> 8 -> 4 -> 2 -> 1 (4 steps) -> O(log n)",
            "Halving Loop (i /= 2) or Doubling (i *= 2) -> O(log2 n)",
            "Halving Loop (n = 16): Only 4 steps -> Big-O of log n!",
            "16 -> 8 -> 4 -> 2 -> 1 stops in log2(16) = 4 steps",
            "Dividing or multiplying by 2 each step gives O(log n)!",
            cells_specs=[((c, 4), v, "#FFD166", "#2A220A", "#FFD166", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Halving", "i /= 2 loop", "4", "O(log n)", "O(1)"))],
            extra_anims=[Transform(poly_box, b_half)],
        )

        ui["wait_until"](t0 + 28.5)
        b_tri = make_range_box(cells, ("A", 5), ("E", 5), color="#FF6B6B")
        sync_step(
            6, "#FF6B6B", "Nest", "j = i..n -> n(n+1)/2 = 136 steps -> O(n^2)",
            "Triangle Loop: 16+15+..+1 = 136 -> Still Quadratic O(n^2)!",
            "Nested Triangle Loop: 136 steps at n=16 -> Big-O of n^2!",
            "n*(n+1)/2 = 0.5*n^2 + 0.5*n -> drop 0.5 & 0.5n -> O(n^2)",
            "Even when j starts at i, nested loops stay O(n^2)!",
            cells_specs=[((c, 5), v, "#FF6B6B", "#3A151B", "#FF6B6B", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Triangle", "j = i..n", "136", "O(n^2)", "O(1)"))],
            extra_anims=[Transform(poly_box, b_tri)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Sequential Loops (M + N) & if-else Worst Case ===
        t0, t_end = ui["start_voice"]("seg_03_branches_inputs")
        ui["set_status"]("Sequential Loops O(M + N) & if-else Worst Case", "#4ECDC4")

        b_mn = make_range_box(cells, ("A", 6), ("E", 6), color="#4ECDC4")
        sync_step(
            8, "#4ECDC4", "M + N", "Loop1(M) + Loop2(N) -> O(M + N) [Distinct!]",
            "Independent Inputs Rule: Separate loops ADD -> O(M + N)",
            "Two Loops (M and N): Different inputs -> O(M + N), not O(n)!",
            "Never merge M and N unless both inputs are guaranteed equal",
            "Sequential independent loops take O(M + N) time!",
            cells_specs=[((c, 6), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Two Loops", "LoopM + LoopN", "M+N", "O(M+N)", "O(1)"))],
            extra_anims=[Transform(poly_box, b_mn)],
        )

        ui["wait_until"](t0 + 16.5)
        sync_step(
            9, "#C3E88D", "IfElse", "if (cond) O(1) else O(n) -> Worst: O(n)",
            "Branching Rule: Total Time = max(Branch 1, Branch 2)",
            "if-else Branch: Only worst (heavier) branch counts -> O(n)!",
            "Take max(O(1), O(n)) = O(n) for Big-O worst-case guarantee",
            "Big-O measures the heaviest path taken in if-else conditions!",
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Recursion Trees & Call Stack Auxiliary Space ===
        t0, t_end = ui["start_voice"]("seg_04_recursion_space")
        ui["set_status"]("Recursion & Auxiliary Call Stack Space", "#C792EA")

        b_fact = make_range_box(cells, ("A", 7), ("E", 7), color="#C792EA")
        sync_step(
            11, "#C792EA", "Fact", "T(n) = T(n-1) + O(1) -> Time O(n), Space O(n)",
            "Factorial Call Stack holds n active frames -> Aux Space O(n)",
            "Factorial Recursion: n frames on Call Stack -> Time & Space O(n)!",
            "Iterative loop = O(1) space; recursion uses O(n) call stack",
            "Call Stack depth equals Auxiliary Space in recursive code!",
            cells_specs=[((c, 7), v, "#C792EA", "#231538", "#C792EA", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Fact(n)", "T(n-1)+1", "16", "O(n)", "O(n)"))],
            extra_anims=[Transform(poly_box, b_fact)],
        )

        ui["wait_until"](t0 + 11.0)
        b_ms = make_range_box(cells, ("A", 8), ("E", 8), color="#82AAFF")
        sync_step(
            12, "#82AAFF", "Merge", "Binary Search: O(log n) | MergeSort: O(n log n)",
            "Merge Sort: log n levels * n work/level -> O(n log n), Aux O(n)",
            "Binary Search = O(log n) | Merge Sort = O(n log n), Aux O(n)",
            "Merge Sort splits in log n levels and merges n items each level",
            "Temporary merge array requires O(n) auxiliary space!",
            cells_specs=[((c, 8), v, "#82AAFF", "#121D35", "#82AAFF", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("MergeSort", "2T(n/2)+n", "64", "O(n logn)", "O(n)"))],
            extra_anims=[Transform(poly_box, b_ms)],
        )

        ui["wait_until"](t0 + 26.5)
        b_fib = make_range_box(cells, ("A", 9), ("E", 9), color="#FF6B6B")
        sync_step(
            13, "#FF6B6B", "Fib", "T(n)=T(n-1)+T(n-2)+1 (2 children) -> O(2^n)",
            "Branching Tree: Each node spawns 2 children -> Exponential O(2^n)",
            "Naive Fibonacci: Each node creates 2 children -> Time O(2^n)!",
            "Tree has depth n -> Space = O(n), but ~2^n total calls (65,536!)",
            "Memoization (DP) cuts Fibonacci from O(2^n) down to O(n)!",
            cells_specs=[((c, 9), v, "#FF6B6B", "#3A151B", "#FF6B6B", 6.9) for c, v in zip(("A", "B", "C", "D", "E"), ("Fib(n)", "2 children", "65536", "O(2^n)", "O(n)"))],
            extra_anims=[Transform(poly_box, b_fib)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Growth Scale at n = 1000 & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_scale_summary_qr")
        ui["set_status"]("Growth Scale (n = 1000) & Auxiliary Space", "#FFD166")

        scale_specs = [
            (("C", 1), "n=1000", "#FFFFFF", "#1D3D63", "#FFD166", 6.8),
            (("C", 2), "1,000,000", "#FF6B6B", "#3A151B", "#FF6B6B", 6.4),
            (("C", 3), "1000", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("C", 4), "~10", "#4ECDC4", "#10292D", "#4ECDC4", 6.9),
            (("C", 5), "~1M", "#FF6B6B", "#3A151B", "#FF6B6B", 6.9),
            (("C", 8), "~10000", "#82AAFF", "#121D35", "#82AAFF", 6.8),
            (("C", 9), "HUGE!", "#FF6B6B", "#3A151B", "#FF6B6B", 6.8),
        ]
        b_colc = make_range_box(cells, ("C", 1), ("C", 9), color="#FFD166")
        sync_step(
            2, "#FFD166", "1000", "O(1)=1 | log=10 | n=1000 | nlogn=10k | n^2=1M!",
            "Growth Hierarchy at n=1000: O(log n)=10 vs O(n^2)=1,000,000!",
            "At n=1000: O(log n)≈10, O(n)=1000, O(n log n)≈10k, O(n^2)=1M!",
            "Always look for O(log n), O(n), or O(n log n) over O(n^2)!",
            "Auxiliary Space = Extra Memory beyond original input array!",
            cells_specs=scale_specs,
            extra_anims=[Transform(poly_box, b_colc)],
        )

        ui["wait_until"](t0 + 24.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_time_complexity_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR COMPLEXITY GUIDE", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Time & Space Complexity", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 3-Step Rule & Big-O / Ω / Θ\n"
            "• Loops: O(n), O(log n), O(n^2)\n"
            "• Recursion Trees & Call Stack\n"
            "• Growth Scale (n=1000 Cheat)",
            font="Consolas",
            font_size=6.6,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/000_000_how-to-calculate-time-complexity-easy-guide/0",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, poly_box)),
            Transform(ui["right_hdr_lbl"], Text("Study Complexity Guide Online", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for interactive solver!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "01_dsa_time_complexity_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        DSATimeComplexityEnglish().render()
