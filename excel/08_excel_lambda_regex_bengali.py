"""Bengali Excel Tutorial Part 8 (4K): LET, LAMBDA, Helper Engines (MAP, BYROW, SCAN, REDUCE) & Native Regex (REGEXTEST, REGEXEXTRACT, REGEXREPLACE)."""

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
    "seg_01_let_lambda",
    "seg_02_map_byrow",
    "seg_03_scan_reduce",
    "seg_04_regex",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_let_lambda": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.02),
        ("আজ এক্সেল ফাংশনস Part 8: LET, LAMBDA ও নেটিভ Regex ফাংশন।", 2.02, 7.83),
        ("LET Syntax: =LET(name1, val1, calculation)—", 7.83, 19.35),
        ("sub=10*500 (5000), tax=18% (900) -> মোট 5900 টাকা!", 19.35, 29.50),
        ("LAMBDA Syntax: =LAMBDA(param, calc)—VBA ছাড়াই কাস্টম ফাংশন!", 29.50, 40.056),
    ],
    "seg_02_map_byrow": [
        ("এবার LAMBDA-এর হেল্পার ইঞ্জিন: MAP এবং BYROW!", 0.00, 4.65),
        ("MAP Syntax: =MAP(array, LAMBDA(x, calc))—", 4.65, 10.68),
        ("B2:B4-এ 18% GST যোগ হয়ে 1180, 2360 ও 3540 দেখাবে!", 10.68, 25.08),
        ("BYROW Syntax: =BYROW(array, LAMBDA(r, calc))—প্রতি সারির যোগফল স্পিল করে!", 25.08, 37.200),
    ],
    "seg_03_scan_reduce": [
        ("এখন রানিং টোটাল ও ফোল্ডিংয়ে SCAN এবং REDUCE ফাংশন।", 0.00, 4.43),
        ("SCAN Syntax: =SCAN([init], array, LAMBDA(acc, val, calc))—", 4.43, 11.75),
        ("0 থেকে যোগ করলে প্রতিটি ধাপের ব্যালেন্স 1000, 3000 ও 6000 মিলবে!", 11.75, 22.60),
        ("REDUCE-এর Syntax-ও এক, তবে সরাসরি চূড়ান্ত ফল 6000 দেবে!", 22.60, 31.392),
    ],
    "seg_04_regex": [
        ("এবার Excel 365-এর নেটিভ Regular Expression (Regex) ফাংশন!", 0.00, 5.55),
        ("REGEXTEST Syntax: =REGEXTEST(text, pattern) -> TRUE / FALSE।", 5.55, 19.58),
        ("REGEXEXTRACT Syntax: =REGEXEXTRACT(text, pattern) -> কোড বা সংখ্যা আলাদা করে।", 19.58, 31.10),
        ("REGEXREPLACE(text, pattern, repl) দিলে অবাঞ্ছিত স্পেস/চিহ্ন বদলে দেয়!", 31.10, 38.064),
    ],
    "seg_05_summary_qr": [
        ("Part 8 সারাংশ: ভেরিয়েবলে LET ও কাস্টম ফাংশনে LAMBDA ব্যবহার করুন।", 0.00, 7.43),
        ("ডেটা ট্রান্সফর্মে MAP/BYROW, রানিং টোটালে SCAN/REDUCE,", 7.43, 13.45),
        ("এবং ভ্যালিডেশনে REGEXTEST, REGEXEXTRACT ও REGEXREPLACE অপরিহার্য।", 13.45, 21.48),
        ("LAMBDA ও Regex নোটস এবং শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 21.48, 30.960),
    ],
}

ADV_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Variables & Reusable Functions (Zero-VBA!):", "#82AAFF"),
    ("=LET(name1, val1, [name2, val2], calculation)", "#C3E88D"),
    ("=LAMBDA(param1, [param2], calc)  // Name Manager!", "#C3E88D"),
    ("// 2. LAMBDA Helper Engines (O(N) In-Memory):", "#7CE0F7"),
    ("=MAP(array, LAMBDA(x, x*1.18))   // Cell-by-Cell", "#7CE0F7"),
    ("=BYROW(array, LAMBDA(r, SUM(r))) // Row-by-Row", "#7CE0F7"),
    ("=SCAN(0, array, LAMBDA(a, v, a+v))   // Running Sum", "#C792EA"),
    ("=REDUCE(0, array, LAMBDA(a, v, a+v)) // Final Scalar", "#C792EA"),
    ("// 3. Native PCRE Regular Expressions (Excel 365):", "#F78C6C"),
    ("=REGEXTEST(text, pattern)       -> TRUE / FALSE", "#F78C6C"),
    ("=REGEXEXTRACT(text, pattern)    -> Extract Match", "#F78C6C"),
    ("=REGEXREPLACE(text, pattern, replacement)", "#FFD166"),
    ("  Ex Mobile: ^[6-9]\\d{9}$  |  Ex Digits: \\d+", "#8D9EC4"),
    ("  Ex Spaces: \\s+ -> \" \"   (Clean Multi-Spaces!)", "#8D9EC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Item / Metric", "Base Amt", "Bonus", "Output / Spill"],
    ["Item A", "1000", "200", "--"],
    ["Item B", "2000", "300", "--"],
    ["Item C", "3000", "500", "--"],
    ["LET / LAMBDA:", "--", "REDUCE Sum:", "--"],
    ["SCAN Running:", "--", "BYROW(B2:C4):", "--"],
    ["Mobile Input:", "9830012345", "REGEXTEST:", "--"],
    ["Code Input:", "INV-2026-845", "REGEXEXTRACT:", "--"],
    ["Dirty Text:", "Hi   Excel", "REGEXREPLACE:", "--"],
]


class ExcelLambdaRegexBengali(Scene):
    """4K Bengali Excel Part-8 tutorial with SYNTAX bar for LET, LAMBDA, Helper Engines & Native Regex."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "08_excel_lambda_regex_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Part 8 (LET, LAMBDA & Regex)",
            "LET, LAMBDA, MAP, BYROW, SCAN, REDUCE, REGEXTEST, REGEXEXTRACT & REGEXREPLACE",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Functional Array & Regex Sheet (Excel 365)",
            "Every formula shown with formal SYNTAX + Live In-Memory Demo",
            "LET/LAMBDA remove helper grids & VBA macros completely!",
            "Native Regex validates, extracts & cleans text at SIMD speed",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B5", formula="=LET(sub, 10*500, tax, sub*0.18, sub+tax)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=LET(name1, value1, ..., calculation)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            ADV_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.8, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "LET caches vars (1x calc)  |  SCAN = Running vs REDUCE = Final\nRegex: REGEXTEST (Bool) | EXTRACT (Token) | REPLACE (Clean)",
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

        # Right Panel: Functional & Regex Sheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.42, 1.38, 1.34, 1.44],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.4,
        )

        # === SEGMENT 1: LET & LAMBDA ===
        t0, t_end = ui["start_voice"]("seg_01_let_lambda")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 7.9)
        hl(1, "#C3E88D")
        set_syntax_bar(self, sbar, "=LET(name1, value1, ..., calculation)", "#C3E88D")

        ui["wait_until"](t0 + 19.4)
        update_excel_cell(self, cells, ("B", 5), "5900 (LET)", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.4)
        ui["set_mode_vars"]("sub = 10*500 = 5000  |  tax = 900  ->  Total = 5900!", "#C3E88D", "Variables avoid repeating subexpressions (faster & readable!)")

        ui["wait_until"](t0 + 29.5)
        hl(2, "#C3E88D")
        set_syntax_bar(self, sbar, "=LAMBDA(param1, [param2], calculation)", "#C3E88D")
        set_formula_bar(self, fbar, "B5", "=LAMBDA(q, p, q*p*1.18)(10, 500)", "#C3E88D")
        ui["set_trace"]("Save LAMBDA in Name Manager to create custom =ADDGST() without VBA!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: MAP & BYROW ===
        t0, t_end = ui["start_voice"]("seg_02_map_byrow")
        ui["set_status"]("LAMBDA Helper Engines: MAP() & BYROW()", "#7CE0F7")

        ui["wait_until"](t0 + 4.7)
        hl(4, "#7CE0F7")
        set_syntax_bar(self, sbar, "=MAP(array, LAMBDA(x, calculation))", "#7CE0F7")
        set_formula_bar(self, fbar, "D2", "=MAP(B2:B4, LAMBDA(x, x*1.18))", "#7CE0F7")
        b_box = make_range_box(cells, ("B", 2), ("B", 4), color="#7CE0F7")
        self.play(Create(b_box), run_time=0.4)

        ui["wait_until"](t0 + 13.5)
        update_excel_cell(self, cells, ("D", 2), "1180", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        update_excel_cell(self, cells, ("D", 3), "2360", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        update_excel_cell(self, cells, ("D", 4), "3540", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        ui["set_mode_vars"]("MAP transforms each element (+18% GST) dynamically!", "#7CE0F7", "1000->1180  |  2000->2360  |  3000->3540")

        ui["wait_until"](t0 + 25.1)
        self.play(FadeOut(b_box), run_time=0.25)
        bc_box = make_range_box(cells, ("B", 2), ("C", 4), color="#4ECDC4")
        self.play(Create(bc_box), run_time=0.35)
        hl(5, "#7CE0F7")
        set_syntax_bar(self, sbar, "=BYROW(array, LAMBDA(row, calculation))", "#7CE0F7")
        set_formula_bar(self, fbar, "D6", "=BYROW(B2:C4, LAMBDA(r, SUM(r)))", "#7CE0F7")
        update_excel_cell(self, cells, ("D", 6), "[1200;2300;3500]", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=6.2)
        ui["set_trace"]("BYROW spills row-wise sums [1200; 2300; 3500] in 1 formula!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 3: SCAN & REDUCE ===
        t0, t_end = ui["start_voice"]("seg_03_scan_reduce")
        ui["set_status"]("Linear O(N) Accumulators: SCAN() vs REDUCE()", "#C792EA")
        self.play(FadeOut(bc_box), run_time=0.3)

        ui["wait_until"](t0 + 4.5)
        hl(6, "#C792EA")
        set_syntax_bar(self, sbar, "=SCAN([initial_val], array, LAMBDA(acc, val, calc))", "#C792EA", font_size=7.6)
        set_formula_bar(self, fbar, "B6", "=SCAN(0, B2:B4, LAMBDA(a, v, a+v))", "#C792EA")
        b_box2 = make_range_box(cells, ("B", 2), ("B", 4), color="#C792EA")
        self.play(Create(b_box2), run_time=0.35)

        ui["wait_until"](t0 + 13.0)
        update_excel_cell(self, cells, ("B", 6), "[1000;3000;6000]", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=6.2)
        ui["set_mode_vars"]("SCAN preserves every progressive running balance step!", "#C792EA", "0+1000=1000 -> +2000=3000 -> +3000=6000 (Linear O(N)!)")

        ui["wait_until"](t0 + 22.6)
        hl(7, "#C792EA")
        set_syntax_bar(self, sbar, "=REDUCE([initial_val], array, LAMBDA(acc, val, calc))", "#C792EA", font_size=7.5)
        set_formula_bar(self, fbar, "D5", "=REDUCE(0, B2:B4, LAMBDA(a, v, a+v))", "#C792EA")
        update_excel_cell(self, cells, ("D", 5), "6000 (Final)", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.2)
        ui["set_trace"]("REDUCE folds entire array into 1 final result (6000)!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Native Regex Functions ===
        t0, t_end = ui["start_voice"]("seg_04_regex")
        ui["set_status"]("Native PCRE Regex: REGEXTEST, REGEXEXTRACT & REGEXREPLACE", "#F78C6C")
        self.play(FadeOut(b_box2), run_time=0.3)

        ui["wait_until"](t0 + 5.6)
        hl(9, "#F78C6C")
        set_syntax_bar(self, sbar, "=REGEXTEST(text, pattern, [case_sensitivity])", "#F78C6C", font_size=7.9)
        set_formula_bar(self, fbar, "D7", '=REGEXTEST(B7, "^[6-9]\\d{9}$")', "#F78C6C")
        mob_box = make_range_box(cells, ("B", 7), ("B", 7), color="#F78C6C")
        self.play(Create(mob_box), run_time=0.3)
        ui["wait_until"](t0 + 13.5)
        update_excel_cell(self, cells, ("D", 7), "TRUE", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("REGEXTEST validates 10-digit Indian mobile -> TRUE!", "#C3E88D", "Pattern ^[6-9]\\d{9}$ checks full string start-to-end")

        ui["wait_until"](t0 + 19.6)
        self.play(FadeOut(mob_box), run_time=0.2)
        code_box = make_range_box(cells, ("B", 8), ("B", 8), color="#F78C6C")
        self.play(Create(code_box), run_time=0.25)
        hl(10, "#F78C6C")
        set_syntax_bar(self, sbar, "=REGEXEXTRACT(text, pattern, [return_mode])", "#F78C6C", font_size=8.0)
        set_formula_bar(self, fbar, "D8", '=REGEXEXTRACT(B8, "\\d+")', "#F78C6C")
        update_excel_cell(self, cells, ("D", 8), "2026", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        ui["set_mode_vars"]("REGEXEXTRACT pulls numbers (\\d+) cleanly -> '2026'", "#7CE0F7", "Add return_mode=1 to extract all numeric tokens [2026, 845]")

        ui["wait_until"](t0 + 31.1)
        self.play(FadeOut(code_box), run_time=0.2)
        hl(11, "#FFD166")
        set_syntax_bar(self, sbar, "=REGEXREPLACE(text, pattern, replacement)", "#FFD166", font_size=8.2)
        set_formula_bar(self, fbar, "D9", '=REGEXREPLACE(B9, "\\s+", " ")', "#FFD166")
        update_excel_cell(self, cells, ("D", 9), "Hi Excel", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.6)
        ui["set_trace"]("REGEXREPLACE collapses multiple spaces/symbols instantly!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 8 Recap & LAMBDA + Regex Study Guide QR", "#7CE0F7")
        ui["set_mode_vars"]("LET / LAMBDA (Custom)  |  MAP / BYROW / SCAN / REDUCE", "#7CE0F7", "REGEXTEST / REGEXEXTRACT / REGEXREPLACE (Native PCRE)")

        ui["wait_until"](t0 + 21.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part8_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-8", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("LET, LAMBDA & Regex — Guide", font_size=13.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• LET() & LAMBDA() Zero-VBA Engines\n"
            "• MAP(), BYROW() Vector Transforms\n"
            "• SCAN() & REDUCE() O(N) Accumulators\n"
            "• REGEXTEST, EXTRACT & REPLACE",
            font="Consolas",
            font_size=7.7,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/004_003_custom-functions-with-lambda-and-helper-engines/0",
            font="Consolas",
            font_size=5.1,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study LAMBDA & Regex Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for LAMBDA & Regex workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "08_excel_lambda_regex_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelLambdaRegexBengali().render()
