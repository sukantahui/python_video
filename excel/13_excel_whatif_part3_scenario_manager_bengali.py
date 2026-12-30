"""Bengali Excel Tutorial: What-If Analysis Part 3 (4K) — Slow, Step-by-Step Guide to Scenario Manager & Summary Reports."""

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
    "seg_01_why_scenarios",
    "seg_02_setup_add",
    "seg_03_show_switch",
    "seg_04_summary_report",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_why_scenarios": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.20),
        ("আজ What-If Analysis Part 3: Scenario Manager ও Summary রিপোর্ট!", 2.20, 8.10),
        ("Part 2-তে Data Table কেবল ১ বা ২টি ইনপুট সেল নিয়ে কাজ করত।", 8.10, 14.28),
        ("কিন্তু মন্দা বা তেজি বাজারে Price, Cost, Units ও Fixed Cost একসাথে বদলায়।", 14.28, 25.20),
        ("৩২টি পর্যন্ত ইনপুট সেভ করে Best, Base ও Worst Case তুলনা করে Scenario Manager!", 25.20, 35.928),
    ],
    "seg_02_setup_add": [
        ("Scenario Manager ব্যবহারের সঠিক নিয়ম ও ধাপগুলো ধীরে ধীরে শিখি:", 0.00, 5.28),
        ("প্রো টিপ: Name Box থেকে সেলের নাম দিন (Price, UnitCost, Units, NetProfit),", 5.28, 17.43),
        ("নাহলে রিপোর্টে নামের বদলে কেবল $B$2, $B$3 দেখাবে!", 17.43, 22.60),
        ("Data > What-If > Scenario Manager (Alt+A+W+S) -> Add চাপুন,", 22.60, 31.18),
        ("এবং Base, Worst ও Best Case-এর জন্য Changing cells ($B$2:$B$5) দিন!", 31.18, 41.376),
    ],
    "seg_03_show_switch": [
        ("সেভ করা ৩টি সিনারিও কীভাবে মুহূর্তে পরিবর্তন হয় তা লাইভ দেখি:", 0.00, 5.28),
        ("Base Case: Price=500, Cost=300, Units=250 -> Revenue 125000, Profit 10000!", 5.28, 15.08),
        ("Worst Case (Show): Price=450, Cost=340, Units=150 -> Profit -28500!", 15.08, 26.20),
        ("Best Case (Show): Price=550, Units=350 -> Profit 59500! (Base সেভ রাখুন!)", 26.20, 40.680),
    ],
    "seg_04_summary_report": [
        ("ম্যানেজমেন্টের জন্য পাশাপাশি তুলনামূলক Summary রিপোর্ট তৈরি করি:", 0.00, 4.10),
        ("Summary... ক্লিক করলে Scenario Summary ও Scenario PivotTable অপশন আসে।", 4.10, 13.20),
        ("Result cells ($B$6:$B$7) দিলে নতুন শিটে Worst, Base ও Best Case সাজিয়ে দেয়!", 13.20, 27.18),
        ("সতর্কতা: এটি Static Snapshot—ফর্মুলা বদলালে Summary আবার তৈরি করতে হবে!", 27.18, 36.456),
    ],
    "seg_05_summary_qr": [
        ("Part 3 সারাংশ: ৩২টি পর্যন্ত চলক একসাথে তুলনায় Scenario Manager সেরা।", 0.00, 9.33),
        ("সেলের নামকরণ ও Base Case সংরক্ষণ করা অত্যন্ত জরুরি।", 9.33, 16.20),
        ("পরবর্তী Part 4-এ শিখবো Excel Solver (অপ্টিমাইজেশন টুল)!", 16.20, 23.50),
        ("নোটস ও প্র্যাকটিস শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 23.50, 30.984),
    ],
}

SCENARIO_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Scenario Manager Capabilities & Shortcut:", "#82AAFF"),
    ("Data > What-If Analysis > Scenario Manager (Alt+A+W+S)", "#C3E88D"),
    ("  - Handles up to 32 Changing Cells simultaneously!", "#8D9EC4"),
    ("// 2. Pro Best Practice: Name Your Cells FIRST:", "#FFD166"),
    ("  Name Box: $B$2->Price, $B$3->UnitCost, $B$4->Units", "#FFD166"),
    ("  Result Names: $B$6->Revenue, $B$7->NetProfit", "#FFD166"),
    ("// 3. Defining & Switching Business Scenarios:", "#7CE0F7"),
    ("  Add 'Base Case' FIRST (protects original inputs!)", "#7CE0F7"),
    ("  Add 'Worst Case' & 'Best Case' -> Click 'Show'", "#7CE0F7"),
    ("// 4. Management Comparison Reports (Summary...):", "#C792EA"),
    ("  Option A: Scenario Summary (Clean Outline Table)", "#C792EA"),
    ("  Option B: Scenario PivotTable (Interactive Filter)", "#C792EA"),
    ("// 5. Static Snapshot Warning:", "#F78C6C"),
    ("  Not live formulas! Re-run Summary if model changes.", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Name (Cell)", "Base Case", "Worst Case", "Best Case"],
    ["Price ($B$2)", "500", "--", "--"],
    ["UnitCost ($B$3)", "300", "--", "--"],
    ["Units ($B$4)", "250", "--", "--"],
    ["FixedCost ($B$5)", "40000", "--", "--"],
    ["Revenue ($B$6)", "125000", "--", "--"],
    ["NetProfit ($B$7)", "10000", "--", "--"],
    ["Active Scenario:", "Base Case", "Changing:", "$B$2:$B$5"],
    ["Report Type:", "--", "Snapshot:", "Static Copy"],
]


class ExcelWhatIfPart3ScenarioManagerBengali(Scene):
    """4K Bengali Excel Tutorial: What-If Analysis Part 3 — Scenario Manager & Summary Reports."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "13_excel_whatif_part3_scenario_manager_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "What-If Analysis Part 3: Scenario Manager",
            "Multi-Variable Cases (Worst, Base, Best), Defined Names & Executive Summary",
            "Scenario Setup, Best Practices & Report Options",
            "Multi-Case Financial Model & Summary Sheet",
            "Part 3 of Multi-Part Series: Scenario Manager Step-by-Step",
            "Up to 32 Changing Cells  |  Name Cells BEFORE generating Summary!",
            "Always save a 'Base Case' so 'Show' never loses original inputs",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX/Path Bar + 14 Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B7", formula="=(Price-UnitCost)*Units - FixedCost"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Data > What-If Analysis > Scenario Manager (Alt+A+W+S)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            SCENARIO_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.7, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Data Tables max out at 2 inputs; Scenario Manager handles 32!\nAssign Defined Names first so Summary uses 'NetProfit' vs '$B$7'.",
            font="Consolas",
            font_size=7.6,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        # Right Panel: Scenario Comparison Sheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.54, 1.34, 1.34, 1.36],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.1,
        )

        # === SEGMENT 1: Why Scenario Manager? ===
        t0, t_end = ui["start_voice"]("seg_01_why_scenarios")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 14.3)
        hl(2, "#82AAFF")
        ui["set_mode_vars"]("Data Table = max 2 inputs | Scenario Manager = up to 32!", "#7CE0F7", "Change Price, UnitCost, Units & FixedCost together in 1 click!")

        ui["wait_until"](t0 + 25.2)
        ui["set_trace"]("Compare Worst Case, Base Case & Best Case side-by-side cleanly!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Pro Naming & Scenario Setup ===
        t0, t_end = ui["start_voice"]("seg_02_setup_add")
        ui["set_status"]("Setup Step-by-Step: Defined Names + Add Scenarios", "#FFD166")

        ui["wait_until"](t0 + 5.3)
        hl(4, "#FFD166")
        name_box = make_range_box(cells, ("A", 2), ("A", 7), color="#FFD166")
        self.play(Create(name_box), run_time=0.4)
        set_syntax_bar(self, sbar, "Name Box FIRST: Price, UnitCost, Units, FixedCost, NetProfit", "#FFD166", font_size=7.4)
        ui["set_mode_vars"]("Pro Tip: Define cell names BEFORE running Summary!", "#FFD166", "Avoids ugly '$B$2 / $B$7' labels in Management Reports")

        ui["wait_until"](t0 + 22.6)
        self.play(FadeOut(name_box), run_time=0.25)
        hl(1, "#C3E88D")
        set_syntax_bar(self, sbar, "Add Scenarios -> Changing cells: $B$2:$B$5 (up to 32 cells)", "#C3E88D", font_size=7.5)
        inp_box = make_range_box(cells, ("B", 2), ("B", 5), color="#C3E88D")
        self.play(Create(inp_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 8), "$B$2:$B$5", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        ui["set_trace"]("Add 'Base Case' first so original model inputs are never lost!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Live Scenario Switching ('Show') ===
        t0, t_end = ui["start_voice"]("seg_03_show_switch")
        ui["set_status"]("Live Scenario Switching ('Show'): Base -> Worst -> Best", "#7CE0F7")
        self.play(FadeOut(inp_box), run_time=0.25)

        ui["wait_until"](t0 + 5.3)
        hl(7, "#7CE0F7")
        base_box = make_range_box(cells, ("B", 2), ("B", 7), color="#7CE0F7")
        self.play(Create(base_box), run_time=0.35)
        update_excel_cell(self, cells, ("B", 6), "125000", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        update_excel_cell(self, cells, ("B", 7), "10000", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        ui["set_mode_vars"]("Base Case: 500 price, 300 cost, 250 units -> Profit 10000", "#7CE0F7", "Revenue = 500 * 250 = 125000  |  FC = 40000")

        ui["wait_until"](t0 + 15.1)
        self.play(FadeOut(base_box), run_time=0.2)
        hl(8, "#FF6B6B")
        set_syntax_bar(self, sbar, "Click 'Worst Case' -> 'Show' (Overwrites Active Sheet!)", "#FF6B6B", font_size=7.8)
        update_excel_cell(self, cells, ("B", 8), "Worst Case", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.3)
        update_excel_cell(self, cells, ("C", 2), "450", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        update_excel_cell(self, cells, ("C", 3), "340", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        update_excel_cell(self, cells, ("C", 4), "150", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        update_excel_cell(self, cells, ("C", 5), "45000", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        update_excel_cell(self, cells, ("C", 6), "67500", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        update_excel_cell(self, cells, ("C", 7), "-28500", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        ui["set_mode_vars"]("Worst Case: 450 price, 340 cost, 150 units -> -28500 Loss!", "#FF6B6B", "Lower margin (110) * 150 - 45000 FC = -28500")

        ui["wait_until"](t0 + 26.2)
        set_syntax_bar(self, sbar, "Click 'Best Case' -> 'Show' (High Margin & Demand!)", "#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("B", 8), "Best Case", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        update_excel_cell(self, cells, ("D", 2), "550", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("D", 3), "280", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("D", 4), "350", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("D", 5), "35000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("D", 6), "192500", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("D", 7), "59500", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        ui["set_trace"]("Best Case: 550 price, 280 cost, 350 units -> Profit 59500!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Scenario Summary & PivotTable Reports ===
        t0, t_end = ui["start_voice"]("seg_04_summary_report")
        ui["set_status"]("Generating Scenario Summary & PivotTable Reports", "#C792EA")

        ui["wait_until"](t0 + 4.1)
        hl(10, "#C792EA")
        set_syntax_bar(self, sbar, "Summary... -> Scenario Summary  |  Result cells: $B$6:$B$7", "#C792EA", font_size=7.5)
        set_formula_bar(self, fbar, "B6:B7", "Result cells: Revenue ($B$6), NetProfit ($B$7)", "#C792EA")

        ui["wait_until"](t0 + 13.2)
        sum_box = make_range_box(cells, ("B", 6), ("D", 7), color="#C792EA")
        self.play(Create(sum_box), run_time=0.4)
        update_excel_cell(self, cells, ("B", 9), "Summary/Pivot", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.0)
        ui["set_mode_vars"]("Side-by-Side KPIs: Worst (-28500) vs Base (10K) vs Best (59.5K)", "#C792EA", "Scenario PivotTable option creates an interactive Pivot view!")

        ui["wait_until"](t0 + 27.2)
        hl(13, "#F78C6C")
        ui["set_trace"]("Static Snapshot Alert: Re-run Summary if base formulas change!", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary, Part 4 Preview & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 3 Recap, Part 4 Preview (Excel Solver) & QR", "#7CE0F7")
        self.play(FadeOut(sum_box), run_time=0.25)
        ui["set_mode_vars"]("Part 3 Done: Scenario Manager (32 Inputs + Summary Sheet)", "#7CE0F7", "Next in Part 4: Excel Solver (LP Optimization & Constraints)")

        ui["wait_until"](t0 + 16.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_whatif_part3_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR WHAT-IF PART-3", font="Consolas", font_size=7.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("What-If Part 3: Scenarios", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Defined Names First (Clean Reports)\n"
            "• Base, Worst & Best Cases (<=32)\n"
            "• Scenario Summary & Pivot Views\n"
            "• Next: Part 4 (Excel Solver)",
            font="Consolas",
            font_size=7.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/003_003_what-if-analysis-and-scenario-planning/5",
            font="Consolas",
            font_size=5.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Scenario Manager Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Scenario Manager workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "13_excel_whatif_part3_scenario_manager_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelWhatIfPart3ScenarioManagerBengali().render()