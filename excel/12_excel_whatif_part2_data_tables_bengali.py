"""Bengali Excel Tutorial: What-If Analysis Part 2 (4K) — Slow, Step-by-Step Guide to 1-Variable & 2-Variable Data Tables + Calculation Performance."""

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
    "seg_01_why_datatable",
    "seg_02_one_var",
    "seg_03_two_var",
    "seg_04_rules_perf",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_why_datatable": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.12),
        ("আজ What-If Analysis Part 2: 1-Variable এবং 2-Variable Data Table!", 2.12, 7.93),
        ("Part 1-এ Goal Seek একসাথে কেবল ১টি লক্ষ্যই সমাধান করত।", 7.93, 14.38),
        ("কিন্তু সুদের হার 8%, 10%, 12%, 14% হলে কিস্তি কত? বা Price ও Units বদলালে Profit?", 14.38, 30.80),
        ("ফর্মুলা কপি না করে ১টি গ্রিডে অসংখ্য ফলাফল দেখায় Data Table!", 30.80, 38.856),
    ],
    "seg_02_one_var": [
        ("ধীরে ধীরে 1-Variable Data Table তৈরি শিখি (কলামে সুদের হার বদলাবে)।", 0.00, 6.78),
        ("ধাপ ১: বাম কলামে ইনপুট 8%, 10%, 12% ও 14% নিচে নিচে লিখুন।", 6.78, 15.03),
        ("ধাপ ২: ডান কলামের ১ ঘর ওপরে ফলাফলের লিংক (=D6) বসান (সংখ্যা নয়!)।", 15.03, 27.48),
        ("ধাপ ৩: রেঞ্জ সিলেক্ট করে Data > What-If > Data Table (Alt+A+W+T)।", 27.48, 37.65),
        ("ধাপ ৪: Row input ফাঁকা রেখে Column input-এ মূল Rate ($D$3) দিন -> ৪টি EMI তৈরি!", 37.65, 54.912),
    ],
    "seg_03_two_var": [
        ("এবার 2-Variable Data Table: Price vs Units-এর 3x3 প্রফিট ম্যাট্রিক্স!", 0.00, 8.98),
        ("ওপর-বামের কোণার Anchor সেলে (A5) প্রফিট ফর্মুলার লিংক দিন।", 8.98, 17.80),
        ("ওপরের সারিতে Price (450, 500, 550) ও বাম কলামে Units (150, 200, 300)।", 17.80, 31.70),
        ("Row input = Price, Column input = Units -> 500 & 200-এ Break-Even 0, 550 & 300-এ 35000!", 31.70, 52.824),
    ],
    "seg_04_rules_perf": [
        ("Data Table-এর ২টি জরুরি নিয়ম ও পারফরম্যান্স টিপস:", 0.00, 6.68),
        ("১) {=TABLE()} একটি অবিভাজ্য অ্যারে—১টি সেল ডিলিট করলে এরর; পুরো ব্লক সিলেক্ট করতে হয়!", 6.68, 25.00),
        ("২) বড় মডেলে ধীরগতি এড়াতে Formulas > Automatic Except for Data Tables (Alt+M+X+E),", 25.00, 40.17),
        ("এবং প্রয়োজনে F9 চেপে টেবিল রিফ্রেশ করুন!", 40.17, 47.616),
    ],
    "seg_05_summary_qr": [
        ("Part 2 সারাংশ: ১ চলকে 1-Variable ও ২ চলকের ম্যাট্রিক্সে 2-Variable Data Table।", 0.00, 10.48),
        ("অ্যাংকর লিংক ঠিক রাখা ও Automatic Except for Data Tables চালু রাখা জরুরি।", 10.48, 18.60),
        ("পরবর্তী Part 3-তে শিখবো Scenario Manager (Best, Base ও Worst Case)!", 18.60, 28.55),
        ("নোটস ও প্র্যাকটিস শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 28.55, 36.264),
    ],
}

DATATABLE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Data Table Menu & Keyboard Shortcut:", "#82AAFF"),
    ("Data > What-If Analysis > Data Table  (Alt+A+W+T)", "#C3E88D"),
    ("// 2. 1-Variable Data Table (Column Layout):", "#7CE0F7"),
    ("  - Top-Right cell = Formula Link (=D6, NOT number!)", "#7CE0F7"),
    ("  - Row input cell: [BLANK]  | Col input: $D$3 (Rate)", "#7CE0F7"),
    ("  - Excel writes Array Formula:  {=TABLE(, D3)}", "#8D9EC4"),
    ("// 3. 2-Variable Data Table (3x3 Cross-Matrix):", "#FFD166"),
    ("  - Top-Left Anchor (A5) = Formula Link (=Profit)", "#FFD166"),
    ("  - Row input: Price ($B$2)  | Col input: Units ($B$5)", "#FFD166"),
    ("  - Excel writes Array Formula:  {=TABLE(B2, B5)}", "#8D9EC4"),
    ("// 4. Array Rules & Performance Optimization:", "#F78C6C"),
    ("  - Cannot delete 1 cell inside {=TABLE()}; select ALL", "#F78C6C"),
    ("  - Large files lag? Formulas > Calculation Options:", "#C792EA"),
    ("    'Automatic Except for Data Tables' (Alt+M+X+E), F9", "#C792EA"),
]

SHEET_ROWS: list[list[str]] = [
    ["1-Var: Rate", "EMI (=D6)", "Dialog Field", "Setting"],
    ["(Empty Left)", "=-23536.74", "Row input:", "(Blank!)"],
    ["8%  |  10%", "--", "Col input:", "Rate ($D$3)"],
    ["12% |  14%", "--", "Formula:", "{=TABLE(,D3)}"],
    ["Anchor=Profit", "Price: 450", "Price: 500", "Price: 550"],
    ["Units: 150", "--", "--", "--"],
    ["Units: 200", "--", "--", "--"],
    ["Units: 300", "--", "--", "--"],
    ["Perf / Rule:", "Alt+M+X+E", "Refresh: F9", "Select All Del"],
]


class ExcelWhatIfPart2DataTablesBengali(Scene):
    """4K Bengali Excel Tutorial: What-If Analysis Part 2 — 1-Variable & 2-Variable Data Tables."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "12_excel_whatif_part2_data_tables_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "What-If Analysis Part 2: Data Tables",
            "1-Variable Rate Sensitivity, 2-Variable Price vs Units Matrix & Speed Tuning",
            "Data Table Architecture, Array Rules & Shortcuts",
            "Live 1-Variable & 2-Variable Sensitivity Grids",
            "Part 2 of Multi-Part Series: 1D & 2D Data Tables",
            "1-Variable = Formula 1-row above col  |  2-Variable = Top-Left Anchor",
            "Large Models: Automatic Except for Data Tables (Alt+M+X+E) + F9",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX/Path Bar + 14 Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B2", formula="=PMT(D3/12, D4, D2)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Data > What-If Analysis > Data Table (Alt+A+W+T)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            DATATABLE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.7, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "MUST use a Formula Link (=Cell) as Anchor, never a plain number!\n{=TABLE()} is an Array: select entire output block to clear/edit.",
            font="Consolas",
            font_size=7.7,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        # Right Panel: Stacked 1-Var & 2-Var Sensitivity Grids (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.42, 1.46, 1.32, 1.38],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.1,
        )

        # === SEGMENT 1: Why Data Tables? ===
        t0, t_end = ui["start_voice"]("seg_01_why_datatable")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 14.4)
        hl(1, "#82AAFF")
        ui["set_mode_vars"]("Goal Seek = 1 target  |  Data Table = Entire Grid at once!", "#7CE0F7", "Test 4 rates (8%..14%) OR a 3x3 Price vs Units profit matrix!")

        ui["wait_until"](t0 + 30.8)
        ui["set_trace"]("Zero formula copying! Dynamic {=TABLE()} handles everything cleanly.", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: 1-Variable Data Table Step-by-Step ===
        t0, t_end = ui["start_voice"]("seg_02_one_var")
        ui["set_status"]("Step-by-Step 1-Variable Data Table (Loan EMI vs Rate)", "#7CE0F7")
        t1_box = make_range_box(cells, ("A", 2), ("B", 4), color="#7CE0F7")
        self.play(Create(t1_box), run_time=0.4)

        ui["wait_until"](t0 + 6.8)
        hl(2, "#7CE0F7")
        update_excel_cell(self, cells, ("A", 3), "8%  |  10%", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        update_excel_cell(self, cells, ("A", 4), "12% |  14%", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)

        ui["wait_until"](t0 + 15.1)
        hl(3, "#FFD166")
        set_syntax_bar(self, sbar, "1-Var Top-Right B2 = '=D6' (Formula Link, NOT plain number!)", "#FFD166", font_size=7.6)
        update_excel_cell(self, cells, ("B", 2), "=D6 (-23537)", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.8)
        ui["set_mode_vars"]("Step 2: Put Output Formula link 1 row above & 1 col right!", "#FFD166", "Step 3: Select A2:B6 > Data > What-If > Data Table (Alt+A+W+T)")

        ui["wait_until"](t0 + 37.7)
        hl(4, "#7CE0F7")
        set_syntax_bar(self, sbar, "Row input cell: [BLANK]  |  Column input cell: $D$3 (Rate)", "#7CE0F7", font_size=7.7)
        set_formula_bar(self, fbar, "B3", "{=TABLE(, D3)}", "#7CE0F7")
        update_excel_cell(self, cells, ("B", 3), "-22614 | -23072", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=6.7)
        update_excel_cell(self, cells, ("B", 4), "-23537 | -24006", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=6.7)
        ui["set_trace"]("Solved 4 Loan EMIs at once: -22613.65 to -24006.44!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: 2-Variable Data Table (3x3 Cross-Matrix) ===
        t0, t_end = ui["start_voice"]("seg_03_two_var")
        ui["set_status"]("Step-by-Step 2-Variable Data Table (Price vs Units Matrix)", "#FFD166")
        self.play(FadeOut(t1_box), run_time=0.25)
        t2_box = make_range_box(cells, ("A", 5), ("D", 8), color="#FFD166")
        self.play(Create(t2_box), run_time=0.4)

        ui["wait_until"](t0 + 9.0)
        hl(7, "#FFD166")
        update_excel_cell(self, cells, ("A", 5), "=B6 (Anchor)", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.0)
        set_syntax_bar(self, sbar, "2-Var Anchor (A5) = '=B6' | Row=Price ($B$2) | Col=Units ($B$5)", "#FFD166", font_size=7.3)
        set_formula_bar(self, fbar, "A5", "=B6  (Profit = (Price-300)*Units - 40000)", "#FFD166")

        ui["wait_until"](t0 + 17.8)
        ui["set_mode_vars"]("Top Row = Price (450, 500, 550) | Left Col = Units (150, 200, 300)", "#FFD166", "Dialog: Row input = Price ($B$2)  |  Col input = Units ($B$5)")

        ui["wait_until"](t0 + 31.7)
        hl(8, "#FFD166")
        set_formula_bar(self, fbar, "B6", "{=TABLE(B2, B5)}", "#C3E88D")
        update_excel_cell(self, cells, ("B", 6), "-17500", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.4)
        update_excel_cell(self, cells, ("C", 6), "-10000", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.4)
        update_excel_cell(self, cells, ("D", 6), "-2500", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.4)
        update_excel_cell(self, cells, ("B", 7), "-10000", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.4)
        update_excel_cell(self, cells, ("C", 7), "0 (BE!)", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.4)
        update_excel_cell(self, cells, ("D", 7), "10000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        update_excel_cell(self, cells, ("B", 8), "5000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        update_excel_cell(self, cells, ("C", 8), "20000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        update_excel_cell(self, cells, ("D", 8), "35000 (Max)", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=6.9)
        ui["set_trace"]("Matrix Insight: 500 & 200 -> 0 Break-Even | 550 & 300 -> 35000 Max!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Array Deletion Rule & Performance Optimization ===
        t0, t_end = ui["start_voice"]("seg_04_rules_perf")
        ui["set_status"]("Array Rules & Performance: Automatic Except for Data Tables", "#C792EA")
        self.play(FadeOut(t2_box), run_time=0.25)

        ui["wait_until"](t0 + 6.7)
        hl(11, "#F78C6C")
        set_syntax_bar(self, sbar, "{=TABLE()} Array Rule: Select ENTIRE Output Range to Delete!", "#F78C6C", font_size=7.5)
        ui["set_mode_vars"]("Error: 'Cannot change part of a data table' on 1-cell Del!", "#F78C6C", "Always select the complete {=TABLE()} block before pressing Delete")
        ui["set_trace"]("Never edit or delete 1 cell inside a {=TABLE()} array!", "#F78C6C")

        ui["wait_until"](t0 + 25.0)
        hl(13, "#C792EA")
        set_syntax_bar(self, sbar, "Formulas > Calculation Options > Automatic Except for Data Tables", "#C792EA", font_size=7.1)
        perf_box = make_range_box(cells, ("A", 9), ("D", 9), color="#C792EA")
        self.play(Create(perf_box), run_time=0.35)
        update_excel_cell(self, cells, ("B", 9), "Alt+M+X+E", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.2)
        update_excel_cell(self, cells, ("C", 9), "F9 Refresh", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.2)
        ui["set_mode_vars"]("Prevents workbook lag on 50,000-row models (Alt+M+X+E)!", "#C792EA", "Routine edits stay instant -> Press F9 when ready to update tables!")
        ui["set_trace"]("Press F9 to recalculate Data Tables on demand!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary, Part 3 Preview & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 2 Recap, Part 3 Preview (Scenario Manager) & QR", "#7CE0F7")
        self.play(FadeOut(perf_box), run_time=0.25)
        ui["set_mode_vars"]("Part 2 Done: 1-Variable & 2-Variable Data Tables", "#7CE0F7", "Next in Part 3: Scenario Manager (Best, Base & Worst Case)")

        ui["wait_until"](t0 + 18.6)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_whatif_part2_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR WHAT-IF PART-2", font="Consolas", font_size=7.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("What-If Part 2: Data Tables", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 1-Var Column Rate Sensitivity\n"
            "• 2-Var Price vs Units 3x3 Matrix\n"
            "• {=TABLE()} Array Rules & F9\n"
            "• Next: Part 3 (Scenario Manager)",
            font="Consolas",
            font_size=7.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/003_003_what-if-analysis-and-scenario-planning/2",
            font="Consolas",
            font_size=5.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study 1D & 2D Data Tables Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Data Table workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "12_excel_whatif_part2_data_tables_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelWhatIfPart2DataTablesBengali().render()