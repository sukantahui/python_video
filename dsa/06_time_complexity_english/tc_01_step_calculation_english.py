"""English Complexity Series Part 1 (4K): Step-by-Step Time Complexity Calculation & 5 Golden Rules."""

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
    "seg_01_what_is_tc",
    "seg_02_line_by_line",
    "seg_03_drop_constants",
    "seg_04_multi_blocks",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_what_is_tc": [
        ("Welcome to Coder & AccoTax! Time Complexity Part 1: Step Calculation & 5 Rules.", 0.000, 14.000),
        ("Time Complexity measures operation growth vs N (not seconds!) | a + b = O(1).", 14.000, 32.256),
    ],
    "seg_02_line_by_line": [
        ("Line-by-Line Sum: sum=0 (1x) | for i < N (N+1 checks, N i++).", 0.000, 16.000),
        ("Body sum += a[i] (N times) + return sum (1 time) -> Total = 3N + 3 steps!", 16.000, 32.688),
    ],
    "seg_03_drop_constants": [
        ("Rule 1: Drop Constants -> 3N + 3 simplifies to O(N) Linear Time!", 0.000, 16.000),
        ("Rule 2: Keep Dominant Power -> 5N^2 + 100N + 500 = O(N^2) (N=10k => 10^8)!", 16.000, 33.792),
    ],
    "seg_04_multi_blocks": [
        ("Sequential Loops ADD: Loop(N) + Loop(N) = 2N -> O(N)!", 0.000, 14.000),
        ("Nested Loops MULTIPLY: N * N -> O(N^2) | if-else takes MAX branch -> O(N)!", 14.000, 30.672),
    ],
    "seg_05_summary_qr": [
        ("5 Golden Rules: Count -> Add Seq -> Mult Nest -> Max Branch -> Drop Constants!", 0.000, 12.500),
        ("Scan QR or visit codernaccotax.co.in for our interactive Complexity Solver!", 12.500, 23.616),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Constant Operation O(1):", "#82AAFF"),
    ("int c = a + b;           // 1 step -> O(1)", "#C3E88D"),
    ("// 2. Line-by-Line Array Sum Count:", "#7CE0F7"),
    ("int sum = 0;             // 1 time", "#C3E88D"),
    ("for (i=0; i<N; i++)      // N+1 checks + N i++", "#FFD166"),
    ("    sum += a[i];         // N times", "#4ECDC4"),
    ("return sum;              // 1 time => 3N + 3", "#82AAFF"),
    ("// 3. Simplify (Constants & Lower Terms):", "#C792EA"),
    ("3N + 3 => O(N) | 5N^2 + 100N + 500 => O(N^2)", "#C792EA"),
    ("// 4. Sequential vs Nested vs Branching:", "#FFD166"),
    ("Loop(N) + Loop(N)        // 2N      => O(N)", "#C3E88D"),
    ("for(N) { for(N) { ... }} // N * N   => O(N^2)", "#FF6B6B"),
    ("if(c) O(1) else O(N)     // max()   => O(N)", "#7CE0F7"),
    ("// Always rate of growth as N grows large!", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Line / Code", "Exec Count", "Raw Formula", "Simplified", "Class"],
    ["a + b", "1 step", "1", "O(1)", "Constant"],
    ["int sum = 0", "1 time", "1", "O(1)", "Init"],
    ["for i < N", "N + 1 chk", "N + 1", "O(N)", "Loop Hdr"],
    ["sum += a[i]", "N + N ops", "2N + 1", "Total 3N+3", "Linear"],
    ["Poly Eq", "5N^2+100N+500", "N=10k->10^8", "O(N^2)", "Quadratic"],
    ["Sequential", "LoopN + LoopN", "N + N = 2N", "O(N)", "Add Rule"],
    ["Nested", "LoopN * LoopN", "N * N", "O(N^2)", "Mult Rule"],
    ["if-else", "O(1) vs O(N)", "max(1, N)", "O(N)", "Max Brnch"],
]


class TC01StepCalculationEnglish(Scene):
    """4K English Complexity Part 1: Step-by-Step Time Complexity Calculation."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_01_step_calc_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 1: Step Calculation",
            "Line-by-Line Operation Counting, Drop Constants & 5 Golden Rules",
            "Code Snippets & Operation Counts",
            "Step Count & Simplification Table",
            "1. Growth Rate (Not Wall-Clock Seconds!)",
            "Fast & Slow CPUs differ; Primitive op (a+b) = O(1)",
            "Time Complexity counts operations vs input size N, not seconds!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Ops", formula="Count Ops -> Simplify => Big-O Growth"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="5 Rules: Count | Add Seq | Mult Nest | Max Branch | Drop", color="#C3E88D"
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
            "Sequential Loops -> ADD (N + N = O(N)) | Nested Loops -> MULTIPLY (O(N^2))\nDrop multipliers (3N -> N) and lower powers (5N^2 + 100N -> O(N^2))!",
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
            col_widths=[1.02, 1.24, 1.22, 1.00, 0.94],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: What is Time Complexity ===
        t0, t_end = ui["start_voice"]("seg_01_what_is_tc")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 14.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 2), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "O(1)", "int c = a + b => 1 Primitive Op = O(1) Constant",
            "Measures how operations grow as input size N grows!",
            "1. Growth Rate vs Input N: O(1) Constant Time",
            "a + b takes 1 unit regardless of hardware speed!",
            "Single primitive operation takes O(1) Constant Time!",
            cells_specs=[((c, 2), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("a + b", "1 step", "1", "O(1)", "Constant"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Line-by-Line Sum ===
        t0, t_end = ui["start_voice"]("seg_02_line_by_line")
        ui["set_status"]("Line-by-Line Step Counting on Array Sum", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 3), ("E", 5), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "Lines", "sum=0(1) + for(N+1) + body(2N) + ret(1) = 3N+3",
            "Loop header runs N + 1 times including exit check!",
            "2. Line-by-Line Sum: 1 + (N+1) + 2N + 1 = 3N + 3",
            "N=100 => 303 basic ops | Grows linearly with N",
            "Exact line-by-line total count = 3N + 3 primitive steps!",
            cells_specs=[((c, 5), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("sum += a[i]", "N + N ops", "2N + 1", "Total 3N+3", "Linear"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Drop Constants & Lower Terms ===
        t0, t_end = ui["start_voice"]("seg_03_drop_constants")
        ui["set_status"]("Rule 1 & 2: Drop Constants & Keep Dominant Power", "#C792EA")

        b3 = make_range_box(cells, ("A", 6), ("E", 6), color="#C792EA")
        sync_step(
            8, "#C792EA", "Drop", "3N+3 -> O(N) | 5N^2 + 100N + 500 -> O(N^2)",
            "At N = 10,000, N^2 = 10^8 dwarfs 100N and 500!",
            "3. Simplify: 5N^2 + 100N + 500 => O(N^2)",
            "Drop multiplier 5 and lower terms 100N + 500!",
            "Drop constants and lower powers -> keep dominant O(N^2)!",
            cells_specs=[((c, 6), v, "#C792EA", "#231538", "#C792EA", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Poly Eq", "5N^2+100N+500", "N=10k->10^8", "O(N^2)", "Quadratic"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Sequential, Nested & if-else ===
        t0, t_end = ui["start_voice"]("seg_04_multi_blocks")
        ui["set_status"]("Sequential (Add), Nested (Multiply) & if-else (Max)", "#FFD166")

        b4 = make_range_box(cells, ("A", 7), ("E", 9), color="#FFD166")
        sync_step(
            11, "#FFD166", "Rules", "Seq: N+N = O(N) | Nest: N*N = O(N^2) | Max Brnch",
            "Only one branch runs in if-else -> take worst O(N)!",
            "4. Add Sequential, Multiply Nested, Max in if-else",
            "2 separate N-loops = O(N) | Nested N-loops = O(N^2)",
            "Sequential adds (O(N)), Nested multiplies (O(N^2))!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("if-else", "O(1) vs O(N)", "max(1, N)", "O(N)", "Max Brnch"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 1 Summary & Interactive Complexity Solver", "#4ECDC4")

        sync_step(
            0, "#4ECDC4", "5Rules", "Count -> Add Seq -> Mult Nest -> Max -> Drop!",
            "Apply these 5 rules to analyze any iterative code!",
            "5. 5 Golden Complexity Rules Mastered!",
            "Next Part 2: Big-O, Omega, Theta & Best/Avg/Worst",
            "5 Golden Rules make calculating Time Complexity effortless!",
        )

        ui["wait_until"](t0 + 12.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_01_step_calc.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EASY GUIDE", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 1: Step Calculation", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Count Primitive Ops Line-by-Line\n"
            "• Sequential Loops Add: O(N)\n"
            "• Nested Loops Multiply: O(N^2)\n"
            "• Drop Constants & Lower Powers",
            font="Consolas",
            font_size=6.4,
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
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Step-by-Step Guide Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Complexity Solver!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_01_step_calculation_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC01StepCalculationEnglish().render()
