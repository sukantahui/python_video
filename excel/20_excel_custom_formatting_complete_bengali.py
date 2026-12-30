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
    "seg_01_golden_4sec",
    "seg_02_placeholders",
    "seg_03_indian_scaling",
    "seg_04_units_arrows",
    "seg_05_time_hide_qr",
]

SEGMENT_CUES = {
    "seg_01_golden_4sec": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব Custom Number Formatting (Shortcut: Ctrl+1)!", 0.00, 7.90),
        ("সোনালী নিয়ম: ফরম্যাটিং সেলের দেখানো রূপ বদলায়; আসল সংখ্যা বা ম্যাথ একদমই বদলায় না!", 7.90, 17.45),
        ("৪টি অংশ (;) দিয়ে ভাগ: Positive ; Negative ; Zero ; Text (@)!", 17.45, 33.504),
    ],
    "seg_02_placeholders": [
        ("এবার দেখি প্লেসহোল্ডার 0 ও # এবং ৪-সেকশন ফরম্যাটের ব্যবহার!", 0.00, 6.40),
        ("উদাহরণ ১: 0 = Forced Digit, # = Optional! 42-কে 0000 দিলে দেখায় 0042!", 6.40, 22.32),
        ("উদাহরণ ২ (4-Section): [Green]#,##0;[Red](#,##0);\"Nil\";@ -> -250 হয় (250)!", 22.32, 39.264),
    ],
    "seg_03_indian_scaling": [
        ("এবার ভারতীয় লাখ-কোটি কমা গ্রুপিং ও বড় সংখ্যার স্কেলিং শিখি!", 0.00, 4.72),
        ("উদাহরণ ৩ (Indian ₹): ##,##,##0 দিলে 1500000 সুন্দরভাবে ₹ 15,00,000 দেখায়!", 4.72, 19.88),
        ("উদাহরণ ৪ (Scaling): , = K (÷1000), ,, = M (÷10L), আর 0!.00,\" L\" -> 15.00 L!", 19.88, 42.720),
    ],
    "seg_04_units_arrows": [
        ("এবার সংখ্যার সাথে ইউনিট লেখা ও কন্ডিশনাল তীরচিহ্ন শিখি!", 0.00, 4.82),
        ("উদাহরণ ৫ (Math-Safe Unit): 25 লিখে #\" Kg\" দিলে \"25 Kg\" দেখায় + SUM কাজ করে!", 4.82, 23.67),
        ("উদাহরণ ৬ (Arrows): [>=100][Green]▲ #,##0;[Red]▼ #,##0 দিয়ে ডাইনামিক অ্যারো!", 23.67, 33.984),
    ],
    "seg_05_time_hide_qr": [
        ("শেষে অফিস ও টাইমশিটের দুটি প্রো ট্রিক জেনে নিন:", 0.00, 3.73),
        ("১) ২৪ ঘণ্টার বেশি যোগে [h]:mm দিন -> 28:30 নির্ভুল দেখাবে (hh:mm ভুল হয়)!", 3.73, 16.52),
        ("২) তিনটি সেমিকোলন ;;; দিলে ড্যাশবোর্ড বা প্রিন্টে সেলের মান অদৃশ্য থাকে!", 16.52, 22.55),
        ("বিস্তারিত কোড ও প্র্যাকটিস শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 22.55, 32.376),
    ],
}

CF_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Golden Rule (Ctrl+1 -> Custom Format):", "#82AAFF"),
    ("Changes DISPLAY ONLY — underlying value stays real!", "#C3E88D"),
    ("4 Sections (;): Positive ; Negative ; Zero ; Text", "#C3E88D"),
    ("// 2. Placeholders (0, #, ?) & 4-Section Colors:", "#7CE0F7"),
    ("  Ex1: 0000          -> 42 shows 0042 (# = optional)", "#7CE0F7"),
    ("  Ex2: [Green]#,##0;[Red](#,##0);\"Nil\";@ -> (250)", "#FF6B6B"),
    ("// 3. Indian Rupee (₹) & K / M / Lakhs Scaling:", "#FFD166"),
    ("  Ex3: [$₹-4009] ##,##,##0   -> ₹ 15,00,000", "#FFD166"),
    ("  Ex4: 0.0,\" K\" | 0.00,,\" M\" | 0!.00,\" L\" -> 15.00 L", "#4ECDC4"),
    ("// 4. Math-Safe Unit Suffixes & Cond Arrows:", "#C792EA"),
    ("  Ex5: #\" Kg\"        -> 25 shows 25 Kg (SUM works!)", "#C792EA"),
    ("  Ex6: [>=100][Green]▲ #,##0;[Red]▼ #,##0", "#C3E88D"),
    ("// 5. Timesheet [h]:mm & Stealth Hide (;;;):", "#F78C6C"),
    ("  [h]:mm -> 28:30 (no 24h wrap) | ;;; -> hidden!", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Rule Type", "Stored Val", "Format Code", "Displayed As"],
    ["Zero Pad", "42", "0000", "--"],
    ["4-Section", "-250", "+ ; - ; 0 ; @", "--"],
    ["Indian ₹", "1500000", "##,##,##0", "--"],
    ["Lakhs(L)", "1500000", "0!.00,\" L\"", "--"],
    ["Math Unit", "25", "#\" Kg\"", "--"],
    ["CondArrow:", "--", "Time[h]:", "--"],
    ["Stealth:", "--", "SUM(B6):", "--"],
    ["Shortcut:", "Ctrl + 1", "Underlying:", "Unchanged!"],
]


class ExcelCustomFormattingCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Custom Number Formatting Masterclass (Lakhs/Crores, 4-Section, Math Units)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "20_excel_custom_formatting_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Custom Number Formatting Masterclass",
            "4-Section Syntax, Indian ₹ (##,##,##0), Lakhs Scaling, Math Units & [h]:mm",
            "Format Engine, 4-Section & Pattern Guide",
            "Live Display vs Stored Value Grid (A1:D9)",
            "Golden Rule: Formatting changes DISPLAY only, never math!",
            "Positive ; Negative ; Zero ; Text  (Ctrl + 1)",
            "Keep numbers numeric while showing ₹, L, Kg, arrows & colors!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B2", formula="42   (Formula Bar shows RAW stored value!)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Format: Positive ; Negative ; Zero ; Text (@)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CF_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Ctrl + 1 -> Number -> Custom  |  Formula Bar = Stored Value\nEscaped units (#\" Kg\") keep SUM/AVERAGE 100% functional!",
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
            col_widths=[1.34, 1.24, 1.38, 1.62],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.1,
        )

        # === SEGMENT 1: Golden Rule & 4-Section Architecture ===
        t0, t_end = ui["start_voice"]("seg_01_golden_4sec")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 7.90)
        hl(1, "#C3E88D")
        col_b_box = make_range_box(cells, ("B", 2), ("B", 6), color="#C3E88D")
        self.play(Create(col_b_box), run_time=0.35)
        ui["set_mode_vars"]("Golden Rule: Display changes — Stored Value stays intact!", "#C3E88D", "Formula Bar always keeps raw math number (SUM/AVG safe)")

        ui["wait_until"](t0 + 17.45)
        hl(2, "#82AAFF")
        ui["set_mode_vars"]("4 Sections: Positive ; Negative ; Zero ; Text (@)", "#82AAFF", "Example: [Green]#,##0 ; [Red](#,##0) ; \"Nil\" ; @")
        ui["set_trace"]("Omit sections? 2 parts=Pos+Zero;Neg | 3 parts=Pos;Neg;Zero!", "#82AAFF")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Ex1 Placeholders (0, #, ?) & Ex2 4-Section Colors ===
        t0, t_end = ui["start_voice"]("seg_02_placeholders")
        ui["set_status"]("Ex 1-2: Placeholders (0 vs #) & 4-Section Color Codes", "#7CE0F7")
        self.play(FadeOut(col_b_box), run_time=0.25)

        ui["wait_until"](t0 + 6.40)
        hl(4, "#7CE0F7")
        set_formula_bar(self, fbar, "D2", "42  [Display format: 0000]", "#7CE0F7")
        set_syntax_bar(self, sbar, "Ex 1: 0 = Forced digit (0042)  |  # = Optional digit (42)", "#7CE0F7", font_size=7.0)
        r2_box = make_range_box(cells, ("B", 2), ("D", 2), color="#7CE0F7")
        self.play(Create(r2_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 2), "0042", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.5)
        ui["set_mode_vars"]("Ex 1: Code 0000 pads 42 -> 0042 (# hides unused zeroes)", "#7CE0F7", "Stored value in B2 is still plain numeric 42!")
        ui["set_trace"]("Use 0000 for Employee IDs, Roll Nos & Invoice serials!", "#7CE0F7")

        ui["wait_until"](t0 + 22.32)
        hl(5, "#FF6B6B")
        set_formula_bar(self, fbar, "D3", "-250  [Red Negative Bracket]", "#FF6B6B")
        set_syntax_bar(self, sbar, "Ex 2: [Green]#,##0;[Red](#,##0);\"Nil\";\"Item: \"@", "#FF6B6B", font_size=6.8)
        r3_box = make_range_box(cells, ("B", 3), ("D", 3), color="#FF6B6B")
        self.play(Transform(r2_box, r3_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 3), "(250)", text_color="#FF6B6B", fill_color="#3A151B", stroke_color="#FF6B6B", font_size=7.5)
        ui["set_mode_vars"]("Ex 2: -250 displays RED (250) — math stays -250!", "#FF6B6B", "Zero shows \"Nil\" and @ auto-formats text cells cleanly")
        ui["set_trace"]("Stored = -250 while accounting report displays red (250)!", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Ex3 Indian Rupee Grouping & Ex4 K / M / Lakhs Scaling ===
        t0, t_end = ui["start_voice"]("seg_03_indian_scaling")
        ui["set_status"]("Ex 3-4: Indian ₹ Grouping (##,##,##0) & K / M / Lakhs Scale", "#FFD166")
        self.play(FadeOut(r2_box), run_time=0.25)

        ui["wait_until"](t0 + 4.72)
        hl(7, "#FFD166")
        set_formula_bar(self, fbar, "D4", "1500000  [Indian Comma Grouping]", "#FFD166")
        set_syntax_bar(self, sbar, "Ex 3: [$₹-4009] ##,##,##0 -> 2-digit Lakhs/Crores commas!", "#FFD166", font_size=6.9)
        r4_box = make_range_box(cells, ("B", 4), ("D", 4), color="#FFD166")
        self.play(Create(r4_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 4), "₹ 15,00,000", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.1)
        ui["set_mode_vars"]("Ex 3: 1500000 formats as ₹ 15,00,000 (not 1,500,000!)", "#FFD166", "Locale [$₹-4009] ##,##,##0 gives 2-2-3 Indian commas")
        ui["set_trace"]("Displays ₹ 15,00,000 visually; raw value stays 1500000!", "#FFD166")

        ui["wait_until"](t0 + 19.88)
        hl(8, "#4ECDC4")
        set_formula_bar(self, fbar, "D5", "1500000  [Scaled via 0!.00,\" L\"]", "#4ECDC4")
        set_syntax_bar(self, sbar, "Ex 4: , = ÷1000 (K) | ,, = ÷1M (M) | 0!.00,\" L\" = Lakhs", "#4ECDC4", font_size=6.7)
        r5_box = make_range_box(cells, ("B", 5), ("D", 5), color="#4ECDC4")
        self.play(Transform(r4_box, r5_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 5), "15.00 L", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.4)
        ui["set_mode_vars"]("Ex 4: \" K\"(÷1k) | \" M\"(÷1M) | 0!.00,\" L\" -> 15.00 L", "#4ECDC4", "Clean Executive MIS scaling without dividing real numbers!")
        ui["set_trace"]("Trailing comma divides display by 1000; 0!.00,\" L\" -> 15.00 L!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Ex5 Math-Safe Units & Ex6 Conditional Arrows ===
        t0, t_end = ui["start_voice"]("seg_04_units_arrows")
        ui["set_status"]("Ex 5-6: Math-Safe Unit Suffixes (#\" Kg\") & Cond Arrows", "#C792EA")
        self.play(FadeOut(r4_box), run_time=0.25)

        ui["wait_until"](t0 + 4.82)
        hl(10, "#C792EA")
        set_formula_bar(self, fbar, "D6", "25  [Format: #\" Kg\" -> SUM works!]", "#C792EA")
        set_syntax_bar(self, sbar, "Ex 5: #\" Kg\" appends unit visually while staying numeric!", "#C792EA", font_size=6.9)
        r6_box = make_range_box(cells, ("B", 6), ("D", 6), color="#C792EA")
        self.play(Create(r6_box), run_time=0.35)
        update_excel_cell(self, cells, ("D", 6), "25 Kg", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.4)
        update_excel_cell(self, cells, ("D", 8), "SUM = 25 Kg", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.1)
        ui["set_mode_vars"]("Ex 5: Store 25, format #\" Kg\" -> shows 25 Kg + SUM works!", "#C792EA", "Typing \"25 Kg\" breaks SUM; Custom Format keeps math alive")
        ui["set_trace"]("Also works for \"INV-\"0000, \"Units\", \"Hrs\" & GST rates!", "#C792EA")

        ui["wait_until"](t0 + 23.67)
        hl(11, "#C3E88D")
        self.play(FadeOut(r6_box), run_time=0.2)
        set_formula_bar(self, fbar, "B7", "[>=100][Green]▲ #,##0;[Red]▼ #,##0", "#C3E88D")
        set_syntax_bar(self, sbar, "Ex 6: Brackets [>=100] + [Green]/[Red] + Unicode ▲/▼!", "#C3E88D", font_size=6.9)
        update_excel_cell(self, cells, ("B", 7), "▲ 140 / ▼ 85", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=6.9)
        ui["set_mode_vars"]("Ex 6: Conditional [>=100][Green]▲ vs [Red]▼ inside 1 cell!", "#C3E88D", "Copy Unicode arrows ▲ ▼ for instant KPI variance tags")
        ui["set_trace"]("Embedded conditions color positive/negative variance automatically!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Timesheet [h]:mm, Stealth ;;; & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_time_hide_qr")
        ui["set_status"]("Pro Tricks: Elapsed Time [h]:mm, Stealth ;;; & Notes QR", "#F78C6C")

        ui["wait_until"](t0 + 3.73)
        hl(13, "#F78C6C")
        set_formula_bar(self, fbar, "D7", "[h]:mm  -> 28:30 (Total > 24 hrs!)", "#F78C6C")
        update_excel_cell(self, cells, ("D", 7), "28:30 hrs", text_color="#F78C6C", fill_color="#381A18", stroke_color="#F78C6C", font_size=7.3)
        ui["set_mode_vars"]("Timesheet Tip: [h]:mm shows 28:30 (hh:mm resets at 24h!)", "#F78C6C", "Brackets around [h] accumulate hours past 24:00 cleanly")
        ui["set_trace"]("Without [h], 28:30 displays wrongly as 04:30!", "#F78C6C")

        ui["wait_until"](t0 + 16.52)
        update_excel_cell(self, cells, ("B", 8), "(Hidden ;;;)", text_color="#8D9EC4", fill_color="#1B2133", stroke_color="#8D9EC4", font_size=7.0)
        ui["set_trace"]("Three semicolons (;;;) hide cell text on print & dashboards!", "#FFD166")

        ui["wait_until"](t0 + 22.55)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_custom_format_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR FORMAT CODES", font="Consolas", font_size=7.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Custom Format Masterclass", font_size=12.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 4-Section: Pos ; Neg ; Zero ; Text\n"
            "• Indian ₹ (##,##,##0) & Lakhs Scale\n"
            "• Math-Safe Units (#\" Kg\") & Arrows\n"
            "• Elapsed [h]:mm & Stealth Hide ;;;",
            font="Consolas",
            font_size=7.0,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/001_005_custom-number-formatting-and-styling/1",
            font="Consolas",
            font_size=4.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Format Codes Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "20_excel_custom_formatting_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelCustomFormattingCompleteBengali().render()
