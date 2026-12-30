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
    "seg_02_errors_hidden",
    "seg_03_cond_large",
    "seg_04_nested_kpi",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_anatomy": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখব অলরাউন্ডার ফাংশন AGGREGATE — ১৯টি ফর্মুলা ও ৮টি অপশন!", 0.00, 12.03),
        ("সাধারণ SUM বা SUBTOTAL একটিমাত্র #DIV/0! এরর পেলেই পুরো রিপোর্ট নষ্ট করে দেয়।", 12.03, 20.40),
        ("Syntax: =AGGREGATE(function_num, options, array, [k]) — এরর ও হিডেন রো বাদ দেয়!", 20.40, 31.416),
    ],
    "seg_02_errors_hidden": [
        ("প্রথমে দেখি ডার্টি ডেটা থেকে এরর ও হিডেন রো বাদ দেওয়ার জাদু!", 0.00, 4.58),
        ("উদাহরণ ১ (Option 6): =AGGREGATE(9, 6, B2:B6) -> #DIV/0! বাদ দিয়ে মোট = 2300!", 4.58, 22.77),
        ("উদাহরণ ২ (Option 7): ফিল্টার্ড/হিডেন রো (900) ও এরর দুটোই বাদ -> উত্তর = 1400!", 22.77, 33.216),
    ],
    "seg_03_cond_large": [
        ("উদাহরণ ৩: কন্ডিশনাল LARGE/SMALL — Ctrl+Shift+Enter অ্যারে ছাড়াই!", 0.00, 7.70),
        ("আমাদের শুধু East রিজিয়নের সর্বোচ্চ সেলস দরকার (B2:B6/(A2:A6=\"East\"))।", 7.70, 13.10),
        ("=AGGREGATE(14, 6, B2:B6/(A2:A6=\"East\"), 1) — West রো শূন্য দিয়ে ভাগ হয়ে #DIV/0! হয়।", 13.10, 24.30),
        ("Option 6 সব #DIV/0! এরর ইগনোর করে East-এর Top-1 অর্থাৎ 900 এনে দেয়!", 24.30, 34.872),
    ],
    "seg_04_nested_kpi": [
        ("এবার দেখি নেস্টেড সাবটোটাল প্রোটেকশন ও ডাইনামিক KPI সুইচার!", 0.00, 5.90),
        ("উদাহরণ ৪ (Option 3): Nested SUBTOTAL/AGGREGATE ডাবল-কাউন্ট হয় না + এরর/হিডেন বাদ!", 5.90, 16.95),
        ("উদাহরণ ৫ (KPI Switch): E1-এ 9 (SUM), 1 (AVG), বা 4 (MAX) বেছে ১ সেলেই সব রিপোর্ট!", 16.95, 33.072),
    ],
    "seg_05_summary_qr": [
        ("SUBTOTAL এরর দেখলেই থেমে যায়; কিন্তু AGGREGATE অপশন 6 ও 7 ড্যাশবোর্ডকে রাখে এরর-প্রুফ!", 0.00, 9.72),
        ("কন্ডিশনাল LARGE/SMALL ও ১ সেলে ১৯টি মেট্রিক — ডেটা অ্যানালিসিসের সেরা অস্ত্র!", 9.72, 18.08),
        ("বিস্তারিত ফাংশন টেবিল ও নোটসের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 18.08, 27.024),
    ],
}

AGGREGATE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Syntax: =AGGREGATE(fn_num, opt, array, [k])", "#82AAFF"),
    ("19 Functions (1=AVG, 4=MAX, 9=SUM, 14=LARGE)", "#C3E88D"),
    ("8 Ignore Options (3=All, 5=Hidden, 6=Err, 7=Both)", "#C3E88D"),
    ("// 2. Dirty Data & Filtered Dashboard Totals:", "#7CE0F7"),
    ("  Ex1: =AGGREGATE(9, 6, B2:B6)       // SkipErr=2300", "#7CE0F7"),
    ("  Ex2: =AGGREGATE(9, 7, B2:B6)       // Vis+Err=1400", "#FFD166"),
    ("// 3. Conditional LARGE/SMALL (No CSE Array!):", "#C792EA"),
    ("  Ex3: =AGGREGATE(14,6,B2:B6/(A2:A6=\"East\"),1)", "#C792EA"),
    ("       West -> div by 0 (#DIV/0!) -> Opt 6 skips!", "#8D9EC4"),
    ("       Top-1 East = 900  |  Top-2 East = 700", "#4ECDC4"),
    ("// 4. Nested Safety & Dynamic KPI Switcher:", "#F78C6C"),
    ("  Ex4: Opt 3 skips Nested SUBTOTAL + Hidden + Err", "#FFD166"),
    ("  Ex5: =AGGREGATE(E1, 7, B2:B6)      // 9/1/4/5 KPI", "#C3E88D"),
    ("// 5. Why It Beats SUBTOTAL: Error-Proof Analytics!", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Region", "Sales", "Row State", "AGGREGATE Demo"],
    ["East", "400", "Visible", "--"],
    ["West", "#DIV/0!", "Visible", "--"],
    ["East", "900", "Hidden", "--"],
    ["East", "700", "Visible", "--"],
    ["West", "300", "Visible", "--"],
    ["Sum(Opt 6):", "--", "VisSum(7):", "--"],
    ["Top1East(14):", "--", "KPI(E1=9):", "--"],
    ["Nested(Opt 3):", "--", "Vs SUBTOTAL:", "Error-Proof!"],
]


class ExcelAggregateCompleteBengali(Scene):
    """4K Bengali Excel Tutorial: Complete AGGREGATE Function Masterclass (Error-Proof & Filter-Aware)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "18_excel_aggregate_complete_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel AGGREGATE Function Masterclass",
            "Ignore Errors (Opt 6), Skip Hidden (Opt 7), Cond LARGE/SMALL & KPI Switcher",
            "AGGREGATE (19 Fns x 8 Options) Guide",
            "Dirty & Filtered Regional Sales (A1:D9)",
            "19 Statistical/Math Functions + 8 Ignore Options in 1 Engine",
            "=AGGREGATE(function_num, options, array, [k])",
            "Replaces SUBTOTAL, SUM, AVG, MAX & LARGE cleanly!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B7", formula="=AGGREGATE(fn_num, options, array, [k])"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=AGGREGATE(function_num, options, array, [k])", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            AGGREGATE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.6, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "SUBTOTAL crashes on #DIV/0!  |  AGGREGATE Opt 6/7 skips them!\nfn: 1=AVG, 4=MAX, 5=MIN, 9=SUM, 14=LARGE, 15=SMALL",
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
        ui["wait_until"](t0 + 12.03)
        hl(1, "#FF6B6B")
        err_box = make_range_box(cells, ("B", 3), ("B", 3), color="#FF6B6B")
        self.play(Create(err_box), run_time=0.35)
        update_excel_cell(self, cells, ("B", 3), "#DIV/0!", text_color="#FF6B6B", fill_color="#3A151B", stroke_color="#FF6B6B", font_size=7.3)
        ui["set_mode_vars"]("SUM & SUBTOTAL crash immediately if B3 contains #DIV/0!", "#FF6B6B", "1 bad cell breaks the entire KPI summary without Option 6/7")

        ui["wait_until"](t0 + 20.40)
        hl(0, "#82AAFF")
        self.play(FadeOut(err_box), run_time=0.2)
        ui["set_mode_vars"]("Syntax: =AGGREGATE(function_num, options, array, [k])", "#82AAFF", "19 fn numbers + 8 ignore options + optional [k] for LARGE/SMALL")
        ui["set_trace"]("fn 9 = SUM | opt 6 = Ignore Errors | opt 7 = Hidden + Errors!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Ex1 Option 6 (Ignore Errors) & Ex2 Option 7 (Hidden + Errors) ===
        t0, t_end = ui["start_voice"]("seg_02_errors_hidden")
        ui["set_status"]("Ex 1-2: Skip Errors (Option 6) & Skip Hidden + Errors (Option 7)", "#7CE0F7")

        ui["wait_until"](t0 + 4.58)
        hl(4, "#7CE0F7")
        set_formula_bar(self, fbar, "B7", "=AGGREGATE(9, 6, B2:B6)", "#7CE0F7")
        set_syntax_bar(self, sbar, "Ex 1: fn=9 (SUM), opt=6 (Skip Errors) -> 400+900+700+300", "#7CE0F7", font_size=7.0)
        rng_box = make_range_box(cells, ("B", 2), ("B", 6), color="#7CE0F7")
        self.play(Create(rng_box), run_time=0.4)
        update_excel_cell(self, cells, ("B", 7), "Sum = 2300", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        update_excel_cell(self, cells, ("D", 2), "Opt6: +400", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.1)
        update_excel_cell(self, cells, ("D", 3), "Skipped!", text_color="#FF6B6B", fill_color="#3A151B", stroke_color="#FF6B6B", font_size=7.2)
        ui["set_mode_vars"]("Ex 1: =AGGREGATE(9, 6, B2:B6) ignores #DIV/0! -> 2300!", "#7CE0F7", "Adds 400 + 900 + 700 + 300 cleanly without helper columns")
        ui["set_trace"]("Option 6 skips B3 (#DIV/0!) and sums clean numbers = 2300!", "#7CE0F7")

        ui["wait_until"](t0 + 22.77)
        hl(5, "#FFD166")
        set_formula_bar(self, fbar, "D7", "=AGGREGATE(9, 7, B2:B6)", "#FFD166")
        set_syntax_bar(self, sbar, "Ex 2: fn=9 (SUM), opt=7 (Skip Hidden Row 4 + #DIV/0!) = 1400", "#FFD166", font_size=6.8)
        update_excel_cell(self, cells, ("B", 4), "900 (Hide)", text_color="#8D9EC4", fill_color="#1B2133", stroke_color="#8D9EC4", font_size=7.0)
        update_excel_cell(self, cells, ("D", 4), "Hidden Out", text_color="#8D9EC4", fill_color="#1B2133", stroke_color="#8D9EC4", font_size=7.0)
        update_excel_cell(self, cells, ("D", 7), "Vis = 1400", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        ui["set_mode_vars"]("Ex 2: =AGGREGATE(9, 7, B2:B6) hides Row 4 (900) -> 1400!", "#FFD166", "400 + 700 + 300 = 1400 (Filtered rows & errors skipped!)")
        ui["set_trace"]("Option 7 is AutoFilter-ready + error-proof (2300 - 900 = 1400)!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Ex3 Conditional LARGE/SMALL Without CSE ===
        t0, t_end = ui["start_voice"]("seg_03_cond_large")
        ui["set_status"]("Ex 3: Conditional LARGE/SMALL (No Ctrl+Shift+Enter!)", "#C792EA")
        self.play(FadeOut(rng_box), run_time=0.25)

        ui["wait_until"](t0 + 7.7)
        hl(7, "#C792EA")
        update_excel_cell(self, cells, ("B", 4), "900", text_color="#EAEAF2", fill_color="#0F172A", stroke_color="#324370", font_size=7.3)
        east_box = make_range_box(cells, ("A", 2), ("B", 5), color="#C792EA")
        self.play(Create(east_box), run_time=0.35)
        ui["set_mode_vars"]("Goal: Top-1 (MAX) Sales for \"East\" Region ONLY (No CSE!)", "#C792EA", "Boolean test (A2:A6=\"East\") yields {1, 0, 1, 1, 0}")
        ui["set_trace"]("Ex 3: Dividing non-East by 0 -> #DIV/0! -> Option 6 skips!", "#C792EA")

        ui["wait_until"](t0 + 13.1)
        set_formula_bar(self, fbar, "B8", "=AGGREGATE(14,6,B2:B6/(A2:A6=\"East\"),1)", "#C792EA")
        set_syntax_bar(self, sbar, "fn=14 (LARGE), opt=6 (Skip #DIV/0!), array/(cond), k=1", "#C792EA", font_size=6.9)
        hl(8, "#8D9EC4")

        ui["wait_until"](t0 + 24.3)
        hl(9, "#4ECDC4")
        update_excel_cell(self, cells, ("B", 8), "Top1 = 900", text_color="#4ECDC4", fill_color="#10292D", stroke_color="#4ECDC4", font_size=7.3)
        update_excel_cell(self, cells, ("D", 5), "East2=700", text_color="#C792EA", fill_color="#26163B", stroke_color="#C792EA", font_size=7.1)
        ui["set_mode_vars"]("West -> /0 (#DIV/0!) -> Opt 6 skips -> East Max = 900!", "#4ECDC4", "Set k=2 at end for 2nd highest East (700); fn=15 for SMALL!")
        ui["set_trace"]("Works in ALL Excel versions (2010 to 365) without CSE keys!", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Ex4 Nested Safety & Ex5 Interactive KPI Switcher ===
        t0, t_end = ui["start_voice"]("seg_04_nested_kpi")
        ui["set_status"]("Ex 4-5: Nested Subtotal Protection & KPI Switcher Cell", "#F78C6C")
        self.play(FadeOut(east_box), run_time=0.25)

        ui["wait_until"](t0 + 5.9)
        hl(11, "#FFD166")
        update_excel_cell(self, cells, ("B", 9), "No DblCnt", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.2)
        ui["set_mode_vars"]("Ex 4: Opt 3 skips Nested SUBTOTAL + Err + Hidden!", "#FFD166", "Prevents accidental double-counting in section-wise reports!")
        ui["set_trace"]("Option 3 skips existing SUBTOTAL/AGGREGATE rows safely!", "#FFD166")

        ui["wait_until"](t0 + 16.95)
        hl(12, "#C3E88D")
        set_formula_bar(self, fbar, "D8", "=AGGREGATE(E1, 7, B2:B6)", "#C3E88D")
        set_syntax_bar(self, sbar, "Ex 5: E1 Dropdown = 9 (SUM), 1 (AVG), 4 (MAX), 5 (MIN)!", "#C3E88D", font_size=7.0)
        update_excel_cell(self, cells, ("D", 8), "E1=9->1400", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.2)
        ui["set_mode_vars"]("Ex 5: One KPI Cell switches SUM(9), AVG(1), MAX(4)!", "#C3E88D", "Link E1 dropdown to fn_num for instant Executive Dashboards")
        ui["set_trace"]("Pick 9 -> SUM, 1 -> AVERAGE, 4 -> MAX in a single cell!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("AGGREGATE Masterclass Complete! Error-Proof Reporting QR", "#7CE0F7")
        hl(13, "#4ECDC4")
        ui["set_mode_vars"]("Opt 6 (Err) | Opt 7 (Vis+Err) | Cond LARGE | 19-in-1 KPI", "#7CE0F7", "Upgrade SUBTOTAL -> AGGREGATE for crash-free MIS!")
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for full fn_num table!", "#4ECDC4")

        ui["wait_until"](t0 + 18.08)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_aggregate_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR AGGREGATE NOTES", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Excel AGGREGATE Masterclass", font_size=12.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Opt 6 (Ignore Errors) & Opt 7 (Both)\n"
            "• Conditional LARGE/SMALL (No CSE)\n"
            "• Nested Subtotal Safety (Opt 3)\n"
            "• 19-Function Dynamic KPI Switcher",
            font="Consolas",
            font_size=7.1,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/009_001_advanced-mathematical-arithmetic-and-aggregation-functions/1",
            font="Consolas",
            font_size=4.2,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study AGGREGATE Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "18_excel_aggregate_complete_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelAggregateCompleteBengali().render()
