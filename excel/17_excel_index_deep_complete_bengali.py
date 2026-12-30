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
    update_excel_cell,
)

SEGMENT_IDS = [
    "seg_01_anatomy",
    "seg_02_zero_slice",
    "seg_03_expand_rolling",
    "seg_04_last_multi_area",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_anatomy": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব নন-ভোলাটাইল সুপার ফাংশন INDEX-এর অজানা ব্যবহার!", 0.00, 12.03),
        ("INDEX কেবল মান দেয় না — এটি সরাসরি একটি সেল বা রেঞ্জ রেফারেন্স রিটার্ন করে!", 12.03, 20.45),
        ("Syntax: =INDEX(array, row_num, [column_num], [area_num]) — ৪টি আর্গুমেন্ট।", 20.45, 29.43),
        ("লক্ষ রো ফাইলেও OFFSET-এর চেয়ে INDEX কেন বহুগুণ দ্রুত, আজ হাতে-কলমে দেখব!", 29.43, 36.624),
    ],
    "seg_02_zero_slice": [
        ("উদাহরণ ১ (2D Lookup): =INDEX(B2:C6, 3, 2) -> Row 3, Col 2 (C4) = 350!", 0.00, 18.33),
        ("উদাহরণ ২ (Zero Slice): row_num=0 দিলে পুরো কলাম! SUM(INDEX(B2:C6,0,1)) = 1500।", 18.33, 33.75),
        ("আবার column_num=0 দিলে পুরো রো সিলেক্ট হয় — মার্চের গড় (300 ও 350) = 325!", 33.75, 39.408),
    ],
    "seg_03_expand_rolling": [
        ("এবার OFFSET-এর নন-ভোলাটাইল বিকল্প: Auto-Expanding ও Rolling Range!", 0.00, 6.45),
        ("উদাহরণ ৩: =SUM(B2:INDEX(B:B, COUNTA(B:B))) — কোলনের পরে INDEX সেল রেফারেন্স দেয়!", 6.45, 16.45),
        ("নতুন ডেটা যোগ হলেই স্বয়ংক্রিয়ভাবে B2:B6 পর্যন্ত বেড়ে 1500 দেয় — একদম নন-ভোলাটাইল!", 16.45, 31.98),
        ("উদাহরণ ৪ (Rolling 3-Mo Avg): দুপাশে দুটি INDEX দিয়ে শেষ ৩ মাস (300,400,500) গড় = 400!", 31.98, 42.216),
    ],
    "seg_04_last_multi_area": [
        ("উদাহরণ ৫ (Last Entry): =INDEX(B:B, COUNT(B:B)+1) -> শেষ সংখ্যার সেল B6 = 500!", 0.00, 20.05),
        ("উদাহরণ ৬ (Multi-Area): 4th Arg area_num -> Zone 1, Zone 2 ও Zone 3 প্রাইস টেবিল!", 20.05, 31.75),
        ("=INDEX((Zone1,Zone2,Zone3), r, c, E1) — ১ ফর্মুলাতেই একাধিক টেবিল সুইচ করা যায়!", 31.75, 39.672),
    ],
    "seg_05_summary_qr": [
        ("INDEX হলো Excel-এর দ্রুততম নন-ভোলাটাইল ডাইনামিক রেফারেন্স ইঞ্জিন!", 0.00, 7.65),
        ("Zero Slicing, Auto-Expanding, Rolling Avg ও Multi-Area — বিশাল শিটেও সুপার ফাস্ট!", 7.65, 21.42),
        ("নোটস ও অনুশীলনের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 21.42, 30.672),
    ],
}

INDEX_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Syntax: =INDEX(array, row, [col], [area])", "#82AAFF"),
    ("Returns a LIVE cell/range ref (Non-Volatile!)", "#C3E88D"),
    ("// 2. 2D Lookup & Zero (0) Whole Row/Col Slice:", "#7CE0F7"),
    ("  Ex1: =INDEX(B2:C6, 3, 2)           // C4 -> 350", "#7CE0F7"),
    ("  Ex2a:=SUM(INDEX(B2:C6, 0, 1))      // Col1=1500", "#FFD166"),
    ("  Ex2b:=AVERAGE(INDEX(B2:C6, 3, 0))  // Row3=325", "#FFD166"),
    ("// 3. Non-Volatile Auto-Expand & Rolling Avg:", "#4ECDC4"),
    ("  Ex3: =SUM(B2:INDEX(B:B,COUNTA(B:B)))  // 1500", "#4ECDC4"),
    ("  Ex4: =AVG(INDEX(B:B,n-2):INDEX(B:B,n))// 400", "#C3E88D"),
    ("// 4. Latest Numeric Entry & Multi-Area Arg 4:", "#C792EA"),
    ("  Ex5: =INDEX(B:B, COUNT(B:B)+1)     // May->500", "#C792EA"),
    ("  Ex6: =INDEX((Z1,Z2,Z3), r, c, E1)  // area_num", "#F78C6C"),
    ("// 5. Why INDEX Beats OFFSET on Large Files:", "#82AAFF"),
    ("  No full-sheet recalc -> 10x faster 100k+ rows!", "#C3E88D"),
]

SHEET_ROWS: list[list[str]] = [
    ["Month", "North", "South", "INDEX Demo"],
    ["Jan", "100", "150", "--"],
    ["Feb", "200", "250", "--"],
    ["Mar", "300", "350", "--"],
    ["Apr", "400", "450", "--"],
    ["May", "500", "550", "--"],
    ["Row/Col(0):", "--", "ExpandSum:", "--"],
    ["Roll3Avg:", "--", "LastEntry:", "--"],
    ["MultiArea:", "--", "Engine:", "Non-Volatile"],
]


class ExcelIndexDeepCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Deep INDEX Masterclass (Zero Slicing, Non-Volatile Ranges, Multi-Area)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "17_excel_index_deep_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Deep INDEX Masterclass (Non-Volatile)",
            "Matrix Access, Zero (0) Slicing, Auto-Expanding, Rolling Avg & Multi-Area",
            "INDEX Syntax, 6 Hidden Powers & Speed",
            "North & South Regional Sales (A1:D9)",
            "Returns Cell/Range Reference -> Non-Volatile Alternative to OFFSET",
            "=INDEX(array, row_num, [column_num], [area_num])",
            "INDEX works as a super-fast dynamic range anchor in Excel!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="D4", formula="=INDEX(array, row, [col], [area])"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=INDEX(array, row_num, [column_num], [area_num])", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            INDEX_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.6, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "INDEX returns a reference, so B2:INDEX(...) builds ranges!\nNon-Volatile -> Zero unnecessary recalc lag on 100k+ rows",
            font="Consolas",
            font_size=7.4,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.42, 1.24, 1.32, 1.60],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.1,
        )

        # === SEGMENT 1: Syntax & Reference Concept ===
        t0, t_end = ui["start_voice"]("seg_01_anatomy")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 12.03)
        hl(1, "#C3E88D")
        grid_box = make_range_box(cells, ("B", 2), ("C", 6), color="#C3E88D")
        self.play(Create(grid_box), run_time=0.35)
        ui["set_mode_vars"]("INDEX returns a LIVE cell/range address (not just a value)", "#C3E88D", "Works cleanly after colon (:) like B2:INDEX(...)!")

        ui["wait_until"](t0 + 20.45)
        hl(0, "#82AAFF")
        ui["set_mode_vars"]("4 Arguments: (array, row_num, [column_num], [area_num])", "#82AAFF", "4th arg area_num picks among multiple separate ranges")

        ui["wait_until"](t0 + 29.43)
        hl(13, "#C3E88D")
        ui["set_trace"]("Non-Volatile: recalculates ONLY when input cells change!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Ex1 Matrix Access & Ex2 Zero (0) Slicing ===
        t0, t_end = ui["start_voice"]("seg_02_zero_slice")
        ui["set_status"]("Ex 1-2: 2D Matrix Lookup & Zero (0) Whole Row/Col Slice", "#7CE0F7")
        self.play(FadeOut(grid_box), run_time=0.25)

        ui["wait_until"](t0 + 5.0)
        hl(3, "#7CE0F7")
        set_formula_bar(self, fbar, "D4", "=INDEX(B2:C6, 3, 2)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Ex 1: Inside B2:C6 -> 3rd Row (Mar), 2nd Col (South) = C4", "#7CE0F7", font_size=7.0)
        c4_box = make_range_box(cells, ("C", 4), ("C", 4), color="#7CE0F7")
        self.play(Create(c4_box), run_time=0.35)
        update_excel_cell(self, cells, ("C", 4), "350", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.5)
        update_excel_cell(self, cells, ("D", 4), "2D = 350", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        ui["set_mode_vars"]("Ex 1: =INDEX(B2:C6, 3, 2) lands on C4 (Mar South) = 350!", "#7CE0F7", "Row 3 inside B2:C6 is Row 4; Col 2 is Col C (South)")
        ui["set_trace"]("2D Grid coordinates: Row 3, Col 2 -> C4 = 350!", "#7CE0F7")

        ui["wait_until"](t0 + 18.33)
        hl(4, "#FFD166")
        set_formula_bar(self, fbar, "B7", "=SUM(INDEX(B2:C6, 0, 1))", "#FFD166")
        set_syntax_bar(self, sbar, "Ex 2a: row_num = 0 returns ALL rows of Column 1 (B2:B6)!", "#FFD166", font_size=7.0)
        col1_box = make_range_box(cells, ("B", 2), ("B", 6), color="#FFD166")
        self.play(FadeOut(c4_box), Create(col1_box), run_time=0.4)
        update_excel_cell(self, cells, ("B", 7), "Col1=1500", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.2)
        ui["set_mode_vars"]("Ex 2a: row_num=0 slices ENTIRE Col 1 -> SUM = 1500!", "#FFD166", "Zero in row_num slices vertical columns without helpers")
        ui["set_trace"]("row_num=0 slices North column -> 100+200+300+400+500 = 1500!", "#FFD166")

        ui["wait_until"](t0 + 33.75)
        hl(5, "#FFD166")
        set_formula_bar(self, fbar, "D3", "=AVERAGE(INDEX(B2:C6, 3, 0))", "#FFD166")
        row3_box = make_range_box(cells, ("B", 4), ("C", 4), color="#C3E88D")
        self.play(Transform(col1_box, row3_box), run_time=0.4)
        update_excel_cell(self, cells, ("D", 3), "MarAvg=325", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.1)
        ui["set_mode_vars"]("Ex 2b: col_num=0 slices Row 3 (300,350) Avg = 325!", "#C3E88D", "Zero in column_num returns horizontal row slice B4:C4")
        ui["set_trace"]("col_num=0 slices Mar row -> AVERAGE(300, 350) = 325!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Ex3 Non-Volatile Auto-Expanding & Ex4 Rolling 3-Mo Avg ===
        t0, t_end = ui["start_voice"]("seg_03_expand_rolling")
        ui["set_status"]("Ex 3-4: Non-Volatile Auto-Expanding & Rolling 3-Month Avg", "#4ECDC4")
        self.play(FadeOut(col1_box), run_time=0.25)

        ui["wait_until"](t0 + 6.45)
        hl(7, "#4ECDC4")
        set_formula_bar(self, fbar, "D7", "=SUM(B2:INDEX(B:B,COUNTA(B:B)))", "#4ECDC4")
        set_syntax_bar(self, sbar, "Colon (:) joins B2 with INDEX -> Dynamic B2:B6 (Non-Volatile)", "#4ECDC4", font_size=6.8)
        exp_box = make_range_box(cells, ("B", 2), ("B", 6), color="#4ECDC4")
        self.play(Create(exp_box), run_time=0.4)

        ui["wait_until"](t0 + 16.45)
        update_excel_cell(self, cells, ("D", 7), "Exp=1500", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.3)
        ui["set_mode_vars"]("Ex 3: =SUM(B2:INDEX(B:B,COUNTA(B:B))) -> 1500!", "#4ECDC4", "Direct Non-Volatile replacement for OFFSET in charts & sums")
        ui["set_trace"]("COUNTA(B:B)=6 -> evaluates B2:B6 = 1500 cleanly!", "#4ECDC4")

        ui["wait_until"](t0 + 31.98)
        hl(8, "#C3E88D")
        set_formula_bar(self, fbar, "B8", "=AVG(INDEX(B:B,n-2):INDEX(B:B,n))", "#C3E88D")
        set_syntax_bar(self, sbar, "Ex 4: Two INDEX calls form rolling B4:B6 window -> Avg = 400", "#C3E88D", font_size=6.9)
        roll_box = make_range_box(cells, ("B", 4), ("B", 6), color="#C3E88D")
        self.play(Transform(exp_box, roll_box), run_time=0.45)
        update_excel_cell(self, cells, ("B", 8), "Roll3=400", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        ui["set_mode_vars"]("Ex 4: Rolling Last 3 Months (300, 400, 500) Avg = 400!", "#C3E88D", "n = COUNTA(B:B); slides automatically with zero volatility!")
        ui["set_trace"]("B4:B6 rolling window -> AVERAGE(300, 400, 500) = 400!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Ex5 Latest Entry & Ex6 Multi-Area (area_num) ===
        t0, t_end = ui["start_voice"]("seg_04_last_multi_area")
        ui["set_status"]("Ex 5-6: Latest Numeric Entry & Multi-Area Table Switcher", "#C792EA")
        self.play(FadeOut(exp_box), run_time=0.25)

        ui["wait_until"](t0 + 6.45)
        hl(10, "#C792EA")
        set_formula_bar(self, fbar, "D8", "=INDEX(B:B, COUNT(B:B)+1)", "#C792EA")
        set_syntax_bar(self, sbar, "Ex 5: COUNT(B:B)=5 numbers + 1 header = Row 6 (May = 500)!", "#C792EA", font_size=6.9)
        b6_box = make_range_box(cells, ("B", 6), ("B", 6), color="#C792EA")
        self.play(Create(b6_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 8), "Last=500", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.3)
        update_excel_cell(self, cells, ("D", 6), "Latest=500", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.1)
        ui["set_mode_vars"]("Ex 5: =INDEX(B:B, COUNT(B:B)+1) -> Last = 500!", "#C792EA", "Add +1 for header row; auto-tracks newest monthly figure")
        ui["set_trace"]("Row 5+1 = B6 -> returns May North Sales = 500!", "#C792EA")

        ui["wait_until"](t0 + 20.05)
        hl(11, "#F78C6C")
        self.play(FadeOut(b6_box), run_time=0.2)
        set_formula_bar(self, fbar, "B9", "=INDEX((Z1,Z2,Z3), 2, 1, E1)", "#F78C6C")
        set_syntax_bar(self, sbar, "Ex 6: Wrap disjoint ranges in ( ) -> 4th arg E1 picks table!", "#F78C6C", font_size=6.8)
        update_excel_cell(self, cells, ("B", 9), "Zone2->OK", text_color="#F78C6C", fill_color="#381A18", stroke_color="#F78C6C", font_size=7.3)
        ui["set_mode_vars"]("Ex 6: area_num switches (Zone1, Zone2, Zone3)!", "#F78C6C", "Parentheses group multiple ranges; E1 selects active table")
        ui["set_trace"]("Change area_num E1 from 1 to 2 or 3 -> switches price table!", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Performance Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Deep INDEX Complete! Non-Volatile Reference Speed & Notes QR", "#7CE0F7")
        ui["set_mode_vars"]("Zero Slice | Auto-Expand | Rolling Avg | Last | Multi-Area", "#7CE0F7", "10x faster than OFFSET/INDIRECT on huge 100k+ row sheets!")
        ui["set_trace"]("Prefer INDEX() for scalable, responsive Excel dashboards!", "#4ECDC4")

        ui["wait_until"](t0 + 21.42)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_index_deep_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR INDEX NOTES", font="Consolas", font_size=7.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Deep INDEX Masterclass", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Zero (0) Whole Row/Col Slicing\n"
            "• Non-Volatile Auto-Expand & Rolling\n"
            "• Latest Numeric Entry with COUNT\n"
            "• 4th Arg area_num Multi-Area Switch",
            font="Consolas",
            font_size=7.2,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_005_lookup-functions-vlookup-hlookup-index-match-and-xlookup/12",
            font="Consolas",
            font_size=4.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Deep INDEX Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "17_excel_index_deep_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelIndexDeepCompleteBengali().render()
