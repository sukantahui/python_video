"""Bengali Excel Tutorial Part 5 (4K): SUMPRODUCT, SUBTOTAL, AGGREGATE, SPILL, UNIQUE, FILTER, SORT & SEQUENCE."""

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
    "seg_01_sumproduct",
    "seg_02_subtotal_aggregate",
    "seg_03_spill_unique",
    "seg_04_filter_sort",
    "seg_05_sequence_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_sumproduct": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.91),
        ("আজ এক্সেল ফাংশনস Part 5: Business Aggregation ও Dynamic Arrays!", 1.91, 8.58),
        ("প্রথমেই SUMPRODUCT—Syntax: =SUMPRODUCT(array1, [array2])।", 8.58, 16.26),
        ("কোনো helper কলাম ছাড়াই Qty x Price যোগ করে দেবে 127000!", 16.26, 28.76),
        ("শর্ত দিয়ে শুধু Kolkata-র মোট 120000 বের করা যায়।", 28.76, 34.344),
    ],
    "seg_02_subtotal_aggregate": [
        ("এবার ফিল্টার রিপোর্টের জন্য SUBTOTAL ও AGGREGATE।", 0.00, 4.05),
        ("SUBTOTAL Syntax: =SUBTOTAL(function_num, ref1)।", 4.05, 10.49),
        ("function_num 109 দিলে লুকানো রো বাদ দিয়ে দৃশ্যমান Qty = 6!", 10.49, 19.57),
        ("ডেটায় #N/A থাকলে সাধারণ SUM ভাঙে—তাই AGGREGATE ব্যবহার করুন।", 19.57, 26.57),
        ("Syntax: =AGGREGATE(9, 6, D2:D6) দিলে এরর বাদ দিয়ে যোগফল 82000!", 26.57, 39.168),
    ],
    "seg_03_spill_unique": [
        ("এখন Excel 365-এর Dynamic Array ও SPILL ইঞ্জিন বুঝি।", 0.00, 5.12),
        ("উত্তর নিচের সেলে ছড়িয়ে পড়ে (SPILL); সেল ভরা থাকলে #SPILL! এরর!", 5.12, 14.22),
        ("UNIQUE Syntax: =UNIQUE(array, [by_col], [exactly_once])।", 14.22, 24.03),
        ("A2:A6 দিলে Laptop, Mouse ও Keyboard—3টি unique প্রোডাক্ট দেবে!", 24.03, 30.792),
    ],
    "seg_04_filter_sort": [
        ("এবার সবচেয়ে জনপ্রিয় দুটি ডাইনামিক ফাংশন—FILTER ও SORT!", 0.00, 4.31),
        ("FILTER Syntax: =FILTER(array, include, [if_empty])।", 4.31, 11.90),
        ("B2:B5='Kolkata' দিলে Kolkata-র সব রো আসবে—না পেলে 'No Data'!", 11.90, 21.80),
        ("SORT Syntax: =SORT(array, [sort_index], [sort_order])।", 21.80, 30.37),
        ("sort_order 1=Ascending, -1=Descending; অক্ষরক্রমে সাজানো লিস্ট দেবে!", 30.37, 40.056),
    ],
    "seg_05_sequence_qr": [
        ("শেষে ডাইনামিক সিরিয়ালের জন্য SEQUENCE ফাংশন।", 0.00, 3.95),
        ("Syntax: =SEQUENCE(rows, [columns], [start], [step])—", 3.95, 13.58),
        ("5 rows, 1 col, start 1, step 1 লিখলেই 1 থেকে 5 তৈরি হয়ে যাবে!", 13.58, 22.63),
        ("সব Syntax ও কুইজের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 22.63, 35.016),
    ],
}

ARRAY_REF_LINES: list[tuple[str, str]] = [
    ("=SUMPRODUCT(array1, [array2], ...) -> Sum of products", "#C3E88D"),
    ("=SUMPRODUCT((B2:B5=\"Kolkata\")*C2:C5*D2:D5) -> 120000", "#FFD166"),
    ("=SUBTOTAL(function_num, ref1, ...)", "#7CE0F7"),
    ("  109=SUM skipping filtered & manual hidden rows", "#8D9EC4"),
    ("=AGGREGATE(function_num, options, array, [k])", "#F78C6C"),
    ("  9=SUM, opt 6=Ignore errors (#N/A, #DIV/0!)", "#8D9EC4"),
    ("", "#E2E8F0"),
    ("// Excel 365 Dynamic Array Spill (#SPILL! if blocked):", "#82AAFF"),
    ("=UNIQUE(array, [by_col], [exactly_once])", "#C792EA"),
    ("=FILTER(array, include, [if_empty])", "#4ECDC4"),
    ("=SORT(array, [sort_index], [sort_order], [by_col])", "#FFD166"),
    ("  sort_order: 1 = Ascending  |  -1 = Descending", "#8D9EC4"),
    ("=SEQUENCE(rows, [cols], [start], [step])", "#C3E88D"),
    ("  Example: =SEQUENCE(5, 1, 1, 1) -> Spills 1..5", "#8D9EC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Product", "City", "Qty", "Price"],
    ["Laptop", "Kolkata", "2", "40000"],
    ["Mouse", "Delhi", "5", "500"],
    ["Laptop", "Kolkata", "1", "40000"],
    ["Keyboard", "Mumbai", "3", "1500"],
    ["Mouse", "Delhi", "4", "#N/A"],
    ["SUMPRODUCT:", "--", "SUBTOTAL(109):", "--"],
    ["AGGREGATE:", "--", "UNIQUE(3):", "--"],
    ["FILTER(Kol):", "--", "SORT / SEQ:", "--"],
]


class ExcelBusinessDynamicArraysBengali(Scene):
    """4K Bengali Excel Part-5 tutorial with SYNTAX bar for SUMPRODUCT, SUBTOTAL, AGGREGATE & Dynamic Arrays."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "05_excel_business_dynamic_arrays_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Part 5 (Aggregation & Dynamic Arrays)",
            "SUMPRODUCT, SUBTOTAL, AGGREGATE, UNIQUE, FILTER, SORT & SEQUENCE",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Sales Dataset & Dynamic Array Output (Sheet1)",
            "Every formula shown with formal SYNTAX + Live Spill Demo",
            "SUMPRODUCT multiplies & sums arrays without helper columns",
            "Excel 365 Dynamic Arrays spill results automatically (#)",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B7", formula="=SUMPRODUCT(C2:C5, D2:D5)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=SUMPRODUCT(array1, [array2], ...)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            ARRAY_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.8, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "SUBTOTAL(109) skips hidden  |  AGGREGATE(9,6) skips errors\nSpill Ref: =A10# references entire dynamic spill output!",
            font="Consolas",
            font_size=7.9,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        # Right Panel: Sales Sheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.48, 1.30, 1.38, 1.42],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.6,
        )

        # === SEGMENT 1: SUMPRODUCT ===
        t0, t_end = ui["start_voice"]("seg_01_sumproduct")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 8.6)
        hl(0, "#C3E88D")
        set_syntax_bar(self, sbar, "=SUMPRODUCT(array1, [array2], ...)", "#C3E88D")
        qty_price_box = make_range_box(cells, ("C", 2), ("D", 5), color="#C3E88D")
        self.play(Create(qty_price_box), run_time=0.45)

        ui["wait_until"](t0 + 21.0)
        update_excel_cell(self, cells, ("B", 7), "127000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("(2*40000)+(5*500)+(1*40000)+(3*1500) = 127000", "#C3E88D", "No helper 'Total' column required!")

        ui["wait_until"](t0 + 28.8)
        hl(1, "#FFD166")
        set_formula_bar(self, fbar, "B7", '=SUMPRODUCT((B2:B5="Kolkata")*C2:C5*D2:D5)', "#FFD166")
        update_excel_cell(self, cells, ("B", 7), "Kol: 120000", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.2)
        ui["set_trace"]("Conditional SUMPRODUCT filters Kolkata -> 120000!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 2: SUBTOTAL & AGGREGATE ===
        t0, t_end = ui["start_voice"]("seg_02_subtotal_aggregate")
        ui["set_status"]("SUBTOTAL(109) for Hidden Rows & AGGREGATE(9,6) for Errors", "#7CE0F7")
        self.play(FadeOut(qty_price_box), run_time=0.3)

        ui["wait_until"](t0 + 4.1)
        hl(2, "#7CE0F7")
        set_syntax_bar(self, sbar, "=SUBTOTAL(function_num, ref1, [ref2])", "#7CE0F7")
        set_formula_bar(self, fbar, "D7", "=SUBTOTAL(109, C2:C6)", "#7CE0F7")
        ui["wait_until"](t0 + 13.0)
        update_excel_cell(self, cells, ("D", 7), "6 (Visible)", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.2)
        ui["set_mode_vars"]("109 = SUM skipping filtered AND manually hidden rows!", "#7CE0F7", "If Delhi (5 & 4) are hidden -> Visible Qty = 2+1+3 = 6")

        ui["wait_until"](t0 + 21.0)
        d6_box = make_range_box(cells, ("D", 6), ("D", 6), color="#FF6B6B")
        self.play(Create(d6_box), run_time=0.35)
        hl(4, "#F78C6C")
        set_syntax_bar(self, sbar, "=AGGREGATE(function_num, options, array)", "#F78C6C", font_size=8.4)
        set_formula_bar(self, fbar, "B8", "=AGGREGATE(9, 6, D2:D6)", "#F78C6C")
        ui["wait_until"](t0 + 31.0)
        update_excel_cell(self, cells, ("B", 8), "82000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("Option 6 skips #N/A -> 40000+500+40000+1500 = 82000", "#F78C6C", "Normal SUM(D2:D6) crashes with #N/A!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: SPILL & UNIQUE ===
        t0, t_end = ui["start_voice"]("seg_03_spill_unique")
        ui["set_status"]("Excel 365 Dynamic Arrays, #SPILL! & UNIQUE()", "#C792EA")
        self.play(FadeOut(d6_box), run_time=0.3)
        ui["set_mode_vars"]("Dynamic Arrays SPILL results into empty cells below!", "#C792EA", "If cells below are non-empty -> Excel shows #SPILL! error")

        ui["wait_until"](t0 + 14.2)
        hl(8, "#C792EA")
        set_syntax_bar(self, sbar, "=UNIQUE(array, [by_col], [exactly_once])", "#C792EA", font_size=8.2)
        set_formula_bar(self, fbar, "D8", "=UNIQUE(A2:A6)", "#C792EA")
        a_box = make_range_box(cells, ("A", 2), ("A", 6), color="#C792EA")
        self.play(Create(a_box), run_time=0.4)
        ui["wait_until"](t0 + 24.0)
        update_excel_cell(self, cells, ("D", 8), "Laptop,Mouse,KB", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=6.4)
        ui["set_trace"]("UNIQUE(A2:A6) spills 3 distinct items (removes duplicates!)", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 4: FILTER & SORT ===
        t0, t_end = ui["start_voice"]("seg_04_filter_sort")
        ui["set_status"]("Dynamic FILTER() & SORT() with Sort Order (1 vs -1)", "#4ECDC4")
        self.play(FadeOut(a_box), run_time=0.3)

        ui["wait_until"](t0 + 4.3)
        hl(9, "#4ECDC4")
        set_syntax_bar(self, sbar, "=FILTER(array, include, [if_empty])", "#4ECDC4", font_size=8.8)
        set_formula_bar(self, fbar, "B9", '=FILTER(A2:D5, B2:B5="Kolkata", "No Data")', "#4ECDC4")
        ui["wait_until"](t0 + 13.0)
        update_excel_cell(self, cells, ("B", 9), "2 Rows (Lap)", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.0)
        ui["set_mode_vars"]("FILTER returns all matching Kolkata rows dynamically!", "#4ECDC4", "3rd arg [if_empty]='No Data' prevents #CALC! error")

        ui["wait_until"](t0 + 21.8)
        hl(10, "#FFD166")
        set_syntax_bar(self, sbar, "=SORT(array, [sort_index], [sort_order])", "#FFD166", font_size=8.2)
        set_formula_bar(self, fbar, "D9", "=SORT(UNIQUE(A2:A6), 1, 1)", "#FFD166")
        ui["wait_until"](t0 + 30.5)
        update_excel_cell(self, cells, ("D", 9), "KB, Lap, Mouse", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.6)
        ui["set_mode_vars"]("sort_order: 1 = Ascending (A->Z)  |  -1 = Descending", "#FFD166", "Nesting SORT(UNIQUE(...)) builds clean dropdown lists!")
        ui["wait_until"](t_end)

        # === SEGMENT 5: SEQUENCE & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_sequence_qr")
        ui["set_status"]("Dynamic Serials with SEQUENCE() & Website Notes + QR", "#C3E88D")
        ui["wait_until"](t0 + 3.9)
        hl(12, "#C3E88D")
        set_syntax_bar(self, sbar, "=SEQUENCE(rows, [cols], [start], [step])", "#C3E88D", font_size=8.2)
        set_formula_bar(self, fbar, "D9", "=SEQUENCE(5, 1, 1, 1)", "#C3E88D")
        ui["wait_until"](t0 + 13.5)
        update_excel_cell(self, cells, ("D", 9), "[1; 2; 3; 4; 5]", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=6.6)
        ui["set_mode_vars"]("SEQUENCE(5, 1, 1, 1) spills 1..5 automatically!", "#C3E88D", "Great for dynamic invoice serial numbers & date calendars")

        ui["wait_until"](t0 + 22.6)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part5_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-5", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Aggregation & Dynamic Arrays — Guide", font_size=13.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• SUMPRODUCT() & SUBTOTAL(109, range)\n"
            "• AGGREGATE(9, 6, range) skips errors\n"
            "• Dynamic Spill (#SPILL!) & UNIQUE()\n"
            "• FILTER(), SORT(), SORTBY & SEQUENCE()",
            font="Consolas",
            font_size=7.8,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/004_001_modern-lookup-and-dynamic-array-functions/0",
            font="Consolas",
            font_size=5.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Dynamic Arrays & Spill Guide Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Dynamic Array sheets!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "05_excel_business_dynamic_arrays_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelBusinessDynamicArraysBengali().render()
