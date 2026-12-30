"""Bengali Excel Tutorial Part 4 (4K): Text, Date & Time Functions with Explicit Formula Syntax."""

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
    "seg_01_clean_case",
    "seg_02_substring_len",
    "seg_03_join_text",
    "seg_04_date_engine",
    "seg_05_datedif_workdays_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_clean_case": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.18),
        ("এক্সেল ফাংশনস Part 4-এ আমরা Text, Date ও Time ফাংশন শিখবো।", 2.18, 9.59),
        ("প্রথমে ডেটা পরিচ্ছন্নতা: TRIM Syntax হলো =TRIM(text)।", 9.59, 14.02),
        ("এটি শুরু, শেষ ও মাঝের অতিরিক্ত স্পেস দূর করে।", 14.02, 21.27),
        ("PROPER Syntax: =PROPER(text)—প্রতি শব্দের প্রথম অক্ষর বড় করে।", 21.27, 29.22),
        ("=PROPER(TRIM(A2)) ব্যবহার করলে শুদ্ধ হয়ে 'Amit Das' প্রদর্শিত হবে।", 29.22, 36.35),
        ("UPPER সব অক্ষর বড় ও LOWER ছোট হরফে রূপান্তর করে।", 36.35, 42.384),
    ],
    "seg_02_substring_len": [
        ("এবার টেক্সটের দৈর্ঘ্য নির্ণয় ও অংশ পৃথক করার ফাংশন।", 0.00, 5.31),
        ("LEN Syntax: =LEN(text)—'EMP-2026-IND'-এর অক্ষর সংখ্যা 12।", 5.31, 16.22),
        ("LEFT Syntax: =LEFT(text, num_chars)—শুরু থেকে 3 অক্ষর 'EMP';", 16.22, 25.67),
        ("RIGHT(text, num_chars) ডানদিক থেকে দেবে 'IND'।", 25.67, 31.69),
        ("MID Syntax: =MID(text, start_num, num_chars)—", 31.69, 40.25),
        ("position 5 থেকে 4 অক্ষর নিলে পাওয়া যাবে '2026'।", 40.25, 45.46),
        ("কোনো চিহ্ন বা হাইফেনের অবস্থান খুঁজতে =FIND(find_text, within_text)।", 45.46, 54.096),
    ],
    "seg_03_join_text": [
        ("একাধিক সেলের তথ্য ডিলিমিটারসহ যুক্ত করতে কার্যকর ফাংশন TEXTJOIN।", 0.00, 7.98),
        ("Syntax: =TEXTJOIN(delimiter, ignore_empty, text1, text2)।", 7.98, 16.49),
        ("delimiter ', ' ও TRUE দিলে শূন্য সেল পরিহার করে পাওয়া যায় 'Amit, Kolkata'।", 16.49, 27.48),
        ("TEXT-এর Syntax হলো =TEXT(value, format_text)।", 27.48, 34.02),
        ("45000-এ \"#,##0.00\" প্রয়োগ করলে কমা-সহ দশমিক সংখ্যা প্রদর্শিত হয়,", 34.02, 46.01),
        ("অথবা তারিখে \"dd-mmm-yyyy\" দিয়ে কাঙ্ক্ষিত তারিখ ফরম্যাট তৈরি করা যায়।", 46.01, 56.424),
    ],
    "seg_04_date_engine": [
        ("এবার এক্সেলের Date ও Time পরিচালনার মূল নীতি বুঝে নিই।", 0.00, 4.06),
        ("প্রতিটি তারিখ প্রকৃতপক্ষে serial number—01-Jan-1900 হলো 1।", 4.06, 13.26),
        ("TODAY Syntax: =TODAY() ও সময়ের জন্য =NOW()—কোনো argument নেই।", 13.26, 28.49),
        ("তারিখ গঠনে DATE Syntax: =DATE(year, month, day)।", 28.49, 37.07),
        ("3 মাস পরের তারিখ নির্ণয়ে =EDATE(start_date, months),", 37.07, 43.55),
        ("আর মাসের শেষ তারিখ নির্ণয়ে =EOMONTH(start_date, months) ব্যবহৃত হয়।", 43.55, 52.392),
    ],
    "seg_05_datedif_workdays_qr": [
        ("সবশেষে দুটি অত্যন্ত কার্যকর ফাংশন আলোচনা করবো।", 0.00, 3.52),
        ("DATEDIF Syntax: =DATEDIF(start_date, end_date, unit)—", 3.52, 13.58),
        ("'Y' পূর্ণ বছর, 'M' মাস এবং 'D' ব্যবহার করলে মোট দিন নির্ণীত হয়।", 13.58, 23.23),
        ("NETWORKDAYS Syntax: =NETWORKDAYS(start_date, end_date, [holidays])—", 23.23, 33.25),
        ("সাপ্তাহিক ও নির্ধারিত ছুটি বাদ দিয়ে প্রকৃত working days হিসাব করে।", 33.25, 39.20),
        ("সব Syntax ও কুইজের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 39.20, 51.816),
    ],
}

SYNTAX_REF_LINES: list[tuple[str, str]] = [
    ("=TRIM(text)                 | =PROPER(text)", "#C3E88D"),
    ("=UPPER(text)                | =LOWER(text)", "#82AAFF"),
    ("=LEN(text)                  -> Count chars (12)", "#7CE0F7"),
    ("=LEFT(text, [num_chars])    -> First N chars", "#FFD166"),
    ("=RIGHT(text, [num_chars])   -> Last N chars", "#FFD166"),
    ("=MID(text, start_num, num_chars) -> Substring", "#C792EA"),
    ("=FIND(find_text, within_text, [start]) -> Case+", "#F78C6C"),
    ("=TEXTJOIN(delim, ignore_empty, txt1, ...)", "#4ECDC4"),
    ("=TEXT(value, format_text)   -> Custom format", "#FFD166"),
    ("=TODAY()  |  =NOW()  |  =DATE(yr, mon, day)", "#82AAFF"),
    ("=EDATE(start_date, months)  -> Same day +N mon", "#C3E88D"),
    ("=EOMONTH(start_date, months)-> Month-end date", "#C3E88D"),
    ("=DATEDIF(start, end, unit)  -> 'Y' / 'M' / 'D'", "#C792EA"),
    ("=NETWORKDAYS(start, end, [holidays]) -> Mon-Fri", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Input / Item", "Text Result", "Date / Join", "Out"],
    ["  amit   das ", "--", "15-Jan-26", "--"],
    ["EMP-2026-IND", "--", "City 2:", "Kolkata"],
    ["LEFT / RIGHT:", "--", "EDATE(+3):", "--"],
    ["MID(5, 4):", "--", "EOMONTH(+3):", "--"],
    ["FIND(\"-\"):", "--", "TEXT(45000):", "--"],
    ["TEXTJOIN:", "--", "DATEDIF(\"Y\"):", "--"],
    ["UPPER / LOWER:", "--", "NETWORKDAYS:", "--"],
    ["TODAY():", "--", "End Date:", "15-Feb-26"],
]


class ExcelTextDateTimeBengali(Scene):
    """4K Bengali Excel Part-4 tutorial with dedicated SYNTAX Bar for Text, Date & Time functions."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "04_excel_text_date_time_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Functions Part 4 (Text, Date & Time)",
            "Every Formula with Formal Syntax | Cleaning, Parsing & Dates",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Interactive Text & Date Worksheet (Sheet1)",
            "Every formula shown with exact SYNTAX + Live Result!",
            "Excel stores dates as serial numbers (01-Jan-1900 = 1)",
            "Notice Syntax bar above for exact required & [optional] args",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: Live fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B2", formula="=PROPER(TRIM(A2))"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=TRIM(text)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            SYNTAX_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=7.0, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Args in [brackets] are optional  |  FIND() is Case-Sensitive\nDates = Serials (1900-01-01 = 1) -> Format with TEXT()",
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

        # Right Panel: 4-column Worksheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.62, 1.38, 1.38, 1.20],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.6,
        )

        # === SEGMENT 1: TRIM, PROPER, UPPER, LOWER ===
        t0, t_end = ui["start_voice"]("seg_01_clean_case")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 9.6)
        hl(0, "#C3E88D")
        set_syntax_bar(self, sbar, "=TRIM(text)", "#C3E88D")
        set_formula_bar(self, fbar, "B2", "=TRIM(A2)", "#C3E88D")
        a2_box = make_range_box(cells, ("A", 2), ("A", 2), color="#FFD166")
        self.play(Create(a2_box), run_time=0.4)
        update_excel_cell(self, cells, ("B", 2), "amit das", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)

        ui["wait_until"](t0 + 21.3)
        set_syntax_bar(self, sbar, "=PROPER(text)", "#C3E88D")
        set_formula_bar(self, fbar, "B2", "=PROPER(TRIM(A2))", "#C3E88D")
        update_excel_cell(self, cells, ("B", 2), "Amit Das", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("=PROPER(TRIM(A2)) removes extra spaces + Title Cases!", "#C3E88D", "'  amit   das '  ->  'Amit Das'")

        ui["wait_until"](t0 + 36.3)
        hl(1, "#82AAFF")
        set_syntax_bar(self, sbar, "=UPPER(text)  |  =LOWER(text)", "#82AAFF")
        set_formula_bar(self, fbar, "B8", "=UPPER(B2)", "#82AAFF")
        update_excel_cell(self, cells, ("B", 8), "AMIT DAS", text_color="#82AAFF", fill_color="#121E3A", stroke_color="#82AAFF", font_size=7.6)
        ui["wait_until"](t_end)

        # === SEGMENT 2: LEN, LEFT, RIGHT, MID, FIND ===
        t0, t_end = ui["start_voice"]("seg_02_substring_len")
        ui["set_status"]("Substring Parsing: LEN, LEFT, RIGHT, MID & FIND Syntax", "#FFD166")
        self.play(FadeOut(a2_box), run_time=0.3)
        a3_box = make_range_box(cells, ("A", 3), ("A", 3), color="#7CE0F7")
        self.play(Create(a3_box), run_time=0.35)

        ui["wait_until"](t0 + 5.3)
        hl(2, "#7CE0F7")
        set_syntax_bar(self, sbar, "=LEN(text)", "#7CE0F7")
        set_formula_bar(self, fbar, "B3", "=LEN(A3)", "#7CE0F7")
        update_excel_cell(self, cells, ("B", 3), "12 chars", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)

        ui["wait_until"](t0 + 16.2)
        hl(3, "#FFD166")
        set_syntax_bar(self, sbar, "=LEFT(text, [num_chars])", "#FFD166")
        set_formula_bar(self, fbar, "B4", "=LEFT(A3, 3)", "#FFD166")
        update_excel_cell(self, cells, ("B", 4), "EMP", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.8)

        ui["wait_until"](t0 + 25.7)
        hl(4, "#FFD166")
        set_syntax_bar(self, sbar, "=RIGHT(text, [num_chars])", "#FFD166")
        set_formula_bar(self, fbar, "B4", "=RIGHT(A3, 3)", "#FFD166")
        update_excel_cell(self, cells, ("B", 4), "EMP / IND", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.6)

        ui["wait_until"](t0 + 31.7)
        hl(5, "#C792EA")
        set_syntax_bar(self, sbar, "=MID(text, start_num, num_chars)", "#C792EA")
        set_formula_bar(self, fbar, "B5", "=MID(A3, 5, 4)", "#C792EA")
        update_excel_cell(self, cells, ("B", 5), "2026", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.8)
        ui["set_mode_vars"]("=MID(A3, 5, 4) starts at 5, extracts 4 -> '2026'", "#C792EA", "Count: E(1) M(2) P(3) -(4) 2(5) 0(6) 2(7) 6(8)")

        ui["wait_until"](t0 + 45.5)
        hl(6, "#F78C6C")
        set_syntax_bar(self, sbar, "=FIND(find_text, within_text, [start])", "#F78C6C", font_size=8.4)
        set_formula_bar(self, fbar, "B6", '=FIND("-", A3)', "#F78C6C")
        update_excel_cell(self, cells, ("B", 6), "Pos: 4", text_color="#F78C6C", fill_color="#2E1912", stroke_color="#F78C6C", font_size=7.8)
        ui["wait_until"](t_end)

        # === SEGMENT 3: TEXTJOIN & TEXT ===
        t0, t_end = ui["start_voice"]("seg_03_join_text")
        ui["set_status"]("TEXTJOIN() Delimiters & TEXT() Number/Date Formats", "#4ECDC4")
        self.play(FadeOut(a3_box), run_time=0.3)

        ui["wait_until"](t0 + 8.0)
        hl(7, "#4ECDC4")
        set_syntax_bar(self, sbar, "=TEXTJOIN(delim, ignore_empty, txt1, ...)", "#4ECDC4", font_size=8.2)
        set_formula_bar(self, fbar, "B7", '=TEXTJOIN(", ", TRUE, B2, "", D3)', "#4ECDC4", run_time=0.32)
        ui["wait_until"](t0 + 18.0)
        update_excel_cell(self, cells, ("B", 7), "Amit, Kolkata", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.0)
        ui["set_mode_vars"]("ignore_empty=TRUE skips blank cells automatically!", "#4ECDC4", "Joins 'Amit Das' + '' + 'Kolkata' cleanly with ', '")

        ui["wait_until"](t0 + 27.5)
        hl(8, "#FFD166")
        set_syntax_bar(self, sbar, "=TEXT(value, format_text)", "#FFD166")
        set_formula_bar(self, fbar, "D6", '=TEXT(45000, "#,##0.00")', "#FFD166")
        ui["wait_until"](t0 + 36.0)
        update_excel_cell(self, cells, ("D", 6), "45,000.00", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.4)
        ui["set_trace"]('TEXT(C2, "dd-mmm-yyyy") -> "15-Jan-2026" (Custom fmt)', "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Serial Number, TODAY, NOW, DATE, EDATE, EOMONTH ===
        t0, t_end = ui["start_voice"]("seg_04_date_engine")
        ui["set_status"]("Date Serials, TODAY(), NOW(), DATE(), EDATE() & EOMONTH()", "#C3E88D")
        c2_box = make_range_box(cells, ("C", 2), ("C", 2), color="#C3E88D")
        self.play(Create(c2_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 2), "46037", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        ui["set_mode_vars"]("15-Jan-26 = Serial 46037  |  01-Jan-1900 = 1", "#7CE0F7", "Excel stores dates as numbers for easy date arithmetic!")

        ui["wait_until"](t0 + 13.3)
        hl(9, "#82AAFF")
        set_syntax_bar(self, sbar, "=TODAY()   |   =NOW()  [0 Arguments]", "#82AAFF")
        set_formula_bar(self, fbar, "B9", "=TODAY()", "#82AAFF")
        update_excel_cell(self, cells, ("B", 9), "27-Dec-26", text_color="#82AAFF", fill_color="#121E3A", stroke_color="#82AAFF", font_size=7.6)

        ui["wait_until"](t0 + 28.5)
        set_syntax_bar(self, sbar, "=DATE(year, month, day)", "#82AAFF")
        set_formula_bar(self, fbar, "C2", "=DATE(2026, 1, 15)", "#82AAFF")

        ui["wait_until"](t0 + 37.1)
        hl(10, "#C3E88D")
        set_syntax_bar(self, sbar, "=EDATE(start_date, months)", "#C3E88D")
        set_formula_bar(self, fbar, "D4", "=EDATE(C2, 3)", "#C3E88D")
        update_excel_cell(self, cells, ("D", 4), "15-Apr-26", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)

        ui["wait_until"](t0 + 43.6)
        hl(11, "#C3E88D")
        set_syntax_bar(self, sbar, "=EOMONTH(start_date, months)", "#C3E88D")
        set_formula_bar(self, fbar, "D5", "=EOMONTH(C2, 3)", "#C3E88D")
        update_excel_cell(self, cells, ("D", 5), "30-Apr-26", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        ui["set_mode_vars"]("EDATE(C2,3)->15-Apr-26 | EOMONTH(C2,3)->30-Apr-26", "#C3E88D", "EOMONTH(start, 0) gives current month-end (31-Jan-26)!")
        ui["wait_until"](t_end)

        # === SEGMENT 5: DATEDIF, NETWORKDAYS & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_datedif_workdays_qr")
        ui["set_status"]("DATEDIF() Tenure, NETWORKDAYS() Workdays + QR Notes", "#C792EA")
        self.play(FadeOut(c2_box), run_time=0.3)

        ui["wait_until"](t0 + 3.6)
        hl(12, "#C792EA")
        set_syntax_bar(self, sbar, "=DATEDIF(start_date, end_date, unit)", "#C792EA", font_size=8.6)
        set_formula_bar(self, fbar, "D7", '=DATEDIF(C2, D9, "Y")', "#C792EA")
        update_excel_cell(self, cells, ("D", 7), "0 Y (31 D)", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.2)

        ui["wait_until"](t0 + 23.2)
        hl(13, "#F78C6C")
        set_syntax_bar(self, sbar, "=NETWORKDAYS(start_date, end_date, [hols])", "#F78C6C", font_size=8.0)
        set_formula_bar(self, fbar, "D8", "=NETWORKDAYS(C2, D9)", "#F78C6C")
        update_excel_cell(self, cells, ("D", 8), "22 Days", text_color="#F78C6C", fill_color="#2E1912", stroke_color="#F78C6C", font_size=7.6)
        ui["set_mode_vars"]("NETWORKDAYS skips Sat/Sun + optional [holidays] range!", "#F78C6C", "15-Jan-26 to 15-Feb-26 = 22 Mon-Fri workdays")

        ui["wait_until"](t0 + 39.2)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part4_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-4", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Text, Date & Time — Syntax Guide", font_size=13.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• TRIM, PROPER, UPPER, LOWER & LEN\n"
            "• LEFT, RIGHT, MID, FIND & TEXTJOIN\n"
            "• TEXT(val, fmt), TODAY(), NOW(), DATE\n"
            "• EDATE, EOMONTH, DATEDIF & NETWORKDAYS",
            font="Consolas",
            font_size=7.9,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_002_text-date-and-time-functions/0",
            font="Consolas",
            font_size=6.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Full Text & Date Syntax Online", font_size=14, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for all Syntax sheets & quiz!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "04_excel_text_date_time_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelTextDateTimeBengali().render()
