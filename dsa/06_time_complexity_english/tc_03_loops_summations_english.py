"""English Complexity Series Part 3 (4K): Single, Independent & Dependent Nested Loops and Step-Counting Summations."""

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
    "seg_01_single_step_stride",
    "seg_02_independent_nested",
    "seg_03_dependent_triangle",
    "seg_04_early_break_tricky",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_single_step_stride": [
        ("Welcome to Coder & AccoTax! Complexity Part 3: Single & Nested Loop Analysis.", 0.000, 14.000),
        ("Fixed loop 0..100 => O(1) | Strided loop (i++, i--, i += 5) => N/5 = O(N)!", 14.000, 33.576),
    ],
    "seg_02_independent_nested": [
        ("Independent Loops: N x N => O(N^2) | M rows x N cols => O(M * N) (Not O(N^2)!).", 0.000, 18.000),
        ("3 Equal Nested Loops (i, j, k from 0..N-1) => Time Complexity = O(N^3)!", 18.000, 30.264),
    ],
    "seg_03_dependent_triangle": [
        ("Dependent Inner Loop (j = 0..i or i..N): 1+2+3+...+N = N(N+1)/2 Steps!", 0.000, 16.000),
        ("At N=100: 5,050 steps (~0.5 N^2), yet dropping 1/2 gives Big-O(N^2)!", 16.000, 30.264),
    ],
    "seg_04_early_break_tricky": [
        ("Interview Trap: Outer for(i=0..N) + Non-resetting while(j<N && a[j]<b[i]) j++!", 0.000, 16.000),
        ("Pointer j never resets -> advances at most N total steps -> 2N = O(N), NOT O(N^2)!", 16.000, 30.456),
    ],
    "seg_05_summary_qr": [
        ("Recap: Stride->O(N), Matrix->O(MN), Triangle->O(N^2), Monotone While->O(N)!", 0.000, 13.000),
        ("Scan QR or visit codernaccotax.co.in for our Loop Summation Solver!", 13.000, 23.136),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Constant vs Strided Single Loops:", "#82AAFF"),
    ("for (i = 0; i < 100; i++)      // Fixed => O(1)", "#C3E88D"),
    ("for (i = 0; i < N; i += 5)     // N/5   => O(N)", "#7CE0F7"),
    ("// 2. Independent & Multi-Var Nested Loops:", "#FFD166"),
    ("for(i=0..M-1) for(j=0..N-1)    // O(M * N)", "#4ECDC4"),
    ("for(i=0..N-1) for(j=0..N-1)    // O(N^2) / 3->N^3", "#FF6B6B"),
    ("// 3. Dependent Triangle Summation:", "#C792EA"),
    ("for (i = 0; i < N; i++)", "#C792EA"),
    ("  for (j = 0; j <= i; j++)     // 1+2+..+N", "#FFD166"),
    ("// Total = N(N+1)/2 (5050 @ N=100) => O(N^2)!", "#FF6B6B"),
    ("// 4. Tricky Monotonic While Loop (NO Reset!):", "#4ECDC4"),
    ("int j = 0; for (i = 0; i < N; i++)", "#C3E88D"),
    ("  while (j < N && a[j] < b[i]) j++; // Total N!", "#C3E88D"),
    ("// i moves N times, j moves N total => O(N)!", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Loop Pattern", "Bounds / Step", "Exact Count", "N = 100", "Big-O"],
    ["Fixed Loop", "0 to 100", "100", "100", "O(1)"],
    ["Stride +5", "0..N, i += 5", "N / 5", "20", "O(N)"],
    ["Square Nest", "0..N x 0..N", "N * N", "10,000", "O(N^2)"],
    ["Matrix M x N", "0..M x 0..N", "M * N", "M * N", "O(M * N)"],
    ["Cube Nest", "3 N-loops", "N * N * N", "1,000,000", "O(N^3)"],
    ["Triangle j<=i", "1+2+..+N", "N(N+1)/2", "5,050", "O(N^2)"],
    ["No-Reset Whl", "j never 0!", "N + N = 2N", "200", "O(N)!"],
    ["Summary", "Check Reset!", "Add Monotone", "Optimal", "Verified"],
]


class TC03LoopsSummationsEnglish(Scene):
    """4K English Complexity Part 3: Loop Step-Counting & Dependent Summations."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_03_loops_summations_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 3: Loop Analysis",
            "Strided Loops, M*N Matrices, Dependent Summations & Monotone While",
            "Loop Code Patterns & Bounds",
            "Iteration Count (N = 100) Matrix",
            "1. Fixed Loop O(1) vs Stride O(N)",
            "i++ or i += 5 or i-- => Always linear O(N)!",
            "Fixed bound 0..100 without N is O(1); i += 5 is still O(N)!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Loop", formula="Fixed 100 => O(1) | i += 5 => O(N)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Triangle 1+2+..+N = N(N+1)/2 -> O(N^2) | No-Reset = O(N)!", color="#C3E88D"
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
            "Dependent Triangle (j=i..N or 0..i) = N(N+1)/2 = 5,050 @ N=100 => O(N^2)\nNon-Resetting Inner While (Two Pointers): total N + N steps => O(N)!",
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
            col_widths=[1.08, 1.18, 1.18, 1.00, 0.98],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Fixed & Stride Loops ===
        t0, t_end = ui["start_voice"]("seg_01_single_step_stride")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#7CE0F7")
        sync_step(
            2, "#7CE0F7", "Stride", "i += 5 => N / 5 steps = O(N) | 0..100 => O(1)",
            "Constant step 1/5 is dropped; fixed 100 has no N!",
            "1. Strided Loop O(N) vs Constant Bound O(1)",
            "N=100: i+=5 runs 20x -> O(N) | 0..100 runs 100x -> O(1)",
            "i += 5 still grows linearly O(N); fixed bound 100 is O(1)!",
            cells_specs=[((c, 3), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Stride +5", "0..N, i += 5", "N / 5", "20", "O(N)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Independent Nested & M*N ===
        t0, t_end = ui["start_voice"]("seg_02_independent_nested")
        ui["set_status"]("Independent Nested Loops: O(N^2), O(M * N) & O(N^3)", "#4ECDC4")

        b2 = make_range_box(cells, ("A", 4), ("E", 6), color="#4ECDC4")
        sync_step(
            4, "#4ECDC4", "Matrix", "Rows M x Cols N => O(M * N) [NOT O(N^2)!]",
            "3 equal N-loops multiply N * N * N => O(N^3)",
            "2. Multi-Variable Matrix Loop: O(M * N) & O(N^3)",
            "Distinct inputs M, N stay distinct -> O(M * N)!",
            "M rows & N cols take O(M * N); 3 equal loops take O(N^3)!",
            cells_specs=[((c, 5), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Matrix M x N", "0..M x 0..N", "M * N", "M * N", "O(M * N)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Dependent Triangle Summation ===
        t0, t_end = ui["start_voice"]("seg_03_dependent_triangle")
        ui["set_status"]("Dependent Inner Loop: Arithmetic Series O(N^2)", "#FF6B6B")

        b3 = make_range_box(cells, ("A", 7), ("E", 7), color="#FF6B6B")
        sync_step(
            9, "#FF6B6B", "TriSum", "1 + 2 + .. + N = N(N+1)/2 = 5,050 -> O(N^2)!",
            "Even though half of N^2, dropping 1/2 gives O(N^2)!",
            "3. Dependent Triangle Loop: N(N+1)/2 => O(N^2)",
            "Bubble & Selection Sort both follow this 1+2+..+N sum!",
            "Arithmetic sum N(N+1)/2 = 5,050 at N=100 -> Still O(N^2)!",
            cells_specs=[((c, 7), v, "#FF6B6B", "#3A151B", "#FF6B6B", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Triangle j<=i", "1+2+..+N", "N(N+1)/2", "5,050", "O(N^2)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Tricky Non-Resetting While ===
        t0, t_end = ui["start_voice"]("seg_04_early_break_tricky")
        ui["set_status"]("Hidden Trap: Non-Resetting While Loop is O(N)!", "#C3E88D")

        b4 = make_range_box(cells, ("A", 8), ("E", 8), color="#C3E88D")
        sync_step(
            12, "#C3E88D", "NoReset", "j NEVER resets to 0 => Total N + N = 2N = O(N)!",
            "Count total increments of j across ALL iterations!",
            "4. Non-Resetting While Loop = Linear O(N)!",
            "for(i=0..N) + while(j<N) j++ => 200 ops @ N=100!",
            "Since j never resets, total inner iterations across run = N!",
            cells_specs=[((c, 8), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("No-Reset Whl", "j never 0!", "N + N = 2N", "200", "O(N)!"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 3 Loop Summary & Study QR Code", "#FFD166")

        b5 = make_range_box(cells, ("A", 9), ("E", 9), color="#FFD166")
        sync_step(
            0, "#FFD166", "Recap", "Stride=O(N) | M*N | Triangle=O(N^2) | Monotone=O(N)",
            "Always trace total pointer movement before multiplying!",
            "5. Loop Step-Counting Mastery Complete",
            "Next Part 4: Why & How Logarithms O(log N) Work!",
            "Check if inner pointer resets before assuming O(N^2)!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Summary", "Check Reset!", "Add Monotone", "Optimal", "Verified"))],
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 12.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_03_loops_summations.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR LOOP LABS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 3: Loop Summations", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Strided i += K => Still O(N)\n"
            "• Matrix M Rows x N Cols => O(M*N)\n"
            "• Triangle 1+2+..+N => O(N^2)\n"
            "• Non-Resetting While => O(N)!",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_002_time-complexity-loop-analysis-and-step-counting/10",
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
            Transform(ui["right_hdr_lbl"], Text("Study Loop Analysis Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Loop Step Solver!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_03_loops_summations_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC03LoopsSummationsEnglish().render()
