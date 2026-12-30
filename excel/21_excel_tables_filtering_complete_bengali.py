"""Bengali Excel Tutorial (4K): Excel Tables (Ctrl + T), Structured References, Multi-Level Sorting, Wildcard & Advanced Filtering, Total Row & SUBTOTAL(109)."""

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
    "seg_01_ctrl_t_table",
    "seg_02_structured_refs",
    "seg_03_sorting_hierarchy",
    "seg_04_filter_advanced",
    "seg_05_total_subtotal_qr",
]

SEGMENT_CUES = {
    "seg_01_ctrl_t_table": [
        ("Coder & AccoTax-এ স্বাগতম! আজকের বিষয়: Excel Tables, Structured References ও Advanced Filtering.", 0.00, 8.08),
        ("সাধারণ রেঞ্জে Ctrl + T চাপলেই ডেটা ডায়নামিক Excel Table (ListObject)-এ পরিণত হয়!", 8.08, 15.48),
        ("নাম দিন SalesTbl — Row 7 যোগে Auto-Expand হয়ে Total Row 11,300 -> 13,700!", 15.48, 33.288),
    ],
    "seg_02_structured_refs": [
        ("=C2*D2 নয় — Table-এ সহজ Structured Reference: =[@Qty]*[@Price]!", 0.00, 11.65),
        ("@ মানে This Row — ১ সেলে Enter দিলেই Calculated Column-এ অটো ফিল!", 11.65, 23.05),
        ("বাইরে লিখুন =SUM(SalesTbl[Total]) — নতুন সারি যোগ হলেও রেফারেন্স ভাঙে না!", 23.05, 31.224),
    ],
    "seg_03_sorting_hierarchy": [
        ("Single Sort: হেডার ড্রপডাউন থেকে A-Z বা Largest to Smallest সাজান!", 0.00, 12.70),
        ("Multi-Level Sort: Region (A-Z) -> Total (High-Low) = Rohan 3000, Ananya 2400, Arijit 2000!", 12.70, 29.12),
        ("সপ্তাহের দিন বা High -> Medium -> Low সাজাতে Custom List Sort ব্যবহার করুন!", 29.12, 36.024),
    ],
    "seg_04_filter_advanced": [
        ("AutoFilter + Wildcard: A* দিলে Arijit ও Ananya আসে (? = ১টি অক্ষর)!", 0.00, 16.70),
        ("Advanced Filter (AND = একই সারি): Region=East & Total>2000 -> Rohan, Ananya!", 16.70, 31.12),
        ("Advanced Filter (OR = আলাদা সারি): একাধিক শর্তের যেকোনো একটি মিললে আসে!", 31.12, 35.064),
    ],
    "seg_05_total_subtotal_qr": [
        ("Table Design -> Remove Duplicates! আর Ctrl+Shift+T চাপলে Total Row আসে!", 0.00, 15.33),
        ("East ফিল্টারে SUM=13,700 (ভুল!), কিন্তু SUBTOTAL(109, SalesTbl[Total])=7,400!", 15.33, 30.03),
        ("সম্পূর্ণ নোটস ও প্র্যাকটিস শিট পেতে QR স্ক্যান বা codernaccotax.co.in দেখুন!", 30.03, 38.232),
    ],
}

TABLE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Range -> Dynamic Table (Ctrl + T):", "#82AAFF"),
    ("Name: SalesTbl (ListObject) | Auto-Expands!", "#C3E88D"),
    ("// 2. Structured References & Calculated Col:", "#7CE0F7"),
    ("Row Math : =[@Qty]*[@Price]   (@ = This Row)", "#7CE0F7"),
    ("External : =SUM(SalesTbl[Total])", "#C3E88D"),
    ("Specials : [#All] [#Headers] [#Data] [#Totals]", "#82AAFF"),
    ("// 3. Multi-Level & Custom List Sorting:", "#FFD166"),
    ("Level 1: Region (A->Z) | Level 2: Total (Hi->Lo)", "#FFD166"),
    ("Custom : High -> Medium -> Low (Custom List)", "#4ECDC4"),
    ("// 4. Wildcard & Advanced Filter (AND / OR):", "#C792EA"),
    ("Wildcard: A* (starts A) | ? = exact 1 char", "#C792EA"),
    ("Criteria: Same row = AND  | Diff rows = OR", "#C3E88D"),
    ("// 5. Clean & Dynamic Total (Ctrl+Shift+T):", "#F78C6C"),
    ("SUBTOTAL(109, SalesTbl[Total]) ignores hidden!", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Rep", "Region", "Qty", "Price", "Total"],
    ["Arijit", "East", "4", "500", "2000"],
    ["Priya", "West", "3", "800", "2400"],
    ["Rohan", "East", "5", "600", "3000"],
    ["Sneha", "North", "2", "700", "1400"],
    ["Dev", "West", "5", "500", "2500"],
    ["--", "--", "--", "--", "--"],
    ["Total Row", "All Rows", "--", "--", "11300"],
    ["Summary:", "--", "External:", "--", "--"],
]


class ExcelTablesFilteringCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Excel Tables (Ctrl+T), Structured References, Sorting, Advanced Filter & SUBTOTAL."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "21_excel_tables_filtering_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Tables (Ctrl+T) & Adv Filtering",
            "Structured Refs ([@Qty]), Multi-Level Sort, Wildcard/AND/OR Filter & SUBTOTAL(109)",
            "Table Architecture, Syntax & Rules",
            "Live SalesTbl Grid (A1:E9)",
            "Step 1: Convert raw range into SalesTbl with Ctrl + T",
            "ListObject | Table Design -> Table Name: SalesTbl",
            "Auto-Expand adds rows, styles, and formulas automatically!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="A1:E6", formula="Ctrl + T -> Create Table (Headers Checked)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Table Syntax: TableName[[#Section],[ColumnName]]", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            TABLE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Ctrl + T -> Table  |  Ctrl + Shift + T -> Total Row (SUBTOTAL)\nSame Row Criteria = AND Logic  |  Different Rows = OR Logic",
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
            col_widths=[1.22, 1.00, 0.78, 0.94, 1.48],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.0,
        )

        # === SEGMENT 1: Ctrl+T, ListObject Naming & Auto-Expand ===
        t0, t_end = ui["start_voice"]("seg_01_ctrl_t_table")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )

        ui["wait_until"](t0 + 8.08)
        hl(1, "#C3E88D")
        tbl_box = make_range_box(cells, ("A", 1), ("E", 6), color="#C3E88D")
        self.play(Create(tbl_box), run_time=0.35)
        hdr_specs = [
            ((col, 1), lbl, "#FFFFFF", "#1D3D63", "#7CE0F7", 6.8)
            for col, lbl in zip(("A", "B", "C", "D", "E"), ("Rep ▼", "Region ▼", "Qty ▼", "Price ▼", "Total ▼"))
        ]
        batch_cells(hdr_specs, run_time=0.38)
        ui["set_mode_vars"]("Ctrl+T wraps A1:E6 into ListObject 'SalesTbl'!", "#C3E88D", "Built-in Filter Arrows ▼ & banded rows added")
        ui["set_trace"]("Name Table via Table Design -> SalesTbl (no spaces!)", "#C3E88D")

        ui["wait_until"](t0 + 19.23)
        r7_box = make_range_box(cells, ("A", 7), ("E", 7), color="#7CE0F7")
        self.play(Transform(tbl_box, r7_box), run_time=0.30)
        r7_specs = [
            ((c_let, 7), val, "#7CE0F7", "#10253A", "#7CE0F7", 7.0)
            for c_let, val in zip(("A", "B", "C", "D", "E"), ("Ananya", "East", "6", "400", "2400"))
        ] + [(("E", 8), "13700", "#FFD166", "#2A220A", "#FFD166", 7.2)]
        batch_cells(r7_specs, run_time=0.40)
        ui["set_mode_vars"]("Auto-Expand! Typing Row 7 copies formula + styling!", "#7CE0F7", "Total updates 11,300 -> 13,700 automatically!")
        ui["set_trace"]("6 x 400 = 2,400 added; Total Row jumps 11,300 -> 13,700!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Structured References & Calculated Columns ===
        t0, t_end = ui["start_voice"]("seg_02_structured_refs")
        ui["set_status"]("Structured References: [@Qty]*[@Price] & SalesTbl[Total]", "#7CE0F7")
        self.play(FadeOut(tbl_box), run_time=0.25)

        hl(3, "#7CE0F7")
        set_formula_bar(self, fbar, "E2", "=[@Qty]*[@Price]  (Readable!)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Syntax: =[@ColumnName] refers strictly to THIS row", "#7CE0F7", font_size=6.8)
        col_e_box = make_range_box(cells, ("E", 2), ("E", 7), color="#7CE0F7")
        self.play(Create(col_e_box), run_time=0.35)
        ui["set_mode_vars"]("Replace C2*D2 with =[@Qty]*[@Price] (@ = This Row)", "#7CE0F7", "Self-documenting formulas stay readable in big sheets")

        ui["wait_until"](t0 + 11.65)
        hl(4, "#C3E88D")
        ui["set_mode_vars"]("Calculated Column: 1 cell Enter auto-fills E2:E7!", "#C3E88D", "No manual drag-down needed; never breaks on inserts")
        ui["set_trace"]("Enter once in E2 -> Excel cascades formula down E2:E7!", "#C3E88D")

        ui["wait_until"](t0 + 23.05)
        hl(5, "#82AAFF")
        set_formula_bar(self, fbar, "E9", "=SUM(SalesTbl[Total])", "#C3E88D")
        set_syntax_bar(self, sbar, "Modifiers: [#All] [#Headers] [#Data] [#Totals]", "#82AAFF", font_size=6.8)
        self.play(FadeOut(col_e_box), run_time=0.25)
        batch_cells([
            (("D", 9), "SUM:", "#82AAFF", "#121D35", "#82AAFF", 7.0),
            (("E", 9), "13700", "#C3E88D", "#142A24", "#C3E88D", 7.2),
        ], run_time=0.35)
        ui["set_trace"]("External =SUM(SalesTbl[Total]) auto-grows when rows add!", "#82AAFF")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Single, Multi-Level & Custom List Sorting ===
        t0, t_end = ui["start_voice"]("seg_03_sorting_hierarchy")
        ui["set_status"]("Sorting: Multi-Level Hierarchy & Custom List Order", "#FFD166")

        hl(7, "#FFD166")
        set_formula_bar(self, fbar, "Sort", "Lvl1: Region(A-Z) -> Lvl2: Total(Hi-Lo)", "#FFD166")
        set_syntax_bar(self, sbar, "Data -> Sort -> Add Level | Options -> Custom Lists", "#FFD166", font_size=6.8)
        ui["set_mode_vars"]("Single Sort via Header ▼ | Multi-Level via Data->Sort", "#FFD166", "Level 1 = Region A->Z | Level 2 = Total Largest->Smallest")

        ui["wait_until"](t0 + 12.70)
        sorted_rows = [
            ("Rohan", "East", "5", "600", "3000"),
            ("Ananya", "East", "6", "400", "2400"),
            ("Arijit", "East", "4", "500", "2000"),
            ("Sneha", "North", "2", "700", "1400"),
            ("Dev", "West", "5", "500", "2500"),
            ("Priya", "West", "3", "800", "2400"),
        ]
        sort_specs = []
        for idx, row_vals in enumerate(sorted_rows, start=2):
            fg = "#FFD166" if row_vals[1] == "East" else "#EAEAF2"
            bg = "#251E0D" if row_vals[1] == "East" else "#121A2D"
            for c_let, val in zip(("A", "B", "C", "D", "E"), row_vals):
                sort_specs.append(((c_let, idx), val, fg, bg, "#354A75", 7.0))
        batch_cells(sort_specs, run_time=0.45)
        east_box = make_range_box(cells, ("A", 2), ("E", 4), color="#FFD166")
        self.play(Create(east_box), run_time=0.35)
        ui["set_trace"]("East grouped cleanly: Rohan 3000 > Ananya 2400 > Arijit 2000!", "#FFD166")

        ui["wait_until"](t0 + 29.12)
        hl(8, "#4ECDC4")
        self.play(FadeOut(east_box), run_time=0.25)
        ui["set_mode_vars"]("Custom List Sort: Sun..Sat or High -> Medium -> Low", "#4ECDC4", "Sort -> Order -> Custom List overrides A-Z alphabetically")
        ui["set_trace"]("Avoid alphabetical 'High, Low, Medium' using Custom List!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: AutoFilter Wildcards & Advanced Filter (AND vs OR) ===
        t0, t_end = ui["start_voice"]("seg_04_filter_advanced")
        ui["set_status"]("Filtering: Wildcards (A*, ?) & Advanced Filter (AND/OR)", "#C792EA")

        hl(10, "#C792EA")
        set_formula_bar(self, fbar, "Filter", "Wildcard: * = any chars | ? = 1 char", "#C792EA")
        set_syntax_bar(self, sbar, "Search: A* -> Arijit, Ananya | Top 10 | Date Ranges", "#C792EA", font_size=6.8)
        ui["set_mode_vars"]("AutoFilter Wildcard: A* keeps Arijit & Ananya only", "#C792EA", "? replaces single char (e.g., R?han matches Rohan)")
        wild_specs = []
        for row_i, vis in [(2, False), (3, True), (4, True), (5, False), (6, False), (7, False)]:
            for c_let in ("A", "B", "C", "D", "E"):
                val = sorted_rows[row_i - 2][("A", "B", "C", "D", "E").index(c_let)]
                wild_specs.append(((c_let, row_i), val, "#C792EA" if vis else "#46516D", "#231538" if vis else "#0D1220", "#C792EA" if vis else "#1D263B", 7.0))
        batch_cells(wild_specs, run_time=0.45)
        ui["set_trace"]("A* matches rows starting with A (Ananya & Arijit)!", "#C792EA")

        ui["wait_until"](t0 + 16.70)
        hl(11, "#C3E88D")
        set_formula_bar(self, fbar, "Crit.", "Same Row: Region=East AND Total>2000", "#C3E88D")
        set_syntax_bar(self, sbar, "Data -> Advanced | Criteria: Same Row=AND, Diff Row=OR", "#C3E88D", font_size=6.7)
        and_specs = [
            ((c_let, 2), val, "#C3E88D", "#142A24", "#C3E88D", 7.0)
            for c_let, val in zip(("A", "B", "C", "D", "E"), ("Rohan", "East", "5", "600", "3000"))
        ] + [
            ((c_let, 3), val, "#C3E88D", "#142A24", "#C3E88D", 7.0)
            for c_let, val in zip(("A", "B", "C", "D", "E"), ("Ananya", "East", "6", "400", "2400"))
        ] + [
            ((c_let, 4), val, "#46516D", "#0D1220", "#1D263B", 7.0)
            for c_let, val in zip(("A", "B", "C", "D", "E"), ("Arijit", "East", "4", "500", "2000"))
        ]
        batch_cells(and_specs, run_time=0.42)
        adv_box = make_range_box(cells, ("A", 2), ("E", 3), color="#C3E88D")
        self.play(Create(adv_box), run_time=0.35)
        ui["set_mode_vars"]("Advanced Filter (AND): East + >2000 -> Rohan, Ananya", "#C3E88D", "Arijit (2000) excluded! Copy to another location ready")
        ui["set_trace"]("Criteria on SAME row = AND | Criteria on DIFF rows = OR!", "#C3E88D")

        ui["wait_until"](t0 + 31.12)
        self.play(FadeOut(adv_box), run_time=0.25)
        ui["set_mode_vars"]("OR Logic: Separate criteria rows match ANY condition!", "#FFD166", "Ex: Row1 Region=North  |  Row2 Total>=3000 -> Sneha, Rohan")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Remove Duplicates, Total Row, SUBTOTAL(109) & QR ===
        t0, t_end = ui["start_voice"]("seg_05_total_subtotal_qr")
        ui["set_status"]("Remove Duplicates, Total Row & SUBTOTAL(109) vs SUM", "#F78C6C")

        hl(13, "#F78C6C")
        set_formula_bar(self, fbar, "E8", "=SUBTOTAL(109, SalesTbl[Total])", "#F78C6C")
        set_syntax_bar(self, sbar, "Total Row (Ctrl+Shift+T): 109 = Visible Rows SUM only!", "#F78C6C", font_size=6.8)
        east_sub_specs = [
            ((c_let, 4), val, "#C3E88D", "#142A24", "#C3E88D", 7.0)
            for c_let, val in zip(("A", "B", "C", "D", "E"), ("Arijit", "East", "4", "500", "2000"))
        ] + [
            (("B", 8), "East Only", "#F78C6C", "#381A18", "#F78C6C", 6.9),
            (("D", 8), "SUBTOTAL:", "#F78C6C", "#381A18", "#F78C6C", 6.8),
            (("E", 8), "7400", "#C3E88D", "#142A24", "#C3E88D", 7.3),
            (("D", 9), "SUM(wrong):", "#FF6B6B", "#3A151B", "#FF6B6B", 6.7),
            (("E", 9), "13700", "#FF6B6B", "#3A151B", "#FF6B6B", 7.2),
        ]
        batch_cells(east_sub_specs, run_time=0.45)

        ui["set_mode_vars"]("Clean via Remove Duplicates | Toggle Total: Ctrl+Shift+T", "#F78C6C", "Total Row injects SUBTOTAL(109) automatically!")

        ui["wait_until"](t0 + 15.33)
        sub_box = make_range_box(cells, ("D", 8), ("E", 9), color="#FFD166")
        self.play(Create(sub_box), run_time=0.35)
        ui["set_mode_vars"]("East Filtered: SUM=13,700 (WRONG) vs SUBTOTAL=7,400!", "#FFD166", "Code 109 ignores AutoFilter & manually hidden rows!")
        ui["set_trace"]("Always use SUBTOTAL(109) for filtered dashboards!", "#FFD166")

        ui["wait_until"](t0 + 30.03)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_tables_filtering_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR TABLES NOTES", font="Consolas", font_size=7.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel Tables Masterclass", font_size=12.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Ctrl + T (Table) & Auto-Expand\n"
            "• Structured Refs: [@Qty]*[@Price]\n"
            "• Multi-Level & Custom List Sort\n"
            "• Adv Filter (AND/OR) & SUBTOTAL(109)",
            font="Consolas",
            font_size=6.8,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_001_tables-sorting-and-filtering/0",
            font="Consolas",
            font_size=4.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, sub_box)),
            Transform(ui["right_hdr_lbl"], Text("Study Tables & Filters Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "21_excel_tables_filtering_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelTablesFilteringCompleteBengali().render()
