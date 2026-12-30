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
    "seg_02_rev_weighted",
    "seg_03_and_unary",
    "seg_04_or_unique",
    "seg_05_traps_qr",
]

SEGMENT_CUES = {
    "seg_01_anatomy": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব Matrix ও Array ক্যালকুলেটর SUMPRODUCT!", 0.00, 10.40),
        ("কোনো হেল্পার কলাম ছাড়াই একসাথে Qty x Price গুণ করে মোট যোগফল দেয় SUMPRODUCT।", 10.40, 25.20),
        ("Syntax: =SUMPRODUCT(array1, [array2], [array3]) — SUMIFS ও Weighted Avg-ও করে!", 25.20, 38.544),
    ],
    "seg_02_rev_weighted": [
        ("প্রথমে দেখি টোটাল রেভিনিউ এবং Weighted Average Price!", 0.00, 3.68),
        ("উদাহরণ ১: =SUMPRODUCT(B2:B6, C2:C6) — Qty x Price পাশাপাশি গুণ হয়ে যোগ হয়।", 3.68, 14.07),
        ("500 + 400 + 800 + 480 + 420 মিলে মোট রেভিনিউ আসে = 2600!", 14.07, 31.77),
        ("উদাহরণ ২ (Weighted Avg): 2600 / SUM(Qty 50) = 52 (সাধারণ গড় ছিল 58)!", 31.77, 45.528),
    ],
    "seg_03_and_unary": [
        ("এবার শিখব Double Unary (--) বা * দিয়ে Multi-Criteria AND শর্ত!", 0.00, 6.43),
        ("Excel কন্ডিশন TRUE/FALSE দেয়; ডাবল মাইনাস (--) বা * তাকে 1 এবং 0-তে বদলায়!", 6.43, 15.18),
        ("উদাহরণ ৩: =SUMPRODUCT((A2:A6=\"East\") * B2:B6 * C2:C6) -> বাকি রিজিয়ন 0 হয়ে বাদ!", 15.18, 29.73),
        ("East-এর 500 + 800 = 1300! আর Price >= 45 শর্ত জুড়লে উত্তর হবে = 500!", 29.73, 42.336),
    ],
    "seg_04_or_unique": [
        ("এবার দেখব + দিয়ে OR কন্ডিশন এবং ইউনিক আইটেম কাউন্ট!", 0.00, 4.85),
        ("উদাহরণ ৪ (OR +): =SUMPRODUCT(((A2:A6=\"East\")+(A2:A6=\"North\"))*B2:B6*C2:C6) = 1780!", 4.85, 20.58),
        ("দুটি শর্ত একসাথে সত্য হতে পারলে ডাবল-কাউন্ট আটকাতে SIGN(...) ফাংশন ব্যবহার করুন!", 20.58, 26.83),
        ("উদাহরণ ৫ (Unique Count): =SUMPRODUCT(1/COUNTIF(A2:A6, A2:A6)) -> East,West,North = 3!", 26.83, 45.096),
    ],
    "seg_05_traps_qr": [
        ("শেষে SUMPRODUCT ব্যবহারের দুটি জরুরি নিয়ম মনে রাখবেন:", 0.00, 4.08),
        ("১) সব অ্যারের Row ও Column সাইজ হুবহু সমান হতে হবে; নইলে #VALUE! এরর আসবে।", 4.08, 12.28),
        ("২) রেঞ্জে টেক্সট থাকলে * বদলে কমা (,) ও ডাবল মাইনাস (--) নিরাপদ!", 12.28, 21.98),
        ("বিস্তারিত ম্যাট্রিক্স নোটস ও শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 21.98, 31.104),
    ],
}

SUMPRODUCT_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Syntax: =SUMPRODUCT(array1, [arr2], [arr3])", "#82AAFF"),
    ("Multiplies arrays row-by-row, then sums products", "#C3E88D"),
    ("// 2. Total Revenue & Weighted Average Price:", "#7CE0F7"),
    ("  Ex1: =SUMPRODUCT(B2:B6, C2:C6)        // = 2600", "#7CE0F7"),
    ("  Ex2: =SUMPRODUCT(B2:B6,C2:C6)/SUM(B2:B6)// = 52", "#FFD166"),
    ("// 3. Boolean Logic: -- or * turns TRUE/FALSE->1/0", "#C792EA"),
    ("  Ex3a:=SUMPRODUCT((A2:A6=\"East\")*B2:B6*C2:C6)//1300", "#C792EA"),
    ("  Ex3b:=SUMPRODUCT(--(A=\"East\"),--(C>=45),B,C)//500", "#4ECDC4"),
    ("// 4. OR (+) Condition & SIGN Double-Count Guard:", "#FFD166"),
    ("  Ex4: ((A=\"East\")+(A=\"North\"))*B*C      // = 1780", "#FFD166"),
    ("       Use SIGN((cond1)+(cond2)) to cap at 1!", "#8D9EC4"),
    ("// 5. Distinct Unique Count & Dimension Trap:", "#4ECDC4"),
    ("  Ex5: =SUMPRODUCT(1/COUNTIF(A2:A6,A2:A6))// = 3", "#C3E88D"),
    ("  Err: Mismatched size->#VALUE! | Text -> use , & --", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Region", "Qty", "Price", "Row Qty*Price"],
    ["East", "10", "50", "500 (virtual)"],
    ["West", "5", "80", "400 (virtual)"],
    ["East", "20", "40", "800 (virtual)"],
    ["North", "8", "60", "480 (virtual)"],
    ["West", "7", "60", "420 (virtual)"],
    ["TotalRev:", "--", "W.Avg:", "--"],
    ["EastSum:", "--", "East>=45:", "--"],
    ["OR(E+N):", "--", "Unique(A):", "--"],
]


class ExcelSumproductCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Complete SUMPRODUCT Masterclass (Weighted Avg, Boolean AND/OR, Unique Count)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "19_excel_sumproduct_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel SUMPRODUCT Function Masterclass",
            "Pairwise Revenue, Weighted Avg, Double Unary (--) AND, OR (+), Unique Count",
            "SUMPRODUCT Syntax, Logic & Trap Guide",
            "Live Invoice & Sales Matrix (A1:D9)",
            "Pairwise Multiply + Sum Without Any Helper Columns!",
            "=SUMPRODUCT(array1, [array2], [array3])",
            "Boolean 1/0 turns SUMPRODUCT into an all-in-one matrix engine!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B7", formula="=SUMPRODUCT(array1, [array2], ...)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=SUMPRODUCT(array1, [array2], [array3])", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            SUMPRODUCT_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "AND = * (or , with --)  |  OR = + (wrap in SIGN() if overlapping)\nAll array sizes MUST match exactly, otherwise #VALUE! Error",
            font="Consolas",
            font_size=7.3,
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
            col_widths=[1.34, 1.24, 1.24, 1.76],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.1,
        )

        # === SEGMENT 1: Concept & Syntax ===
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
        ui["wait_until"](t0 + 10.40)
        hl(1, "#C3E88D")
        pair_box = make_range_box(cells, ("B", 2), ("C", 6), color="#C3E88D")
        self.play(Create(pair_box), run_time=0.35)
        ui["set_mode_vars"]("No helper column D needed — multiplies Qty x Price in RAM!", "#C3E88D", "Multiplies pairs row-by-row, then returns total sum")

        ui["wait_until"](t0 + 25.20)
        hl(0, "#82AAFF")
        ui["set_mode_vars"]("Syntax: =SUMPRODUCT(array1, [array2], [array3])", "#82AAFF", "Replaces SUMIFS, COUNTIFS & Weighted Avg in one formula")
        ui["set_trace"]("Pairs B2:B6 & C2:C6 stay cleanly inside 1 dynamic formula!", "#7CE0F7")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Ex1 Total Revenue & Ex2 Weighted Average ===
        t0, t_end = ui["start_voice"]("seg_02_rev_weighted")
        ui["set_status"]("Ex 1-2: Pairwise Revenue (2600) & Weighted Avg Price (52)", "#7CE0F7")
        self.play(FadeOut(pair_box), run_time=0.25)

        ui["wait_until"](t0 + 4.5)
        hl(3, "#7CE0F7")
        set_formula_bar(self, fbar, "B7", "=SUMPRODUCT(B2:B6, C2:C6)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Ex 1: (10*50) + (5*80) + (20*40) + (8*60) + (7*60)", "#7CE0F7", font_size=7.0)
        rev_box = make_range_box(cells, ("B", 2), ("C", 6), color="#7CE0F7")
        self.play(Create(rev_box), run_time=0.4)

        ui["wait_until"](t0 + 14.5)
        update_excel_cell(self, cells, ("B", 7), "Rev = 2600", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        ui["set_mode_vars"]("Ex 1: 500 + 400 + 800 + 480 + 420 -> Total = 2600!", "#7CE0F7", "Total Qty = 10+5+20+8+7 = 50 units sold across 5 rows")
        ui["set_trace"]("Pairwise sum of all 5 virtual products = 2600!", "#7CE0F7")

        ui["wait_until"](t0 + 31.77)
        hl(4, "#FFD166")
        set_formula_bar(self, fbar, "D7", "=SUMPRODUCT(B2:B6,C2:C6)/SUM(B2:B6)", "#FFD166")
        set_syntax_bar(self, sbar, "Ex 2: Weighted Avg = Total Revenue (2600) / Total Qty (50)", "#FFD166", font_size=6.9)
        update_excel_cell(self, cells, ("D", 7), "WAvg = 52", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        ui["set_mode_vars"]("Ex 2: Weighted Avg = 2600 / 50 = 52 (Simple Avg = 58!)", "#FFD166", "Weights high-volume 20-unit order properly vs naive AVERAGE")
        ui["set_trace"]("2600 / 50 = 52 true weighted average price per unit!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Ex3 Double Unary (--) & Multi-Criteria AND ===
        t0, t_end = ui["start_voice"]("seg_03_and_unary")
        ui["set_status"]("Ex 3: Double Unary (--) & Multi-Criteria AND (*) Logic", "#C792EA")
        self.play(FadeOut(rev_box), run_time=0.25)

        ui["wait_until"](t0 + 6.43)
        hl(5, "#C792EA")
        ui["set_mode_vars"]("Boolean Trick: --(Cond) or * turns TRUE/FALSE into 1/0!", "#C792EA", "--TRUE -> -(-1) = 1   |   --FALSE -> -(-0) = 0")
        ui["set_trace"]("Zero (0) zeroes out non-matching rows during multiplication!", "#C792EA")

        ui["wait_until"](t0 + 15.18)
        hl(6, "#C792EA")
        set_formula_bar(self, fbar, "B8", "=SUMPRODUCT((A2:A6=\"East\")*B2:B6*C2:C6)", "#C792EA")
        set_syntax_bar(self, sbar, "Ex 3a: {1,0,1,0,0} * Qty * Price = 500 + 0 + 800 + 0 + 0", "#C792EA", font_size=6.8)
        e2_box = make_range_box(cells, ("A", 2), ("D", 2), color="#C792EA")
        e4_box = make_range_box(cells, ("A", 4), ("D", 4), color="#C792EA")
        self.play(Create(e2_box), Create(e4_box), run_time=0.4)
        update_excel_cell(self, cells, ("B", 8), "East=1300", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.3)
        ui["set_mode_vars"]("Ex 3a: East Only = (1*500) + (1*800) = 1300!", "#C792EA", "West & North rows become 0 and vanish automatically")

        ui["wait_until"](t0 + 29.73)
        hl(7, "#4ECDC4")
        self.play(FadeOut(e4_box), run_time=0.25)
        set_formula_bar(self, fbar, "D8", "=SUMPRODUCT(--(A=\"East\"),--(C>=45),B,C)", "#4ECDC4")
        set_syntax_bar(self, sbar, "Ex 3b: East AND Price>=45 -> only Row 2 passes (10*50=500)", "#4ECDC4", font_size=6.8)
        update_excel_cell(self, cells, ("D", 8), "E&>=45:500", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.1)
        ui["set_mode_vars"]("Ex 3b: East AND Price >= 45 -> Row 2 only = 500!", "#4ECDC4", "Comma (,) + double unary (--) is text-safe AND logic")
        ui["set_trace"]("Row 4 has Price 40 (<45), so only Row 2 (500) passes both!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Ex4 OR (+) & SIGN Guard, Ex5 Unique Count ===
        t0, t_end = ui["start_voice"]("seg_04_or_unique")
        ui["set_status"]("Ex 4-5: OR (+) with SIGN Guard & Distinct Unique Count", "#FFD166")
        self.play(FadeOut(e2_box), run_time=0.25)

        ui["wait_until"](t0 + 4.85)
        hl(9, "#FFD166")
        set_formula_bar(self, fbar, "B9", "=SUMPRODUCT(((A=\"East\")+(A=\"North\"))*B*C)", "#FFD166")
        set_syntax_bar(self, sbar, "Ex 4: + gives OR logic -> East (500,800) + North (480) = 1780", "#FFD166", font_size=6.8)
        or_box = make_range_box(cells, ("A", 2), ("A", 5), color="#FFD166")
        self.play(Create(or_box), run_time=0.35)
        update_excel_cell(self, cells, ("B", 9), "E+N=1780", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        ui["set_mode_vars"]("Ex 4: East OR North = 500 + 800 + 480 = 1780!", "#FFD166", "Use SIGN((cond1)+(cond2)) when 2 conditions overlap")
        ui["set_trace"]("Ex 4: SIGN() caps 1+1=2 back to 1 to stop double-counting!", "#FFD166")

        ui["wait_until"](t0 + 26.83)
        hl(12, "#C3E88D")
        self.play(FadeOut(or_box), run_time=0.2)
        uniq_box = make_range_box(cells, ("A", 2), ("A", 6), color="#C3E88D")
        self.play(Create(uniq_box), run_time=0.35)
        set_formula_bar(self, fbar, "D9", "=SUMPRODUCT(1/COUNTIF(A2:A6, A2:A6))", "#C3E88D")
        set_syntax_bar(self, sbar, "Ex 5: East(1/2+1/2) + West(1/2+1/2) + North(1/1) = 3 Unique!", "#C3E88D", font_size=6.8)
        update_excel_cell(self, cells, ("D", 9), "Unique = 3", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        ui["set_mode_vars"]("Ex 5: Distinct Count = 1/2+1/2 + 1/2+1/2 + 1 = 3!", "#C3E88D", "Works in ALL Excel versions without Excel 365 UNIQUE()")
        ui["set_trace"]("Each repeated item's fractions sum cleanly to 1 -> 3 unique!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Rules (#VALUE! & Text Trap) + QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_traps_qr")
        ui["set_status"]("SUMPRODUCT Rules (#VALUE! Size Match & Text Safety) + QR", "#F78C6C")
        self.play(FadeOut(uniq_box), run_time=0.25)

        ui["wait_until"](t0 + 4.1)
        hl(13, "#FF6B6B")
        ui["set_mode_vars"]("Rule 1: Equal array dimensions always (else #VALUE!)", "#FF6B6B", "Rule 2: Comma (,) ignores text; * crashes on text!")
        ui["set_trace"]("Prefer , with --(--) when ranges might hold text strings!", "#F78C6C")

        ui["wait_until"](t0 + 21.98)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_sumproduct_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR SUMPRODUCT NOTES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel SUMPRODUCT Masterclass", font_size=11.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Total Revenue & Weighted Average\n"
            "• Double Unary (--) & AND (*) Logic\n"
            "• OR (+) Criteria with SIGN() Guard\n"
            "• Distinct Unique Count & Trap Rules",
            font="Consolas",
            font_size=7.0,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/009_001_advanced-mathematical-arithmetic-and-aggregation-functions/0",
            font="Consolas",
            font_size=4.2,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study SUMPRODUCT Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "19_excel_sumproduct_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelSumproductCompleteBengali().render()
