"""English Complexity Series Part 8 (4K): sqrt(N) Primality, Harmonic Series O(N log N) & Sieve O(N log log N)."""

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
    "seg_01_sqrt_intro",
    "seg_02_sqrt_primality",
    "seg_03_harmonic_series",
    "seg_04_sieve_loglogn",
    "seg_05_sqrt_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_sqrt_intro": [
        ("Welcome to Coder & AccoTax! Complexity Part 8: sqrt(N), Harmonic & Sieve!", 0.000, 16.000),
        ("Loop bounds i*i <= N & steps j += i yield sqrt(N) and log(N) naturally!", 16.000, 30.288),
    ],
    "seg_02_sqrt_primality": [
        ("Primality Test: If N = a*b, at least one factor must be <= sqrt(N)!", 0.000, 17.500),
        ("while(i*i <= N) => O(sqrt(N))! For N=10^9, only ~31,600 iterations!", 17.500, 36.912),
    ],
    "seg_03_harmonic_series": [
        ("Harmonic Trick: for(i=1..N) inner j += i => N/1 + N/2 + N/3 + ... + N/N!", 0.000, 20.000),
        ("NOT O(N^2)! Sum = N * (1 + 1/2 + ... + 1/N) ≈ O(N log N)!", 20.000, 38.232),
    ],
    "seg_04_sieve_loglogn": [
        ("Sieve of Eratosthenes: Mark multiples ONLY when p is prime, start j=p*p!", 0.000, 11.000),
        ("N/2 + N/3 + N/5 + N/7 + ... = N * Sum(1/p) => O(N log log N)!", 11.000, 31.296),
    ],
    "seg_05_sqrt_summary_qr": [
        ("3 Laws: i*i <= N => O(sqrt N) | j += i => O(N log N) | Sieve => N loglog N!", 0.000, 23.500),
        ("Scan QR or visit codernaccotax.co.in for Code Templates & Drills!", 23.500, 32.664),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Square-Root Primality Check -> O(sqrt(N)):", "#C3E88D"),
    ("for (int i = 2; i * i <= n; i++) {", "#C3E88D"),
    ("    if (n % i == 0) return false;", "#7CE0F7"),
    ("} // N=10^9 => only ~31,622 steps!", "#FFD166"),
    ("// 2. Harmonic Divisor Loop -> O(N log N):", "#82AAFF"),
    ("for (int i = 1; i <= n; i++)", "#82AAFF"),
    ("    for (int j = i; j <= n; j += i)", "#4ECDC4"),
    ("        divs[j]++; // N*(1 + 1/2 + ..) = N log N", "#C792EA"),
    ("// 3. Sieve of Eratosthenes -> O(N log log N):", "#FFD166"),
    ("for (int p = 2; p * p <= n; p++) {", "#FFD166"),
    ("    if (isPrime[p])", "#C3E88D"),
    ("        for (int j = p*p; j <= n; j += p)", "#4ECDC4"),
    ("            isPrime[j] = false; // N*Sum(1/p)", "#FF6B6B"),
    ("// Harmonic & Sieve beat O(N^2) by huge margin!", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Pattern", "Loop Bound / Step", "Math Sum", "Complexity", "At N=10^6"],
    ["Naive Prime", "for i=2..N-1", "N - 2 steps", "O(N)", "1,000,000"],
    ["Factor Pair", "36 = 6 * 6", "min(a,b)<=sqrtN", "O(sqrt N)", "1,000"],
    ["i*i <= N", "Square-Root Stop", "i <= N^(1/2)", "O(sqrt N)", "1,000"],
    ["j += i Loop", "N/1 + N/2 + N/3..", "N * H_N", "O(N log N)", "~1.4e7"],
    ["Why Not N^2", "Step jumps by i", "Shrinks 1/i", "Harmonic", "Not N^2!"],
    ["Sieve Primes", "p = 2,3,5,7 only", "N * Sum(1/p)", "O(N loglogN)", "~4.3e6"],
    ["Sieve j=p*p", "Skip < p^2 marks", "Primes <= sqrtN", "O(N loglogN)", "Near Linear"],
    ["Gold Rule", "Jump by i or p", "Reciprocal Sum", "Log / LogLog", "Fast!"],
]


class TC08SqrtSieveHarmonicEnglish(Scene):
    """4K English Complexity Part 8: sqrt(N), Harmonic Series & Sieve."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_08_sqrt_sieve_harmonic_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 8: sqrt(N) & Sieve",
            "How Square-Root Bounds & Jumping Steps Yield O(sqrt N), O(N log N), O(N log log N)",
            "Primality, Divisors & Sieve Code",
            "Summation & Operation Scaling Matrix",
            "1. Hidden Roots & Logs Without Math Functions",
            "Loop stop i*i <= N gives sqrt(N); step j += i gives N log N!",
            "Even without calling log() or sqrt(), loop geometry creates them!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Series", formula="i*i <= N -> sqrt(N) | j += i -> N log N"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Harmonic: N(1+1/2+1/3+..) = O(N log N) | Primes: O(N log log N)", color="#C3E88D"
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
            "Never call two nested loops O(N^2) automatically!\nCheck if inner loop jumps by i (N log N) or only runs on primes!",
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
            col_widths=[1.02, 1.24, 1.18, 1.04, 0.94],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.4,
        )

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_sqrt_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )
        ui["wait_until"](t0 + 16.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 4), color="#C3E88D")
        self.play(Create(r_box), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: sqrt(N) Primality ===
        t0, t_end = ui["start_voice"]("seg_02_sqrt_primality")
        ui["set_status"]("Factor Symmetry: At Least One Factor <= sqrt(N)", "#C3E88D")
        sync_step(
            1, "#C3E88D", "sqrt(N)", "while(i*i <= N): 36=1*36..6*6 => Stops at sqrt(N)!",
            "If N=1,000,000,000 -> loop runs only ~31,600 times!",
            "2. O(sqrt N) Primality & Factorization",
            "Pair factors balance at sqrt(N) => no need to check up to N!",
            "i*i <= N reduces 10^9 checks down to just ~31,600 steps!",
            cells_specs=[((c, 4), v, "#C3E88D", "#142A24", "#C3E88D", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("i*i <= N", "Square-Root Stop", "i <= N^(1/2)", "O(sqrt N)", "1,000"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Harmonic Series O(N log N) ===
        t0, t_end = ui["start_voice"]("seg_03_harmonic_series")
        ui["set_status"]("Harmonic Series: N/1 + N/2 + ... + N/N = O(N log N)", "#82AAFF")
        b3 = make_range_box(cells, ("A", 5), ("E", 6), color="#82AAFF")
        sync_step(
            6, "#82AAFF", "Harm", "N/1 + N/2 + N/3 + .. + N/N = N * ln(N) => O(N log N)",
            "Inner loop steps by i -> sum of 1/i equals Harmonic ln(N)!",
            "3. Harmonic Divisor Loop: O(N log N)",
            "NOT O(N^2)! For N=10^6, steps ~ 1.4e7 instead of 10^12!",
            "Step j += i collapses quadratic loop into O(N log N)!",
            cells_specs=[((c, 5), v, "#82AAFF", "#11223A", "#82AAFF", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("j += i Loop", "N/1 + N/2 + N/3..", "N * H_N", "O(N log N)", "~1.4e7"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Sieve O(N log log N) ===
        t0, t_end = ui["start_voice"]("seg_04_sieve_loglogn")
        ui["set_status"]("Sieve of Eratosthenes: Sum over Primes => O(N log log N)", "#FFD166")
        b4 = make_range_box(cells, ("A", 7), ("E", 8), color="#FFD166")
        sync_step(
            11, "#FFD166", "Sieve", "N*(1/2 + 1/3 + 1/5 + ...) = O(N log log N)",
            "Skip composite numbers & start inner marking at j = p*p!",
            "4. Sieve of Eratosthenes: O(N log log N)",
            "For N=10^6, log2(log2(N)) ~ 4.3 -> practically linear speed!",
            "Prime reciprocal sum shrinks O(N log N) down to O(N log log N)!",
            cells_specs=[((c, 7), v, "#FFD166", "#2A220A", "#FFD166", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Sieve Primes", "p = 2,3,5,7 only", "N * Sum(1/p)", "O(N loglogN)", "~4.3e6"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_sqrt_summary_qr")
        ui["set_status"]("Part 8 Summary & Number-Theory Code Templates", "#4ECDC4")
        b5 = make_range_box(cells, ("A", 9), ("E", 9), color="#4ECDC4")
        sync_step(
            13, "#4ECDC4", "3Laws", "i*i<=N: sqrtN | j+=i: N logN | Sieve: N loglogN",
            "Always trace step size before claiming O(N^2)!",
            "5. Three Essential Non-Obvious Bounds Mastered!",
            "Next Part 9: Space Complexity, Auxiliary & Call Stack Depth!",
            "Check loop step increments to spot sqrt(N), log N, & log log N!",
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 23.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_08_sqrt_sieve_harmonic.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR TEMPLATES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 8: Sqrt & Harmonic", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• i*i <= N Stop -> O(sqrt N)\n"
            "• j += i Loop -> Harmonic N log N\n"
            "• Prime Sieve -> O(N log log N)\n"
            "• Never guess O(N^2) blindly!",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_002b_logarithms-in-computer-science-and-complexity-analysis/10",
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
            Transform(ui["right_hdr_lbl"], Text("Study Sqrt & Harmonic Math Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Sieve & Divisor Code!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_08_sqrt_sieve_harmonic_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC08SqrtSieveHarmonicEnglish().render()
