"""Bengali Excel Tutorial Part 10 (4K): Information, Auditing & Error Diagnostics (ISNUMBER, ISTEXT, ISBLANK, ISERROR, ISNA, ERROR.TYPE, ISFORMULA, FORMULATEXT, ISREF, TYPE, CELL)."""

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
    "seg_01_type_checks",
    "seg_02_error_audit",
    "seg_03_formula_audit",
    "seg_04_type_cell_metadata",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_type_checks": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.95),
        ("আজ এক্সেল ফাংশনস Part 10: Information, Auditing ও Error Diagnostics!", 1.95, 8.98),
        ("ISNUMBER Syntax: =ISNUMBER(value)—সংখ্যায় TRUE দেয়।", 8.98, 15.68),
        ("A2 (500) -> ISNUMBER TRUE, B2 (Amit) -> ISTEXT TRUE,", 15.68, 24.05),
        ("C2 ফাঁকা -> ISBLANK TRUE (ফর্মুলার \"\" হলে FALSE)!", 24.05, 34.920),
    ],
    "seg_02_error_audit": [
        ("এবার এরর শনাক্ত করতে ISERROR, ISNA ও ERROR.TYPE।", 0.00, 6.03),
        ("ISERROR(value) যেকোনো এররে TRUE ফেরত দেয়।", 6.03, 14.70),
        ("ISNA কেবল #N/A-তে TRUE, কিন্তু #DIV/0!-এ FALSE দেয়!", 14.70, 21.40),
        ("ERROR.TYPE এরর কোড জানায়: #DIV/0! = 2, আর #N/A = 7!", 21.40, 34.800),
    ],
    "seg_03_formula_audit": [
        ("এখন ফর্মুলা অডিটিং: ISFORMULA, FORMULATEXT এবং ISREF।", 0.00, 5.62),
        ("ISFORMULA(A3) সেলে ফর্মুলা থাকলে TRUE দেয়।", 5.62, 15.33),
        ("FORMULATEXT(A3) আসল ফর্মুলা লেখাটি সরাসরি দেখায়, আর ISREF রেফারেন্স যাচাই করে!", 15.33, 30.432),
    ],
    "seg_04_type_cell_metadata": [
        ("ডেটা-টাইপ নম্বর ও মেটাডেটার জন্য TYPE এবং CELL ফাংশন।", 0.00, 5.30),
        ("TYPE Syntax: =TYPE(value)—Num=1, Text=2, Bool=4, Err=16!", 5.30, 17.25),
        ("CELL Syntax: =CELL(info_type, [reference])—", 17.25, 24.60),
        ("'address' দিলে $A$2 ও 'filename' দিলে পুরো পাথ পাওয়া যায়!", 24.60, 31.584),
    ],
    "seg_05_summary_qr": [
        ("Part 10 সারাংশ: ধরন যাচাইয়ে ISNUMBER, ISTEXT ও ISBLANK;", 0.00, 7.33),
        ("এরর নির্ণয়ে ISERROR/ISNA/ERROR.TYPE ও অডিটিংয়ে ISFORMULA/FORMULATEXT!", 7.33, 18.10),
        ("মেটাডেটায় TYPE ও CELL; নোটস ও শিটের জন্য QR স্ক্যান করুন!", 18.10, 32.928),
    ],
}

INFO_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Value & Blank Inspection (Returns TRUE/FALSE):", "#82AAFF"),
    ("=ISNUMBER(val) | =ISTEXT(val) | =ISBLANK(ref)", "#C3E88D"),
    ("  Note: Formula returning \"\" -> ISBLANK is FALSE!", "#8D9EC4"),
    ("// 2. Error Diagnostics & Error Code Mapping:", "#FF6B6B"),
    ("=ISERROR(val)  // Catches ALL (#N/A, #DIV/0!, #REF!)", "#FF6B6B"),
    ("=ISNA(val)     // Catches #N/A ONLY!", "#FFD166"),
    ("=ERROR.TYPE(err) // #DIV/0!=2 | #VALUE!=3 | #N/A=7", "#FFD166"),
    ("// 3. Formula & Reference Auditing:", "#7CE0F7"),
    ("=ISFORMULA(ref)   | =FORMULATEXT(ref) | =ISREF(val)", "#7CE0F7"),
    ("// 4. Type Codes & Workbook Metadata:", "#C792EA"),
    ("=TYPE(val)        // 1=Num, 2=Txt, 4=Bool, 16=Err", "#C792EA"),
    ("=CELL(info_type, [ref]) -> \"address\", \"filename\"", "#4ECDC4"),
    ("  Ex: =CELL(\"address\", A2) -> \"$A$2\"", "#4ECDC4"),
    ("  Great for Data Validation & Audit Dashboards!", "#8D9EC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Sample Val", "Amit (B2)", "Blank (C2)", "Error / Formula"],
    ["500", "Amit", "", "#N/A"],
    ["=A2*2 (900)", "Text Cell", "Formula \"\"", "#DIV/0!"],
    ["ISNUMBER(A2):", "--", "ISTEXT(B2):", "--"],
    ["ISBLANK(C2):", "--", "ISBLANK(C3):", "--"],
    ["ISERROR(D3):", "--", "ISNA(D2):", "--"],
    ["ERR.TYPE(D3/2):", "--", "ISFORMULA(A3):", "--"],
    ["FORMULATEXT:", "--", "ISREF(A2):", "--"],
    ["TYPE(A2/B2):", "--", "CELL addr(A2):", "--"],
]


class ExcelInformationAuditingBengali(Scene):
    """4K Bengali Excel Part-10 tutorial with SYNTAX bar for Information, Auditing & Error Diagnostic functions."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "10_excel_information_auditing_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Part 10 (Information & Auditing)",
            "ISNUMBER, ISTEXT, ISBLANK, ISERROR, ISNA, ERROR.TYPE, ISFORMULA, FORMULATEXT, TYPE & CELL",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Cell Type, Error Diagnostics & Audit Sheet",
            "Every formula shown with formal SYNTAX + Live Cell Audit",
            "IS-functions validate inputs safely before downstream math",
            "FORMULATEXT & ERROR.TYPE turn messy errors into clear audits",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B4", formula="=ISNUMBER(A2)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=ISNUMBER(value)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            INFO_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.7, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "ISBLANK(formula \"\") = FALSE  |  ISNA = #N/A vs ISERROR = All\nTYPE Codes: 1=Number, 2=Text, 4=Logical, 16=Error, 64=Array",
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

        # Right Panel: Inspection & Audit Sheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.46, 1.24, 1.44, 1.44],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.3,
        )

        # === SEGMENT 1: ISNUMBER, ISTEXT & ISBLANK ===
        t0, t_end = ui["start_voice"]("seg_01_type_checks")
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
        set_syntax_bar(self, sbar, "=ISNUMBER(val) | =ISTEXT(val) | =ISBLANK(ref)", "#C3E88D", font_size=8.0)
        abc_box = make_range_box(cells, ("A", 2), ("C", 2), color="#C3E88D")
        self.play(Create(abc_box), run_time=0.4)

        ui["wait_until"](t0 + 16.0)
        update_excel_cell(self, cells, ("B", 4), "TRUE", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("D", 4), "TRUE", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("A2 (500) -> ISNUMBER=TRUE  |  B2 ('Amit') -> ISTEXT=TRUE", "#C3E88D", "Excel Dates are stored as numbers -> ISNUMBER=TRUE for Dates!")

        ui["wait_until"](t0 + 24.5)
        set_formula_bar(self, fbar, "B5", "=ISBLANK(C2)  vs  =ISBLANK(C3)", "#C3E88D")
        update_excel_cell(self, cells, ("B", 5), "TRUE", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("D", 5), "FALSE", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.8)
        ui["set_trace"]('Trap: A cell with formula ="" is NOT empty -> ISBLANK returns FALSE!', "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 2: ISERROR, ISNA & ERROR.TYPE ===
        t0, t_end = ui["start_voice"]("seg_02_error_audit")
        ui["set_status"]("Error Diagnostics: ISERROR(), ISNA() & ERROR.TYPE()", "#FF6B6B")
        self.play(FadeOut(abc_box), run_time=0.25)
        err_box = make_range_box(cells, ("D", 2), ("D", 3), color="#FF6B6B")
        self.play(Create(err_box), run_time=0.35)

        ui["wait_until"](t0 + 6.1)
        hl(4, "#FF6B6B")
        set_syntax_bar(self, sbar, "=ISERROR(value)", "#FF6B6B")
        set_formula_bar(self, fbar, "B6", "=ISERROR(D3)", "#FF6B6B")
        update_excel_cell(self, cells, ("B", 6), "TRUE", text_color="#FF6B6B", fill_color="#2E1318", stroke_color="#FF6B6B", font_size=7.8)

        ui["wait_until"](t0 + 14.8)
        hl(5, "#FFD166")
        set_syntax_bar(self, sbar, "=ISNA(value)", "#FFD166")
        set_formula_bar(self, fbar, "D6", "=ISNA(D2)", "#FFD166")
        update_excel_cell(self, cells, ("D", 6), "TRUE (D3:F)", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.8)
        ui["set_mode_vars"]("ISNA detects #N/A specifically (returns FALSE on #DIV/0!)", "#FFD166", "ISERROR catches all 7 Excel errors (#N/A, #DIV/0!, #REF!, etc.)")

        ui["wait_until"](t0 + 21.5)
        hl(6, "#FFD166")
        set_syntax_bar(self, sbar, "=ERROR.TYPE(error_val)", "#FFD166")
        set_formula_bar(self, fbar, "B7", "=ERROR.TYPE(D3)  &  =ERROR.TYPE(D2)", "#FFD166")
        update_excel_cell(self, cells, ("B", 7), "2  |  7", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.8)
        ui["set_trace"]("ERROR.TYPE codes: #DIV/0! = 2  |  #VALUE! = 3  |  #N/A = 7", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Formula Auditing (ISFORMULA, FORMULATEXT, ISREF) ===
        t0, t_end = ui["start_voice"]("seg_03_formula_audit")
        ui["set_status"]("Formula Auditing: ISFORMULA(), FORMULATEXT() & ISREF()", "#7CE0F7")
        self.play(FadeOut(err_box), run_time=0.25)
        a3_box = make_range_box(cells, ("A", 3), ("A", 3), color="#7CE0F7")
        self.play(Create(a3_box), run_time=0.35)

        ui["wait_until"](t0 + 6.0)
        hl(8, "#7CE0F7")
        set_syntax_bar(self, sbar, "=ISFORMULA(ref) | =FORMULATEXT(ref) | =ISREF(val)", "#7CE0F7", font_size=7.8)
        set_formula_bar(self, fbar, "D7", "=ISFORMULA(A3)", "#7CE0F7")
        update_excel_cell(self, cells, ("D", 7), "TRUE", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)

        ui["wait_until"](t0 + 15.5)
        set_formula_bar(self, fbar, "B8", "=FORMULATEXT(A3)  |  =ISREF(A2)", "#7CE0F7")
        update_excel_cell(self, cells, ("B", 8), '"=A2*2"', text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        update_excel_cell(self, cells, ("D", 8), "TRUE", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_mode_vars"]("FORMULATEXT prints exact formula string ('=A2*2') in cell!", "#7CE0F7", "ISREF(A2) confirms valid cell reference; fails on plain strings")
        ui["wait_until"](t_end)

        # === SEGMENT 4: TYPE & CELL Metadata ===
        t0, t_end = ui["start_voice"]("seg_04_type_cell_metadata")
        ui["set_status"]("Type Codes & Workbook Metadata: TYPE() & CELL()", "#C792EA")
        self.play(FadeOut(a3_box), run_time=0.25)

        ui["wait_until"](t0 + 5.3)
        hl(10, "#C792EA")
        set_syntax_bar(self, sbar, "=TYPE(value)", "#C792EA")
        set_formula_bar(self, fbar, "B9", "=TYPE(A2)  &  =TYPE(B2)", "#C792EA")
        update_excel_cell(self, cells, ("B", 9), "1  |  2", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.8)
        ui["set_mode_vars"]("TYPE: 1=Number, 2=Text, 4=Logical, 16=Error, 64=Array", "#C792EA", "Helpful before passing inputs to math or text engines")

        ui["wait_until"](t0 + 17.3)
        hl(11, "#4ECDC4")
        set_syntax_bar(self, sbar, "=CELL(info_type, [reference])", "#4ECDC4")
        set_formula_bar(self, fbar, "D9", '=CELL("address", A2)', "#4ECDC4")
        update_excel_cell(self, cells, ("D", 9), "$A$2", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.8)
        ui["set_trace"]('CELL("filename") gives full workbook path + active sheet name!', "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 10 Recap & Information Functions Guide QR", "#7CE0F7")
        ui["set_mode_vars"]("ISNUMBER, ISTEXT, ISBLANK | ISERROR, ISNA, ERROR.TYPE", "#7CE0F7", "ISFORMULA, FORMULATEXT, ISREF, TYPE & CELL Metadata")

        ui["wait_until"](t0 + 18.1)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part10_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-10", font="Consolas", font_size=8.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Information & Auditing — Guide", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• ISNUMBER, ISTEXT, ISBLANK Checks\n"
            "• ISERROR, ISNA & ERROR.TYPE()\n"
            "• ISFORMULA, FORMULATEXT & ISREF\n"
            "• TYPE() Codes & CELL() Metadata",
            font="Consolas",
            font_size=7.7,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/009_001_information-and-cell-inspection-functions/0",
            font="Consolas",
            font_size=5.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Information & Auditing Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Information & Audit sheets!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "10_excel_information_auditing_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelInformationAuditingBengali().render()