"""Bengali Excel Tutorial: What-If Analysis Part 1 (4K) — Slow, Step-by-Step Guide to Goal Seek (Break-Even & Loan EMI)."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import warnings
import av
import numpy as np
from manim import *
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
    set_formula_bar,
    set_syntax_bar,
    update_excel_cell,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_concept",
    "seg_02_syntax",
    "seg_03_breakeven",
    "seg_04_loan_rules",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_concept": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.10),
        ("আজ আমরা শিখবো Excel-এর অত্যন্ত গুরুত্বপূর্ণ অধ্যায়: What-If Analysis Part 1 — Goal Seek!", 2.10, 10.33),
        ("এই বিষয়টি আমরা কয়েকটি অংশে ধীরে সুস্থে, প্রতিটি ধাপ বুঝিয়ে শিখবো।", 10.33, 17.50),
        ("সাধারণ মডেলে ইনপুট থেকে আউটপুট পাই; কিন্তু লক্ষ্যমাত্রা ছুঁতে ইনপুট কত চাই?", 17.50, 31.12),
        ("What-If টুল ৪টি: Goal Seek, Data Table, Scenario Manager ও Solver। আজ শুরু Goal Seek দিয়ে!", 31.12, 43.584),
    ],
    "seg_02_syntax": [
        ("Goal Seek কোথায় পাবেন এবং ৩টি অপশন কীভাবে কাজ করে, তা ধীরে ধীরে বুঝে নিই।", 0.00, 6.18),
        ("Data > What-If Analysis > Goal Seek (শর্টকাট: Alt + A + W + G)।", 6.18, 14.38),
        ("প্রথম ঘর Set cell: ফলাফলের সেল—এতে অবশ্যই ফর্মুলা থাকতে হবে!", 14.38, 29.00),
        ("দ্বিতীয় ঘর To value: কাঙ্ক্ষিত লক্ষ্য সংখ্যা (যেমন 0 বা 20000)।", 29.00, 35.30),
        ("তৃতীয় ঘর By changing cell: ইনপুট সেল—কেবল হার্ডকোডেড সংখ্যা, ফর্মুলা নয়!", 35.30, 42.120),
    ],
    "seg_03_breakeven": [
        ("বাস্তব উদাহরণ: Price=500, Cost=300, Fixed Cost=40000 টাকা।", 0.00, 15.85),
        ("বর্তমানে 150 ইউনিটে Profit (B6) হচ্ছে -10000 টাকা (লোকসান)।", 15.85, 24.35),
        ("Break Even-এ Set cell=B6, To value=0, By changing=B5 দিলে -> 200 Units!", 24.35, 39.90),
        ("আর To value=20000 দিলে ২০ হাজার লাভের জন্য লাগবে 300 Units!", 39.90, 47.256),
    ],
    "seg_04_loan_rules": [
        ("দ্বিতীয় উদাহরণ: 24 মাসে 12% সুদে আপনার EMI বাজেট সর্বোচ্চ 20000 টাকা।", 0.00, 14.58),
        ("D2-তে 500000 টাকা লোনে PMT আসে -23536.74 টাকা (বাজেটের বাইরে)।", 14.58, 27.77),
        ("Goal Seek: Set=D6, To value=-20000, By changing=D2 -> 424867.75 টাকা লোন!", 27.77, 47.00),
        ("সীমাবদ্ধতা: Goal Seek একসাথে কেবল ১টি ইনপুট সেলই বদলাতে পারে!", 47.00, 52.536),
    ],
    "seg_05_summary_qr": [
        ("Part 1 সারাংশ: Set cell-এ ফর্মুলা এবং By changing cell-এ হার্ডকোডেড সংখ্যা বাধ্যতামূলক।", 0.00, 12.18),
        ("Break Even, সেলস টার্গেট ও লোন বাজেটে Goal Seek দারুণ কার্যকর।", 12.18, 19.55),
        ("পরবর্তী Part 2-তে শিখবো 1-Variable ও 2-Variable Data Table!", 19.55, 26.52),
        ("নোটস ও প্র্যাকটিস শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 26.52, 34.944),
    ],
}

GOALSEEK_REF_LINES: list[tuple[str, str]] = [
    ("// 1. What-If Analysis Decision Suite (4 Parts):", "#82AAFF"),
    ("  Part 1: Goal Seek  | Part 2: 1D & 2D Data Tables", "#8D9EC4"),
    ("  Part 3: Scenarios  | Part 4: Solver Optimization", "#8D9EC4"),
    ("// 2. Goal Seek Path & Dialog Parameters:", "#C3E88D"),
    ("Data > What-If Analysis > Goal Seek (Alt+A+W+G)", "#C3E88D"),
    ("  [1] Set cell:         Output KPI (MUST BE FORMULA!)", "#FFD166"),
    ("  [2] To value:         Exact target (e.g. 0 / -20000)", "#FFD166"),
    ("  [3] By changing cell: Input cell (HARDCODED NUMBER!)", "#FFD166"),
    ("// 3. Live Formulas Used in Sheet:", "#7CE0F7"),
    ("B6 (Profit): =(B2-B3)*B5 - B4   // Price-Cost*Units-FC", "#7CE0F7"),
    ("D6 (EMI):    =PMT(D3/12, D4, D2) // Monthly Cash Outflow", "#4ECDC4"),
    ("// 4. Crucial Limitations (Why Data Tables & Solver):", "#F78C6C"),
    ("  - Changes ONLY 1 input cell & solves 1 exact value", "#F78C6C"),
    ("  - Cannot enforce <= or >= constraints (Solver does!)", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Case 1: Break-Even", "Value", "Case 2: Loan EMI", "Value"],
    ["Selling Price:", "500", "Loan Principal:", "500000"],
    ["Unit Cost:", "300", "Annual Rate:", "12%"],
    ["Fixed Cost:", "40000", "Tenure (Mos):", "24"],
    ["Units Sold (In):", "150", "Budget Limit:", "-20000"],
    ["Net Profit (fx):", "-10000", "Monthly EMI (fx):", "-23536.74"],
    ["Set cell (fx):", "--", "Status:", "Ready"],
    ["To value:", "--", "Goal:", "--"],
    ["By changing:", "--", "Solved Input:", "--"],
]


class ExcelWhatIfPart1GoalSeekBengali(Scene):
    """4K Bengali Excel Tutorial: What-If Analysis Part 1 — Goal Seek (Step-by-Step)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "11_excel_whatif_part1_goal_seek_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "What-If Analysis Part 1: Goal Seek",
            "Backwards-Solving Targets: Break-Even Point, Profit Goal & Loan Affordability",
            "Goal Seek Rules, Navigation & Dialog Parameters",
            "Business Profit & Loan EMI Decision Sheet",
            "Part 1 of Multi-Part Series: Goal Seek Step-by-Step",
            "Forward Model: Input -> Formula -> Output",
            "Goal Seek (Backwards): Output Target -> Solves Exact Input!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX/Path Bar + 14 Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B6", formula="=(B2-B3)*B5 - B4"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Data > What-If Analysis > Goal Seek (Alt+A+W+G)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            GOALSEEK_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.7, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[4], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Golden Rule 1: Set cell MUST contain a Formula (=...)\nGolden Rule 2: By changing cell MUST be Hardcoded Number!",
            font="Consolas",
            font_size=7.8,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        # Right Panel: Case 1 + Case 2 + Live Goal Seek Dialog Tracker (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.48, 1.24, 1.54, 1.32],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.2,
        )

        # === SEGMENT 1: Concept of What-If Analysis ===
        t0, t_end = ui["start_voice"]("seg_01_concept")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 17.5)
        hl(0, "#82AAFF")
        ui["set_mode_vars"]("Normal Excel: Input (150) -> Formula -> Output (-10000)", "#7CE0F7", "What-If Backwards: Desired Output (0) -> Finds Input (200)!")

        ui["wait_until"](t0 + 31.2)
        hl(1, "#82AAFF")
        ui["set_trace"]("Roadmap: Pt 1 Goal Seek -> Pt 2 Table -> Pt 3 Scenario -> Pt 4 Solver", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Navigation & 3 Dialog Parameters ===
        t0, t_end = ui["start_voice"]("seg_02_syntax")
        ui["set_status"]("How Goal Seek Works: 3 Dialog Fields & Golden Rules", "#C3E88D")

        ui["wait_until"](t0 + 6.2)
        hl(4, "#C3E88D")
        set_syntax_bar(self, sbar, "Data > What-If Analysis > Goal Seek (Alt+A+W+G)", "#C3E88D", font_size=8.1)

        ui["wait_until"](t0 + 14.4)
        hl(5, "#FFD166")
        update_excel_cell(self, cells, ("B", 7), "Formula Cell", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.0)
        ui["set_mode_vars"]("[1] Set cell: Target output KPI (MUST be a formula!)", "#FFD166", "Excel error if Set cell has only a plain hardcoded number")

        ui["wait_until"](t0 + 29.0)
        hl(6, "#FFD166")
        update_excel_cell(self, cells, ("B", 8), "Exact Number", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.0)

        ui["wait_until"](t0 + 35.3)
        hl(7, "#FFD166")
        update_excel_cell(self, cells, ("B", 9), "Hardcoded In", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.0)
        ui["set_trace"]("[3] By changing cell MUST be a raw hardcoded number (never a formula)!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Case 1 — Break-Even & Target Profit ===
        t0, t_end = ui["start_voice"]("seg_03_breakeven")
        ui["set_status"]("Case 1: Break-Even Point (Profit=0) & Target Profit (20000)", "#7CE0F7")
        hl(9, "#7CE0F7")
        set_syntax_bar(self, sbar, "Set cell: B6  |  To value: 0  |  By changing cell: B5", "#7CE0F7", font_size=8.2)
        c1_box = make_range_box(cells, ("A", 2), ("B", 6), color="#7CE0F7")
        self.play(Create(c1_box), run_time=0.4)

        ui["wait_until"](t0 + 16.0)
        update_excel_cell(self, cells, ("B", 6), "-10000 (Loss)", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=6.9)
        ui["set_mode_vars"]("At 150 units: (500-300)*150 - 40000 = -10000 Loss!", "#FF6B6B", "Goal: Find minimum units for Break-Even (No Profit, No Loss)")

        ui["wait_until"](t0 + 24.4)
        update_excel_cell(self, cells, ("B", 7), "B6", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        update_excel_cell(self, cells, ("B", 8), "0", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        update_excel_cell(self, cells, ("B", 9), "B5", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        update_excel_cell(self, cells, ("D", 8), "Break-Even", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.2)

        ui["wait_until"](t0 + 34.0)
        update_excel_cell(self, cells, ("B", 5), "200", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("B", 6), "0", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("D", 7), "Converged!", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        update_excel_cell(self, cells, ("D", 9), "200 Units", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        ui["set_mode_vars"]("Break-Even Solved! Need 200 Units -> Profit = 0", "#C3E88D", "200 * (500-300) - 40000 = 0")

        ui["wait_until"](t0 + 40.0)
        set_syntax_bar(self, sbar, "Set cell: B6  |  To value: 20000  |  By changing cell: B5", "#FFD166", font_size=7.9)
        update_excel_cell(self, cells, ("B", 8), "20000", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.6)
        update_excel_cell(self, cells, ("D", 8), "Profit Target", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.8)
        update_excel_cell(self, cells, ("B", 5), "300", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.8)
        update_excel_cell(self, cells, ("B", 6), "20000", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.8)
        update_excel_cell(self, cells, ("D", 9), "300 Units", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.4)
        ui["set_trace"]("Hit Target Profit 20000 -> Must sell 300 Units!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Case 2 — Loan Affordability & Limitations ===
        t0, t_end = ui["start_voice"]("seg_04_loan_rules")
        ui["set_status"]("Case 2: Max Affordable Loan from Budget EMI & Limitations", "#4ECDC4")
        self.play(FadeOut(c1_box), run_time=0.25)
        c2_box = make_range_box(cells, ("C", 2), ("D", 6), color="#4ECDC4")
        self.play(Create(c2_box), run_time=0.35)
        hl(10, "#4ECDC4")
        set_formula_bar(self, fbar, "D6", "=PMT(D3/12, D4, D2)", "#4ECDC4")
        set_syntax_bar(self, sbar, "Set cell: D6  |  To value: -20000  |  By changing cell: D2", "#4ECDC4", font_size=7.7)

        ui["wait_until"](t0 + 14.6)
        ui["set_mode_vars"]("500000 @12%/24m gives EMI = -23536.74 (Exceeds -20000 cap!)", "#FF6B6B", "Note: EMI is negative cash outflow -> Set To value = -20000")
        ui["set_trace"]("Goal Seek will reduce Loan D2 so EMI D6 hits exact -20000!", "#4ECDC4")

        ui["wait_until"](t0 + 27.8)
        update_excel_cell(self, cells, ("B", 7), "D6", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.8)
        update_excel_cell(self, cells, ("B", 8), "-20000", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.6)
        update_excel_cell(self, cells, ("B", 9), "D2", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.8)
        update_excel_cell(self, cells, ("D", 8), "EMI Budget", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.2)

        ui["wait_until"](t0 + 37.3)
        update_excel_cell(self, cells, ("D", 2), "424867.75", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        update_excel_cell(self, cells, ("D", 6), "-20000.00", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        update_excel_cell(self, cells, ("D", 9), "424867.75", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        ui["set_mode_vars"]("Max Affordable Loan = 424867.75 for exact -20000/mo EMI!", "#C3E88D", "Limitation: Only 1 changing cell at a time (multi-var -> Solver!)")

        ui["wait_until"](t0 + 47.0)
        hl(12, "#F78C6C")
        ui["set_trace"]("Need multiple variables or constraints? Wait for Part 2 & Part 4!", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary, Part 2 Preview & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 1 Recap, Part 2 Preview (Data Tables) & Practice QR", "#7CE0F7")
        self.play(FadeOut(c2_box), run_time=0.25)
        ui["set_mode_vars"]("Part 1 Done: Goal Seek (Set cell=fx, By changing=Input)", "#7CE0F7", "Next in Part 2: 1-Variable & 2-Variable Data Tables!")

        ui["wait_until"](t0 + 20.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_whatif_part1_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR WHAT-IF PART-1", font="Consolas", font_size=7.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("What-If Part 1: Goal Seek Guide", font_size=12.4, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Data > What-If > Goal Seek\n"
            "• Set cell (fx) -> To value (Target)\n"
            "• Break-Even & Loan EMI Examples\n"
            "• Next: Part 2 (1D/2D Data Tables)",
            font="Consolas",
            font_size=7.6,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/003_003_what-if-analysis-and-scenario-planning/1",
            font="Consolas",
            font_size=5.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study What-If Goal Seek Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
            FadeIn(notes_card),
            FadeIn(qr_bg),
            FadeIn(qr_img),
            FadeIn(qr_cap),
            FadeIn(notes_hdr),
            FadeIn(notes_pts),
            FadeIn(url_pill),
            FadeIn(url_txt),
            run_time=0.85,
        )
        ui["set_trace"]("Scan QR or visit link above for Goal Seek workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "11_excel_whatif_part1_goal_seek_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelWhatIfPart1GoalSeekBengali().render()