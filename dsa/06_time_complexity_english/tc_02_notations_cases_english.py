"""English Complexity Series Part 2 (4K): Asymptotic Notations (Big-O, Omega, Theta, Little-o/omega) & Best/Avg/Worst."""

from pathlib import Path
import sys
import numpy as np
from manim import *

ROOT_DIR = Path(__file__).resolve().parents[2]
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
)

SEGMENT_IDS = [
    "seg_01_why_asymptotic",
    "seg_02_big_o_omega_theta",
    "seg_03_best_avg_worst",
    "seg_04_little_o_omega",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_why_asymptotic": [
        ("Welcome to Coder & AccoTax! Complexity Part 2: Big-O, Omega & Theta Bounds.", 0.000, 14.000),
        ("Exact count 4N^2 + 7N + 2 is machine-dependent -> Asymptotic Bounds as N -> inf!", 14.000, 29.496),
    ],
    "seg_02_big_o_omega_theta": [
        ("Big-O (O) = Upper Ceiling: f(n) <= c*g(n) | Omega (Ω) = Lower Floor >= c*g(n).", 0.000, 15.000),
        ("Big-Theta (Θ) = Tight Sandwich Bound when Upper == Lower (e.g., 2N+5 = Θ(N))!", 15.000, 28.680),
    ],
    "seg_03_best_avg_worst": [
        ("Linear Search [10,25,30,45,99]: Target 10 @ idx 0 => Best Ω(1) | Mid => Avg Θ(N).", 0.000, 20.000),
        ("Target missing or @ N-1 => scans all N items -> Worst Big-O(N) (Interviews ask!)", 20.000, 35.376),
    ],
    "seg_04_little_o_omega": [
        ("GATE Trap — Little-o (<): N = O(N) & N = O(N^2) TRUE, yet N = o(N) is FALSE!", 0.000, 16.000),
        ("Strict Inequality: N = o(N^2) TRUE (<) | N^2 = ω(N) TRUE (>)!", 16.000, 29.136),
    ],
    "seg_05_summary_qr": [
        ("Cheat Sheet: O(<=), Ω(>=), Θ(==), o(<), ω(>) | Cases = Inputs, Notations = Bounds!", 0.000, 13.000),
        ("Scan QR or visit codernaccotax.co.in for Asymptotic Proofs & Practice MCQs!", 13.000, 24.216),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Asymptotic Bounds as N -> Infinity:", "#82AAFF"),
    ("f(n) = 4n^2 + 7n + 2  ==>  Theta(n^2)", "#C3E88D"),
    ("Big-O (<=):   f(n) <= c*g(n)  [Upper Ceiling]", "#FF6B6B"),
    ("Omega (>=):   f(n) >= c*g(n)  [Lower Floor]", "#7CE0F7"),
    ("Theta (==):   c1*g <= f <= c2*g [Tight Bound]", "#4ECDC4"),
    ("// 2. Linear Search [10, 25, 30, 45, 99]:", "#FFD166"),
    ("for (int i = 0; i < N; i++) if (a[i] == k) return i;", "#C3E88D"),
    ("k = 10  (idx 0): 1 step     => Best Omega(1)", "#7CE0F7"),
    ("k = 30  (mid):   N/2 steps  => Avg  Theta(N)", "#FFD166"),
    ("k = 999 (miss):  N steps    => Worst Big-O(N)", "#FF6B6B"),
    ("// 3. Little-o (<) vs Big-O (<=) GATE Trap:", "#C792EA"),
    ("N = O(N)    [TRUE <=]  |  N = o(N)    [FALSE <]", "#FF6B6B"),
    ("N = o(N^2)  [TRUE < ]  |  N^2 = w(N)  [TRUE >]", "#C3E88D"),
    ("// Interviews always ask Worst-Case Big-O!", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Notation", "Math Meaning", "Example f(n)", "Truth", "Usage"],
    ["Big-O (O)", "f <= c*g (Upper)", "2n+5 = O(n), O(n^2)", "True <=", "Worst Ceiling"],
    ["Omega (Ω)", "f >= c*g (Lower)", "2n+5 = Ω(n), Ω(1)", "True >=", "Best Floor"],
    ["Theta (Θ)", "c1*g <= f <= c2*g", "2n+5 = Θ(n)", "Tight", "Exact Rate"],
    ["Best Case", "Min input luck", "Target @ idx 0", "1 step", "Omega(1)"],
    ["Avg Case", "Expected steps", "Target @ mid N/2", "N / 2", "Theta(N)"],
    ["WorstCase", "Max adversarial", "Missing or @ N-1", "N steps", "Big-O(N)!"],
    ["Little-o", "Strictly < (lim 0)", "n = o(n) is FALSE", "False!", "n = o(n^2)"],
    ["Little-w", "Strictly > (inf)", "n^2 = w(n) is TRUE", "True >", "Strict Grw"],
]


class TC02NotationsCasesEnglish(Scene):
    """4K English Complexity Part 2: Asymptotic Notations & Case Analysis."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_02_notations_cases_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 2: Big-O, Ω, Θ",
            "Upper/Lower/Tight Bounds, Little-o/omega & Best/Average/Worst Case",
            "Math Definitions & Linear Search",
            "Asymptotic Bounds & Cases Matrix",
            "1. Why Asymptotic? Machine-Independent Bounds",
            "Ignore constants & hardware as N -> infinity!",
            "Asymptotic notation captures true growth as N grows large!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Bound", formula="f(n) = 4n^2 + 7n + 2  ==>  Theta(n^2)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="O(<=) | Omega(>=) | Theta(==) | o(<) | omega(>)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Note: Best/Avg/Worst describe INPUT cases; O / Ω / Θ describe BOUNDS!\nEvery function f(n) can have Best Ω(1), Avg Θ(N), and Worst O(N)!",
            font="Consolas",
            font_size=6.7,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def sync_step(line_idx: int, col: str, cell_ref: str, formula: str, syntax: str, mode_txt: str, vars_txt: str, trace_txt: str, cells_specs=None, extra_anims=None, run_time: float = 0.45):
            nt = Text(trace_txt, font_size=15.0, color=col).move_to(ui["trace_text"].get_center())
            nb = SurroundingRectangle(nt, color=col, buff=0.13, corner_radius=0.08)
            anims = [
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                Transform(fbar["name_lbl"], Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(fbar["name_box"].get_center())),
                Transform(fbar["formula_lbl"], Text(formula, font="Consolas", font_size=10.0, color=col, weight=BOLD).move_to(fbar["f_anchor"], aligned_edge=LEFT)),
                fbar["outer"].animate.set_stroke(col),
                Transform(sbar["syn_lbl"], Text(syntax, font="Consolas", font_size=6.7, color=col, weight=BOLD).move_to(sbar["s_anchor"], aligned_edge=LEFT)),
                sbar["outer"].animate.set_stroke(col),
                sbar["tag_box"].animate.set_stroke(col),
                Transform(ui["mode_txt"], Text(mode_txt, font_size=13.5, color=col, weight=BOLD).move_to(ui["mode_pill"].get_center())),
                Transform(ui["vars_txt"], Text(vars_txt, font="Consolas", font_size=12.6, color="#EAEAF2").move_to(ui["vars_pill"].get_center())),
                Transform(ui["trace_text"], nt),
                Transform(ui["trace_box"], nb),
            ]
            if cells_specs:
                for addr, val, tc, fc, sc, fsz in cells_specs:
                    rect, txt, pos = cells[addr]
                    nc = Text(val, font="Consolas", font_size=fsz, color=tc, weight=BOLD).move_to(pos).set_z_index(7)
                    anims.append(rect.animate.set_fill(fc, opacity=0.95).set_stroke(sc, width=2.0))
                    anims.append(Transform(txt, nc))
            if extra_anims:
                anims.extend(extra_anims)
            self.play(*anims, run_time=run_time)

        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D", "E"],
            col_widths=[0.96, 1.24, 1.36, 0.84, 1.02],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.5,
        )

        # === SEGMENT 1: Why Asymptotic ===
        t0, t_end = ui["start_voice"]("seg_01_why_asymptotic")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.5)
        r_box = make_range_box(cells, ("A", 2), ("E", 4), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "Asymp", "4n^2 + 7n + 2 -> Drop constants -> Theta(n^2)",
            "Compare curve shapes as N approaches infinity!",
            "1. Machine-Independent Growth Curves",
            "Constants vanish at large N -> clean math bounds!",
            "Asymptotic notations let us compare algorithms cleanly!",
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Big-O, Omega, Theta ===
        t0, t_end = ui["start_voice"]("seg_02_big_o_omega_theta")
        ui["set_status"]("Big-O (Upper), Big-Omega (Lower) & Big-Theta (Tight)", "#4ECDC4")

        sync_step(
            4, "#4ECDC4", "O/Ω/Θ", "Big-O (<=), Omega (>=), Theta (Tight ==)",
            "2n+5 has upper O(n) and lower Omega(n) => Tight Theta(n)!",
            "2. Big-O (Ceiling), Omega (Floor), Theta (Tight)",
            "f(n) = 2n + 5 is bounded tightly between c1*n and c2*n!",
            "Upper == Lower gives exact Tight Bound Big-Theta!",
            cells_specs=[((c, 4), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.5) for c, v in zip(("A", "B", "C", "D", "E"), ("Theta (Θ)", "c1*g <= f <= c2*g", "2n+5 = Θ(n)", "Tight", "Exact Rate"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Best, Average & Worst Cases ===
        t0, t_end = ui["start_voice"]("seg_03_best_avg_worst")
        ui["set_status"]("Linear Search [10,25,30,45,99]: Best, Avg & Worst", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 5), ("E", 7), color="#7CE0F7")
        sync_step(
            7, "#7CE0F7", "Best", "Target=10 @ idx 0 => 1 step = Best Case Omega(1)",
            "Lucky first element stops loop in constant 1 check!",
            "3. Best Case Omega(1) vs Avg Theta(N)",
            "Best: idx 0 (1 step) | Avg: middle (N/2 = Theta(N))",
            "Target at index 0 gives Best Case Omega(1)!",
            extra_anims=[Transform(r_box, b2)],
        )

        ui["wait_until"](t0 + 21.0)
        sync_step(
            9, "#FF6B6B", "Worst", "Target Missing / @ End => N steps = Worst Big-O(N)",
            "Interviews ALWAYS ask Worst-Case Big-O guarantee!",
            "3. Worst Case Big-O(N): Max Adversarial Input",
            "Target absent -> scans all N items -> Big-O(N)!",
            "Interviews care about Worst-Case Big-O guarantee!",
            cells_specs=[((c, 7), v, "#FF6B6B", "#3A151B", "#FF6B6B", 6.5) for c, v in zip(("A", "B", "C", "D", "E"), ("WorstCase", "Max adversarial", "Missing or @ N-1", "N steps", "Big-O(N)!"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Little-o & Little-omega ===
        t0, t_end = ui["start_voice"]("seg_04_little_o_omega")
        ui["set_status"]("Exam / GATE Concept: Little-o (<) & Little-omega (>)", "#C792EA")

        b3 = make_range_box(cells, ("A", 8), ("E", 9), color="#C792EA")
        sync_step(
            12, "#C792EA", "Lit-o", "N = O(N) TRUE, N = o(N) FALSE! N = o(N^2) TRUE!",
            "Little-o means STRICTLY smaller (<), never equal (==)!",
            "4. Little-o (<) vs Big-O (<=) Exam Trap",
            "N = o(N^2) TRUE | N = o(N) FALSE | N^2 = ω(N) TRUE",
            "Big-O allows equality (<=), Little-o requires strict (<)!",
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 2 Notations Cheat Sheet & Study QR", "#FFD166")

        sync_step(
            2, "#FFD166", "Recap", "O(<=) | Ω(>=) | Θ(==) | o(<) | ω(>)",
            "Worst-Case Big-O gives strict upper performance ceiling!",
            "5. Asymptotic Notations & Case Mastery",
            "Next Part 3: Loops & Dependent Summations!",
            "Remember: Cases = Inputs, Notations = Bounds!",
        )

        ui["wait_until"](t0 + 12.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_02_notations_cases.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR NOTATIONS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 2: Big-O, Ω & Θ", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Big-O (<=), Omega (>=), Theta (==)\n"
            "• Best Ω(1), Avg Θ(N), Worst O(N)\n"
            "• Little-o Strictly (<): n != o(n)\n"
            "• Interviews Ask Worst-Case Big-O",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_001_asymptotic-notations-and-mathematical-bounds/10",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Asymptotic Proofs Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
            FadeIn(notes_card),
            FadeIn(qr_bg),
            FadeIn(qr_img),
            FadeIn(qr_cap),
            FadeIn(notes_hdr),
            FadeIn(notes_pts),
            FadeIn(url_pill),
            FadeIn(url_txt),
            run_time=0.80,
        )
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Proofs & MCQs!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_02_notations_cases_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC02NotationsCasesEnglish().render()
