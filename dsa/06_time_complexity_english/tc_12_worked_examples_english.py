"""English Complexity Series Part 12 (4K): Grand Finale - 10 Tricky Code Snippets Solved Live!"""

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
    "seg_01_exam_intro",
    "seg_02_snippets_1_to_4",
    "seg_03_snippets_5_to_7",
    "seg_04_snippets_8_to_10",
    "seg_05_mastery_qr",
]

SEGMENT_CUES = {
    "seg_01_exam_intro": [
        ("Welcome to Coder & AccoTax! Complexity Part 12 Grand Finale: 10 Tricky Snippets!", 0.000, 11.500),
        ("Exam, Viva & Interview loop bounds, steps & recursion solved live!", 11.500, 21.720),
    ],
    "seg_02_snippets_1_to_4": [
        ("#1: i+=2 => O(N) | #2: j*=2 => O(log N) | #3: N * log N => O(N log N)!", 0.000, 29.500),
        ("#4: Sequential Loops N + N^2 + N log N => Dominant O(N^2)!", 29.500, 38.952),
    ],
    "seg_03_snippets_5_to_7": [
        ("#5: j=0..i => N(N-1)/2 = O(N^2) | #6: Persistent j++ => Amortized O(N)!", 0.000, 20.000),
        ("Non-reset while j++ never resets to 0 -> Total moves <= N => O(N)!", 20.000, 34.500),
        ("#7: i*i < N => O(sqrt(N)) Square-Root Bound!", 34.500, 43.200),
    ],
    "seg_04_snippets_8_to_10": [
        ("#8: j+=i => Harmonic O(N log N)!", 0.000, 16.500),
        ("#9: f(n-1) called twice per step => Exponential O(2^N) Tree!", 16.500, 26.500),
        ("#10: N-loop + n/=2 => N + N/2 + N/4 + ... = 2N => Linear O(N)!", 26.500, 43.008),
    ],
    "seg_05_mastery_qr": [
        ("Congratulations! All 12 Parts of Time & Space Complexity Series Complete!", 0.000, 15.000),
        ("Scan QR or visit codernaccotax.co.in for Complexity Solver, Quiz & Notes!", 15.000, 27.144),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("#1: for(i=0; i<n; i+=2)           // O(N)", "#C3E88D"),
    ("#2: for(j=1; j<n; j*=2)           // O(log N)", "#7CE0F7"),
    ("#3: for(n) for(j=1; j<n; j*=2)    // O(N log N)", "#82AAFF"),
    ("#4: Loop(N); Loop(N^2); Loop(NlgN)// O(N^2)", "#FFD166"),
    ("#5: for(i<n) for(j=0; j<i; j++)   // O(N^2)", "#FF6B6B"),
    ("#6: for(i<n) while(j<n&&ok) j++;  // O(N) Amort!", "#C3E88D"),
    ("#7: for(i=1; i*i<n; i++)          // O(sqrt N)", "#4ECDC4"),
    ("#8: for(i=1..n) for(j=i..n; j+=i) // O(N log N)", "#82AAFF"),
    ("#9: f(n) { f(n-1); f(n-1); }      // O(2^N) Exp!", "#FF6B6B"),
    ("#10: while(n>1){ for(n)op; n/=2; }// O(N) Geom!", "#C792EA"),
    ("// Checklist: 1.Check step += / *=", "#7CE0F7"),
    ("// 2.Check if inner var resets each outer step", "#FFD166"),
    ("// 3.Geometric halve + N work = 2N = O(N)!", "#C3E88D"),
    ("// Congrats: All 12 Complexity Parts Mastered!", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["#", "Snippet Pattern", "Key Trick", "Exact Sum", "Big-O"],
    ["#1", "for(i=0;i<N;i+=2)", "Const step 2", "N / 2", "O(N)"],
    ["#2", "for(j=1;j<N;j*=2)", "Powers of 2", "2^k = N", "O(log N)"],
    ["#3", "N-loop * j*=2", "Mult N * logN", "N * log2(N)", "O(N log N)"],
    ["#4", "Seq: N, N^2, NlgN", "Max dominates", "N^2 wins", "O(N^2)"],
    ["#5", "j=0..i Triangular", "0+1+2+..+(N-1)", "N(N-1)/2", "O(N^2)"],
    ["#6", "Non-reset while j++", "j stops at N", "Total <= 2N", "O(N)"],
    ["#7", "i*i < N loop", "i < N^(1/2)", "sqrt(N)", "O(sqrt N)"],
    ["#8", "j+=i & #9/#10 Mix", "Harm / 2^N / 2N", "NlgN / 2^N / N", "Check Row!"],
]


class TC12WorkedExamplesEnglish(Scene):
    """4K English Complexity Part 12: 10 Tricky Snippets Solved Live."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_12_worked_examples_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Complexity Part 12: 10 Worked Examples",
            "Grand Finale: 10 Classic Exam & Coding Interview Snippets Solved Live",
            "10 Tricky Code Snippets (#1 - #10)",
            "Live Answer Key & Proof Matrix",
            "Grand Finale: 10 Tricky Interview & Exam Drills",
            "Spot step changes, non-reset pointers, Harmonic & Geometric sums!",
            "Test every rule from Parts 1-11 on 10 tricky code snippets!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Exam10", formula="10 Real Exam Snippets -> Inspect Bound, Step & Reset!"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Check: i+=c -> N | i*=2 -> logN | j+=i -> NlgN | no-reset -> O(N)", color="#FFD166"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "#6 & #10 trap 90% of students: non-reset while(j<n) is O(N),\nand while(n>1){loop(n); n/=2;} sums N+N/2+... = 2N = O(N)!",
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
            col_widths=[0.46, 1.32, 1.18, 1.24, 1.22],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.3,
        )

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_exam_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )
        ui["wait_until"](t0 + 11.5)
        r_box = make_range_box(cells, ("A", 2), ("E", 5), color="#C3E88D")
        self.play(Create(r_box), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Snippets #1 - #4 ===
        t0, t_end = ui["start_voice"]("seg_02_snippets_1_to_4")
        ui["set_status"]("Snippets #1-#4: Step +=2, *=2, N*logN & Sequential Max", "#C3E88D")
        sync_step(
            2, "#C3E88D", "#1-#4", "#1:O(N) | #2:O(logN) | #3:O(N logN) | #4:O(N^2)",
            "Multiplying j*=2 halves distance -> logN | Seq keeps max power!",
            "Snippets #1 to #4: Basic Steps & Sequential Max",
            "i+=2 drops 1/2 -> O(N) | N + N^2 + N log N -> O(N^2)",
            "Const steps stay O(N); *=2 gives log N; seq loops pick dominant!",
            cells_specs=[((c, 4), v, "#82AAFF", "#11223A", "#82AAFF", 6.3) for c, v in zip(("A", "B", "C", "D", "E"), ("#3", "N-loop * j*=2", "Mult N * logN", "N * log2(N)", "O(N log N)"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Snippets #5 - #7 ===
        t0, t_end = ui["start_voice"]("seg_03_snippets_5_to_7")
        ui["set_status"]("Snippets #5-#7: Triangular O(N^2), Non-Reset O(N) & sqrt(N)", "#FFD166")
        b3 = make_range_box(cells, ("A", 6), ("E", 8), color="#FFD166")
        sync_step(
            5, "#FFD166", "#5-#7", "#5: O(N^2) | #6: no-reset j++ O(N) | #7: O(sqrtN)",
            "CRITICAL: Check whether inner pointer 'j' resets to 0 or persists!",
            "Snippets #5 to #7: Dependent & Non-Reset Loops",
            "#5 triangular sum -> N^2 | #6 persistent j++ -> O(N) total!",
            "Persistent j++ makes nested while-loop run in amortized O(N)!",
            cells_specs=[((c, 7), v, "#C3E88D", "#142A24", "#C3E88D", 6.3) for c, v in zip(("A", "B", "C", "D", "E"), ("#6", "Non-reset while j++", "j stops at N", "Total <= 2N", "O(N)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Snippets #8 - #10 ===
        t0, t_end = ui["start_voice"]("seg_04_snippets_8_to_10")
        ui["set_status"]("Snippets #8-#10: Harmonic O(N log N), 2^N & Geometric O(N)", "#C792EA")
        b4 = make_range_box(cells, ("A", 9), ("E", 9), color="#C792EA")
        sync_step(
            9, "#C792EA", "#8-#10", "#8: N log N | #9: 2^N | #10: N+N/2+..=2N=O(N)",
            "Watch #10 carefully: work halves with N => geometric sum 2N = O(N)!",
            "Snippets #8 to #10: Harmonic, Exp 2^N & Geometric O(N)",
            "N + N/2 + N/4 + ... < 2N => Linear O(N) (NOT N log N)!",
            "#8 is Harmonic O(N log N); #9 is 2^N; #10 geometric sum is O(N)!",
            cells_specs=[((c, 9), v, "#C792EA", "#231538", "#C792EA", 6.3) for c, v in zip(("A", "B", "C", "D", "E"), ("#8-10", "j+=i | 2T | n/=2", "Harm | Exp | 2N", "NlgN | 2^N | N", "Mastery!"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Mastery Finale & QR ===
        t0, t_end = ui["start_voice"]("seg_05_mastery_qr")
        ui["set_status"]("12-Part Time & Space Complexity Series Completed!", "#4ECDC4")
        sync_step(
            13, "#4ECDC4", "DONE!", "12 Parts Done: Steps, Logs, Master & Amortized!",
            "You can now derive Time & Space Complexity for any algorithm!",
            "Congratulations! Complete 12-Part Series Mastered!",
            "Visit codernaccotax.co.in for Calculator, Quiz & Solved Notes!",
            "Full 12-Part Complexity Mastery unlocked! Scan QR to practice!",
        )

        ui["wait_until"](t0 + 14.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_12_worked_examples.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR SOLVER", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 12: 10 Worked Drills", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 10 Live Exam & Interview Proofs\n"
            "• Non-Reset while & Harmonic Traps\n"
            "• Geometric Halving N+N/2+..=O(N)\n"
            "• Full 12-Part Complexity Mastery",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_001b_step-by-step-time-complexity-calculator-and-solver/10",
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
            Transform(ui["right_hdr_lbl"], Text("Full Complexity Solver & Notes", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Complexity Calculator!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_12_worked_examples_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC12WorkedExamplesEnglish().render()
