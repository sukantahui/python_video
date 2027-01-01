"""English Complexity Series Part 7 (4K): Recursion Trees & Master Theorem Cases 1, 2, 3."""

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
    "seg_01_recurrence_intro",
    "seg_02_two_patterns",
    "seg_03_recursion_tree",
    "seg_04_master_theorem",
    "seg_05_master_examples_qr",
]

SEGMENT_CUES = {
    "seg_01_recurrence_intro": [
        ("Welcome to Coder & AccoTax! Complexity Part 7: Recursion Tree & Master Theorem!", 0.000, 12.500),
        ("Convert recursive code to Recurrence Relation: T(N) = a*T(N/b) + f(N).", 12.500, 30.024),
    ],
    "seg_02_two_patterns": [
        ("Linear Recursion: T(N) = T(N-1) + O(1) -> single chain, total O(N)!", 0.000, 18.500),
        ("Branching Recursion (Fib): T(N) = T(N-1)+T(N-2)+O(1) -> O(2^N) Exponential!", 18.500, 36.024),
    ],
    "seg_03_recursion_tree": [
        ("Merge Sort Tree: T(N) = 2T(N/2) + O(N) -> Every level sums to N!", 0.000, 20.000),
        ("Total levels = log2(N), each level costs N -> Total Time = O(N log N)!", 20.000, 36.000),
    ],
    "seg_04_master_theorem": [
        ("Master Theorem: T(N) = aT(N/b) + O(N^d) | Critical exponent c = log_b(a)!", 0.000, 15.500),
        ("Case 1 (d < c): O(N^log_b a) | Case 2 (d == c): O(N^d log N)!", 15.500, 34.500),
        ("Case 3 (d > c): Root dominates -> Theta(N^d)!", 34.500, 45.792),
    ],
    "seg_05_master_examples_qr": [
        ("Quick Drills: Binary Search = O(log N) | Strassen Matrix Mult = O(N^2.81)!", 0.000, 28.500),
        ("Scan QR or visit codernaccotax.co.in for Recursion Tree notes & quizzes!", 28.500, 40.320),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Linear Recursion -> O(N):", "#82AAFF"),
    ("int fact(int n) { return n<=1 ? 1 : n*fact(n-1); }", "#C3E88D"),
    ("// 2. Branching Recursion -> O(2^N):", "#FF6B6B"),
    ("int fib(int n) { return n<=1 ? n : fib(n-1)+fib(n-2); }", "#FF6B6B"),
    ("// 3. Divide & Conquer (Merge Sort):", "#7CE0F7"),
    ("// T(N) = 2*T(N/2) + O(N) -> log2(N) levels * N", "#4ECDC4"),
    ("// 4. Master Theorem: T(N) = a*T(N/b) + O(N^d)", "#C792EA"),
    ("// Critical value c = log_b(a):", "#FFD166"),
    ("// Case 1 (d < c): Leaf heavy  -> O(N^(log_b a))", "#FF6B6B"),
    ("// Case 2 (d == c): Equal lvls -> O(N^d * log N)", "#C3E88D"),
    ("// Case 3 (d > c): Root heavy  -> O(N^d)", "#7CE0F7"),
    ("// Drills:", "#82AAFF"),
    ("// Binary Search: a=1, b=2, d=0 -> O(log N)", "#C3E88D"),
    ("// Strassen:      a=7, b=2, d=2 -> O(N^2.81)", "#FFD166"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algorithm", "Recurrence T(N)", "a, b, d", "Master Case", "Complexity"],
    ["Factorial", "T(N-1) + O(1)", "Linear", "Subtract 1", "O(N)"],
    ["Naive Fib", "T(N-1)+T(N-2)+1", "2 branches", "Exp Tree", "O(2^N)"],
    ["Merge Sort", "2T(N/2) + O(N)", "a=2,b=2,d=1", "Case 2: d==c", "O(N log N)"],
    ["Case 1", "d < log_b(a)", "Leaf Heavy", "Theta(N^c)", "O(N^log_b a)"],
    ["Case 2", "d == log_b(a)", "Balanced", "Mult log N", "O(N^d log N)"],
    ["Case 3", "d > log_b(a)", "Root Heavy", "Root Wins", "O(N^d)"],
    ["Bin Search", "T(N/2) + O(1)", "a=1,b=2,d=0", "Case 2 (c=0)", "O(log N)"],
    ["Strassen", "7T(N/2) + O(N^2)", "c=log2(7)", "Case 1: 2<2.81", "O(N^2.81)"],
]


class TC07RecursionMasterEnglish(Scene):
    """4K English Complexity Part 7: Recursion Trees & Master Theorem."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_07_recursion_master_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 7: Recursion & Master",
            "Recurrence Relations, Level-Sum Trees & Master Theorem Cases 1, 2, 3",
            "Recurrence Code & Master Rules",
            "Recursion Tree & Master Theorem Matrix",
            "1. Recurrence Relation: T(N) = a*T(N/b) + f(N)",
            "Count branching factor 'a', shrink rate 'b', work f(N)",
            "Convert recursive functions into T(N) recurrence relations first!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="T(N)", formula="a*T(N/b) + O(N^d) | Compare d vs log_b(a)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Case 1: d < c | Case 2: d == c (*logN) | Case 3: d > c", color="#82AAFF"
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
            "Recursion Tree Depth = steps to hit base case T(1)\nTotal Cost = Sum of work across ALL nodes at EVERY level!",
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
            col_widths=[1.00, 1.24, 1.06, 1.12, 1.00],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.4,
        )

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_recurrence_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )
        ui["wait_until"](t0 + 12.5)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#82AAFF")
        self.play(Create(r_box), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Linear vs Branching ===
        t0, t_end = ui["start_voice"]("seg_02_two_patterns")
        ui["set_status"]("Linear Subtraction T(N-1) vs Branching Fib 2^N", "#FF6B6B")
        b2 = make_range_box(cells, ("A", 2), ("E", 3), color="#FF6B6B")
        sync_step(
            3, "#FF6B6B", "T(N-1)", "Fact: O(N) single chain | Fib: 2 branches => O(2^N)!",
            "Subtracting 1 creates N levels; 2 calls per level = 2^N!",
            "2. Linear O(N) vs Exponential Branching O(2^N)",
            "T(N-1)+1 = O(N) | T(N-1)+T(N-2)+1 = O(2^N) Exponential!",
            "Single branch adds up linearly; 2 branches explode to 2^N!",
            cells_specs=[((c, 3), v, "#FF6B6B", "#301218", "#FF6B6B", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Naive Fib", "T(N-1)+T(N-2)+1", "2 branches", "Exp Tree", "O(2^N)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Recursion Tree Level Sum ===
        t0, t_end = ui["start_voice"]("seg_03_recursion_tree")
        ui["set_status"]("Merge Sort Tree: log2(N) Levels x N Work per Level", "#7CE0F7")
        b3 = make_range_box(cells, ("A", 4), ("E", 4), color="#7CE0F7")
        sync_step(
            5, "#7CE0F7", "Tree", "Lvl0:N | Lvl1:N | ... log2(N) lvls => O(N log N)",
            "log2(N) tree height * N work on every single level!",
            "3. Merge Sort Recursion Tree: O(N log N)",
            "Depth = log2(N) until subproblem size reaches 1",
            "Each level sums to N across log2(N) levels -> O(N log N)!",
            cells_specs=[((c, 4), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Merge Sort", "2T(N/2) + O(N)", "a=2,b=2,d=1", "Case 2: d==c", "O(N log N)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Master Theorem Cases 1, 2, 3 ===
        t0, t_end = ui["start_voice"]("seg_04_master_theorem")
        ui["set_status"]("Master Theorem: Compare Work Exponent d vs log_b(a)", "#C792EA")
        b4 = make_range_box(cells, ("A", 5), ("E", 7), color="#C792EA")
        sync_step(
            9, "#C792EA", "Master", "Case1(d<c):N^c | Case2(d=c):N^d logN | Case3:N^d",
            "Compare work power d with critical exponent c = log_b(a)!",
            "4. Master Theorem: Three Cases (d vs log_b a)",
            "Leaves Heavy -> O(N^c) | Equal -> O(N^d log N) | Root -> O(N^d)",
            "Case 1 leaves win, Case 2 multiply log N, Case 3 root wins!",
            cells_specs=[((c, 6), v, "#C3E88D", "#142A24", "#C3E88D", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Case 2", "d == log_b(a)", "Balanced", "Mult log N", "O(N^d log N)"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Drills & QR ===
        t0, t_end = ui["start_voice"]("seg_05_master_examples_qr")
        ui["set_status"]("Master Theorem Drills & Online Interactive Notes", "#FFD166")
        b5 = make_range_box(cells, ("A", 8), ("E", 9), color="#FFD166")
        sync_step(
            13, "#FFD166", "Drills", "BinSrch: O(log N) | Strassen: N^(log2 7)=N^2.81",
            "a=1,b=2,d=0 => Case 2 O(logN) | a=7,b=2,d=2 => Case 1 N^2.81",
            "5. Binary Search O(log N) & Strassen O(N^2.81)",
            "Next Part 8: sqrt(N) Primality, Harmonic N log N & Sieve!",
            "Master Theorem solves Divide-and-Conquer recurrences instantly!",
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 28.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_07_recursion_master.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR NOTES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 7: Recursion & Master", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Linear T(N-1)+1 = O(N) vs Fib 2^N\n"
            "• Merge Sort Tree: log N lvls * N\n"
            "• Master: compare d vs log_b(a)\n"
            "• Case 2 Balanced: mult by log N",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_003_recurrence-relations-and-divide-and-conquer/10",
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
            Transform(ui["right_hdr_lbl"], Text("Study Recurrence Trees Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Master Theorem Quiz!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_07_recursion_master_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC07RecursionMasterEnglish().render()
