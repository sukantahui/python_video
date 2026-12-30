"""Bengali Excel Tutorial Part 9 (4K): Database Queries (DSUM, DAVERAGE, DCOUNT, DGET), Precision Rounding (ROUND, ROUNDUP, ROUNDDOWN, MROUND) & Statistical Functions (MEDIAN, LARGE, RANK.EQ, CORREL)."""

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
    "seg_01_dsum_daverage",
    "seg_02_dcount_dget",
    "seg_03_rounding",
    "seg_04_stats_rank_correl",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_dsum_daverage": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.05),
        ("আজ এক্সেল ফাংশনস Part 9: Database, Stats ও Precision Rounding!", 2.05, 8.95),
        ("DSUM Syntax: =DSUM(database, field, criteria)—", 8.95, 21.70),
        ("IT বিভাগে অমিত (450) + সুমন (550) -> DSUM = 1000!", 21.70, 33.85),
        ("একই criteria দিলে IT-র গড় Sales: DAVERAGE = 500!", 33.85, 39.696),
    ],
    "seg_02_dcount_dget": [
        ("এবার ডেটাবেসের দুটি শক্তিশালী ফাংশন—DCOUNT এবং DGET!", 0.00, 5.08),
        ("DCOUNT Syntax: =DCOUNT(database, field, criteria)—", 5.08, 12.58),
        ("IT এবং Sales>400 শর্তে ২টি রেকর্ড গণনা করে দেখাবে 2!", 12.58, 21.33),
        ("DGET একটি মাত্র মিল পেলে মান দেয়; একাধিক হলে #NUM! এরর!", 21.33, 35.256),
    ],
    "seg_03_rounding": [
        ("অ্যাকাউন্টিং ও ইনভয়েসে সঠিক রাউন্ডিং ফাংশন:", 0.00, 5.20),
        ("ROUND Syntax: =ROUND(number, num_digits) -> 124.57।", 5.20, 18.98),
        ("ROUNDUP বাড়িয়ে দেয় 124.6, কিন্তু ROUNDDOWN রাখে 124.5।", 18.98, 28.85),
        ("MROUND(47, 5) দিলে 5-এর নিকটতম গুণিতক 45 পাওয়া যায়!", 28.85, 39.984),
    ],
    "seg_04_stats_rank_correl": [
        ("এবার স্ট্যাটিস্টিক্যাল বিশ্লেষণ: MEDIAN, LARGE, RANK.EQ ও CORREL।", 0.00, 6.20),
        ("MEDIAN মাঝে 500 দেয়; LARGE(range, 2) দেয় ২য় সর্বোচ্চ 550!", 6.20, 24.00),
        ("RANK.EQ(550, C2:C5, 0) দিলে র‍্যাংক আসবে 2!", 24.00, 34.30),
        ("Sales ও Target-এর সম্পর্ক পরিমাপে CORREL = 0.9752!", 34.30, 41.568),
    ],
    "seg_05_summary_qr": [
        ("Part 9 সারাংশ: ডেটাবেস কোয়েরিতে DSUM, DAVERAGE, DCOUNT ও DGET।", 0.00, 8.28),
        ("নির্ভুল হিসাব-নিকাশে ROUND, ROUNDUP, ROUNDDOWN ও MROUND,", 8.28, 14.23),
        ("এবং বিশ্লেষণে MEDIAN, LARGE, RANK.EQ ও CORREL অপরিহার্য।", 14.23, 21.55),
        ("নোটস ও প্র্যাকটিস শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 21.55, 31.536),
    ],
}

DB_STATS_LINES: list[tuple[str, str]] = [
    ("// 1. Database Query Functions (Criteria Table Rules!):", "#82AAFF"),
    ("=DSUM(database, field, criteria)     // Sum Matches", "#C3E88D"),
    ("=DAVERAGE(database, field, criteria) // Avg Matches", "#C3E88D"),
    ("=DCOUNT(db, field, crit) / =DGET(db, field, crit)", "#7CE0F7"),
    ("  Warning: DGET returns #NUM! if >1 row matches!", "#8D9EC4"),
    ("// 2. Precision Rounding (Invoice & Tax Standard):", "#F78C6C"),
    ("=ROUND(124.567, 2) -> 124.57  | =MROUND(47, 5) -> 45", "#F78C6C"),
    ("=ROUNDUP(124.561,1)-> 124.6   | =ROUNDDOWN(...,1)->124.5", "#FFD166"),
    ("// 3. Statistical & Performance Metrics:", "#C792EA"),
    ("=MEDIAN(number1, [number2], ...) -> Middle (500)", "#C792EA"),
    ("=LARGE(array, k) / =SMALL(array, k) -> k-th Top", "#C792EA"),
    ("=RANK.EQ(number, ref, [order])   // 0 = Descending", "#4ECDC4"),
    ("=CORREL(array1, array2)          // -1.0 to +1.0", "#4ECDC4"),
    ("  +0.9752 = Strong Positive Sales-Target Correlation", "#8D9EC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Dept", "Name", "Sales", "Target"],
    ["IT", "Amit", "450", "400"],
    ["HR", "Riya", "320", "350"],
    ["IT", "Suman", "550", "500"],
    ["HR", "Neha", "600", "550"],
    ["DSUM(IT):", "--", "DAVERAGE(IT):", "--"],
    ["DCOUNT(IT>400):", "--", "DGET(Amit):", "--"],
    ["ROUND(124.567):", "--", "UP/DN/MROUND:", "--"],
    ["MEDIAN / LRG2:", "--", "RANK / CORREL:", "--"],
]


class ExcelDatabaseStatsRoundingBengali(Scene):
    """4K Bengali Excel Part-9 tutorial with SYNTAX bar for Database, Statistical & Rounding functions."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "09_excel_database_stats_rounding_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Part 9 (DB, Stats & Rounding)",
            "DSUM, DAVERAGE, DCOUNT, DGET, ROUND, MROUND, MEDIAN, LARGE, RANK.EQ & CORREL",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Department Sales, Criteria & Analytics Sheet",
            "Every formula shown with formal SYNTAX + Verified Excel Output",
            "Database criteria use headers (Dept='IT', Sales>400) in cells",
            "Rounding alters stored cell value; formatting changes display only",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B6", formula='=DSUM(A1:D5, "Sales", F1:F2)'
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=DSUM(database, field, criteria)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            DB_STATS_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.7, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Database Criteria = Header + Condition cells (AND across cols)\nMEDIAN beats AVERAGE when outliers skew data; CORREL in [-1,+1]",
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

        # Right Panel: Sales & Analytics Sheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.44, 1.30, 1.44, 1.40],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.3,
        )

        # === SEGMENT 1: DSUM & DAVERAGE ===
        t0, t_end = ui["start_voice"]("seg_01_dsum_daverage")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 9.0)
        hl(1, "#C3E88D")
        set_syntax_bar(self, sbar, "=DSUM(database, field, criteria)", "#C3E88D")
        db_box = make_range_box(cells, ("A", 1), ("D", 5), color="#C3E88D")
        self.play(Create(db_box), run_time=0.4)

        ui["wait_until"](t0 + 21.7)
        update_excel_cell(self, cells, ("B", 6), "1000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("IT Sales: Amit (450) + Suman (550) = 1000 via DSUM!", "#C3E88D", "Criteria supports wildcards, >, <, OR rows & AND columns")

        ui["wait_until"](t0 + 33.9)
        hl(2, "#C3E88D")
        set_syntax_bar(self, sbar, "=DAVERAGE(database, field, criteria)", "#C3E88D")
        set_formula_bar(self, fbar, "D6", '=DAVERAGE(A1:D5, "Sales", F1:F2)', "#C3E88D")
        update_excel_cell(self, cells, ("D", 6), "500", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_trace"]("DAVERAGE(IT) -> (450 + 550) / 2 = 500!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: DCOUNT & DGET ===
        t0, t_end = ui["start_voice"]("seg_02_dcount_dget")
        ui["set_status"]("Database Counting & Exact Lookup: DCOUNT() & DGET()", "#7CE0F7")

        ui["wait_until"](t0 + 5.1)
        hl(3, "#7CE0F7")
        set_syntax_bar(self, sbar, "=DCOUNT(database, field, criteria)", "#7CE0F7")
        set_formula_bar(self, fbar, "B7", '=DCOUNT(A1:D5, "Sales", F1:G2)', "#7CE0F7")

        ui["wait_until"](t0 + 12.6)
        update_excel_cell(self, cells, ("B", 7), "2", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        ui["set_mode_vars"]("Dept='IT' AND Sales>400 -> 2 numeric matches (450, 550)", "#7CE0F7", "Use DCOUNTA() to count non-blank text fields instead")

        ui["wait_until"](t0 + 21.3)
        set_syntax_bar(self, sbar, "=DGET(database, field, criteria)", "#7CE0F7")
        set_formula_bar(self, fbar, "D7", '=DGET(A1:D5, "Sales", F4:F5)', "#7CE0F7")
        update_excel_cell(self, cells, ("D", 7), "450 (#NUM!>1)", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.8)
        ui["set_trace"]("DGET returns single match (450), or #NUM! if >1 records match!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Precision Rounding ===
        t0, t_end = ui["start_voice"]("seg_03_rounding")
        ui["set_status"]("Precision Rounding: ROUND, ROUNDUP, ROUNDDOWN & MROUND", "#F78C6C")
        self.play(FadeOut(db_box), run_time=0.3)

        ui["wait_until"](t0 + 5.2)
        hl(6, "#F78C6C")
        set_syntax_bar(self, sbar, "=ROUND(number, num_digits)", "#F78C6C")
        set_formula_bar(self, fbar, "B8", "=ROUND(124.567, 2)", "#F78C6C")
        ui["wait_until"](t0 + 13.5)
        update_excel_cell(self, cells, ("B", 8), "124.57", text_color="#F78C6C", fill_color="#2D1B12", stroke_color="#F78C6C", font_size=7.8)
        ui["set_mode_vars"]("ROUND changes stored value (unlike Format Decimal display!)", "#F78C6C", "Prevents GST/invoice total penny mismatches")

        ui["wait_until"](t0 + 19.0)
        hl(7, "#FFD166")
        set_syntax_bar(self, sbar, "=ROUNDUP / =ROUNDDOWN(number, num_digits)", "#FFD166", font_size=8.0)
        set_formula_bar(self, fbar, "D8", "=ROUNDUP(124.561,1) | =MROUND(47,5)", "#FFD166")
        ui["wait_until"](t0 + 28.9)
        update_excel_cell(self, cells, ("D", 8), "124.6|124.5|45", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.7)
        ui["set_trace"]("MROUND(47, 5) snaps 47 to nearest multiple of 5 -> 45!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: MEDIAN, LARGE, RANK.EQ & CORREL ===
        t0, t_end = ui["start_voice"]("seg_04_stats_rank_correl")
        ui["set_status"]("Statistics & Analytics: MEDIAN, LARGE, RANK.EQ & CORREL", "#C792EA")
        sales_box = make_range_box(cells, ("C", 2), ("D", 5), color="#C792EA")
        self.play(Create(sales_box), run_time=0.35)

        ui["wait_until"](t0 + 6.2)
        hl(9, "#C792EA")
        set_syntax_bar(self, sbar, "=MEDIAN(number1, ...) & =LARGE(array, k)", "#C792EA", font_size=8.0)
        set_formula_bar(self, fbar, "B9", "=MEDIAN(C2:C5) & =LARGE(C2:C5, 2)", "#C792EA")
        ui["wait_until"](t0 + 16.9)
        update_excel_cell(self, cells, ("B", 9), "500  |  550", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.4)
        ui["set_mode_vars"]("Sorted [320,450,550,600] -> MEDIAN=500, 2nd Largest=550", "#C792EA", "MEDIAN is outlier-proof vs AVERAGE!")

        ui["wait_until"](t0 + 24.0)
        hl(11, "#4ECDC4")
        set_syntax_bar(self, sbar, "=RANK.EQ(number, ref, [order]) & =CORREL(arr1, arr2)", "#4ECDC4", font_size=7.6)
        set_formula_bar(self, fbar, "D9", "=RANK.EQ(550,C2:C5,0) | =CORREL(C2:C5,D2:D5)", "#4ECDC4")
        ui["wait_until"](t0 + 34.3)
        hl(12, "#4ECDC4")
        update_excel_cell(self, cells, ("D", 9), "Rank 2 | 0.9752", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.0)
        ui["set_trace"]("RANK.EQ(550, desc)=2  |  CORREL(Sales, Target) = +0.9752!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 9 Recap & Database/Stats Study Guide QR", "#7CE0F7")
        self.play(FadeOut(sales_box), run_time=0.3)
        ui["set_mode_vars"]("DSUM, DAVERAGE, DCOUNT, DGET (Structured Database)", "#7CE0F7", "ROUND/MROUND (Precision) | MEDIAN/LARGE/RANK.EQ/CORREL (Stats)")

        ui["wait_until"](t0 + 21.6)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part9_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-9", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("DB, Rounding & Stats — Guide", font_size=12.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• DSUM, DAVERAGE, DCOUNT, DGET\n"
            "• ROUND, ROUNDUP, ROUNDDOWN\n"
            "• MROUND(num, multiple) Snapping\n"
            "• MEDIAN, LARGE, RANK.EQ & CORREL",
            font="Consolas",
            font_size=7.7,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/009_002_excel-database-query-functions/0",
            font="Consolas",
            font_size=5.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Database & Stats Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Database & Statistical sheets!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "09_excel_database_stats_rounding_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelDatabaseStatsRoundingBengali().render()
