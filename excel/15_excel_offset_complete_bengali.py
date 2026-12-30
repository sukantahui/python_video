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
    "seg_02_shift_lookup",
    "seg_03_rolling_range",
    "seg_04_expanding_volatile",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_anatomy": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব Excel-এর শক্তিশালী ডাইনামিক ফাংশন OFFSET।", 0.00, 11.65),
        ("Syntax: =OFFSET(reference, rows, cols, [height], [width]) — ৫টি আর্গুমেন্ট।", 11.65, 21.48),
        ("reference হলো শুরুর অ্যাঙ্কর সেল; +rows নিচে ও -rows উপরে সরে যায়।", 21.48, 28.90),
        ("+cols ডানে, -cols বামে সরে; height ও width দিলে পুরো ডাইনামিক রেঞ্জ পাওয়া যায়!", 28.90, 39.696),
    ],
    "seg_02_shift_lookup": [
        ("উদাহরণ ১ (Basic Shift): =OFFSET(A1, 2, 1) -> A1 থেকে ২ রো নিচে, ১ কলাম ডানে = 200।", 0.00, 19.10),
        ("উদাহরণ ২ (Negative): =OFFSET(C6, -1, -1) -> ১ রো উপরে, ১ কলাম বামে = B5 (400)।", 19.10, 30.08),
        ("উদাহরণ ৩ (2D Lookup): rows ও cols-এ MATCH দিলে স্বয়ংক্রিয় সেল খুঁজে আনে!", 30.08, 41.712),
    ],
    "seg_03_rolling_range": [
        ("উদাহরণ ৪ (Block Sum): =SUM(OFFSET(B1, 1, 0, 3, 1)) -> B2:B4 ব্লকের যোগফল = 600।", 0.00, 23.30),
        ("উদাহরণ ৫ (Rolling 3-Mo Avg): COUNTA(B:B)-3 দিলে শেষ ৩ মাস (300,400,500) গড় = 400!", 23.30, 37.944),
    ],
    "seg_04_expanding_volatile": [
        ("উদাহরণ ৬ (Auto-Expanding): height-এ COUNTA দিলে নতুন ডেটাতে SUM বেড়ে 1500 হয়!", 0.00, 17.88),
        ("উদাহরণ ৭ (Negative Height): B6 থেকে height = -3 দিলে B4:B6 যোগফল = 1200!", 17.88, 28.53),
        ("সতর্কতা: OFFSET একটি Volatile ফাংশন; লক্ষ রো ফাইলে নন-ভোলাটাইল INDEX ব্যবহার করুন!", 28.53, 40.296),
    ],
    "seg_05_summary_qr": [
        ("সারাংশ: Shift, 2D Lookup, Block Sum, Rolling Avg ও Expanding Range সব OFFSET-এ সম্ভব।", 0.00, 12.12),
        ("রেঞ্জের বাইরে গেলে #REF! Error আসে এবং বড় শিটে Volatile সতর্কতা মনে রাখবেন।", 12.12, 18.75),
        ("বিস্তারিত নোটস ও প্র্যাকটিস শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 18.75, 27.384),
    ],
}

OFFSET_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Anatomy: =OFFSET(ref, rows, cols, [h], [w])", "#82AAFF"),
    ("ref=anchor | +rows down/-up | +cols right/-left", "#C3E88D"),
    ("// 2. Single Shift, Negative Offset & 2D Lookup:", "#7CE0F7"),
    ("  Ex1: =OFFSET(A1, 2, 1)              // B3 -> 200", "#7CE0F7"),
    ("  Ex2: =OFFSET(C6, -1, -1)            // B5 -> 400", "#FFD166"),
    ("  Ex3: =OFFSET(A1,MATCH(r),MATCH(c))  // 2D Grid", "#C792EA"),
    ("// 3. Block Sum & Rolling Last-3-Months Average:", "#4ECDC4"),
    ("  Ex4: =SUM(OFFSET(B1, 1, 0, 3, 1))   // B2:B4=600", "#4ECDC4"),
    ("  Ex5: =AVERAGE(OFFSET(B1,COUNTA(B:B)-3,0,3,1))", "#C3E88D"),
    ("// 4. Auto-Expanding, Neg Height & Performance:", "#F78C6C"),
    ("  Ex6: =SUM(OFFSET(B2,0,0,COUNTA(B:B)-1,1))//1500", "#7CE0F7"),
    ("  Ex7: =SUM(OFFSET(B6, 0, 0, -3, 1))  // B4:B6=1200", "#FFD166"),
    ("  Err: Out of grid -> #REF! Error!", "#FF6B6B"),
    ("  Tip: Volatile! Use INDEX() for 100k+ rows", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Month", "Sales", "Profit", "OFFSET Demo"],
    ["Jan", "100", "20", "--"],
    ["Feb", "200", "40", "--"],
    ["Mar", "300", "60", "--"],
    ["Apr", "400", "80", "--"],
    ["May", "500", "100", "--"],
    ["Shift/2D:", "--", "Neg (-1,-1):", "--"],
    ["Sum(3)/Roll:", "--", "AutoExpand:", "--"],
    ["NegHeight(-3):", "--", "Perf Rule:", "Volatile!"],
]


class ExcelOffsetCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Complete OFFSET Function Masterclass with 7 Dynamic Patterns."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "15_excel_offset_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel OFFSET Function Masterclass",
            "Dynamic Shift, Negative Offset, 2D Lookup, Rolling Avg, Expanding & Volatile",
            "OFFSET Syntax, 7 Patterns & INDEX Rule",
            "Live Sales & Profit Grid (A1:D9)",
            "Anchor Reference + Row/Col Shift + Optional [Height, Width]",
            "=OFFSET(reference, rows, cols, [height], [width])",
            "OFFSET builds dynamic cell or range references on the fly!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Syntax Bar + 14 Aligned Pattern Lines + Bottom Box
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="D3", formula="=OFFSET(reference, rows, cols, [h], [w])"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=OFFSET(reference, rows, cols, [height], [width])", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            OFFSET_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.6, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Positive = Down/Right  |  Negative = Up/Left  |  [h,w] = Block\nCaution: OFFSET is Volatile -> prefer INDEX() on huge workbooks",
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

        # Right Panel: Monthly Sales & Profit Sheet (A..D, Rows 1..9)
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

        # === SEGMENT 1: Syntax & 5 Arguments Anatomy ===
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
        ui["wait_until"](t0 + 11.65)
        hl(0, "#82AAFF")
        anchor_box = make_range_box(cells, ("A", 1), ("A", 1), color="#82AAFF")
        self.play(Create(anchor_box), run_time=0.35)
        ui["set_mode_vars"]("5 Arguments: (reference, rows, cols, [height], [width])", "#82AAFF", "1) reference: starting anchor cell (e.g. A1 or B1)")

        ui["wait_until"](t0 + 21.48)
        hl(1, "#C3E88D")
        ui["set_mode_vars"]("rows: + moves DOWN, - moves UP  |  cols: + RIGHT, - LEFT", "#C3E88D", "+rows/+cols go Down/Right; negative rows/cols move Up/Left!")

        ui["wait_until"](t0 + 32.83)
        block_demo = make_range_box(cells, ("B", 2), ("C", 4), color="#4ECDC4")
        self.play(FadeOut(anchor_box), Create(block_demo), run_time=0.35)
        ui["set_trace"]("[height, width] expand a single point into a multi-cell range!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Ex1 Basic Shift, Ex2 Negative Offset, Ex3 2D Lookup ===
        t0, t_end = ui["start_voice"]("seg_02_shift_lookup")
        ui["set_status"]("Ex 1-3: Basic Shift, Negative Offset & 2D MATCH Lookup", "#7CE0F7")
        self.play(FadeOut(block_demo), run_time=0.25)

        ui["wait_until"](t0 + 6.1)
        hl(3, "#7CE0F7")
        set_formula_bar(self, fbar, "D3", "=OFFSET(A1, 2, 1)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Start A1 -> +2 rows down (Row 3) -> +1 col right (Col B) = B3", "#7CE0F7", font_size=7.1)
        a1_box = make_range_box(cells, ("A", 1), ("A", 1), color="#82AAFF")
        b3_box = make_range_box(cells, ("B", 3), ("B", 3), color="#C3E88D")
        self.play(Create(a1_box), run_time=0.25)
        self.play(Transform(a1_box, b3_box), run_time=0.45)
        update_excel_cell(self, cells, ("B", 3), "200", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.5)
        update_excel_cell(self, cells, ("D", 3), "Shift=200", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        update_excel_cell(self, cells, ("B", 7), "B3 = 200", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        ui["set_mode_vars"]("Ex 1: =OFFSET(A1, 2, 1) lands on B3 -> 200!", "#7CE0F7", "Row 1 + 2 = Row 3; Col A + 1 = Col B -> B3 (Feb Sales)")
        ui["set_trace"]("Ex 1: Positive shift walks Down 2 rows & Right 1 col -> 200!", "#7CE0F7")

        ui["wait_until"](t0 + 19.1)
        hl(4, "#FFD166")
        set_formula_bar(self, fbar, "D5", "=OFFSET(C6, -1, -1)", "#FFD166")
        set_syntax_bar(self, sbar, "Start C6 -> -1 row up (Row 5) -> -1 col left (Col B) = B5", "#FFD166", font_size=7.1)
        c6_box = make_range_box(cells, ("C", 6), ("C", 6), color="#FFD166")
        b5_box = make_range_box(cells, ("B", 5), ("B", 5), color="#FFD166")
        self.play(FadeOut(a1_box), Create(c6_box), run_time=0.25)
        self.play(Transform(c6_box, b5_box), run_time=0.45)
        update_excel_cell(self, cells, ("B", 5), "400", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.5)
        update_excel_cell(self, cells, ("D", 5), "Neg=400", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        update_excel_cell(self, cells, ("D", 7), "B5 = 400", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        ui["set_mode_vars"]("Ex 2: =OFFSET(C6, -1, -1) steps Up & Left -> B5 = 400!", "#FFD166", "Negative offsets walk backward from bottom-right anchor C6")
        ui["set_trace"]("Ex 2: Negative rows/cols move Up & Left relative to C6 -> 400!", "#FFD166")

        ui["wait_until"](t0 + 30.1)
        hl(5, "#C792EA")
        self.play(FadeOut(c6_box), run_time=0.2)
        c4_box = make_range_box(cells, ("C", 4), ("C", 4), color="#C792EA")
        self.play(Create(c4_box), run_time=0.35)
        set_formula_bar(self, fbar, "D4", "=OFFSET(A1, MATCH(\"Mar\",A2:A6,0), 2)", "#C792EA")
        set_syntax_bar(self, sbar, "2D Lookup: rows=MATCH(\"Mar\",...), cols=MATCH(\"Profit\",...)", "#C792EA", font_size=6.8)
        update_excel_cell(self, cells, ("D", 4), "2D=60", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.3)
        ui["set_trace"]("Ex 3: MATCH feeds dynamic row & col numbers -> Mar Profit = 60!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Ex4 Dynamic Block Sum & Ex5 Rolling 3-Month Avg ===
        t0, t_end = ui["start_voice"]("seg_03_rolling_range")
        ui["set_status"]("Ex 4-5: Block Sum [Height=3] & Rolling 3-Month Average", "#4ECDC4")
        self.play(FadeOut(c4_box), run_time=0.25)

        ui["wait_until"](t0 + 5.5)
        hl(7, "#4ECDC4")
        set_formula_bar(self, fbar, "D2", "=SUM(OFFSET(B1, 1, 0, 3, 1))", "#4ECDC4")
        set_syntax_bar(self, sbar, "From B1 -> +1 row (B2), 0 col -> Height=3, Width=1 (B2:B4)", "#4ECDC4", font_size=7.1)
        sum3_box = make_range_box(cells, ("B", 2), ("B", 4), color="#4ECDC4")
        self.play(Create(sum3_box), run_time=0.45)

        ui["wait_until"](t0 + 14.33)
        update_excel_cell(self, cells, ("B", 8), "Sum3=600", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.3)
        update_excel_cell(self, cells, ("D", 2), "Jan-Mar=600", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.0)
        ui["set_mode_vars"]("Ex 4: =SUM(OFFSET(B1, 1, 0, 3, 1)) -> 100+200+300 = 600!", "#4ECDC4", "height=3, width=1 creates 3x1 vertical slice B2:B4 dynamically")

        ui["wait_until"](t0 + 23.3)
        hl(8, "#C3E88D")
        set_formula_bar(self, fbar, "B8", "=AVERAGE(OFFSET(B1,COUNTA(B:B)-3,0,3,1))", "#C3E88D")
        roll_box = make_range_box(cells, ("B", 4), ("B", 6), color="#C3E88D")
        self.play(Transform(sum3_box, roll_box), run_time=0.45)
        update_excel_cell(self, cells, ("B", 8), "RollAvg=400", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        ui["set_mode_vars"]("Ex 5: Rolling Last 3 Months (300, 400, 500) Avg = 400!", "#C3E88D", "COUNTA(B:B)-3 slides down automatically whenever new rows arrive")
        ui["set_trace"]("New June data? Window shifts to Apr-May-Jun automatically!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Ex6 Auto-Expanding, Ex7 Negative Height & Volatile Warning ===
        t0, t_end = ui["start_voice"]("seg_04_expanding_volatile")
        ui["set_status"]("Ex 6-7: Auto-Expanding Range, Negative Height & Volatile Warning", "#F78C6C")
        self.play(FadeOut(sum3_box), run_time=0.25)

        ui["wait_until"](t0 + 5.45)
        hl(10, "#7CE0F7")
        set_formula_bar(self, fbar, "D8", "=SUM(OFFSET(B2,0,0,COUNTA(B:B)-1,1))", "#7CE0F7")
        set_syntax_bar(self, sbar, "Fixed top B2 + dynamic height COUNTA(B:B)-1 = B2:B6", "#7CE0F7", font_size=7.2)
        exp_box = make_range_box(cells, ("B", 2), ("B", 6), color="#7CE0F7")
        self.play(Create(exp_box), run_time=0.45)
        update_excel_cell(self, cells, ("D", 8), "B2:B6=1500", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.2)
        ui["set_mode_vars"]("Ex 6: Auto-Expanding B2:B6 (All 5 Months) Total = 1500!", "#7CE0F7", "Great for Named Ranges feeding dynamic Excel Charts & Pivot sources")
        ui["set_trace"]("Ex 6: Height = COUNTA(B:B)-1 expands range automatically -> 1500!", "#7CE0F7")

        ui["wait_until"](t0 + 17.88)
        hl(11, "#FFD166")
        set_formula_bar(self, fbar, "B9", "=SUM(OFFSET(B6, 0, 0, -3, 1))", "#FFD166")
        set_syntax_bar(self, sbar, "Start B6 -> height = -3 expands UPWARD (B4, B5, B6)!", "#FFD166", font_size=7.2)
        neg_h_box = make_range_box(cells, ("B", 4), ("B", 6), color="#FFD166")
        self.play(Transform(exp_box, neg_h_box), run_time=0.45)
        update_excel_cell(self, cells, ("B", 9), "B4:B6=1200", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.2)
        update_excel_cell(self, cells, ("D", 6), "Top3Up=1200", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.0)
        ui["set_mode_vars"]("Ex 7: Negative Height (-3 from B6) sums 300+400+500 = 1200!", "#FFD166", "Negative height selects upward; negative width selects leftward!")
        ui["set_trace"]("Ex 7: B6 with height=-3 spans B4:B6 upward -> 1200!", "#FFD166")

        ui["wait_until"](t0 + 28.53)
        hl(13, "#F78C6C")
        self.play(FadeOut(exp_box), run_time=0.2)
        update_excel_cell(self, cells, ("D", 9), "Use INDEX()", text_color="#F78C6C", fill_color="#381A18", stroke_color="#F78C6C", font_size=7.3)
        set_syntax_bar(self, sbar, "Volatile Warning: Use =SUM(B2:INDEX(B:B, COUNTA(B:B))) on huge data!", "#F78C6C", font_size=6.6)
        ui["set_trace"]("OFFSET recalculates on EVERY edit; INDEX is non-volatile & faster!", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Masterclass Recap & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("OFFSET Masterclass Complete! Rules, #REF! Trap & Notes QR", "#7CE0F7")
        ui["set_mode_vars"]("Shift | 2D MATCH | Block Sum | Rolling Avg | Auto-Expand", "#7CE0F7", "Watch out for #REF! out-of-bounds & Volatile recalc on huge sheets")

        ui["wait_until"](t0 + 12.12)
        hl(12, "#FF6B6B")

        ui["wait_until"](t0 + 18.75)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_offset_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR OFFSET NOTES", font="Consolas", font_size=7.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel OFFSET Masterclass", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Shift (+/-) & 2D MATCH Lookup\n"
            "• Dynamic Block Sum [height, width]\n"
            "• Rolling N-Month & Auto-Expanding\n"
            "• Negative Height & Volatile vs INDEX",
            font="Consolas",
            font_size=7.3,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_005_lookup-functions-vlookup-hlookup-index-match-and-xlookup/0",
            font="Consolas",
            font_size=4.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Lookup & OFFSET Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for practice sheets!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "15_excel_offset_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelOffsetCompleteBengali().render()
