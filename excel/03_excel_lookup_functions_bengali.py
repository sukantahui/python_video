"""Bengali Excel Tutorial Part 3 (4K): VLOOKUP (0 vs 1), HLOOKUP, INDEX+MATCH & XLOOKUP."""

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
    "seg_01_vlookup_exact",
    "seg_02_approx_hlookup",
    "seg_03_index_match",
    "seg_04_xlookup",
    "seg_05_errors_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_vlookup_exact": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.00),
        ("আজ এক্সেল ফাংশনস Part 3—Lookup Mastery!", 2.00, 5.79),
        ("বড় টেবিল থেকে ডেটা খুঁজতে প্রথমেই VLOOKUP।", 5.79, 9.11),
        ("৪টি অংশ: lookup_value, table_array, col_index, ও exact 0।", 9.11, 16.90),
        ("=VLOOKUP(\"E103\", $A$2:$D$5, 4, 0) দিলে", 16.90, 26.24),
        ("প্রথম কলামে E103 খুঁজে 4th কলাম থেকে দেবে 38000!", 26.24, 32.63),
        ("সব সময় table_array F4 দিয়ে $ লক রাখুন।", 32.63, 36.288),
    ],
    "seg_02_approx_hlookup": [
        ("এবার Exact Match 0 বনাম Approximate Match 1 এবং HLOOKUP বুঝে নিই।", 0.00, 6.58),
        ("EmpID বা নামের জন্য সব সময় 0 বা FALSE ব্যবহার করুন।", 6.58, 12.40),
        ("Tax Slab বা Grade ascending থাকলে 1/TRUE কাছাকাছি স্ল্যাব নেবে।", 12.40, 20.15),
        ("টেবিল হরাইজন্টাল হলে রো বরাবর খুঁজতে ব্যবহার হয় HLOOKUP,", 20.15, 28.11),
        ("যেখানে col_index-এর বদলে row_index_num দেওয়া হয়।", 28.11, 32.232),
    ],
    "seg_03_index_match": [
        ("VLOOKUP-এর দুটি সীমাবদ্ধতা—বাঁদিকে খুঁজতে পারে না,", 0.00, 5.18),
        ("আর মাঝে কলাম যোগ করলে col_index ভেঙে যায়!", 5.18, 8.59),
        ("এর শক্তিশালী সমাধান হলো INDEX + MATCH।", 8.59, 12.70),
        ("=MATCH(\"Riya\", B2:B5, 0) দিলে রো নম্বর দেবে: position 2।", 12.70, 21.15),
        ("=INDEX(A2:A5, 2) লিখলে বাঁদিকের EmpID থেকেই দেবে E102!", 21.15, 30.47),
        ("কলাম ইনসার্ট করলেও এই ফর্মুলা ভাঙে না।", 30.47, 33.912),
    ],
    "seg_04_xlookup": [
        ("Excel 365-এ সবচেয়ে আধুনিক সমাধান হলো XLOOKUP!", 0.00, 5.20),
        ("এখানে পুরো টেবিল বা column number গুনতে হয় না।", 5.20, 8.95),
        ("=XLOOKUP(\"Neha\", B2:B5, D2:D5, \"Not Found\") লিখুন!", 8.95, 17.22),
        ("XLOOKUP ডিফল্টে Exact Match ও বাঁদিকেও খোঁজে,", 17.22, 22.93),
        ("৪র্থ আর্গুমেন্টে নিজেই Not Found দেখায়—IFERROR লাগে না!", 22.93, 28.07),
        ("Neha-র বেতন সরাসরি 60000 চলে আসবে!", 28.07, 31.296),
    ],
    "seg_05_errors_qr": [
        ("শেষে ৩টি কমন Lookup এরর মনে রাখুন—", 0.00, 3.93),
        ("#N/A মানে মান পাওয়া যায়নি বা অতিরিক্ত স্পেস;", 3.93, 7.88),
        ("#REF! মানে col_index টেবিলের বাইরে;", 7.88, 11.47),
        ("আর #VALUE! মানে index 0 বা ভুল।", 11.47, 14.55),
        ("পূর্ণ Lookup নোট ও কুইজের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 14.55, 25.704),
    ],
}

LOOKUP_REF_LINES: list[tuple[str, str]] = [
    ("// 1. VLOOKUP (Vertical, Left->Right Only):", "#82AAFF"),
    ("=VLOOKUP(\"E103\", $A$2:$D$5, 4, 0)   -> 38000", "#C3E88D"),
    ("  val='E103' | tbl=$A$2:$D$5 (F4) | col=4 | 0=Exact", "#8D9EC4"),
    ("  Match Mode: 0/FALSE = Exact  |  1/TRUE = Approx Slab", "#FFD166"),
    ("", "#E2E8F0"),
    ("// 2. HLOOKUP (Horizontal Rows):", "#4ECDC4"),
    ("=HLOOKUP(\"Q2\", $A$1:$D$3, 2, 0)    -> Row-wise lookup", "#4ECDC4"),
    ("", "#E2E8F0"),
    ("// 3. INDEX + MATCH (Works Left, Safe on Col Insert):", "#C792EA"),
    ("=MATCH(\"Riya\", B2:B5, 0)            -> 2 (Row pos)", "#7CE0F7"),
    ("=INDEX(A2:A5, MATCH(\"Riya\",B2:B5,0))-> \"E102\" (Left!)", "#C792EA"),
    ("", "#E2E8F0"),
    ("// 4. XLOOKUP (Excel 365 Modern Upgrade):", "#FFD166"),
    ("=XLOOKUP(\"Neha\", B2:B5, D2:D5, \"Not Found\") -> 60000", "#C3E88D"),
    ("", "#E2E8F0"),
    ("// Errors: #N/A (Missing) | #REF! (Bad Col) | #VALUE!", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["EmpID", "Name", "Dept", "Salary"],
    ["E101", "Amit", "IT", "45000"],
    ["E102", "Riya", "Sales", "52000"],
    ["E103", "Suman", "HR", "38000"],
    ["E104", "Neha", "IT", "60000"],
    ["", "", "", ""],
    ["VLOOKUP(E103):", "--", "HLOOKUP:", "Row idx"],
    ["INDEX+MATCH:", "--", "XLOOKUP:", "--"],
    ["Errors:", "#N/A", "#REF!", "#VALUE!"],
]


class ExcelLookupFunctionsBengali(Scene):
    """4K Bengali Excel Part-3 tutorial covering VLOOKUP, HLOOKUP, INDEX+MATCH & XLOOKUP."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "03_excel_lookup_functions_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Functions Part 3 (Lookup Mastery)",
            "VLOOKUP (0 vs 1), HLOOKUP, INDEX + MATCH & XLOOKUP",
            "Live Formula Bar (fx) & Lookup Syntax",
            "Employee Directory & Lookup Trace (Sheet1)",
            "VLOOKUP searches Column 1 of table_array (Left -> Right)",
            "Always lock table_array ($A$2:$D$5) with F4 key!",
            "0 / FALSE = Exact Match   |   1 / TRUE = Sorted Approx",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel
        fbar = make_excel_formula_bar(
            LEFT_X, 1.93, width=5.88, height=0.44, cell_ref="B7", formula='=VLOOKUP("E103", $A$2:$D$5, 4, 0)'
        )
        code_mobs, code_ys = make_aligned_code_block(
            LOOKUP_REF_LINES, LEFT_X, 1.46, row_step=0.205, font_size=7.3, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "VLOOKUP: Right-only  |  INDEX+MATCH: Any direction!\nXLOOKUP (365): Exact default + built-in Not Found",
            font="Consolas",
            font_size=8.2,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.26,
            )

        # Right Panel: Employee Table Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.48, 1.32, 1.48, 1.24],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=8.2,
        )

        # Segment 2 Comparison Overlay Card (Exact 0 vs Approx 1 + HLOOKUP)
        approx_card = RoundedRectangle(
            width=5.96, height=2.24, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.97, stroke_color="#4ECDC4", stroke_width=1.7
        ).move_to(np.array([RIGHT_X, 0.56, 0.0])).set_z_index(9)
        approx_hdr = Text("Exact (0) vs Approx (1) & HLOOKUP", font="Consolas", font_size=11.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X, 1.40, 0.0])
        ).set_z_index(10)
        approx_body = Text(
            "• Exact (0 / FALSE): Use for IDs, Names, Codes\n"
            "• Approx (1 / TRUE): Sorted Ascending Tax/Grade Slab\n"
            "   [0->0%, 50->10%, 80->20%] -> 72 maps to 10%\n"
            "• HLOOKUP: Horizontal Table -> Searches Top Row 1,\n"
            "   returns value by row_index_num (downwards)",
            font="Consolas",
            font_size=8.2,
            color="#EAEAF2",
            line_spacing=1.28,
        ).move_to(np.array([RIGHT_X, 0.36, 0.0])).set_z_index(10)
        approx_grp = VGroup(approx_card, approx_hdr, approx_body)

        # === SEGMENT 1: VLOOKUP Exact Match ===
        t0, t_end = ui["start_voice"]("seg_01_vlookup_exact")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        tbl_box = make_range_box(cells, ("A", 2), ("D", 5), color="#58C4DD")
        self.play(Create(tbl_box), run_time=0.5)

        ui["wait_until"](t0 + 16.9)
        hl(1, "#C3E88D")
        row4_box = make_range_box(cells, ("A", 4), ("D", 4), color="#FFD166")
        self.play(Create(row4_box), run_time=0.45)
        ui["set_mode_vars"]("Found 'E103' in Col 1 -> Move right to Col 4 (Salary)!", "#FFD166", "VLOOKUP('E103', $A$2:$D$5, 4, 0) = 38000")

        ui["wait_until"](t0 + 28.5)
        update_excel_cell(self, cells, ("B", 7), "38000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D")
        ui["set_trace"]("Tip: Always lock table_array ($A$2:$D$5) with F4!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Exact (0) vs Approx (1) & HLOOKUP ===
        t0, t_end = ui["start_voice"]("seg_02_approx_hlookup")
        ui["set_status"]("Exact (0) vs Approx (1) Slab Lookup & HLOOKUP", "#4ECDC4")
        self.play(FadeOut(VGroup(tbl_box, row4_box)), FadeIn(approx_grp), run_time=0.55)
        hl(3, "#FFD166")
        ui["set_mode_vars"]("IDs & Codes MUST use 0 (FALSE) for Exact Match!", "#FFD166", "1 (TRUE) requires sorted ascending brackets (Tax/Grades)")
        ui["wait_until"](t0 + 20.1)
        hl(6, "#4ECDC4")
        set_formula_bar(self, fbar, "D7", '=HLOOKUP("Q2", $A$1:$D$3, 2, 0)', "#4ECDC4")
        ui["set_trace"]("HLOOKUP = Horizontal Lookup using row_index_num!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 3: INDEX + MATCH ===
        t0, t_end = ui["start_voice"]("seg_03_index_match")
        ui["set_status"]("INDEX + MATCH: Left Lookup & Insert-Safe Columns!", "#C792EA")
        self.play(FadeOut(approx_grp), run_time=0.45)
        hl(8, "#C792EA")
        ui["set_mode_vars"]("VLOOKUP Limit: Cannot look LEFT of lookup column!", "#FF6B6B", "Goal: Find EmpID (Col A) using Name 'Riya' (Col B)")

        ui["wait_until"](t0 + 12.7)
        hl(9, "#7CE0F7")
        set_formula_bar(self, fbar, "B8", '=MATCH("Riya", B2:B5, 0)', "#7CE0F7")
        col_b_box = make_range_box(cells, ("B", 2), ("B", 5), color="#7CE0F7")
        self.play(Create(col_b_box), run_time=0.45)
        ui["set_mode_vars"]("MATCH('Riya', B2:B5, 0) returns row position = 2", "#7CE0F7", "Riya is at the 2nd row inside B2:B5!")

        ui["wait_until"](t0 + 21.2)
        hl(10, "#C792EA")
        set_formula_bar(self, fbar, "B8", '=INDEX(A2:A5, MATCH("Riya", B2:B5, 0))', "#C792EA")
        col_a_box = make_range_box(cells, ("A", 2), ("A", 5), color="#C792EA")
        self.play(Create(col_a_box), run_time=0.45)
        update_excel_cell(self, cells, ("B", 8), "E102", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA")
        ui["set_trace"]("INDEX(A2:A5, 2) -> 'E102' (Left lookup works cleanly!)", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 4: XLOOKUP (Excel 365) ===
        t0, t_end = ui["start_voice"]("seg_04_xlookup")
        ui["set_status"]("XLOOKUP (Excel 365): Modern All-in-One Replacement", "#FFD166")
        self.play(FadeOut(VGroup(col_b_box, col_a_box)), run_time=0.35)
        hl(13, "#FFD166")
        set_formula_bar(self, fbar, "D8", '=XLOOKUP("Neha", B2:B5, D2:D5, "Not Found")', "#FFD166")
        ui["set_mode_vars"]("XLOOKUP separates lookup_array & return_array!", "#FFD166", "Default = Exact Match  |  Built-in 'Not Found' fallback")

        ui["wait_until"](t0 + 17.2)
        row5_box = make_range_box(cells, ("B", 5), ("D", 5), color="#C3E88D")
        self.play(Create(row5_box), run_time=0.45)
        ui["wait_until"](t0 + 27.0)
        update_excel_cell(self, cells, ("D", 8), "60000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D")
        ui["set_trace"]("XLOOKUP replaces VLOOKUP, HLOOKUP, INDEX+MATCH & IFERROR!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Common Lookup Errors & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_errors_qr")
        ui["set_status"]("Troubleshooting #N/A, #REF!, #VALUE! + Website QR", "#FF6B6B")
        self.play(FadeOut(row5_box), run_time=0.30)
        hl(15, "#FF6B6B")
        err_box = make_range_box(cells, ("A", 9), ("D", 9), color="#FF6B6B")
        self.play(Create(err_box), run_time=0.4)
        ui["set_mode_vars"]("#N/A: Missing  |  #REF!: Bad col  |  #VALUE!: Index<1", "#FF6B6B", "Trim extra spaces and match data types (Text vs Number)")

        ui["wait_until"](t0 + 14.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part3_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-3", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel Lookup Mastery — Study Guide", font_size=13.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• VLOOKUP(val, $tbl, col, 0) Exact Match\n"
            "• HLOOKUP: Horizontal Row-wise Lookup\n"
            "• INDEX + MATCH: Left Lookup & Insert-Safe\n"
            "• XLOOKUP (365) + #N/A / #REF! Debugging",
            font="Consolas",
            font_size=8.0,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_005_lookup-functions-vlookup-hlookup-index-match-and-xlookup/2",
            font="Consolas",
            font_size=5.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, err_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Download Lookup Practice Sheets & Quiz Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for full Lookup guide & quiz!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "03_excel_lookup_functions_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelLookupFunctionsBengali().render()
