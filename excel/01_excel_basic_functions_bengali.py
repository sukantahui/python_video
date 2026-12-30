"""Bengali Excel Tutorial Part 1 (4K): Formula Anatomy, BODMAS, SUM/AVG/COUNT/MIN/MAX/ROUND & $ Refs."""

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
    set_formula_bar,
    update_excel_cell,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_anatomy_bodmas",
    "seg_02_sum_avg",
    "seg_03_count_family",
    "seg_04_minmax_round",
    "seg_05_cell_ref_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_anatomy_bodmas": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.07),
        ("আজ শুরু হচ্ছে Excel Functions সিরিজ—Part 1।", 2.07, 7.64),
        ("এক্সেলে যেকোনো ফর্মুলা শুরু হয় '=' (equal) দিয়ে।", 7.64, 11.84),
        ("মনে রাখুন BODMAS নিয়ম—", 11.84, 14.86),
        ("Parentheses (), Exponential ^, গুণ-ভাগ *,/, শেষে যোগ-বিয়োগ +,-।", 14.86, 21.30),
        ("যেমন =10+5*2 দিলে উত্তর হবে 20,", 21.30, 25.94),
        ("কিন্তু Parentheses দিলে =(10+5)*2 উত্তর হবে 30!", 25.94, 33.984),
    ],
    "seg_02_sum_avg": [
        ("এবার আসল শীটে দেখি।", 0.00, 1.79),
        ("B2:B6-এ আছে 80, 92, 'Absent', ফাঁকা সেল ও 70।", 1.79, 13.04),
        ("=SUM(B2:B6) লিখুন বা শর্টকাট Alt + = চাপুন।", 13.04, 22.00),
        ("SUM শুধু সংখ্যা যোগ করে দেবে 242।", 22.00, 26.48),
        ("এবার =AVERAGE(B2:B6) দেখুন—", 26.48, 30.71),
        ("টেক্সট ও ফাঁকা বাদ দিয়ে 242 / 3 = 80.67!", 30.71, 39.936),
    ],
    "seg_03_count_family": [
        ("এবার গুরুত্বপূর্ণ ৩টি ফাংশন: COUNT, COUNTA ও COUNTBLANK!", 0.00, 6.64),
        ("=COUNT(B2:B6) শুধু সংখ্যাযুক্ত সেল গুনবে—", 6.64, 12.62),
        ("80, 92, 70 অর্থাৎ উত্তর 3।", 12.62, 17.44),
        ("=COUNTA(B2:B6) 'Absent' টেক্সট সহ সব নন-এম্পটি গুনবে: উত্তর 4!", 17.44, 25.55),
        ("আর =COUNTBLANK(B2:B6) শুধু ফাঁকা B5 গুনবে—উত্তর 1।", 25.55, 30.480),
    ],
    "seg_04_minmax_round": [
        ("এরপর MIN, MAX ও ROUND ফাংশন।", 0.00, 3.74),
        ("=MIN(B2:B6) সবচেয়ে ছোট মান দেবে 70।", 3.74, 9.43),
        ("আর =MAX(B2:B6) সবচেয়ে বড় মান দেবে 92।", 9.43, 13.78),
        ("দশমিকের জন্য =ROUND(80.6667, 2) লিখুন—", 13.78, 21.45),
        ("নির্ভুল ২ দশমিক পর্যন্ত দেখাবে 80.67!", 21.45, 28.200),
    ],
    "seg_05_cell_ref_qr": [
        ("শেষে Relative বনাম Absolute Cell Reference বুঝে নিই।", 0.00, 4.03),
        ("C2-তে D2 গুণ করতে লিখুন =B2*$D$2—", 4.03, 9.38),
        ("F4 চেপে $ চিহ্ন দিয়ে লক করা যায়।", 9.38, 14.14),
        ("ড্র্যাগ করলে B2 হবে B3, কিন্তু $D$2 স্থির থাকবে!", 14.14, 20.16),
        ("লক না করলে D3 ফাঁকা থাকায় উত্তর 0 হতো।", 20.16, 24.75),
        ("প্র্যাকটিস শিট ও কুইজের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 24.75, 34.512),
    ],
}

EXCEL_REF_LINES: list[tuple[str, str]] = [
    ("=10 + 5 * 2             // BODMAS: 10 + 10 = 20", "#82AAFF"),
    ("=(10 + 5) * 2           // Brackets first: 15*2 = 30", "#FFD166"),
    ("", "#E2E8F0"),
    ("=SUM(B2:B6)             // 80 + 92 + 70 = 242 (Alt+=)", "#C3E88D"),
    ("=AVERAGE(B2:B6)         // 242 / 3 = 80.67 (ignores text)", "#4ECDC4"),
    ("=COUNT(B2:B6)           // 3 (Counts NUMBERS only!)", "#7CE0F7"),
    ("=COUNTA(B2:B6)          // 4 (Numbers + Text, skips empty)", "#C792EA"),
    ("=COUNTBLANK(B2:B6)      // 1 (Empty cells only -> B5)", "#F78C6C"),
    ("=MIN(B2:B6)             // 70 (Smallest numeric value)", "#7CE0F7"),
    ("=MAX(B2:B6)             // 92 (Largest numeric value)", "#C3E88D"),
    ("=ROUND(80.6667, 2)      // 80.67 (Exact 2 decimals)", "#FFD166"),
    ("", "#E2E8F0"),
    ("// Cell Reference Locking (Press F4):", "#8D9EC4"),
    ("=B2 * D2     -> Relative: B3 * D3 on drag (Broken!)", "#FF6B6B"),
    ("=B2 * $D$2   -> Absolute: B3 * $D$2 (Row & Col LOCKED)", "#C3E88D"),
    ("$D2 / D$2    -> Mixed: Lock Column OR Lock Row", "#8D9EC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Student", "Marks", "Scaled", "Factor"],
    ["Amit", "80", "", "1.1"],
    ["Riya", "92", "", ""],
    ["Suman", "Absent", "", ""],
    ["Neha", "", "", ""],
    ["Raj", "70", "", ""],
    ["SUM / AVG:", "--", "MIN / MAX:", "--"],
    ["COUNT (Num):", "--", "COUNTA:", "--"],
    ["COUNTBLANK:", "--", "ROUND(,2):", "--"],
]


class ExcelBasicFunctionsBengali(Scene):
    """4K Bengali Excel Part-1 tutorial covering Formula Anatomy, Core Functions & Cell Locking."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "01_excel_basic_functions_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Functions Part 1 (Formulas & Stats)",
            "Formula Anatomy (=), BODMAS & Core Aggregation Functions",
            "Live Formula Bar (fx) & Syntax Reference",
            "Interactive Excel Worksheet (Sheet1)",
            "Every Excel formula MUST begin with '=' (Equal Sign)",
            "BODMAS Order: ( )  ->  ^  ->  *, /  ->  +, -",
            "AutoSum Shortcut: Alt + =   |   Lock Reference: F4",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: Live fx Formula Bar + Reference Lines + Bottom Cheat Box
        fbar = make_excel_formula_bar(LEFT_X, 1.93, width=5.88, height=0.44, cell_ref="D2", formula="=10 + 5 * 2")
        code_mobs, code_ys = make_aligned_code_block(
            EXCEL_REF_LINES, LEFT_X, 1.46, row_step=0.205, font_size=7.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Start formulas with '='  |  AutoSum: Alt + =\nRelative (B2) vs Absolute ($D$2 with F4 key)",
            font="Consolas",
            font_size=8.4,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.26,
            )

        # Right Panel (Part A): BODMAS Demo Card for Segment 1
        bodmas_card = RoundedRectangle(
            width=6.04, height=2.54, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.97, stroke_color="#4ECDC4", stroke_width=1.7
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(5)
        bodmas_hdr = Text("BODMAS Order of Precedence in Excel", font="Consolas", font_size=12.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X, 1.52, 0.0])
        ).set_z_index(6)
        bodmas_order = Text("1. ( ) Parentheses  2. ^ Exponential  3. *, /  4. +, -", font="Consolas", font_size=8.6, color="#7CE0F7", weight=BOLD).move_to(
            np.array([RIGHT_X, 1.12, 0.0])
        ).set_z_index(6)
        ex1_box = RoundedRectangle(
            width=5.56, height=0.52, corner_radius=0.08, fill_color="#0D1526", fill_opacity=0.96, stroke_color="#82AAFF", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, 0.44, 0.0])).set_z_index(6)
        ex1_txt = Text("= 10 + 5 * 2    ->   10 + (10)  =  20", font="Consolas", font_size=11.0, color="#82AAFF", weight=BOLD).move_to(
            ex1_box.get_center()
        ).set_z_index(7)
        ex2_box = RoundedRectangle(
            width=5.56, height=0.52, corner_radius=0.08, fill_color="#142A24", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.5
        ).move_to(np.array([RIGHT_X, -0.22, 0.0])).set_z_index(6)
        ex2_txt = Text("= (10 + 5) * 2  ->   (15) * 2   =  30", font="Consolas", font_size=11.0, color="#C3E88D", weight=BOLD).move_to(
            ex2_box.get_center()
        ).set_z_index(7)
        bodmas_grp = VGroup(bodmas_card, bodmas_hdr, bodmas_order, ex1_box, ex1_txt, ex2_box, ex2_txt)

        # Right Panel (Part B): Interactive Worksheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.52, 1.24, 1.56, 1.16],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=8.4,
        )

        # === SEGMENT 1: Formula Anatomy & BODMAS ===
        t0, t_end = ui["start_voice"]("seg_01_anatomy_bodmas")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], bodmas_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 11.8)
        self.play(Circumscribe(bodmas_order, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t0 + 21.3)
        hl(0, "#82AAFF")
        self.play(Circumscribe(ex1_box, color="#82AAFF"), run_time=0.9)
        ui["wait_until"](t0 + 26.0)
        hl(1, "#C3E88D")
        set_formula_bar(self, fbar, "A1", "=(10 + 5) * 2", "#C3E88D")
        self.play(Circumscribe(ex2_box, color="#C3E88D"), run_time=0.9)
        ui["wait_until"](t_end)

        # === SEGMENT 2: SUM & AVERAGE ===
        t0, t_end = ui["start_voice"]("seg_02_sum_avg")
        ui["set_status"]("SUM() & AVERAGE() on Mixed Data (Numbers, Text & Blank)", "#C3E88D")
        self.play(FadeOut(bodmas_grp), FadeIn(sheet_grp), run_time=0.65)
        range_b = make_range_box(cells, ("B", 2), ("B", 6), color="#FFD166")
        self.play(Create(range_b), run_time=0.5)
        ui["set_mode_vars"]("Range B2:B6 = [ 80, 92, 'Absent', (blank), 70 ]", "#FFD166", "Contains 3 Numbers + 1 Text ('Absent') + 1 Empty Cell")

        # Highlight SUM
        ui["wait_until"](t0 + 13.1)
        hl(3, "#C3E88D")
        set_formula_bar(self, fbar, "B7", "=SUM(B2:B6)", "#C3E88D")
        ui["wait_until"](t0 + 22.0)
        update_excel_cell(self, cells, ("B", 7), "242", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D")
        ui["set_trace"]("SUM(B2:B6) = 80 + 92 + 70 = 242  (AutoSum: Alt + =)", "#C3E88D")

        # Highlight AVERAGE
        ui["wait_until"](t0 + 26.5)
        hl(4, "#4ECDC4")
        set_formula_bar(self, fbar, "B7", "=AVERAGE(B2:B6)", "#4ECDC4")
        ui["wait_until"](t0 + 32.5)
        update_excel_cell(self, cells, ("B", 7), "80.67", text_color="#7CE0F7", fill_color="#102238", stroke_color="#4ECDC4")
        ui["set_mode_vars"]("AVERAGE divides by 3 numeric cells (NOT 5!)", "#4ECDC4", "242 / 3 = 80.6667  ->  Ignores Text & Blank cells!")
        ui["wait_until"](t_end)

        # === SEGMENT 3: COUNT, COUNTA & COUNTBLANK ===
        t0, t_end = ui["start_voice"]("seg_03_count_family")
        ui["set_status"]("Exam Trio: COUNT vs COUNTA vs COUNTBLANK", "#C792EA")
        ui["wait_until"](t0 + 6.6)
        hl(5, "#7CE0F7")
        set_formula_bar(self, fbar, "B8", "=COUNT(B2:B6)", "#7CE0F7")
        ui["wait_until"](t0 + 12.6)
        update_excel_cell(self, cells, ("B", 8), "3", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7")
        ui["set_mode_vars"]("COUNT = 3  (Counts numeric cells 80, 92, 70 ONLY)", "#7CE0F7", "Ignores 'Absent' (B4) and empty cell (B5)")

        ui["wait_until"](t0 + 17.5)
        hl(6, "#C792EA")
        set_formula_bar(self, fbar, "D8", "=COUNTA(B2:B6)", "#C792EA")
        update_excel_cell(self, cells, ("D", 8), "4", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA")
        ui["set_mode_vars"]("COUNTA = 4  (Counts ALL non-empty: includes 'Absent'!)", "#C792EA", "80, 92, 'Absent', 70 -> 4 filled cells")

        ui["wait_until"](t0 + 25.5)
        hl(7, "#F78C6C")
        set_formula_bar(self, fbar, "B9", "=COUNTBLANK(B2:B6)", "#F78C6C")
        update_excel_cell(self, cells, ("B", 9), "1", text_color="#F78C6C", fill_color="#2E1912", stroke_color="#F78C6C")
        ui["set_trace"]("COUNT=3  |  COUNTA=4  |  COUNTBLANK=1  (Notice 'Absent'!)", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 4: MIN, MAX & ROUND ===
        t0, t_end = ui["start_voice"]("seg_04_minmax_round")
        ui["set_status"]("Extreme Values MIN / MAX & Decimal Control ROUND()", "#FFD166")
        ui["wait_until"](t0 + 3.8)
        hl(8, "#7CE0F7")
        set_formula_bar(self, fbar, "D7", "=MIN(B2:B6)", "#7CE0F7")
        update_excel_cell(self, cells, ("D", 7), "Min: 70", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=8.0)

        ui["wait_until"](t0 + 9.4)
        hl(9, "#C3E88D")
        set_formula_bar(self, fbar, "D7", "=MAX(B2:B6)", "#C3E88D")
        update_excel_cell(self, cells, ("D", 7), "70 / 92", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=8.2)
        ui["set_mode_vars"]("MIN(B2:B6) = 70   |   MAX(B2:B6) = 92", "#C3E88D", "Both ignore text ('Absent') and empty cells")

        ui["wait_until"](t0 + 13.8)
        hl(10, "#FFD166")
        set_formula_bar(self, fbar, "D9", "=ROUND(80.6667, 2)", "#FFD166")
        ui["wait_until"](t0 + 21.4)
        update_excel_cell(self, cells, ("D", 9), "80.67", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166")
        ui["set_trace"]("ROUND(val, 2) keeps statutory 2-decimal billing accuracy!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Relative vs Absolute ($D$2) & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_cell_ref_qr")
        ui["set_status"]("Relative vs Absolute Reference ($D$2 with F4) + QR Notes", "#C3E88D")
        self.play(FadeOut(range_b), run_time=0.35)
        d2_box = make_range_box(cells, ("D", 2), ("D", 2), color="#FFD166")
        self.play(Create(d2_box), run_time=0.35)

        ui["wait_until"](t0 + 4.1)
        hl(14, "#C3E88D")
        set_formula_bar(self, fbar, "C2", "=B2*$D$2", "#C3E88D")
        update_excel_cell(self, cells, ("C", 2), "88.0", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D")
        ui["set_mode_vars"]("Press F4 -> $D$2 locks both Column D and Row 2!", "#FFD166", "C2 = 80 * 1.1 = 88.0")

        ui["wait_until"](t0 + 14.1)
        set_formula_bar(self, fbar, "C3", "=B3*$D$2", "#C3E88D")
        update_excel_cell(self, cells, ("C", 3), "101.2", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D")
        ui["set_mode_vars"]("Dragged C2->C3: B2->B3 (Relative) & $D$2 stays locked!", "#C3E88D", "Without '$': =B3*D3 gives 92 * 0 = 0 (D3 is blank!)")

        # Show QR Card at t0 + 24.7
        ui["wait_until"](t0 + 24.7)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part1_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-1", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel Formulas Part 1 — Study Guide", font_size=13.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• BODMAS Order & '=' Formula Start\n"
            "• SUM, AVERAGE, MIN, MAX & ROUND(,2)\n"
            "• COUNT vs COUNTA vs COUNTBLANK\n"
            "• Relative (B2) vs Absolute ($D$2 / F4)",
            font="Consolas",
            font_size=8.2,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/001_003_basic-formulas-and-functions/2",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, d2_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Download Practice Workbook & Quiz Online", font_size=14, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Excel workbook & quiz!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "01_excel_basic_functions_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelBasicFunctionsBengali().render()
