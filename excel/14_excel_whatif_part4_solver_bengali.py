"""Bengali Excel Tutorial: What-If Analysis Part 4 (4K) — Excel Solver & Production Mix Optimization (Simplex LP, GRG Nonlinear, Evolutionary)."""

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
    "seg_01_enable_concept",
    "seg_02_three_pillars",
    "seg_03_production_mix",
    "seg_04_methods_reports",
    "seg_05_summary_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_enable_concept": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.05),
        ("আজ What-If Analysis Part 4: Excel Solver ও অপ্টিমাইজেশন মডেলিং!", 2.05, 8.18),
        ("Goal Seek কেবল ১টি সেল বদলায়; কিন্তু সীমাবদ্ধতার মধ্যে সর্বোচ্চ প্রফিটে চাই Solver!", 8.18, 25.77),
        ("চালু করতে: File > Options > Add-ins > Go > Solver Add-in টিক দিন (Data ট্যাব)!", 25.77, 36.912),
    ],
    "seg_02_three_pillars": [
        ("Solver-এ LP মডেল সাজানোর ৩টি মূল স্তম্ভ ধীরে ধীরে বুঝে নিন:", 0.00, 5.72),
        ("১) Set Objective: ফর্মুলা সেল (প্রফিটে Max, খরচে Min)।", 5.72, 15.65),
        ("২) By Changing Variable Cells: একাধিক ইনপুট সেল (চেয়ার ও টেবিল)।", 15.65, 24.68),
        ("৩) Constraints: <=, >=, Integer (পূর্ণসংখ্যা) ও Binary (0/1) শর্ত!", 24.68, 38.256),
    ],
    "seg_03_production_mix": [
        ("কারখানার Production Mix প্রজেক্ট: Chair=400, Table=600 টাকা প্রফিট।", 0.00, 13.25),
        ("সীমাবদ্ধতা: কাঠ <= 100 kg এবং শ্রমঘণ্টা <= 90 hrs।", 13.25, 20.58),
        ("শুরুতে 10 Chair, 10 Table-এ প্রফিট 10000 (কাঠ ও সময় অব্যবহৃত)।", 20.58, 28.73),
        ("Solve চাপলে: 20 Chair + 15 Table -> কাঠ 100, শ্রম 90 -> Max Profit = 17000!", 28.73, 39.504),
    ],
    "seg_04_methods_reports": [
        ("Solver-এর ৩টি Solving Method (মডেল অনুযায়ী বেছে নিন):", 0.00, 6.88),
        ("Simplex LP (সরলরৈখিক SUMPRODUCT), GRG Nonlinear (মসৃণ বক্ররেখা),", 6.88, 19.15),
        ("এবং Evolutionary (IF/VLOOKUP-এর মতো অ-সরলরৈখিক শর্তের জন্য)!", 19.15, 27.83),
        ("শেষে Answer ও Sensitivity রিপোর্টে প্রতি রিসোর্সের Shadow Price জানা যায়!", 27.83, 37.512),
    ],
    "seg_05_summary_qr": [
        ("What-If ৪-পার্ট সিরিজ সম্পন্ন: Goal Seek, Data Table, Scenario Manager ও Solver!", 0.00, 16.52),
        ("ফিন্যান্সিয়াল মডেলিং ও Solver শিটের জন্য QR স্ক্যান বা codernaccotax.co.in দেখুন!", 16.52, 27.432),
    ],
}

SOLVER_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Enable Solver Add-in (One-Time Setup):", "#82AAFF"),
    ("File > Options > Add-ins > Go > [x] Solver Add-in", "#C3E88D"),
    ("// 2. Three Optimization Pillars (Data > Solver):", "#7CE0F7"),
    ("  [1] Set Objective:   $D$3 (Max Profit / Min Cost)", "#7CE0F7"),
    ("  [2] Variable Cells:  $B$2:$C$2 (Chairs X, Tables Y)", "#7CE0F7"),
    ("  [3] Constraints:     Wood<=100, Labor<=90, X,Y=int", "#FFD166"),
    ("// 3. Linear Formulation (Production Mix LP):", "#C792EA"),
    ("Maximize Z = SUMPRODUCT(B3:C3, B2:C2)  // 400X+600Y", "#C792EA"),
    ("  Wood:  2X + 4Y <= 100   |  Labor: 3X + 2Y <= 90", "#8D9EC4"),
    ("  Binary (0/1) = Yes/No Project Selection Flag", "#8D9EC4"),
    ("// 4. Solving Engines & Management Reports:", "#F78C6C"),
    ("  - Simplex LP    -> Exact Global Opt (Linear only)", "#4ECDC4"),
    ("  - GRG Nonlinear -> Smooth Ratios | Evolutionary->IF", "#F78C6C"),
    ("  - Answer & Sensitivity Reports -> Shadow Price!", "#FFD166"),
]

SHEET_ROWS: list[list[str]] = [
    ["LP Parameter", "Chairs (X)", "Tables (Y)", "Total / Limit"],
    ["Units (Var Cells)", "10", "10", "Target: Max Z"],
    ["Profit / Unit", "400", "600", "Obj: 10000"],
    ["Wood (kg / unit)", "2", "4", "60 <= 100"],
    ["Labor (hrs / unit)", "3", "2", "50 <= 90"],
    ["Set Objective:", "$D$3 (Max)", "Variables:", "$B$2:$C$2"],
    ["Constraints:", "Wood/Labor", "Integer:", "B2:C2 = int"],
    ["Solving Method:", "Simplex LP", "Status:", "Ready"],
    ["Reports:", "--", "Optimal Profit:", "--"],
]


class ExcelWhatIfPart4SolverBengali(Scene):
    """4K Bengali Excel Tutorial: What-If Analysis Part 4 — Excel Solver & Production Mix Optimization."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "14_excel_whatif_part4_solver_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "What-If Analysis Part 4: Excel Solver",
            "Constrained Optimization, Simplex LP, GRG Nonlinear, Evolutionary & Production Mix",
            "Solver Formulation, Constraints & Engine Guide",
            "Manufacturing Production Mix LP Model",
            "Part 4 of What-If Series: Excel Solver Step-by-Step",
            "Objective (Max/Min) + Changing Variables + Constraints (<=, >=, int, bin)",
            "Simplex LP guarantees global optimum for linear SUMPRODUCT models",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel: fx Formula Bar + Dedicated SYNTAX/Path Bar + 14 Reference Lines
        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="D3", formula="=SUMPRODUCT(B3:C3, B2:C2)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Data > Analyze > Solver (Objective + Variables + Constraints)", color="#C3E88D",
        )
        code_mobs, code_ys = make_aligned_code_block(
            SOLVER_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.7, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Goal Seek = 1 variable  |  Solver = Many variables + Constraints!\nSensitivity Report Shadow Price = Profit gain per +1 unit resource",
            font="Consolas",
            font_size=7.6,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        # Right Panel: Production Mix LP Grid (A..D, Rows 1..9)
        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D"],
            col_widths=[1.54, 1.24, 1.24, 1.56],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=7.1,
        )

        # === SEGMENT 1: Enabling Solver & Concept ===
        t0, t_end = ui["start_voice"]("seg_01_enable_concept")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 8.2)
        hl(1, "#C3E88D")
        ui["set_mode_vars"]("Goal Seek = 1 cell  |  Solver = Multi-variable + Constraints!", "#7CE0F7", "Maximize Profit or Minimize Cost within real resource limits")

        ui["wait_until"](t0 + 25.8)
        set_syntax_bar(self, sbar, "File > Options > Add-ins > Go > [x] Solver Add-in", "#C3E88D")
        ui["set_trace"]("Once enabled, Solver appears under Data > Analyze!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 2: 3 Pillars of LP Optimization ===
        t0, t_end = ui["start_voice"]("seg_02_three_pillars")
        ui["set_status"]("Three Solver Pillars: Objective, Variables & Constraints", "#7CE0F7")

        ui["wait_until"](t0 + 5.8)
        hl(3, "#7CE0F7")
        obj_box = make_range_box(cells, ("D", 3), ("D", 3), color="#7CE0F7")
        self.play(Create(obj_box), run_time=0.35)
        ui["set_mode_vars"]("[1] Set Objective: Formula cell ($D$3) -> Max / Min / Value Of", "#7CE0F7", "Objective MUST be a formula connected to Variable Cells!")

        ui["wait_until"](t0 + 15.7)
        self.play(FadeOut(obj_box), run_time=0.2)
        var_box = make_range_box(cells, ("B", 2), ("C", 2), color="#C3E88D")
        self.play(Create(var_box), run_time=0.35)
        hl(4, "#7CE0F7")

        ui["wait_until"](t0 + 24.7)
        self.play(FadeOut(var_box), run_time=0.2)
        con_box = make_range_box(cells, ("D", 4), ("D", 5), color="#FFD166")
        self.play(Create(con_box), run_time=0.35)
        hl(5, "#FFD166")
        set_syntax_bar(self, sbar, "Constraints: <=, >=, =, int (Whole Units), bin (0/1 Yes-No)", "#FFD166", font_size=7.4)
        ui["set_trace"]("Use 'int' for physical items (Chairs) & 'bin' (0/1) for Yes/No choices!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Live Production Mix Optimization ===
        t0, t_end = ui["start_voice"]("seg_03_production_mix")
        ui["set_status"]("Production Mix LP: Maximizing Chair & Table Profit", "#C792EA")
        self.play(FadeOut(con_box), run_time=0.25)
        hl(7, "#C792EA")
        set_syntax_bar(self, sbar, "Maximize Z = 400*Chairs + 600*Tables | Wood<=100, Labor<=90", "#C792EA", font_size=7.3)

        ui["wait_until"](t0 + 20.6)
        ui["set_mode_vars"]("Before Solver: 10 Chairs + 10 Tables -> 10000 Profit (Slack left!)", "#FFD166", "Wood 60/100 kg unused (40 kg idle) | Labor 50/90 hrs (40 hrs idle)")

        ui["wait_until"](t0 + 28.8)
        set_formula_bar(self, fbar, "D3", "=SUMPRODUCT(B3:C3, B2:C2) -> Optimal 17000!", "#C3E88D")
        update_excel_cell(self, cells, ("B", 2), "20 (Opt)", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.5)
        update_excel_cell(self, cells, ("C", 2), "15 (Opt)", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.5)
        update_excel_cell(self, cells, ("D", 3), "Obj: 17000", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.5)
        update_excel_cell(self, cells, ("D", 4), "100 <= 100", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        update_excel_cell(self, cells, ("D", 5), "90 <= 90", text_color="#7CE0F7", fill_color="#102238", stroke_color="#7CE0F7", font_size=7.3)
        update_excel_cell(self, cells, ("D", 8), "Solved!", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.5)
        update_excel_cell(self, cells, ("D", 9), "17000 Max", text_color="#C3E88D", fill_color="#142A24", stroke_color="#C3E88D", font_size=7.5)
        ui["set_mode_vars"]("SOLVED! 20 Chairs + 15 Tables -> Max Profit = 17000!", "#C3E88D", "Both Wood (100/100) & Labor (90/90) utilized 100% efficiently!")
        ui["set_trace"]("20*400 + 15*600 = 8000 + 9000 = 17000 Global Optimum!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Solving Methods & Sensitivity Reports ===
        t0, t_end = ui["start_voice"]("seg_04_methods_reports")
        ui["set_status"]("Solving Methods (Simplex LP, GRG, Evolutionary) & Reports", "#F78C6C")

        ui["wait_until"](t0 + 6.9)
        hl(11, "#4ECDC4")
        set_syntax_bar(self, sbar, "Method 1: Simplex LP (Linear SUMPRODUCT -> Guaranteed Opt)", "#4ECDC4", font_size=7.3)
        ui["set_mode_vars"]("Simplex LP: Linear formulas | GRG Nonlinear: Smooth curves", "#4ECDC4", "Evolutionary: Non-smooth IF(), VLOOKUP(), MAX() genetic search")

        ui["wait_until"](t0 + 19.2)
        hl(12, "#F78C6C")

        ui["wait_until"](t0 + 27.9)
        hl(13, "#FFD166")
        update_excel_cell(self, cells, ("B", 9), "Ans / Sens", text_color="#FFD166", fill_color="#2E240B", stroke_color="#FFD166", font_size=7.3)
        ui["set_trace"]("Answer & Sensitivity Reports show binding limits + Shadow Price!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Full Series Recap & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("What-If 4-Part Series Complete! Solver & Modeling Notes QR", "#7CE0F7")
        ui["set_mode_vars"]("1: Goal Seek  |  2: Data Tables  |  3: Scenarios  |  4: Solver", "#7CE0F7", "Complete Financial Modeling & Constrained Optimization Mastery")

        ui["wait_until"](t0 + 16.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_excel_whatif_part4_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR WHAT-IF PART-4", font="Consolas", font_size=7.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("What-If Part 4: Excel Solver", font_size=12.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Objective, Variable Cells & Limits\n"
            "• Integer & Binary (0/1) Constraints\n"
            "• Simplex LP, GRG & Evolutionary\n"
            "• Answer & Sensitivity Shadow Price",
            font="Consolas",
            font_size=7.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/excel/topic/003_003_what-if-analysis-and-scenario-planning/8",
            font="Consolas",
            font_size=5.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Solver Optimization Online", font_size=13.5, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit link above for Solver LP workbooks!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "14_excel_whatif_part4_solver_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        ExcelWhatIfPart4SolverBengali().render()