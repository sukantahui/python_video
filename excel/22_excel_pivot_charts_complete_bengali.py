"""Bengali Excel Tutorial (4K): Pivot Tables & Pivot Charts (4 Areas, % of Grand Total, Date/Number Grouping, Calculated Fields, Slicers, Timelines, Alt+F1 Chart & Alt+F5 Refresh)."""

from pathlib import Path
import sys
import numpy as np
from manim import *

ROOT_DIR = Path(__file__).resolve().parent.parent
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
    set_formula_bar,
    set_syntax_bar,
)

SEGMENT_IDS = [
    "seg_01_pivot_areas",
    "seg_02_values_show_as",
    "seg_03_grouping_calc_fields",
    "seg_04_slicers_timelines",
    "seg_05_charts_refresh_qr",
]

SEGMENT_CUES = {
    "seg_01_pivot_areas": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব Pivot Tables ও Pivot Charts.", 0.00, 5.62),
        ("Flat Table (Ctrl+T) রাখুন — মাঝে ফাঁকা row বা merged cell রাখবেন না!", 5.62, 17.10),
        ("Rows=Region, Columns=Quarter, Values=Sales -> East 6000, West 4000 (Total 10,000)!", 17.10, 34.488),
    ],
    "seg_02_values_show_as": [
        ("Value Field Settings: Sum, Count, Average ও Data Model-এ Distinct Count!", 0.00, 7.78),
        ("Show Values As -> % of Grand Total: East = 60%, West = 40%!", 7.78, 19.12),
        ("Difference From ও Running Total দিয়ে QoQ প্রবৃদ্ধি সহজেই বের হয়!", 19.12, 24.720),
    ],
    "seg_03_grouping_calc_fields": [
        ("Grouping: Date-এ Right Click -> Group করে Years, Quarters, Months বানান!", 0.00, 14.98),
        ("Calculated Field: Profit = Sales - Cost -> East 1300, Total 2200 (22% Margin)!", 14.98, 31.896),
    ],
    "seg_04_slicers_timelines": [
        ("Insert Slicer (Category=Laptop) -> ১ ক্লিকে East 4500, West 2500, Total 7000!", 0.00, 16.28),
        ("Report Connections-এ Multi-Pivot কন্ট্রোল ও Timeline-এ Q1=6000 ফিল্টার!", 16.28, 30.576),
    ],
    "seg_05_charts_refresh_qr": [
        ("Alt + F1 চাপলেই ডায়নামিক Pivot Chart — Slicer ক্লিকেই সাথে সাথে আপডেট!", 0.00, 11.20),
        ("Tabular Form লেআউট নিন; Source বদলালে Alt + F5 চেপে Pivot Cache Refresh করুন!", 11.20, 25.50),
        ("সম্পূর্ণ নোটস ও প্র্যাকটিস শিট পেতে QR স্ক্যান বা codernaccotax.co.in দেখুন!", 25.50, 32.808),
    ],
}

PIVOT_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Source Prep & 4 Pivot Areas:", "#82AAFF"),
    ("Flat Ctrl+T Table (No blank rows / merges!)", "#C3E88D"),
    ("Areas: Filters | Columns | Rows | Values", "#7CE0F7"),
    ("// 2. Value Settings & Show Values As:", "#7CE0F7"),
    ("Aggregations: Sum, Count, Avg, Distinct Count", "#7CE0F7"),
    ("% of Grand Total | Difference From | Running", "#C3E88D"),
    ("// 3. Grouping & Calculated Fields:", "#FFD166"),
    ("Right-Click Date -> Group (Years/Qtr/Months)", "#FFD166"),
    ("Calc Field: =Sales - Cost  (Aggregates first!)", "#4ECDC4"),
    ("// 4. Slicers & Timelines (Interactive):", "#C792EA"),
    ("Insert Slicer -> Report Connections (Multi)", "#C792EA"),
    ("Insert Timeline -> Filter Date Periods fast", "#C3E88D"),
    ("// 5. Pivot Charts, Layout & Cache Refresh:", "#F78C6C"),
    ("Alt+F1 Chart | Tabular Form | Alt+F5 Refresh!", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Date", "Region", "Cat.", "Sales", "Cost"],
    ["Jan-12", "East", "Laptop", "3500", "2800"],
    ["Feb-18", "West", "Laptop", "2500", "2000"],
    ["Apr-08", "East", "Phone", "1500", "1200"],
    ["May-22", "East", "Laptop", "1000", "700"],
    ["Jun-14", "West", "Phone", "1500", "1100"],
    ["--", "--", "--", "--", "--"],
    ["Source:", "Flat Tbl", "Ctrl+T", "10000", "7800"],
    ["Status:", "Clean", "No Merge", "Ready!", "--"],
]


class ExcelPivotChartsCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Pivot Tables & Pivot Charts Masterclass."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "22_excel_pivot_charts_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Pivot Tables & Pivot Charts",
            "4 Areas, % of Total, Date Grouping, Calc Fields, Slicers, Timelines & Alt+F5",
            "Pivot Engine, Syntax & Controls",
            "Live Source & Pivot Grid (A1:E9)",
            "Prep: Keep flat Ctrl+T data (zero blank rows or merged cells)",
            "Insert -> PivotTable -> From Table/Range (Alt + N + V)",
            "Pivot aggregates millions of rows in milliseconds without VLOOKUP!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Ctrl+T", formula="Flat Source Data -> Insert PivotTable"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Pivot Areas: Rows | Columns | Values | Filters", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            PIVOT_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Alt + F1 -> Instant PivotChart  |  Alt + F5 -> Refresh Cache\nReport Connections links 1 Slicer across multiple Pivot Tables!",
            font="Consolas",
            font_size=7.2,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        def batch_cells(specs: list[tuple[tuple[str, int], str, str, str, str, float]], run_time: float = 0.35) -> None:
            anims = []
            grp = cells.get("_grp")
            for addr, val, text_color, fill_color, stroke_color, fsz in specs:
                rect, txt, pos = cells[addr]
                new_txt = Text(val, font="Consolas", font_size=fsz, color=text_color, weight=BOLD).move_to(pos).set_z_index(7)
                anims.append(rect.animate.set_fill(fill_color, opacity=0.95).set_stroke(stroke_color, width=2.0))
                if not txt.submobjects:
                    if grp is not None and txt in grp.submobjects:
                        grp.remove(txt)
                    self.remove(txt)
                    if grp is not None:
                        grp.add(new_txt)
                    cells[addr] = (rect, new_txt, pos)
                    anims.append(FadeIn(new_txt))
                else:
                    anims.append(Transform(txt, new_txt))
            self.play(*anims, run_time=run_time)

        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D", "E"],
            col_widths=[1.16, 0.94, 0.94, 1.14, 1.24],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.0,
        )

        # === SEGMENT 1: Source Prep & 4 Pivot Areas ===
        t0, t_end = ui["start_voice"]("seg_01_pivot_areas")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )

        ui["wait_until"](t0 + 5.62)
        hl(1, "#C3E88D")
        src_box = make_range_box(cells, ("A", 1), ("E", 6), color="#C3E88D")
        self.play(Create(src_box), run_time=0.35)
        ui["set_mode_vars"]("Flat Table Rule: 1 header row, zero blank rows/merges!", "#C3E88D", "Sales = 10,000 across 5 raw transactions (Jan-Jun)")

        ui["wait_until"](t0 + 17.10)
        hl(2, "#7CE0F7")
        set_formula_bar(self, fbar, "Pivot", "Rows=Region | Cols=Qtr | Values=SUM", "#7CE0F7")
        set_syntax_bar(self, sbar, "Rows: Region | Columns: Q1, Q2 | Values: Sum of Sales", "#7CE0F7", font_size=6.8)
        pivot_matrix = [
            ("Region▼", "Q1", "Q2", "GrandTot", "% / Prof"),
            ("East", "3500", "2500", "6000", "--"),
            ("West", "2500", "1500", "4000", "--"),
            ("GrandTot", "6000", "4000", "10000", "--"),
            ("Values:", "SUM", "Count", "Average", "Distinct"),
            ("Slicer:", "All Cat.", "Laptop", "Phone", "Active"),
            ("Timeline:", "H1 All", "Q1", "Q2", "Jan-Jun"),
            ("Chart:", "Alt+F1", "Live", "Column", "Combo"),
            ("Layout:", "Tabular", "Refresh", "Alt+F5", "Cached"),
        ]
        mtx_specs = []
        for r_idx, row_vals in enumerate(pivot_matrix, start=1):
            for c_let, val in zip(("A", "B", "C", "D", "E"), row_vals):
                if r_idx == 1:
                    fg, bg, st = "#FFFFFF", "#1D3D63", "#7CE0F7"
                elif r_idx in (2, 3):
                    fg, bg, st = "#EAEAF2", "#121A2D", "#354A75"
                elif r_idx == 4:
                    fg, bg, st = "#FFD166", "#2A220A", "#FFD166"
                else:
                    fg, bg, st = "#7F90B8", "#0C1222", "#1F2A44"
                mtx_specs.append(((c_let, r_idx), val, fg, bg, st, 6.9))
        piv_box = make_range_box(cells, ("A", 1), ("D", 4), color="#7CE0F7")
        self.play(Transform(src_box, piv_box), run_time=0.25)
        batch_cells(mtx_specs, run_time=0.45)
        ui["set_mode_vars"]("Pivot Created! East=6,000, West=4,000, Total=10,000", "#7CE0F7", "2D Matrix built in seconds from 5 flat records")
        ui["set_trace"]("Drag Rows/Columns/Values in PivotTable Fields pane!", "#7CE0F7")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Value Field Settings & Show Values As ===
        t0, t_end = ui["start_voice"]("seg_02_values_show_as")
        ui["set_status"]("Value Settings: Aggregations & Show Values As (% Total)", "#C3E88D")
        self.play(FadeOut(src_box), run_time=0.25)

        hl(4, "#7CE0F7")
        set_formula_bar(self, fbar, "Values", "Sum | Count | Avg | Distinct (Model)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Value Field Settings -> Summarize By / Show Values As", "#7CE0F7", font_size=6.8)
        batch_cells([
            (("A", 5), "Values:", "#7CE0F7", "#10253A", "#7CE0F7", 6.9),
            (("B", 5), "SUM", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("E", 5), "Distinct", "#7CE0F7", "#10253A", "#7CE0F7", 6.8),
        ], run_time=0.35)
        ui["set_mode_vars"]("Value Settings: SUM, COUNT, AVG & Distinct Count!", "#7CE0F7", "Check 'Add to Data Model' for unique customer count")

        ui["wait_until"](t0 + 7.78)
        hl(5, "#C3E88D")
        set_formula_bar(self, fbar, "E2:E4", "Show Values As -> % of Grand Total", "#C3E88D")
        pct_box = make_range_box(cells, ("E", 1), ("E", 4), color="#C3E88D")
        self.play(Create(pct_box), run_time=0.30)
        batch_cells([
            (("E", 1), "% Total", "#FFFFFF", "#1D3D63", "#C3E88D", 6.9),
            (("E", 2), "60.0%", "#C3E88D", "#142A24", "#C3E88D", 7.1),
            (("E", 3), "40.0%", "#C3E88D", "#142A24", "#C3E88D", 7.1),
            (("E", 4), "100.0%", "#FFD166", "#2A220A", "#FFD166", 7.1),
        ], run_time=0.40)
        ui["set_mode_vars"]("% of Grand Total: East = 60.0%, West = 40.0%!", "#C3E88D", "Zero manual formulas needed; right-click any value cell")
        ui["set_trace"]("Also try Difference From & Running Total for QoQ growth!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Grouping & Calculated Fields ===
        t0, t_end = ui["start_voice"]("seg_03_grouping_calc_fields")
        ui["set_status"]("Grouping (Years/Qtr/Months) & Calculated Fields", "#FFD166")
        self.play(FadeOut(pct_box), run_time=0.25)

        hl(7, "#FFD166")
        set_formula_bar(self, fbar, "Group", "Date -> Years, Quarters & Months", "#FFD166")
        set_syntax_bar(self, sbar, "Right-Click Date/Number -> Group (Dates or By 1000)", "#FFD166", font_size=6.8)
        qtr_box = make_range_box(cells, ("B", 1), ("C", 4), color="#FFD166")
        self.play(Create(qtr_box), run_time=0.30)
        ui["set_mode_vars"]("Date Grouping turns daily rows into Q1 & Q2 columns!", "#FFD166", "Number Grouping buckets prices/ages by 1000 automatically")
        ui["set_trace"]("Right-click any Date -> Group -> Months & Quarters!", "#FFD166")

        ui["wait_until"](t0 + 14.98)
        hl(8, "#4ECDC4")
        set_formula_bar(self, fbar, "CalcFld", "Profit = Sales - Cost  (Margin = 22%)", "#4ECDC4")
        set_syntax_bar(self, sbar, "PivotTable Analyze -> Fields, Items & Sets -> Calc Field", "#4ECDC4", font_size=6.7)
        prof_box = make_range_box(cells, ("E", 1), ("E", 4), color="#4ECDC4")
        self.play(Transform(qtr_box, prof_box), run_time=0.30)
        batch_cells([
            (("E", 1), "Profit", "#FFFFFF", "#1D3D63", "#4ECDC4", 6.9),
            (("E", 2), "1300", "#4ECDC4", "#10292D", "#4ECDC4", 7.1),
            (("E", 3), "900", "#4ECDC4", "#10292D", "#4ECDC4", 7.1),
            (("E", 4), "2200 (22%)", "#FFD166", "#2A220A", "#FFD166", 6.8),
        ], run_time=0.40)
        ui["set_mode_vars"]("Calc Field: =Sales-Cost -> East 1300, Total 2200 (22%)", "#4ECDC4", "No extra source column; sums first, then computes ratios")
        ui["set_trace"]("Weighted Margin = 2200 / 10000 = 22% computed safely!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Slicers, Report Connections & Timelines ===
        t0, t_end = ui["start_voice"]("seg_04_slicers_timelines")
        ui["set_status"]("Interactive Filtering: Slicers (Multi-Pivot) & Timelines", "#C792EA")
        self.play(FadeOut(qtr_box), run_time=0.25)

        hl(10, "#C792EA")
        set_formula_bar(self, fbar, "Slicer", "Category = [Laptop] Selected!", "#C792EA")
        set_syntax_bar(self, sbar, "Insert -> Slicer | Report Connections (Multi-Pivot)", "#C792EA", font_size=6.8)
        batch_cells([
            (("A", 6), "Slicer:", "#C792EA", "#231538", "#C792EA", 6.9),
            (("C", 6), "Laptop [ON]", "#C3E88D", "#142A24", "#C3E88D", 6.7),
            (("D", 6), "Filtered!", "#C792EA", "#231538", "#C792EA", 6.8),
            (("B", 2), "3500", "#EAEAF2", "#121A2D", "#354A75", 6.9),
            (("C", 2), "1000", "#C792EA", "#231538", "#C792EA", 6.9),
            (("D", 2), "4500", "#C3E88D", "#142A24", "#C3E88D", 7.0),
            (("E", 2), "1000", "#4ECDC4", "#10292D", "#4ECDC4", 6.9),
            (("B", 3), "2500", "#EAEAF2", "#121A2D", "#354A75", 6.9),
            (("C", 3), "0", "#46516D", "#0D1220", "#1D263B", 6.9),
            (("D", 3), "2500", "#C3E88D", "#142A24", "#C3E88D", 7.0),
            (("E", 3), "500", "#4ECDC4", "#10292D", "#4ECDC4", 6.9),
            (("B", 4), "6000", "#FFD166", "#2A220A", "#FFD166", 7.0),
            (("C", 4), "1000", "#FFD166", "#2A220A", "#FFD166", 7.0),
            (("D", 4), "7000", "#C3E88D", "#142A24", "#C3E88D", 7.1),
            (("E", 4), "1500", "#FFD166", "#2A220A", "#FFD166", 7.0),
        ], run_time=0.45)
        ui["set_mode_vars"]("Slicer = Laptop: East 4500 + West 2500 = Total 7,000!", "#C792EA", "Phone rows hidden instantly with clean button UI")

        ui["wait_until"](t0 + 16.28)
        hl(11, "#C3E88D")
        set_formula_bar(self, fbar, "TimeLn", "Timeline = Q1 Only  (Total = 6,000)", "#C3E88D")
        batch_cells([
            (("A", 7), "Timeline:", "#C3E88D", "#142A24", "#C3E88D", 6.8),
            (("C", 7), "Q1 [ON]", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("D", 2), "3500", "#C3E88D", "#142A24", "#C3E88D", 7.0),
            (("E", 2), "700", "#4ECDC4", "#10292D", "#4ECDC4", 6.9),
            (("D", 3), "2500", "#C3E88D", "#142A24", "#C3E88D", 7.0),
            (("E", 3), "500", "#4ECDC4", "#10292D", "#4ECDC4", 6.9),
            (("D", 4), "6000", "#FFD166", "#2A220A", "#FFD166", 7.1),
            (("E", 4), "1200", "#FFD166", "#2A220A", "#FFD166", 7.0),
            (("C", 2), "--", "#46516D", "#0D1220", "#1D263B", 6.9),
            (("C", 3), "--", "#46516D", "#0D1220", "#1D263B", 6.9),
            (("C", 4), "--", "#46516D", "#0D1220", "#1D263B", 6.9),
        ], run_time=0.42)
        ui["set_mode_vars"]("Report Connections -> 1 Slicer drives ALL Pivot Tables!", "#C3E88D", "Timeline slider selects Q1 -> Grand Total = 6,000")
        ui["set_trace"]("Use Timelines for instant Year/Quarter/Month slicing!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Pivot Charts, Tabular Layout, Alt+F5 & QR ===
        t0, t_end = ui["start_voice"]("seg_05_charts_refresh_qr")
        ui["set_status"]("Pivot Chart (Alt+F1), Tabular Form & Alt+F5 Refresh", "#F78C6C")

        hl(13, "#F78C6C")
        set_formula_bar(self, fbar, "Alt+F1", "Dynamic PivotChart (Column / Combo)", "#F78C6C")
        set_syntax_bar(self, sbar, "Design -> Tabular Form | Pivot Analyze -> Refresh (Alt+F5)", "#F78C6C", font_size=6.7)
        batch_cells([
            (("A", 8), "Chart:", "#F78C6C", "#381A18", "#F78C6C", 6.9),
            (("B", 8), "Alt+F1", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("C", 8), "Synced!", "#F78C6C", "#381A18", "#F78C6C", 6.9),
        ], run_time=0.35)
        ui["set_mode_vars"]("Alt+F1 adds live PivotChart linked to Slicer & Timeline", "#F78C6C", "Switch Column / Bar / Line / Combo charts dynamically")

        ui["wait_until"](t0 + 11.20)
        batch_cells([
            (("A", 9), "Layout:", "#FFD166", "#2A220A", "#FFD166", 6.9),
            (("B", 9), "Tabular", "#FFD166", "#2A220A", "#FFD166", 6.9),
            (("D", 9), "Alt+F5", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("E", 9), "Refresh!", "#C3E88D", "#142A24", "#C3E88D", 6.9),
        ], run_time=0.38)
        ui["set_mode_vars"]("Design -> Tabular Form + Repeat All Labels = Clean BI!", "#FFD166", "Pivot reads Pivot Cache -> Always Alt+F5 after edits!")
        ui["set_trace"]("Use Ctrl+T table source + Alt+F5 so Pivot never misses rows!", "#FFD166")

        ui["wait_until"](t0 + 25.50)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_pivot_charts_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR PIVOT NOTES", font="Consolas", font_size=7.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Pivot Tables Masterclass", font_size=12.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 4 Areas + % of Grand Total\n"
            "• Date Grouping & Calc Fields\n"
            "• Slicers (Multi) & Timelines\n"
            "• Alt+F1 Chart & Alt+F5 Refresh",
            font="Consolas",
            font_size=6.8,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_006_introduction-to-pivot-tables-and-pivot-charts/0",
            font="Consolas",
            font_size=4.1,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Pivot & Charts Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for practice files!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "22_excel_pivot_charts_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelPivotChartsCompleteBengali().render()
