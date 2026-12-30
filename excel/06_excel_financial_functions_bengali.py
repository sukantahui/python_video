"""Bengali Excel Tutorial Part 6 (4K): Financial Functions (PMT, IPMT, PPMT, FV, PV, NPER, RATE, NPV, IRR, SLN, DDB)."""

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
    "seg_01_pmt_emi",
    "seg_02_fv_pv",
    "seg_03_npv_irr",
    "seg_04_sln_ddb",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_pmt_emi": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.98),
        ("আজ এক্সেল ফাংশনস Part 6: ফিন্যান্সিয়াল ফাংশনস ও অ্যাকাউন্টিং মডেলিং।", 1.98, 8.40),
        ("প্রথমেই ঋণের মাসিক কিস্তি (EMI)-র জন্য PMT ফাংশন।", 8.40, 13.78),
        ("Syntax: =PMT(rate, nper, pv, [fv], [type])—", 13.78, 22.83),
        ("বার্ষিক সুদকে 12 দিয়ে ভাগ ও বছরকে 12 দিয়ে গুণ করে মাসিক হিসাব!", 22.83, 31.48),
        ("100000 টাকা, 12% সুদে 12 মাসে EMI = -8884.88 (Outflow মাইনাসে)।", 31.48, 43.98),
        ("Month 1: সুদ IPMT = -1000 ও আসল PPMT = -7884.88!", 43.98, 54.648),
    ],
    "seg_02_fv_pv": [
        ("এবার Time Value of Money বোঝার জন্য FV ও PV ফাংশন।", 0.00, 4.35),
        ("FV Syntax: =FV(rate, nper, pmt, [pv], [type])—", 4.35, 14.62),
        ("মাসে 5000 টাকা SIP, 12% হারে 12 মাসে Future Value = 63412.52!", 14.62, 25.27),
        ("PV Syntax: =PV(rate, nper, pmt, [fv], [type])—", 25.27, 35.23),
        ("5 বছর পর 10% সুদে 100000 পেতে আজ 62092.13 টাকা জমা দিতে হবে!", 35.23, 44.784),
    ],
    "seg_03_npv_irr": [
        ("এখন প্রজেক্ট মূল্যায়নের দুটি প্রধান সূত্র—NPV ও IRR!", 0.00, 5.78),
        ("NPV Syntax: =NPV(rate, value1, [value2]) + Initial_Outflow।", 5.78, 16.52),
        ("সতর্কতা: Excel-এর NPV শুধু Year 1 থেকে ভবিষ্যতের আয় ডিসকাউন্ট করে!", 16.52, 24.55),
        ("তাই Year 0 (-100000) বাইরে যোগ করলে 10% হারে Net NPV = 7738.54!", 24.55, 35.92),
        ("IRR Syntax: =IRR(values, [guess])—Year 0 সহ রেঞ্জ দিলে IRR = 14.33%!", 35.92, 47.664),
    ],
    "seg_04_sln_ddb": [
        ("এবার স্থায়ী সম্পদের অবচয় বা Depreciation হিসাবের পদ্ধতি।", 0.00, 4.85),
        ("SLN Syntax: =SLN(cost, salvage, life)—", 4.85, 12.50),
        ("Cost 50000, Salvage 5000, Life 5 হলে প্রতি বছর সমান অবচয় = 9000!", 12.50, 22.05),
        ("DDB Syntax: =DDB(cost, salvage, life, period, [factor])—", 22.05, 32.78),
        ("Year 1 অবচয় = 20000 ও Year 2 = 12000 (শুরুতে অবচয় বেশি)!", 32.78, 41.808),
    ],
    "seg_05_summary_qr": [
        ("Part 6 সারাংশ: EMI ও সুদ-আসল আলাদা করতে PMT, IPMT ও PPMT।", 0.00, 8.93),
        ("FV ও PV দিয়ে মূল্য নির্ণয়, আর মেয়াদ/সুদে NPER ও RATE কাজে লাগে।", 8.93, 17.83),
        ("প্রজেক্ট মূল্যায়নে NPV ও IRR, এবং অবচয়ে SLN ও DDB অপরিহার্য।", 17.83, 25.90),
        ("Financial Modeling নোটস ও শিটের জন্য QR স্ক্যান বা codernaccotax.co.in ভিজিট করুন!", 25.90, 35.304),
    ],
}

FIN_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Loan EMI & Amortization Split (Outflow = Negative):", "#82AAFF"),
    ("=PMT(rate, nper, pv, [fv], [type]) -> Monthly EMI", "#C3E88D"),
    ("=IPMT(rate, per, nper, pv) | =PPMT(rate,per,nper,pv)", "#FFD166"),
    ("// 2. Time Value of Money (Future & Present Value):", "#7CE0F7"),
    ("=FV(rate, nper, pmt, [pv], [type])  -> SIP / RD Value", "#7CE0F7"),
    ("=PV(rate, nper, pmt, [fv], [type])  -> Present Value", "#7CE0F7"),
    ("=NPER(rate,pmt,pv,[fv]) | =RATE(nper,pmt,pv,[fv])", "#8D9EC4"),
    ("// 3. Capital Budgeting (NPV Year-0 Outflow Rule!):", "#C792EA"),
    ("=NPV(rate, val1, val2, ...) + Initial_Outflow", "#C792EA"),
    ("=IRR(values, [guess])   -> Includes Year 0 in range!", "#4ECDC4"),
    ("// 4. Fixed Asset Depreciation:", "#F78C6C"),
    ("=SLN(cost, salvage, life)            -> Equal / Year", "#F78C6C"),
    ("=DDB(cost, salvage, life, period, [factor]) -> Fast", "#F78C6C"),
    ("  Sign Rule: Outflow (-)  |  Inflow (+)  |  Yr->Mo (/12)", "#8D9EC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Metric / Period", "CashFlow (CF)", "Loan / Asset", "Output / Note"],
    ["Yr 0 (Outflow)", "-100000", "Loan: 1L @12%", "12 Months"],
    ["Yr 1 Inflow", "40000", "SIP: -5000/mo", "Rate: 1%/mo"],
    ["Yr 2 Inflow", "50000", "Cost: 50000", "Goal: 1L (5Y)"],
    ["Yr 3 Inflow", "40000", "Salv:5K, L:5Y", "Hurdle: 10%"],
    ["PMT (12m):", "--", "M1 Split:", "--"],
    ["FV (12m SIP):", "--", "PV (5Y@10%):", "--"],
    ["Net NPV(10%):", "--", "IRR(B2:B5):", "--"],
    ["SLN (Annual):", "--", "DDB(Yr1/Yr2):", "--"],
]


class ExcelFinancialFunctionsBengali(Scene):
    """4K Bengali Excel Part-6 tutorial with SYNTAX bar for PMT, IPMT, PPMT, FV, PV, NPER, RATE, NPV, IRR, SLN & DDB."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "06_excel_financial_functions_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Excel Part 6 (Financial Functions)",
            "PMT, IPMT, PPMT, FV, PV, NPER, RATE, NPV, IRR, SLN & DDB",
            "Live Formula Bar (fx) + Formal Syntax Guide",
            "Loan, Investment, Capital Budgeting & Asset Sheet",
            "Every formula shown with formal SYNTAX + Exact Excel Math",
            "Cashflow Sign Convention: Cash Outflow (-)  |  Cash Inflow (+)",
            "Annual Rate / 12 & Years * 12 for monthly EMI / SIP",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX Bar + 14 Syntax Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="B6", formula="=PMT(12%/12, 12, 100000)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="=PMT(rate, nper, pv, [fv], [type])", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            FIN_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.8, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "EMI Rule: Annual Rate/12 & Years*12  |  PMT = IPMT + PPMT\nNPV Trap: Discount Yr 1..N inside NPV(), add Yr 0 outside!",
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

        # Right Panel: Financial Worksheet Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.48, 1.34, 1.38, 1.38],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.5,
        )

        # === SEGMENT 1: Loan EMI (PMT, IPMT, PPMT) ===
        t0, t_end = ui["start_voice"]("seg_01_pmt_emi")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 13.8)
        hl(1, "#C3E88D")
        set_syntax_bar(self, sbar, "=PMT(rate, nper, pv, [fv], [type])", "#C3E88D")
        loan_box = make_range_box(cells, ("C", 2), ("D", 2), color="#C3E88D")
        self.play(Create(loan_box), run_time=0.45)

        ui["wait_until"](t0 + 23.0)
        ui["set_mode_vars"]("rate = 12% / 12 = 1% per month  |  nper = 12 months", "#C3E88D", "Always match rate period & nper period (Monthly vs Yearly)")

        ui["wait_until"](t0 + 31.5)
        update_excel_cell(self, cells, ("B", 6), "-8884.88", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_trace"]("Negative (-) = Cash Outflow! Use = -PMT(...) to show positive EMI", "#C3E88D")

        ui["wait_until"](t0 + 44.0)
        hl(2, "#FFD166")
        set_syntax_bar(self, sbar, "=IPMT / =PPMT(rate, per, nper, pv)", "#FFD166", font_size=8.3)
        set_formula_bar(self, fbar, "D6", "=IPMT(1%,1,12,100000) & =PPMT(1%,1,12,100000)", "#FFD166")
        update_excel_cell(self, cells, ("D", 6), "-1K / -7884.88", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=6.8)
        ui["set_mode_vars"]("Month 1 Check: IPMT (-1000) + PPMT (-7884.88) = -8884.88!", "#FFD166", "Interest decreases every month as Principal reduces")
        ui["wait_until"](t_end)

        # === SEGMENT 2: FV & PV ===
        t0, t_end = ui["start_voice"]("seg_02_fv_pv")
        ui["set_status"]("Time Value of Money: Future Value (FV) & Present Value (PV)", "#7CE0F7")
        self.play(FadeOut(loan_box), run_time=0.3)

        ui["wait_until"](t0 + 4.4)
        hl(4, "#7CE0F7")
        set_syntax_bar(self, sbar, "=FV(rate, nper, pmt, [pv], [type])", "#7CE0F7")
        set_formula_bar(self, fbar, "B7", "=FV(12%/12, 12, -5000)", "#7CE0F7")
        ui["wait_until"](t0 + 14.6)
        update_excel_cell(self, cells, ("B", 7), "63412.52", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.8)
        ui["set_mode_vars"]("Monthly -5000 SIP @12% p.a. grows to 63412.52 in 12 mos!", "#7CE0F7", "type=0 (End of period default) | type=1 (Beginning)")

        ui["wait_until"](t0 + 25.3)
        hl(5, "#7CE0F7")
        set_syntax_bar(self, sbar, "=PV(rate, nper, pmt, [fv], [type])", "#7CE0F7")
        set_formula_bar(self, fbar, "D7", "=PV(10%, 5, 0, 100000)", "#7CE0F7")
        ui["wait_until"](t0 + 35.2)
        update_excel_cell(self, cells, ("D", 7), "-62092.13", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.6)
        ui["set_trace"]("Lump-sum PV: Invest 62092.13 today @10% -> 100000 in 5 Years!", "#7CE0F7")
        ui["wait_until"](t_end)

        # === SEGMENT 3: NPV & IRR ===
        t0, t_end = ui["start_voice"]("seg_03_npv_irr")
        ui["set_status"]("Capital Budgeting: NPV() Day-0 Outflow Rule & IRR()", "#C792EA")

        ui["wait_until"](t0 + 5.8)
        hl(8, "#C792EA")
        set_syntax_bar(self, sbar, "=NPV(rate, val1, [val2], ...) + Initial_Outflow", "#C792EA", font_size=8.0)
        set_formula_bar(self, fbar, "B8", "=NPV(10%, B3:B5) + B2", "#C792EA")
        cf_in_box = make_range_box(cells, ("B", 3), ("B", 5), color="#C792EA")
        self.play(Create(cf_in_box), run_time=0.4)

        ui["wait_until"](t0 + 16.5)
        ui["set_mode_vars"]("CRITICAL: NPV() discounts Yr 1..3 ONLY (107738.54)!", "#C792EA", "NEVER put Year 0 (-100000) inside NPV() brackets!")

        ui["wait_until"](t0 + 24.6)
        update_excel_cell(self, cells, ("B", 8), "7738.54", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.8)
        ui["set_trace"]("Add B2 (-100000) outside -> Net NPV = +7738.54 (Profitable!)", "#C3E88D")

        ui["wait_until"](t0 + 35.9)
        self.play(FadeOut(cf_in_box), run_time=0.25)
        cf_all_box = make_range_box(cells, ("B", 2), ("B", 5), color="#4ECDC4")
        self.play(Create(cf_all_box), run_time=0.35)
        hl(9, "#4ECDC4")
        set_syntax_bar(self, sbar, "=IRR(values, [guess])", "#4ECDC4")
        set_formula_bar(self, fbar, "D8", "=IRR(B2:B5)", "#4ECDC4")
        update_excel_cell(self, cells, ("D", 8), "14.33%", text_color="#4ECDC4", fill_color="#0F262A", stroke_color="#4ECDC4", font_size=7.8)
        ui["set_mode_vars"]("IRR(B2:B5) includes Year 0 inside range -> 14.33% > 10%!", "#4ECDC4", "Needs at least one (-) outflow & one (+) inflow")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Asset Depreciation (SLN & DDB) ===
        t0, t_end = ui["start_voice"]("seg_04_sln_ddb")
        ui["set_status"]("Fixed Asset Depreciation: SLN() vs DDB()", "#F78C6C")
        self.play(FadeOut(cf_all_box), run_time=0.3)

        ui["wait_until"](t0 + 4.9)
        hl(11, "#F78C6C")
        set_syntax_bar(self, sbar, "=SLN(cost, salvage, life)", "#F78C6C")
        set_formula_bar(self, fbar, "B9", "=SLN(50000, 5000, 5)", "#F78C6C")
        asset_box = make_range_box(cells, ("C", 4), ("C", 5), color="#F78C6C")
        self.play(Create(asset_box), run_time=0.4)

        ui["wait_until"](t0 + 12.5)
        update_excel_cell(self, cells, ("B", 9), "9000 / Yr", text_color="#F78C6C", fill_color="#2D1B12", stroke_color="#F78C6C", font_size=7.4)
        ui["set_mode_vars"]("SLN = (50000 - 5000) / 5 = 9000 fixed each year", "#F78C6C", "Straight-line charges uniform depreciation annually")

        ui["wait_until"](t0 + 22.1)
        hl(12, "#FFD166")
        set_syntax_bar(self, sbar, "=DDB(cost, salvage, life, period, [factor])", "#FFD166", font_size=8.1)
        set_formula_bar(self, fbar, "D9", "=DDB(50000, 5000, 5, 1)", "#FFD166")

        ui["wait_until"](t0 + 32.8)
        update_excel_cell(self, cells, ("D", 9), "20K / 12K", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.4)
        ui["set_trace"]("DDB accelerates write-off: Yr 1 = 20000, Yr 2 = 12000!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 6 Recap & Financial Modeling Notes + Practice QR", "#7CE0F7")
        self.play(FadeOut(asset_box), run_time=0.3)
        hl(6, "#7CE0F7")
        set_syntax_bar(self, sbar, "=NPER(rate, pmt, pv, [fv]) | =RATE(nper, pmt, pv, [fv])", "#7CE0F7", font_size=7.6)
        ui["set_mode_vars"]("PMT/IPMT/PPMT (Loans) | FV/PV/NPER/RATE (TVM)", "#7CE0F7", "NPV/IRR (Capital Budgeting) | SLN/DDB (Depreciation)")

        ui["wait_until"](t0 + 25.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_part6_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR EXCEL PART-6", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Financial Functions — Study Guide", font_size=13.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• PMT(), IPMT(), PPMT() Loan EMI Split\n"
            "• FV(), PV(), NPER(), RATE() TVM Core\n"
            "• NPV() Day-0 Outflow Rule & IRR()\n"
            "• SLN() & DDB() Asset Depreciation",
            font="Consolas",
            font_size=7.8,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/003_001_financial-functions-in-excel-basic-to-professional/0",
            font="Consolas",
            font_size=5.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Financial Functions & Models Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Financial Modeling workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "06_excel_financial_functions_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelFinancialFunctionsBengali().render()
