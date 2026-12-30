"""Bengali Excel Tutorial Part 7 (4K): Excel 365 Array Reshaping & Modern Text Split (VSTACK, HSTACK, TOCOL, TOROW, WRAPROWS, TAKE, DROP, CHOOSEROWS, CHOOSECOLS, TEXTSPLIT, TEXTBEFORE, TEXTAFTER)."""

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
    "seg_01_vstack_hstack",
    "seg_02_tocol_wraprows",
    "seg_03_take_drop_choose",
    "seg_04_textsplit",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_vstack_hstack": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.08),
        ("আজ এক্সেল ফাংশনস Part 7: Excel 365 Array Reshaping ও Text Split!", 2.08, 10.80),
        ("VSTACK Syntax: =VSTACK(array1, [array2])—", 10.80, 16.93),
        ("দুটি শাখার টেবিলকে উপর-নিচ জুড়ে ৪ রো-এর লেজার তৈরি করে।", 16.93, 24.52),
        ("HSTACK Syntax: =HSTACK(array1, array2)—আলাদা কলাম পাশাপাশি জোড়ে!", 24.52, 40.704),
    ],
    "seg_02_tocol_wraprows": [
        ("গ্রিডের আকার বদলাতে TOCOL, TOROW ও WRAPROWS ফাংশন।", 0.00, 5.60),
        ("TOCOL Syntax: =TOCOL(array, [ignore], [scan_by_column])—", 5.60, 13.98),
        ("B2:C3-এর ২ কলামকে ১ কলামে আনে (ignore=1 দিলে ফাঁকা সেল বাদ)।", 13.98, 23.12),
        ("WRAPROWS Syntax: =WRAPROWS(vector, wrap_count, [pad_with])—", 23.12, 32.45),
        ("১ সারির লিস্টকে wrap_count=2 দিয়ে সুন্দর ২-কলাম টেবিল বানায়!", 32.45, 38.592),
    ],
    "seg_03_take_drop_choose": [
        ("বড় টেবিল থেকে অংশ কাটতে TAKE, DROP ও CHOOSECOLS।", 0.00, 5.97),
        ("TAKE Syntax: =TAKE(array, rows, [columns])—", 5.97, 13.05),
        ("2 দিলে ওপরের ২ রো, আর -2 দিলে নিচের ২ রো পাওয়া যায়।", 13.05, 18.73),
        ("DROP(array, 1) দিলে প্রথম শিরোনামের রো বাদ দিয়ে ডেটা বের হয়।", 18.73, 24.33),
        ("CHOOSECOLS(array, 1, 3, 2) দিয়ে কলাম ইচ্ছামতো সাজানো যায়!", 24.33, 31.320),
    ],
    "seg_04_textsplit": [
        ("আধুনিক টেক্সট বিভাজনে TEXTSPLIT, TEXTBEFORE ও TEXTAFTER!", 0.00, 6.00),
        ("TEXTSPLIT Syntax: =TEXTSPLIT(text, col_delimiter, [row_delim])—", 6.00, 15.15),
        ("'EMP-2026-IND'-এ '-' দিলে ৩ কলামে EMP, 2026 ও IND স্পিল করে!", 15.15, 25.73),
        ("TEXTBEFORE আগে থেকে 'EMP' ও TEXTAFTER শেষ থেকে 'IND' আনে!", 25.73, 36.336),
    ],
    "seg_05_summary_qr": [
        ("Part 7 সারাংশ: টেবিল জুড়তে VSTACK/HSTACK; গ্রিডে TOCOL/TOROW/WRAPROWS।", 0.00, 10.53),
        ("স্লাইস করতে TAKE/DROP/CHOOSEROWS/CHOOSECOLS ও ভাঙতে TEXTSPLIT!", 10.53, 21.90),
        ("মডার্ন Excel 365 নোটস ও শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 21.90, 33.576),
    ],
}

ARRAY_365_LINES: list[tuple[str, str]] = [
    ("// 1. Union & Stack Tables Vertically / Horizontally:", "#82AAFF"),
    ("=VSTACK(array1, [array2], ...) -> Stack Vertically", "#C3E88D"),
    ("=HSTACK(array1, [array2], ...) -> Stack Side-by-Side", "#C3E88D"),
    ("// 2. Reshape 2D Matrix <-> 1D Vector:", "#7CE0F7"),
    ("=TOCOL(array, [ignore], [scan])  // 1=Skip Blank", "#7CE0F7"),
    ("=TOROW(array, [ignore], [scan])  // 2D -> 1D Row", "#7CE0F7"),
    ("=WRAPROWS(vector, wrap_count, [pad]) -> 2D Grid", "#FFD166"),
    ("// 3. Slice Rows & Reorder Columns:", "#C792EA"),
    ("=TAKE(array, rows, [cols]) // +2 Top | -2 Bot", "#C792EA"),
    ("=DROP(array, rows, [cols]) //  1 Skips Header!", "#C792EA"),
    ("=CHOOSECOLS(array, c1, c2, ...) / =CHOOSEROWS()", "#4ECDC4"),
    ("// 4. Modern Delimiter Split (No FIND/MID!):", "#F78C6C"),
    ("=TEXTSPLIT(text, col_delim, [row_delim])", "#F78C6C"),
    ("=TEXTBEFORE(text, delim) / =TEXTAFTER(...)", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["East Zone", "Sales1", "West Zone", "Sales2"],
    ["Kolkata", "400", "Mumbai", "500"],
    ["Delhi", "350", "Pune", "250"],
    ["Code Input:", "EMP-2026-IND", "--", "--"],
    ["VSTACK(4R):", "--", "HSTACK(4C):", "--"],
    ["TOCOL(B2:C3):", "--", "WRAPROWS(2):", "--"],
    ["TAKE(2)/(-2):", "--", "DROP(1) / COLS:", "--"],
    ["TEXTSPLIT:", "--", "--", "--"],
    ["TEXTBEFORE:", "--", "TEXTAFTER:", "--"],
]


class ExcelArrayReshapingTextSplitBengali(Scene):
    """4K Bengali Excel Part-7 tutorial with SYNTAX bar for Excel 365 Array Reshaping & Text Split functions."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "07_excel_array_reshaping_textsplit_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Part 7 (Array & Text Split)",
            "VSTACK, HSTACK, TOCOL, TOROW, WRAPROWS, TAKE, DROP, CHOOSECOLS & TEXTSPLIT",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Multi-Zone Tables, Code Strings & Spill Sheet",
            "Every Excel 365 formula shown with SYNTAX + Live Grid Spill",
            "Reshape 2D grids & split strings in memory without helper columns",
            "No complex INDEX/OFFSET or brittle FIND/MID nesting needed!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B5", formula="=VSTACK(A2:B3, C2:D3)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=VSTACK(array1, [array2], ...)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            ARRAY_365_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.8, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "VSTACK/HSTACK combine zones  |  TOCOL/WRAPROWS reshape grids\nTAKE/DROP slice Top/Bottom   |  TEXTSPLIT replaces FIND/MID!",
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

        # Right Panel: Multi-Zone Worksheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.42, 1.46, 1.38, 1.32],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.5,
        )

        # === SEGMENT 1: VSTACK & HSTACK ===
        t0, t_end = ui["start_voice"]("seg_01_vstack_hstack")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 10.8)
        hl(1, "#C3E88D")
        set_syntax_bar(self, sbar, "=VSTACK(array1, [array2], ...)", "#C3E88D")
        zones_box = make_range_box(cells, ("A", 2), ("D", 3), color="#C3E88D")
        self.play(Create(zones_box), run_time=0.45)

        ui["wait_until"](t0 + 17.5)
        update_excel_cell(self, cells, ("B", 5), "4 Rows Ledger", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        ui["set_mode_vars"]("VSTACK(A2:B3, C2:D3) -> Kol, Del, Mum, Pun (4 Rows)", "#C3E88D", "Appends multiple branch tables vertically into one table!")

        ui["wait_until"](t0 + 24.6)
        hl(2, "#C3E88D")
        set_syntax_bar(self, sbar, "=HSTACK(array1, [array2], ...)", "#C3E88D")
        set_formula_bar(self, fbar, "D5", "=HSTACK(A2:B3, C2:D3)", "#C3E88D")
        update_excel_cell(self, cells, ("D", 5), "4 Cols Wide", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        ui["set_trace"]("HSTACK joins separate columns side-by-side dynamically!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: TOCOL, TOROW & WRAPROWS ===
        t0, t_end = ui["start_voice"]("seg_02_tocol_wraprows")
        ui["set_status"]("Reshaping Grids: TOCOL(), TOROW() & WRAPROWS()", "#7CE0F7")
        self.play(FadeOut(zones_box), run_time=0.3)

        ui["wait_until"](t0 + 5.6)
        hl(4, "#7CE0F7")
        set_syntax_bar(self, sbar, "=TOCOL(array, [ignore], [scan_by_col])", "#7CE0F7")
        set_formula_bar(self, fbar, "B6", "=TOCOL(B2:C3, 1)", "#7CE0F7")
        grid_box = make_range_box(cells, ("B", 2), ("C", 3), color="#7CE0F7")
        self.play(Create(grid_box), run_time=0.4)

        ui["wait_until"](t0 + 14.0)
        update_excel_cell(self, cells, ("B", 6), "[400;Mum;350;Pun]", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=6.3)
        ui["set_mode_vars"]("TOCOL flattens 2D block -> 1D Column (ignore=1 skips blanks)", "#7CE0F7", "TOROW does the exact same into 1 horizontal row!")

        ui["wait_until"](t0 + 23.2)
        hl(6, "#FFD166")
        set_syntax_bar(self, sbar, "=WRAPROWS(vector, wrap_count, [pad_with])", "#FFD166", font_size=8.1)
        set_formula_bar(self, fbar, "D6", '=WRAPROWS(B6#, 2, "")', "#FFD166")
        ui["wait_until"](t0 + 32.5)
        update_excel_cell(self, cells, ("D", 6), "2x2 Grid", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.4)
        ui["set_trace"]("WRAPROWS(vector, 2) folds 1D stream back into a 2-col table!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: TAKE, DROP & CHOOSECOLS ===
        t0, t_end = ui["start_voice"]("seg_03_take_drop_choose")
        ui["set_status"]("Slicing & Reordering: TAKE(), DROP() & CHOOSECOLS()", "#C792EA")
        self.play(FadeOut(grid_box), run_time=0.3)

        ui["wait_until"](t0 + 6.0)
        hl(8, "#C792EA")
        set_syntax_bar(self, sbar, "=TAKE(array, rows, [columns])", "#C792EA")
        set_formula_bar(self, fbar, "B7", "=TAKE(A1:D3, -2)", "#C792EA")
        tbl_box = make_range_box(cells, ("A", 1), ("D", 3), color="#C792EA")
        self.play(Create(tbl_box), run_time=0.35)

        ui["wait_until"](t0 + 13.1)
        update_excel_cell(self, cells, ("B", 7), "Top2 / Bot2", text_color="#C792EA", fill_color="#231636", stroke_color="#C792EA", font_size=7.2)
        ui["set_mode_vars"]("TAKE(tbl, 2) = Top 2 rows  |  TAKE(tbl, -2) = Bottom 2 rows", "#C792EA", "DROP(tbl, 1) cleanly removes the Header Row!")

        ui["wait_until"](t0 + 19.0)
        hl(9, "#C792EA")
        set_syntax_bar(self, sbar, "=DROP(array, rows, [cols]) & =CHOOSECOLS(array, c1, ...)", "#4ECDC4", font_size=7.5)
        set_formula_bar(self, fbar, "D7", "=CHOOSECOLS(DROP(A1:D3,1), 1, 3, 2)", "#4ECDC4")
        ui["wait_until"](t0 + 24.4)
        hl(10, "#4ECDC4")
        update_excel_cell(self, cells, ("D", 7), "Cols: 1,3,2", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.2)
        ui["set_trace"]("CHOOSECOLS(array, 1, 3, 2) selects & reorders columns cleanly!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: TEXTSPLIT, TEXTBEFORE & TEXTAFTER ===
        t0, t_end = ui["start_voice"]("seg_04_textsplit")
        ui["set_status"]("Modern Text Parsing: TEXTSPLIT, TEXTBEFORE & TEXTAFTER", "#F78C6C")
        self.play(FadeOut(tbl_box), run_time=0.3)

        ui["wait_until"](t0 + 6.0)
        hl(12, "#F78C6C")
        set_syntax_bar(self, sbar, "=TEXTSPLIT(text, col_delimiter, [row_delimiter])", "#F78C6C", font_size=8.0)
        set_formula_bar(self, fbar, "B8", '=TEXTSPLIT(B4, "-")', "#F78C6C")
        code_box = make_range_box(cells, ("B", 4), ("B", 4), color="#F78C6C")
        self.play(Create(code_box), run_time=0.35)

        ui["wait_until"](t0 + 15.2)
        update_excel_cell(self, cells, ("B", 8), "EMP", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        update_excel_cell(self, cells, ("C", 8), "2026", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        update_excel_cell(self, cells, ("D", 8), "IND", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.8)
        ui["set_mode_vars"]('TEXTSPLIT("EMP-2026-IND", "-") spills 3 columns automatically!', "#F78C6C", "Zero FIND(), LEN(), or nested MID() needed!")

        ui["wait_until"](t0 + 25.8)
        hl(13, "#F78C6C")
        set_syntax_bar(self, sbar, "=TEXTBEFORE / =TEXTAFTER(text, delim, [instance_num])", "#F78C6C", font_size=7.6)
        set_formula_bar(self, fbar, "B9", '=TEXTBEFORE(B4,"-")  |  =TEXTAFTER(B4,"-",-1)', "#F78C6C")
        update_excel_cell(self, cells, ("B", 9), "EMP", text_color="#F78C6C", fill_color="#2D1B12", stroke_color="#F78C6C", font_size=7.8)
        update_excel_cell(self, cells, ("D", 9), "IND", text_color="#F78C6C", fill_color="#2D1B12", stroke_color="#F78C6C", font_size=7.8)
        ui["set_trace"]("instance_num = -1 grabs text AFTER the LAST hyphen ('IND')!", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 7 Recap & Excel 365 Array Reshaping Notes + QR", "#7CE0F7")
        self.play(FadeOut(code_box), run_time=0.3)
        ui["set_mode_vars"]("VSTACK/HSTACK (Union) | TOCOL/WRAPROWS (Reshape)", "#7CE0F7", "TAKE/DROP/CHOOSECOLS (Slice) | TEXTSPLIT/BEFORE/AFTER (Parse)")

        ui["wait_until"](t0 + 21.9)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part7_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-7", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel 365 Array Reshaping — Guide", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• VSTACK() & HSTACK() Table Unions\n"
            "• TOCOL(), TOROW() & WRAPROWS()\n"
            "• TAKE(), DROP(), CHOOSEROWS/COLS()\n"
            "• TEXTSPLIT(), TEXTBEFORE & TEXTAFTER()",
            font="Consolas",
            font_size=7.7,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/004_002_next-gen-array-reshaping-and-grid-transformation/0",
            font="Consolas",
            font_size=5.1,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Excel 365 Array Reshaping Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Excel 365 workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "07_excel_array_reshaping_textsplit_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelArrayReshapingTextSplitBengali().render()
