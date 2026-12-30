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
    "seg_02_pointer_lock",
    "seg_03_cross_sheet",
    "seg_04_cascade_r1c1",
    "seg_05_traps_qr",
]

SEGMENT_CUES = {
    "seg_01_anatomy": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব Excel-এর ডাইনামিক রেফারেন্স ফাংশন INDIRECT।", 0.00, 10.45),
        ("সাধারণত Excel সেলের টেক্সটকে কেবল অক্ষর দেখে; INDIRECT তা জীবন্ত রেফারেন্স করে!", 10.45, 23.40),
        ("Syntax: =INDIRECT(ref_text, [a1]) — ২টি আর্গুমেন্ট (১টি অপশনাল)।", 23.40, 30.33),
        ("a1=TRUE (ডিফল্ট) হলো A1 স্টাইল, আর a1=FALSE হলো R1C1 ঠিকানা স্টাইল!", 30.33, 40.992),
    ],
    "seg_02_pointer_lock": [
        ("উদাহরণ ১ (Text-to-Cell): =INDIRECT(\"B3\") সরাসরি B3 সেলের 200 রিটার্ন করে।", 0.00, 15.22),
        ("উদাহরণ ২ (Double-Hop): C2-তে \"B3\" থাকলে =INDIRECT(C2) -> C2 থেকে B3 = 200!", 15.22, 27.90),
        ("উদাহরণ ৩ (Locked Range): =SUM(INDIRECT(\"B2:B6\")) রো ইনসার্টেও 1500-ই থাকবে!", 27.90, 41.544),
    ],
    "seg_03_cross_sheet": [
        ("উদাহরণ ৪ (Cross-Sheet Summary): Jan, Feb, Mar আলাদা মাসিক সেলস শিট আছে।", 0.00, 14.32),
        ("ফর্মুলা: =SUM(INDIRECT(A2 & \"!B2:B6\")) — A2 সেলে শিটের নাম লিখুন।", 14.32, 27.02),
        ("A2-তে Jan বদলে Feb টাইপ করলেই ফর্মুলা না বদলে Feb টোটাল 2400 চলে আসে!", 27.02, 36.936),
    ],
    "seg_04_cascade_r1c1": [
        ("উদাহরণ ৫ (Cascading Dropdown): C4-এ Tech বা Office বেছে নিন।", 0.00, 17.12),
        ("List Source-এ =INDIRECT(C4) দিলে Tech->Laptop,Mouse; Office->Chair,Desk!", 17.12, 28.67),
        ("উদাহরণ ৬ (R1C1 Mode): =INDIRECT(\"R3C2\", FALSE) -> Row 3, Col 2 = B3 (200)!", 28.67, 41.520),
    ],
    "seg_05_traps_qr": [
        ("সতর্কতা ১: শিট মুছলে বা এক্সটার্নাল বুক বন্ধ থাকলে #REF! Error আসে।", 0.00, 15.75),
        ("সতর্কতা ২: INDIRECT একটি Volatile ফাংশন; বড় ডেটাবেসে এটি কম ব্যবহার করুন।", 15.75, 22.65),
        ("নোটস ও ডিপেনডেন্ট ড্রপডাউন শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 22.65, 32.664),
    ],
}

INDIRECT_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Anatomy: =INDIRECT(ref_text, [a1])", "#82AAFF"),
    ("Turns valid text string into live cell/range ref", "#C3E88D"),
    ("a1=TRUE (A1 style)  |  a1=FALSE (R1C1 Row/Col)", "#C3E88D"),
    ("// 2. Text Ref, Cell Pointer & Row-Insert Lock:", "#7CE0F7"),
    ("  Ex1: =INDIRECT(\"B3\")              // Direct -> 200", "#7CE0F7"),
    ("  Ex2: =INDIRECT(C2)                // C2=\"B3\"->200", "#FFD166"),
    ("  Ex3: =SUM(INDIRECT(\"B2:B6\"))      // Locked=1500", "#4ECDC4"),
    ("// 3. Dynamic Cross-Sheet Consolidation:", "#C792EA"),
    ("  Ex4: =SUM(INDIRECT(A2&\"!B2:B6\")) // Jan->Feb=2400", "#C792EA"),
    ("// 4. Cascading Dropdown & R1C1 Addressing:", "#FFD166"),
    ("  Ex5: DataValidation: =INDIRECT(C4)// Tech/Office", "#C3E88D"),
    ("  Ex6: =INDIRECT(\"R3C2\", FALSE)     // Row3 Col2=200", "#7CE0F7"),
    ("// 5. Traps & Performance Warning:", "#FF6B6B"),
    ("  Err: Closed Workbook/Bad Tab->#REF! | Volatile!", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Tab/Sheet", "Sales", "Ref Pointer", "INDIRECT Demo"],
    ["Jan", "100", "B3", "--"],
    ["Feb", "200", "Jan!B2:B6", "--"],
    ["Mar", "300", "Tech", "--"],
    ["Apr", "400", "R3C2", "--"],
    ["May", "500", "B2:B6", "--"],
    ["Ptr(C2):", "--", "Lock(B2:B6):", "--"],
    ["CrossTab:", "--", "Cascade(C4):", "--"],
    ["R1C1:", "--", "Traps/Perf:", "#REF! / Vol"],
]


class ExcelIndirectCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Complete INDIRECT Function Masterclass with 6 Real Patterns."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "16_excel_indirect_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel INDIRECT Function Masterclass",
            "Text-to-Ref, Double-Hop Pointer, Locked Range, Cross-Sheet, Cascade & R1C1",
            "INDIRECT Syntax, 6 Patterns & Traps",
            "Live Multi-Tab & Pointer Grid (A1:D9)",
            "Text String -> Live Excel Reference (Dynamic Formula Bridge)",
            "=INDIRECT(ref_text, [a1])",
            "Turns static text into dynamic cell, range, or sheet references!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Syntax Bar + 14 Aligned Lines + Bottom Box
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="D3", formula="=INDIRECT(ref_text, [a1])"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=INDIRECT(ref_text, [a1])  |  TRUE=A1, FALSE=R1C1", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            INDIRECT_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.6, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Great for Cross-Sheet Summaries & Cascading Dropdowns!\nWarning: External closed workbooks fail (#REF!) & Volatile!",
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

        # Right Panel: Spreadsheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.34, 1.24, 1.38, 1.62],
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
        ui["wait_until"](t0 + 10.45)
        hl(1, "#C3E88D")
        c2_box = make_range_box(cells, ("C", 2), ("C", 2), color="#C3E88D")
        self.play(Create(c2_box), run_time=0.35)
        ui["set_mode_vars"]("Excel sees \"B3\" as plain text — INDIRECT turns it into cell B3!", "#C3E88D", "Wait: valid text becomes live cell, range, or sheet reference")

        ui["wait_until"](t0 + 23.40)
        hl(0, "#82AAFF")
        ui["set_mode_vars"]("Syntax: =INDIRECT(ref_text, [a1])  |  2 Arguments (1 Optional)", "#82AAFF", "ref_text = address string; [a1] = TRUE (A1) or FALSE (R1C1)")

        ui["wait_until"](t0 + 30.33)
        hl(2, "#C3E88D")
        ui["set_trace"]("a1=TRUE -> Column-Row (A1); a1=FALSE -> Row-Column (R3C2)!", "#7CE0F7")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Ex1 Direct Text, Ex2 Pointer, Ex3 Locked Range ===
        t0, t_end = ui["start_voice"]("seg_02_pointer_lock")
        ui["set_status"]("Ex 1-3: Text-to-Ref, Double-Hop Pointer & Locked Range", "#7CE0F7")
        self.play(FadeOut(c2_box), run_time=0.25)

        ui["wait_until"](t0 + 5.2)
        hl(4, "#7CE0F7")
        set_formula_bar(self, fbar, "D3", "=INDIRECT(\"B3\")", "#7CE0F7")
        set_syntax_bar(self, sbar, "Ex 1: Direct text string \"B3\" evaluates straight to cell B3!", "#7CE0F7", font_size=7.0)
        b3_box = make_range_box(cells, ("B", 3), ("B", 3), color="#7CE0F7")
        self.play(Create(b3_box), run_time=0.35)
        update_excel_cell(self, cells, ("B", 3), "200", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.5)
        update_excel_cell(self, cells, ("D", 3), "B3 = 200", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        ui["set_mode_vars"]("Ex 1: =INDIRECT(\"B3\") returns 200 directly from B3!", "#7CE0F7", "Hardcoded text address stays fixed inside formula")
        ui["set_trace"]("Text \"B3\" jumps to cell B3 -> returns 200!", "#7CE0F7")

        ui["wait_until"](t0 + 15.22)
        hl(5, "#FFD166")
        set_formula_bar(self, fbar, "B7", "=INDIRECT(C2)", "#FFD166")
        set_syntax_bar(self, sbar, "Ex 2 (Double-Hop): Read C2 (\"B3\") -> Jump to B3 (200)!", "#FFD166", font_size=7.0)
        ptr_box = make_range_box(cells, ("C", 2), ("C", 2), color="#FFD166")
        self.play(FadeOut(b3_box), Create(ptr_box), run_time=0.25)
        self.play(Transform(ptr_box, make_range_box(cells, ("B", 3), ("B", 3), color="#FFD166")), run_time=0.45)
        update_excel_cell(self, cells, ("B", 7), "Ptr -> 200", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        ui["set_mode_vars"]("Ex 2: =INDIRECT(C2) reads \"B3\" from C2 -> 200!", "#FFD166", "Edit C2 to \"B5\" -> updates dynamically without formula edit")
        ui["set_trace"]("Double-hop pointer: Formula -> C2 (\"B3\") -> B3 = 200!", "#FFD166")

        ui["wait_until"](t0 + 27.90)
        hl(6, "#4ECDC4")
        set_formula_bar(self, fbar, "D7", "=SUM(INDIRECT(\"B2:B6\"))", "#4ECDC4")
        set_syntax_bar(self, sbar, "Ex 3: Row-Insert Proof! \"B2:B6\" NEVER shifts when rows added", "#4ECDC4", font_size=6.9)
        lock_box = make_range_box(cells, ("B", 2), ("B", 6), color="#4ECDC4")
        self.play(FadeOut(ptr_box), Create(lock_box), run_time=0.4)
        update_excel_cell(self, cells, ("D", 7), "Lock=1500", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.3)
        ui["set_mode_vars"]("Ex 3: =SUM(INDIRECT(\"B2:B6\")) locked -> always 1500!", "#4ECDC4", "Regular SUM shifts on row insert; text ref stays B2:B6!")
        ui["set_trace"]("Row-insert proof: sums B2:B6 (100+200+300+400+500 = 1500)!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Ex4 Dynamic Cross-Sheet Summary ===
        t0, t_end = ui["start_voice"]("seg_03_cross_sheet")
        ui["set_status"]("Ex 4: Dynamic Cross-Sheet Summary (Jan / Feb / Mar Tabs)", "#C792EA")
        self.play(FadeOut(lock_box), run_time=0.25)

        ui["wait_until"](t0 + 7.2)
        hl(8, "#C792EA")
        tab_box = make_range_box(cells, ("A", 2), ("A", 3), color="#C792EA")
        self.play(Create(tab_box), run_time=0.35)
        ui["set_mode_vars"]("3 Monthly Tabs: Jan!  |  Feb!  |  Mar!  (Same layout)", "#C792EA", "Stop writing manual ='Jan'!B2:B6 links for every tab!")

        ui["wait_until"](t0 + 14.32)
        set_formula_bar(self, fbar, "B8", "=SUM(INDIRECT(A2&\"!B2:B6\"))", "#C792EA")
        set_syntax_bar(self, sbar, "Concatenate sheet name in A2 + \"!B2:B6\" -> wrap in INDIRECT()", "#C792EA", font_size=6.8)
        update_excel_cell(self, cells, ("B", 8), "Jan=1500", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.3)
        ui["set_trace"]("A2 = \"Jan\" -> evaluates =SUM(Jan!B2:B6) -> 1500!", "#C792EA")

        ui["wait_until"](t0 + 27.02)
        self.play(FadeOut(tab_box), run_time=0.2)
        feb_box = make_range_box(cells, ("A", 3), ("A", 3), color="#C3E88D")
        self.play(Create(feb_box), run_time=0.3)
        update_excel_cell(self, cells, ("B", 8), "Feb=2400", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.3)
        update_excel_cell(self, cells, ("D", 2), "Jan->Feb!", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        ui["set_mode_vars"]("Type \"Feb\" in tab selector -> Instant Feb!B2:B6 = 2400!", "#C3E88D", "Wrap sheet names with spaces: \"'\" & A2 & \"'!B2:B6\"")
        ui["set_trace"]("Switch A2 from Jan to Feb -> pulls Feb total 2400 automatically!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Ex5 Cascading Dropdowns & Ex6 R1C1 Mode ===
        t0, t_end = ui["start_voice"]("seg_04_cascade_r1c1")
        ui["set_status"]("Ex 5-6: Cascading Dropdown Lists & R1C1 Addressing Mode", "#FFD166")
        self.play(FadeOut(feb_box), run_time=0.25)

        ui["wait_until"](t0 + 6.15)
        hl(10, "#C3E88D")
        c4_box = make_range_box(cells, ("C", 4), ("C", 4), color="#C3E88D")
        self.play(Create(c4_box), run_time=0.35)
        ui["set_mode_vars"]("Ex 5: C4 chooses Category (\"Tech\" or \"Office\")", "#C3E88D", "Named Ranges: Tech={Laptop, Mouse}, Office={Chair, Desk}")

        ui["wait_until"](t0 + 17.12)
        set_formula_bar(self, fbar, "D8", "=INDIRECT(C4)  [Data Validation]", "#C3E88D")
        set_syntax_bar(self, sbar, "Data > Data Validation > List > Source: =INDIRECT(C4)", "#C3E88D", font_size=7.0)
        update_excel_cell(self, cells, ("D", 8), "Laptop,Mouse", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=6.8)
        update_excel_cell(self, cells, ("D", 4), "Cat: Tech", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        ui["set_trace"]("Tech selected -> Dependent dropdown loads Laptop & Mouse only!", "#C3E88D")

        ui["wait_until"](t0 + 28.67)
        hl(11, "#7CE0F7")
        self.play(FadeOut(c4_box), run_time=0.2)
        r1c1_box = make_range_box(cells, ("B", 3), ("B", 3), color="#7CE0F7")
        self.play(Create(r1c1_box), run_time=0.35)
        set_formula_bar(self, fbar, "B9", "=INDIRECT(\"R3C2\", FALSE)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Ex 6: FALSE enables R1C1 -> R3 (Row 3), C2 (Col B) = B3 (200)", "#7CE0F7", font_size=6.9)
        update_excel_cell(self, cells, ("B", 9), "R3C2=200", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        update_excel_cell(self, cells, ("D", 5), "R3C2=200", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        ui["set_mode_vars"]("Ex 6: R1C1 mode (a1=FALSE) uses numeric Row/Col!", "#7CE0F7", "Row/Col loops: =INDIRECT(\"R\" & r & \"C\" & c, FALSE)")
        ui["set_trace"]("R3C2 with FALSE -> Row 3, Column 2 = B3 = 200!", "#7CE0F7")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Common Traps (#REF! & Volatile) + QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_traps_qr")
        ui["set_status"]("INDIRECT Traps (#REF! Closed Books, Volatile) & Notes QR", "#F78C6C")
        self.play(FadeOut(r1c1_box), run_time=0.25)

        ui["wait_until"](t0 + 4.0)
        hl(13, "#FF6B6B")
        update_excel_cell(self, cells, ("D", 9), "#REF! Trap", text_color="#FF6B6B", fill_color="#3A151B", stroke_color="#FF6B6B", font_size=7.2)
        ui["set_mode_vars"]("Trap 1: Closed external workbook/bad tab -> #REF! Error", "#FF6B6B", "Trap 2: Volatile! Recalculates on EVERY worksheet edit")
        ui["set_trace"]("Keep external files open or prefer INDEX() for massive workbooks!", "#F78C6C")

        ui["wait_until"](t0 + 22.65)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_indirect_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR INDIRECT NOTES", font="Consolas", font_size=7.3, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel INDIRECT Masterclass", font_size=12.4, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Text-to-Ref & Double-Hop Pointer\n"
            "• Row-Insert Proof Locked Ranges\n"
            "• Cross-Sheet Summary & R1C1 Mode\n"
            "• Cascading Dependent Dropdowns",
            font="Consolas",
            font_size=7.2,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/002_005_lookup-functions-vlookup-hlookup-index-match-and-xlookup/21",
            font="Consolas",
            font_size=4.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Dependent Dropdowns & Ref Notes", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "16_excel_indirect_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelIndirectCompleteBengali().render()
