"""Bengali Excel Tutorial (4K): Data Validation, Dependent Dropdowns (INDIRECT/FILTER), Custom Formulas (No Duplicates, Budget Cap), Alerts, Cleaning, Auditing & Sheet Protection."""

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
)

SEGMENT_IDS = [
    "seg_01_rules_dropdowns",
    "seg_02_dependent_dropdown",
    "seg_03_custom_formulas",
    "seg_04_alerts_auditing",
    "seg_05_sheet_protection_qr",
]

SEGMENT_CUES = {
    "seg_01_rules_dropdowns": [
        ("Coder & AccoTax-এ স্বাগতম! আজকের বিষয়: Data Validation, Cleaning ও Protection.", 0.00, 8.08),
        ("Alt + A + V + V -> Whole (1-50), Text Length (=10) ও Dynamic List (=Dept#)!", 8.08, 31.656),
    ],
    "seg_02_dependent_dropdown": [
        ("Dependent Dropdown: B2-তে Category (Laptop/Phone) নির্বাচন করুন!", 0.00, 13.73),
        ("C2 List = INDIRECT(B2) -> কেবল MacBook/ThinkPad! স্পেসে SUBSTITUTE বা FILTER#", 13.73, 33.504),
    ],
    "seg_03_custom_formulas": [
        ("Custom Rule (No Duplicates): =COUNTIF($A$2:$A$7, A2)=1 -> E102 দুবার লিখলে ব্লক!", 0.00, 23.30),
        ("Budget Cap: =SUM($D$2:$D$7)<=50000 -> 45,000+10,000=55,000 হওয়ায় এন্ট্রি ব্লক!", 23.30, 38.280),
    ],
    "seg_04_alerts_auditing": [
        ("Error Alerts: Stop / Warning / Info; পুরনো ভুল ধরতে Circle Invalid Data!", 0.00, 17.32),
        ("Cleaning: TRIM() ও CLEAN(); Auditing: Trace Precedents, Dependents & Evaluate!", 17.32, 34.776),
    ],
    "seg_05_sheet_protection_qr": [
        ("Protection Step 1: সব সেল ডিফল্ট Locked — আগে Input সেল Ctrl+1 দিয়ে Unlock করুন!", 0.00, 19.18),
        ("Formula Locked+Hidden রেখে Protect Sheet/Workbook ও Document Inspector দিন!", 19.18, 36.50),
        ("সম্পূর্ণ নোটস ও প্র্যাকটিস শিট পেতে QR স্ক্যান বা codernaccotax.co.in দেখুন!", 36.50, 41.712),
    ],
}

VAL_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Data Validation Rules (Alt+A+V+V):", "#82AAFF"),
    ("Whole: 1..50 | Length: 10 | List: =DeptList#", "#C3E88D"),
    ("// 2. Dependent (Cascading) Dropdowns:", "#7CE0F7"),
    ("Classic: =INDIRECT(B2)  [Match Named Ranges!]", "#7CE0F7"),
    ("Space  : =INDIRECT(SUBSTITUTE(B2,\" \",\"_\"))", "#4ECDC4"),
    ("365 Spill: =FILTER(Items, Cat=B2) -> =F2#", "#82AAFF"),
    ("// 3. Custom Formula Validation Rules:", "#FFD166"),
    ("No Dup : =COUNTIF($A$2:$A$7, A2)=1", "#FFD166"),
    ("Max Cap: =SUM($D$2:$D$7)<=50000", "#FF6B6B"),
    ("// 4. Alerts, Cleaning & Formula Auditing:", "#C792EA"),
    ("Stop/Warn/Info | Circle Invalid | TRIM/CLEAN", "#C792EA"),
    ("Formulas -> Trace Precedents / Evaluate", "#C3E88D"),
    ("// 5. 2-Step Protection & Privacy Clean:", "#F78C6C"),
    ("1) Unlock Inputs (Ctrl+1) 2) Protect Sheet+Bk", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["EmpID", "Category", "Model", "Budget", "Status"],
    ["E101", "Laptop", "MacBook", "15000", "Valid OK"],
    ["E102", "Phone", "iPhone", "12000", "Valid OK"],
    ["E103", "Laptop", "ThinkPad", "18000", "Valid OK"],
    ["--", "--", "--", "--", "--"],
    ["Rule:", "Qty 1-50", "Len=10", "List=#", "Alt+A+V+V"],
    ["Total:", "Current:", "45000", "Cap<=", "50000"],
    ["Inputs:", "B2:D4", "Ctrl+1", "Unlock", "Editable"],
    ["Protect:", "E2:E4", "Locked", "Hidden", "SheetPwd"],
]


class ExcelValidationProtectionCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Data Validation, Dependent Dropdowns, Custom Rules, Auditing & Sheet Protection."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "23_excel_validation_protection_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Data Validation & Sheet Protection",
            "Cascading INDIRECT, Duplicate/Cap Formulas, Audits & 2-Step Protection",
            "Validation Formulas & Security Rules",
            "Live Procurement Sheet (A1:E9)",
            "Stop dirty inputs at entry using Data -> Data Validation!",
            "Shortcut: Alt + A + V + V  (or Excel 365 Spill =Range#)",
            "Clean data + locked formulas eliminate accidental spreadsheet errors!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Rule", formula="Data -> Data Validation (Alt + A + V + V)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Allow: Whole | Text Length | List | Custom (=Formula)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            VAL_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Custom Rule: Must return TRUE/FALSE (write for TOP-LEFT cell!)\nProtection Order: Unlock Inputs FIRST -> Protect Sheet SECOND!",
            font="Consolas",
            font_size=7.0,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        def batch_cells(specs: list[tuple[tuple[str, int], str, str, str, str, float]], run_time: float = 0.35) -> None:
            anims = []
            grp = cells.get("_grp")
            for addr, val, text_color, fill_color, stroke_color, fsz in specs:
                rect, txt, pos = cells[addr]
                new_txt = Text(val, font="Consolas", font_size=fsz, color=text_color, weight=BOLD).move_to(pos).set_z_index(7)
                anims.append(rect.animate.set_fill(fill_color, opacity=0.95).set_stroke(stroke_color, width=2.0))
                if not txt.submobjects:
                    if grp is not None and txt in grp.submobjects:
                        grp.remove(txt)
                    self.remove(txt)
                    if grp is not None:
                        grp.add(new_txt)
                    cells[addr] = (rect, new_txt, pos)
                    anims.append(FadeIn(new_txt))
                else:
                    anims.append(Transform(txt, new_txt))
            self.play(*anims, run_time=run_time)

        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D", "E"],
            col_widths=[0.96, 1.06, 1.08, 1.06, 1.26],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.0,
        )

        # === SEGMENT 1: Basic Rules & Dynamic List Dropdowns ===
        t0, t_end = ui["start_voice"]("seg_01_rules_dropdowns")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )

        ui["wait_until"](t0 + 14.45)
        hl(1, "#C3E88D")
        r6_box = make_range_box(cells, ("A", 6), ("E", 6), color="#C3E88D")
        self.play(Create(r6_box), run_time=0.30)
        batch_cells([
            (("B", 2), "Laptop ▼", "#C3E88D", "#142A24", "#C3E88D", 6.8),
            (("B", 3), "Phone ▼", "#C3E88D", "#142A24", "#C3E88D", 6.8),
            (("B", 4), "Laptop ▼", "#C3E88D", "#142A24", "#C3E88D", 6.8),
        ], run_time=0.38)
        ui["set_mode_vars"]("Whole(1-50), TextLen(10) & Dynamic List (=DeptList#)", "#C3E88D", "365 Spill (#) auto-updates dropdowns as items grow!")
        ui["set_trace"]("List Source =Range# or Ctrl+T column keeps dropdowns live!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Dependent (Cascading) Dropdowns ===
        t0, t_end = ui["start_voice"]("seg_02_dependent_dropdown")
        ui["set_status"]("Cascading Dropdown: =INDIRECT(B2) & FILTER Spill", "#7CE0F7")
        self.play(FadeOut(r6_box), run_time=0.25)

        hl(3, "#7CE0F7")
        set_formula_bar(self, fbar, "C2", "=INDIRECT(B2)   [Parent: Laptop]", "#7CE0F7")
        set_syntax_bar(self, sbar, "Create Named Ranges 'Laptop' & 'Phone' matching B2 values", "#7CE0F7", font_size=6.7)
        dep_box = make_range_box(cells, ("B", 2), ("C", 2), color="#7CE0F7")
        self.play(Create(dep_box), run_time=0.30)
        batch_cells([
            (("C", 2), "MacBook ▼", "#7CE0F7", "#10253A", "#7CE0F7", 6.7),
            (("C", 4), "ThinkPad ▼", "#7CE0F7", "#10253A", "#7CE0F7", 6.7),
        ], run_time=0.38)
        ui["set_mode_vars"]("B2='Laptop' -> C2 =INDIRECT(B2) shows MacBook/ThinkPad!", "#7CE0F7", "Named Ranges must match Parent dropdown values exactly")

        ui["wait_until"](t0 + 23.08)
        hl(4, "#4ECDC4")
        set_formula_bar(self, fbar, "C2", "=INDIRECT(SUBSTITUTE(B2,\" \",\"_\"))", "#4ECDC4")
        set_syntax_bar(self, sbar, "Spaces in names? Use SUBSTITUTE(...,\" \",\"_\") or 365 =F2#", "#4ECDC4", font_size=6.7)
        ui["set_mode_vars"]("Space Fix: SUBSTITUTE(B2,\" \",\"_\") | Or 365 FILTER+Spill!", "#4ECDC4", "Excel 365: =FILTER(Models,Cat=B2) -> C2 Source =F2#")
        ui["set_trace"]("Named Ranges disallow spaces — replace space with underscore!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Custom Validation (No Duplicates & Budget Cap) ===
        t0, t_end = ui["start_voice"]("seg_03_custom_formulas")
        ui["set_status"]("Custom Formulas: Duplicate Block & Budget Cap <= 50,000", "#FFD166")
        self.play(FadeOut(dep_box), run_time=0.25)

        hl(7, "#FFD166")
        set_formula_bar(self, fbar, "A5", "=COUNTIF($A$2:$A$7, A2)=1", "#FFD166")
        set_syntax_bar(self, sbar, "Unique ID Rule: Lock range $A$2:$A$7, keep top-left A2 free!", "#FFD166", font_size=6.7)
        batch_cells([
            (("A", 5), "E102 [DUP!]", "#FF6B6B", "#3A151B", "#FF6B6B", 6.6),
            (("E", 5), "BLOCKED!", "#FF6B6B", "#3A151B", "#FF6B6B", 6.9),
        ], run_time=0.40)
        dup_box = make_range_box(cells, ("A", 2), ("A", 5), color="#FF6B6B")
        self.play(Create(dup_box), run_time=0.30)
        ui["set_mode_vars"]("Duplicate Test: Typing E102 again -> COUNT=2 -> BLOCKED!", "#FF6B6B", "Select A2:A7 first -> write rule relative to A2")
        ui["set_trace"]("E102 already exists in A3! Stop alert rejects duplicate ID!", "#FF6B6B")

        ui["wait_until"](t0 + 23.30)
        hl(8, "#FF6B6B")
        set_formula_bar(self, fbar, "D5", "=SUM($D$2:$D$7)<=50000", "#FF6B6B")
        set_syntax_bar(self, sbar, "Budget Cap Rule: 45,000 + 10,000 = 55,000 (>50k) -> STOP!", "#FF6B6B", font_size=6.7)
        cap_box = make_range_box(cells, ("D", 2), ("D", 5), color="#FF6B6B")
        self.play(Transform(dup_box, cap_box), run_time=0.30)
        batch_cells([
            (("A", 5), "E104", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("D", 5), "10000 [>50k]", "#FF6B6B", "#3A151B", "#FF6B6B", 6.5),
            (("E", 5), "CAP ERROR!", "#FF6B6B", "#3A151B", "#FF6B6B", 6.7),
            (("C", 7), "55000!", "#FF6B6B", "#3A151B", "#FF6B6B", 7.0),
        ], run_time=0.42)
        ui["set_mode_vars"]("Budget Cap: 45,000 + 10,000 = 55,000 > 50,000 -> BLOCKED!", "#FF6B6B", "Prevents department overspend before bad rows get saved")
        ui["set_trace"]("Always lock SUM($D$2:$D$7) with $ signs across the range!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Alerts, Circle Invalid Data, Cleaning & Auditing ===
        t0, t_end = ui["start_voice"]("seg_04_alerts_auditing")
        ui["set_status"]("Alerts (Stop/Warn/Info), TRIM/CLEAN & Formula Auditing", "#C792EA")
        self.play(FadeOut(dup_box), run_time=0.25)

        hl(10, "#C792EA")
        set_formula_bar(self, fbar, "Alert", "Stop | Warning | Info  + Circle Invalid", "#C792EA")
        set_syntax_bar(self, sbar, "Data Validation ▼ -> Circle Invalid Data spots pasted errors!", "#C792EA", font_size=6.7)
        batch_cells([
            (("D", 5), "(50000!)", "#FFD166", "#381A18", "#FF6B6B", 6.9),
            (("E", 5), "CIRCLED!", "#FFD166", "#381A18", "#FF6B6B", 6.9),
        ], run_time=0.38)
        ui["set_mode_vars"]("Alerts: Stop blocks | Warn asks Yes/No | Info notifies", "#C792EA", "Paste Values bypasses rules -> use Circle Invalid Data!")

        ui["wait_until"](t0 + 17.32)
        hl(11, "#C3E88D")
        set_formula_bar(self, fbar, "Audit", "=TRIM(CLEAN(cell)) + Trace Precedents", "#C3E88D")
        set_syntax_bar(self, sbar, "Formulas -> Trace Precedents / Dependents / Evaluate Formula", "#C3E88D", font_size=6.6)
        batch_cells([
            (("D", 5), "5000", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("E", 5), "TRIM+OK!", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("C", 7), "50000", "#C3E88D", "#142A24", "#C3E88D", 7.0),
        ], run_time=0.42)
        ui["set_mode_vars"]("Clean with TRIM() & CLEAN() | Audit Circular References!", "#C3E88D", "Trace Precedents arrows show every input feeding a formula")
        ui["set_trace"]("Evaluate Formula steps through complex logic one part at a time!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: 2-Step Sheet Protection, Workbook & Inspector + QR ===
        t0, t_end = ui["start_voice"]("seg_05_sheet_protection_qr")
        ui["set_status"]("2-Step Sheet Protection, Workbook Lock & Inspector", "#F78C6C")

        hl(13, "#F78C6C")
        set_formula_bar(self, fbar, "B2:D4", "Step 1: Ctrl+1 -> Protection -> UNLOCK!", "#F78C6C")
        set_syntax_bar(self, sbar, "Default: ALL cells Locked! Unlock Inputs BEFORE Protect Sheet", "#F78C6C", font_size=6.7)
        inp_box = make_range_box(cells, ("B", 2), ("D", 5), color="#C3E88D")
        self.play(Create(inp_box), run_time=0.30)
        batch_cells([
            (("A", 8), "Inputs:", "#C3E88D", "#142A24", "#C3E88D", 6.9),
            (("D", 8), "Unlocked!", "#C3E88D", "#142A24", "#C3E88D", 6.9),
        ], run_time=0.36)
        ui["set_mode_vars"]("Step 1: Select Inputs (B2:D5) -> Ctrl+1 -> UNCHECK Locked!", "#C3E88D", "Green cells stay editable after sheet password lock!")

        ui["wait_until"](t0 + 19.18)
        set_formula_bar(self, fbar, "E2:E5", "Step 2: Protect Sheet (+Hidden Formulas)", "#F78C6C")
        frm_box = make_range_box(cells, ("E", 2), ("E", 5), color="#F78C6C")
        self.play(Transform(inp_box, frm_box), run_time=0.30)
        batch_cells([
            (("A", 9), "Protect:", "#F78C6C", "#381A18", "#F78C6C", 6.9),
            (("C", 9), "Locked+Hide", "#F78C6C", "#381A18", "#F78C6C", 6.7),
            (("E", 9), "Secured!", "#FFD166", "#2A220A", "#FFD166", 6.9),
        ], run_time=0.38)
        ui["set_mode_vars"]("Step 2: Review -> Protect Sheet & Workbook Structure!", "#F78C6C", "Check 'Hidden' on formulas + scrub metadata via Doc Inspector")
        ui["set_trace"]("Protect Workbook stops sheet deletion; Inspector cleans metadata!", "#FFD166")

        ui["wait_until"](t0 + 36.50)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_validation_protection_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR VALIDATION NOTES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Validation & Protection", font_size=11.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Whole, Len & Cascading INDIRECT\n"
            "• Duplicate Block & Budget Cap Rules\n"
            "• Circle Invalid, TRIM/CLEAN & Audits\n"
            "• Unlock Inputs -> Protect Sheet/Bk",
            font="Consolas",
            font_size=6.6,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/003_002_data-validation-protection-and-cleaning-techniques/0",
            font="Consolas",
            font_size=3.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, inp_box)),
            Transform(ui["right_hdr_lbl"], Text("Study Validation & Security", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "23_excel_validation_protection_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelValidationProtectionCompleteBengali().render()
