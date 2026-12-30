"""Bengali Excel Tutorial Part 2 (4K): IF, AND/OR, IFS, IFERROR, SUMIF/SUMIFS & COUNTIF/COUNTIFS."""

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
    "seg_01_if_and_or",
    "seg_02_ifs_branching",
    "seg_03_iferror",
    "seg_04_sumif_countif",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_if_and_or": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.00),
        ("আজ এক্সেল ফাংশনস Part 2: Logical ও Conditional ফাংশন।", 2.00, 7.78),
        ("IF-এর ৩টি অংশ: condition, value_if_true, value_if_false।", 7.78, 14.93),
        ("=IF(C2>=40, \"Pass\", \"Fail\") -> Amit 85 (Pass), Suman 34 (Fail)!", 14.93, 26.90),
        ("AND দিয়ে দুই শর্ত চেক: Score>=40 এবং Attend>=75।", 26.90, 37.50),
        ("Neha 91 পেলেও Attend 65 বলে Short%; OR দিলে ১টি সত্যই যথেষ্ট!", 37.50, 46.032),
    ],
    "seg_02_ifs_branching": [
        ("একাধিক গ্রেডে Nested IF পড়া খুব কঠিন।", 0.00, 6.28),
        ("আধুনিক সমাধান IFS—অতিরিক্ত parentheses ছাড়াই শর্ত ও ফল!", 6.28, 14.76),
        ("=IFS(C2>=80,\"Grade A\", C2>=60,\"Grade B\", C2>=40,\"Pass\", TRUE,\"Fail\")", 14.76, 27.61),
        ("প্রথম মিল পাওয়া শর্তই দেবে: 85 -> Grade A, 62 -> Grade B!", 27.61, 37.440),
    ],
    "seg_03_iferror": [
        ("0 দিয়ে ভাগ করলে #DIV/0! বা Lookup ব্যর্থ হলে #N/A পুরো শিট নষ্ট করে।", 0.00, 8.81),
        ("সমাধান: =IFERROR(value, fallback_text)!", 8.81, 15.74),
        ("ভুল না থাকলে আসল ফল, এরর এলে পরিষ্কার মেসেজ বা 0 দেখাবে।", 15.74, 27.048),
    ],
    "seg_04_sumif_countif": [
        ("এবার Conditional গণনা: COUNTIF ও SUMIF!", 0.00, 4.50),
        ("=COUNTIF(B2:B6, \"IT\") -> B কলামে মোট IT ছাত্র = 2।", 4.50, 13.65),
        ("=SUMIF(B2:B6, \"Sales\", C2:C6) -> Sales-এর মোট Score = 136।", 13.65, 24.60),
        ("COUNTIFS ও SUMIFS-এ সাবধান—sum_range সবার প্রথমে বসে!", 24.60, 33.12),
        ("=SUMIFS(C2:C6, B2:B6,\"IT\", D2:D6,\">=75\") -> Amit=85, COUNTIFS=1!", 33.12, 42.648),
    ],
    "seg_05_summary_qr": [
        ("Part 2 সারাংশ: IF (একক শর্ত), AND (সব সত্য), OR (যেকোনো ১টি),", 0.00, 9.45),
        ("বহু শর্তে IFS, এরর আটকাতে IFERROR, আর SUMIF/SUMIFS/COUNTIF/COUNTIFS।", 9.45, 18.02),
        ("ড্যাশবোর্ড আর গ্রেডশিটে এগুলোই সবচেয়ে বেশি লাগে।", 18.02, 24.10),
        ("প্র্যাকটিস শিট ও কুইজের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 24.10, 35.760),
    ],
}

LOGIC_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Single & Compound Logic:", "#82AAFF"),
    ("=IF(C2>=40, \"Pass\", \"Fail\")       // Single Condition", "#C3E88D"),
    ("=IF(AND(C5>=40, D5>=75),\"Pass\",\"Short%\") // ALL True", "#FFD166"),
    ("=OR(C2>=90, D2>=95)               // ANY 1 True", "#7CE0F7"),
    ("", "#E2E8F0"),
    ("// 2. Multi-Branching (No Nested IF!):", "#C792EA"),
    ("=IFS(C2>=80,\"Grade A\", C2>=60,\"Grade B\",", "#C792EA"),
    ("     C2>=40,\"Pass\", TRUE,\"Fail\")  // Top->Bottom", "#C792EA"),
    ("", "#E2E8F0"),
    ("// 3. Error Guard:", "#FF6B6B"),
    ("=IFERROR(C2/D7, \"Check Input\")    // Catches #DIV/0!", "#FF6B6B"),
    ("", "#E2E8F0"),
    ("// 4. Conditional Count & Sum (NOTE SUMIFS order!):", "#4ECDC4"),
    ("=COUNTIF(B2:B6, \"IT\")             // -> 2", "#7CE0F7"),
    ("=SUMIF(B2:B6, \"Sales\", C2:C6)     // -> 136", "#C3E88D"),
    ("=SUMIFS(C2:C6, B2:B6,\"IT\", D2:D6,\">=75\") // sum FIRST!", "#FFD166"),
]

SHEET_ROWS: list[list[str]] = [
    ["Name", "Dept", "Score", "Att%", "Result"],
    ["Amit", "IT", "85", "90", "--"],
    ["Riya", "Sales", "62", "82", "--"],
    ["Suman", "IT", "34", "70", "--"],
    ["Neha", "HR", "91", "65", "--"],
    ["Raj", "Sales", "74", "88", "--"],
    ["COUNTIF(IT):", "--", "SUMIF(Sales):", "--", ""],
    ["COUNTIFS:", "--", "SUMIFS(IT):", "--", ""],
    ["Raw (=C2/0):", "--", "IFERROR Safe:", "--", ""],
]


class ExcelLogicalConditionalBengali(Scene):
    """4K Bengali Excel Part-2 tutorial covering IF, AND/OR, IFS, IFERROR, SUMIFS & COUNTIFS."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "02_excel_logical_conditional_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Functions Part 2 (Logic & Criteria)",
            "IF, AND / OR, IFS, IFERROR, SUMIF / SUMIFS & COUNTIF / COUNTIFS",
            "Live Formula Bar (fx) & Logical Syntax",
            "Department Marks & Attendance Sheet (Sheet1)",
            "IF(condition, true_val, false_val) -> 3 Arguments",
            "AND = ALL must be True  |  OR = ANY ONE True",
            "SUMIF sums LAST; SUMIFS sums FIRST (Watch arg order!)",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel
        fbar = make_excel_formula_bar(
            LEFT_X, 1.93, width=5.88, height=0.44, cell_ref="E2", formula='=IF(C2>=40, "Pass", "Fail")'
        )
        code_mobs, code_ys = make_aligned_code_block(
            LOGIC_REF_LINES, LEFT_X, 1.46, row_step=0.205, font_size=7.2, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "SUMIF(crit_rng, crit, sum_rng) vs SUMIFS(sum_rng, ...)\nAlways put TRUE fallback at the bottom of IFS()!",
            font="Consolas",
            font_size=8.1,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.26,
            )

        # Right Panel: 5-column Worksheet Grid (A..E, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D", "E"],
            col_widths=[1.34, 0.88, 1.38, 0.86, 1.06],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.6,
        )

        # === SEGMENT 1: IF, AND & OR ===
        t0, t_end = ui["start_voice"]("seg_01_if_and_or")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 14.9)
        hl(1, "#C3E88D")
        update_excel_cell(self, cells, ("E", 2), "Pass", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("E", 4), "Fail", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.8)
        ui["set_mode_vars"]("IF(C2>=40): Amit 85 -> Pass  |  Suman 34 -> Fail", "#C3E88D", "Single test evaluates True branch vs False branch")

        ui["wait_until"](t0 + 26.9)
        hl(2, "#FFD166")
        set_formula_bar(self, fbar, "E5", '=IF(AND(C5>=40,D5>=75),"Pass","Short%")', "#FFD166")
        neha_box = make_range_box(cells, ("C", 5), ("D", 5), color="#FFD166")
        self.play(Create(neha_box), run_time=0.4)
        update_excel_cell(self, cells, ("E", 5), "Short%", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.8)
        ui["set_trace"]("AND(91>=40, 65>=75) = FALSE -> Short%! (OR would pass!)", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 2: IFS Multi-Branching ===
        t0, t_end = ui["start_voice"]("seg_02_ifs_branching")
        ui["set_status"]("Multi-Grade Branching with Modern IFS() Function", "#C792EA")
        self.play(FadeOut(neha_box), run_time=0.3)
        ui["wait_until"](t0 + 6.3)
        hl(6, "#C792EA")
        set_formula_bar(self, fbar, "E2", '=IFS(C2>=80,"Grade A",C2>=60,"Grade B",...)', "#C792EA")
        ui["set_mode_vars"]("IFS replaces ugly Nested IFs cleanly without extra ()", "#C792EA", "Evaluates top-to-bottom -> First match wins!")

        ui["wait_until"](t0 + 27.6)
        update_excel_cell(self, cells, ("E", 2), "Grade A", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("E", 3), "Grade B", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        update_excel_cell(self, cells, ("E", 4), "Fail", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.6)
        update_excel_cell(self, cells, ("E", 5), "Grade A", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.6)
        update_excel_cell(self, cells, ("E", 6), "Grade B", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        ui["set_trace"]("Always end IFS() with TRUE as default fallback!", "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 3: IFERROR ===
        t0, t_end = ui["start_voice"]("seg_03_iferror")
        ui["set_status"]("Handling #DIV/0! & #N/A Safely with IFERROR()", "#FF6B6B")
        hl(10, "#FF6B6B")
        set_formula_bar(self, fbar, "B9", "=C2/0   ->   #DIV/0!", "#FF6B6B")
        update_excel_cell(self, cells, ("B", 9), "#DIV/0!", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.8)
        ui["wait_until"](t0 + 8.8)
        set_formula_bar(self, fbar, "D9", '=IFERROR(C2/0, "Check")', "#C3E88D")
        update_excel_cell(self, cells, ("D", 9), "Check", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("IFERROR(expr, fallback) stops formula cascade errors!", "#C3E88D", "Returns real value if valid, or fallback ('Check'/0) on error")
        ui["wait_until"](t_end)

        # === SEGMENT 4: COUNTIF / SUMIF / COUNTIFS / SUMIFS ===
        t0, t_end = ui["start_voice"]("seg_04_sumif_countif")
        ui["set_status"]("Criteria Counting & Summing: COUNTIF, SUMIF & SUMIFS", "#4ECDC4")
        dept_box = make_range_box(cells, ("B", 2), ("B", 6), color="#7CE0F7")
        self.play(Create(dept_box), run_time=0.4)

        ui["wait_until"](t0 + 4.5)
        hl(13, "#7CE0F7")
        set_formula_bar(self, fbar, "B7", '=COUNTIF(B2:B6, "IT")', "#7CE0F7")
        update_excel_cell(self, cells, ("B", 7), "2", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=8.2)

        ui["wait_until"](t0 + 13.6)
        hl(14, "#C3E88D")
        set_formula_bar(self, fbar, "D7", '=SUMIF(B2:B6, "Sales", C2:C6)', "#C3E88D")
        update_excel_cell(self, cells, ("D", 7), "136", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=8.2)
        ui["set_mode_vars"]("Sales: Riya 62 + Raj 74 = 136  |  sum_range LAST", "#C3E88D", "COUNTIF('IT') = 2 (Amit & Suman)")

        ui["wait_until"](t0 + 24.6)
        hl(15, "#FFD166")
        set_formula_bar(self, fbar, "D8", '=SUMIFS(C2:C6,B2:B6,"IT",D2:D6,">=75")', "#FFD166")
        update_excel_cell(self, cells, ("B", 8), "1", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=8.2)
        update_excel_cell(self, cells, ("D", 8), "85", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=8.2)
        ui["set_mode_vars"]("CRITICAL: SUMIFS puts sum_range FIRST (C2:C6)!", "#FFD166", "IT & Attend>=75 -> Only Amit qualifies (85, Count=1)!")
        ui["set_trace"]("Suman (IT, 70%) fails >=75% -> excluded from SUMIFS!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Card ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 2 Recap & Website Notes + Practice Quiz QR", "#7CE0F7")

        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part2_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-2", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel Logic & Criteria — Study Guide", font_size=13.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• IF / AND / OR & Multi-Condition IFS()\n"
            "• IFERROR() prevents #DIV/0! & #N/A leaks\n"
            "• COUNTIF & SUMIF (sum_range LAST)\n"
            "• COUNTIFS & SUMIFS (sum_range FIRST!)",
            font="Consolas",
            font_size=8.0,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_003_conditional-logic-with-if-and-related-functions/1",
            font="Consolas",
            font_size=6.0,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        ui["wait_until"](t0 + 18.0)
        self.play(
            FadeOut(VGroup(sheet_grp, dept_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Download Logic & SUMIFS Guide Online", font_size=14, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for IF/SUMIFS workbook & quiz!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "02_excel_logical_conditional_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelLogicalConditionalBengali().render()
