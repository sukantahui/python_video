"""English Complexity Series Part 4 (4K): Use of Logarithms in CS (O(log n), O(log log n), O(n log n), Base & Trees)."""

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
    "seg_01_what_is_log",
    "seg_02_halving_doubling",
    "seg_03_trees_and_binary_search",
    "seg_04_log_log_n_vs_root",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_what_is_log": [
        ("Welcome to Coder & AccoTax! Complexity Part 4: Logarithms & O(log N) in CS.", 0.000, 14.000),
        ("log2(16) = 4 (16->8->4->2->1) | N = 1,024 -> 10 | N = 1,000,000 -> Only 20 steps!", 14.000, 29.736),
    ],
    "seg_02_halving_doubling": [
        ("Loops i *= 2 or i /= 2: After k steps 2^k = N => k = log2(N) -> O(log N)!", 0.000, 16.000),
        ("Base 2, Base 3, Base 10 differ only by a constant factor -> All O(log N)!", 16.000, 36.024),
    ],
    "seg_03_trees_and_binary_search": [
        ("Binary Search halves space -> O(log N) | AVL Tree / Heap Height = O(log N)!", 0.000, 14.500),
        ("Merge Sort & Quick Sort: log N levels x N work/level = Total O(N log N)!", 14.500, 27.528),
    ],
    "seg_04_log_log_n_vs_root": [
        ("Squaring i = i * i (2->4->16->256->65,536 in 4 steps!) & Sieve => O(log log N)!", 0.000, 18.000),
        ("Nesting j *= 2 inside an outer O(N) loop multiplies cleanly to O(N log N)!", 18.000, 33.840),
    ],
    "seg_05_summary_qr": [
        ("Log Rules: Halving=O(log N), 1M->20 | Inside N->O(N log N) | Sq->log log N!", 0.000, 14.000),
        ("Scan QR or visit codernaccotax.co.in for our Log Depth Visualizer!", 14.000, 25.896),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Halving & Doubling Loops -> O(log N):", "#82AAFF"),
    ("for (i = N; i >= 1; i /= 2)    // 16->8->4->2->1", "#C3E88D"),
    ("for (i = 1; i < N; i *= 2)     // 2^k=N => log2(N)", "#7CE0F7"),
    ("for (i = 1; i < N; i *= 3)     // Base 3 => O(logN)", "#4ECDC4"),
    ("// 2. Why Base Disappears in Big-O:", "#FFD166"),
    ("// log10(N) = log2(N) / log2(10) = 0.301*log2(N)", "#FFD166"),
    ("// 3. Trees & Divide-and-Conquer:", "#C792EA"),
    ("BinarySearch(N)   -> halve each cmp => O(log N)", "#C3E88D"),
    ("AVL / Heap(N)     -> height log2(N) => O(log N)", "#7CE0F7"),
    ("MergeSort(N)      -> logN lvls * N  => O(N log N)", "#82AAFF"),
    ("// 4. Squaring & Nested Log Patterns:", "#FF6B6B"),
    ("for (i = 2; i < N; i = i * i)  // O(log log N)!", "#C3E88D"),
    ("for (i=0..N-1) for (j=1; j<N; j*=2) // O(N log N)", "#FFD166"),
    ("// At N = 1,000,000: log2(N) ≈ 20 | loglogN ≈ 4!", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Pattern", "Progression", "N = 16", "N = 10^6", "Big-O"],
    ["Halving /=2", "16->8->4->2->1", "4", "~20", "O(log N)"],
    ["Doubling *=2", "1->2->4->8->16", "4", "~20", "O(log N)"],
    ["Base 3 / 10", "log10 = 0.3*lg2", "Const*", "Drop Base", "O(log N)"],
    ["BinarySearch", "mid cuts space/2", "4 cmps", "20 cmps", "O(log N)"],
    ["BalancedTree", "Height = log2(N)", "4 lvls", "20 lvls", "O(log N)"],
    ["MergeSort", "logN lvls x N", "64 ops", "~20M ops", "O(N logN)"],
    ["N * LogLoop", "for(N) * while(*2)", "64 ops", "~20M ops", "O(N logN)"],
    ["Square i=i*i", "2->4->16->256..", "2", "~4!!", "O(loglogN)"],
]


class TC04LogarithmsCSEnglish(Scene):
    """4K English Complexity Part 4: Logarithms in Computer Science."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_04_logarithms_cs_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 4: Logarithms in CS",
            "How O(log n), O(log log n) & O(n log n) Arise in Loops, Trees & Sorting",
            "Logarithmic Code & Math Rules",
            "Log Growth Scale (N=16 vs 10^6)",
            "1. What Is log2(N)? Divide by 2 Until 1!",
            "16 -> 8 -> 4 -> 2 -> 1 (4 steps) | 1M -> 20 steps!",
            "log2(N) counts how many times N halves before reaching 1!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Log2", formula="2^k = N  <==>  k = log2(N) steps!"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Halve/Double -> log N | N=1M -> 20! | i=i*i -> log log N", color="#C3E88D"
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
            "Why Base doesn't matter: log_a(N) = log2(N)/log2(a) (constant dropped!)\nAt N = 1,000,000: O(N) = 1M ops, O(log N) = 20 ops, O(log log N) = 4 ops!",
            font="Consolas",
            font_size=6.6,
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
            col_widths=[1.04, 1.32, 1.00, 1.02, 1.04],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: What is log2(N) ===
        t0, t_end = ui["start_voice"]("seg_01_what_is_log")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 2), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "Halve", "16->8->4->2->1 (4) | 1,024 (10) | 1M (20!)",
            "Every halving cuts half the problem in just 1 step!",
            "1. Power of log2(N): 1,000,000 Items in 20 Steps!",
            "log2(16)=4 | log2(1024)=10 | log2(10^6) ≈ 20",
            "1 Million elements need only 20 comparisons with O(log N)!",
            cells_specs=[((c, 2), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Halving /=2", "16->8->4->2->1", "4", "~20", "O(log N)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Doubling & Base Conversion ===
        t0, t_end = ui["start_voice"]("seg_02_halving_doubling")
        ui["set_status"]("Multiplicative Loops (i *= 2) & Why Base Disappears", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 3), ("E", 4), color="#7CE0F7")
        sync_step(
            5, "#7CE0F7", "Base", "2^k = N -> k=log2(N) | Base 2, 3, 10 all O(log N)",
            "log10(N) = 0.301 * log2(N) => constant factor dropped!",
            "2. i *= 2, *= 3, /= 2: All Collapse to O(log N)",
            "Constant ratio log2(10) = 3.32 is ignored in Big-O!",
            "Different log bases differ by a constant -> all O(log N)!",
            cells_specs=[((c, 4), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Base 3 / 10", "log10 = 0.3*lg2", "Const*", "Drop Base", "O(log N)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Trees, Binary Search & MergeSort ===
        t0, t_end = ui["start_voice"]("seg_03_trees_and_binary_search")
        ui["set_status"]("Where log N Appears: Binary Search, Trees & Sorting", "#C792EA")

        b3 = make_range_box(cells, ("A", 5), ("E", 7), color="#C792EA")
        sync_step(
            9, "#C792EA", "NlogN", "BinarySearch/Heap O(logN) | MergeSort O(N log N)",
            "Tree Depth = log N levels; MergeSort does N work/level!",
            "3. Binary Search, BST Height & Merge Sort",
            "Depth = log2(N) * N work per level => O(N log N)",
            "Balanced tree height is log N; MergeSort is O(N log N)!",
            cells_specs=[((c, 7), v, "#C792EA", "#231538", "#C792EA", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("MergeSort", "logN lvls x N", "64 ops", "~20M ops", "O(N logN)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: O(log log N) & Nested Log ===
        t0, t_end = ui["start_voice"]("seg_04_log_log_n_vs_root")
        ui["set_status"]("Squaring Loops O(log log N) & Nested O(N log N)", "#FFD166")

        b4 = make_range_box(cells, ("A", 8), ("E", 9), color="#FFD166")
        sync_step(
            12, "#FFD166", "LogLog", "i=i*i: 2->4->16->256->65,536 (O(log log N))!",
            "Sieve = O(N log log N) | for(N)*for(*2) = O(N log N)!",
            "4. O(log log N) Squaring & Nested O(N log N)",
            "2^(2^k) = N => k = log2(log2(N)) (Just 4 steps @ 65k!)",
            "i = i*i runs O(log log N); j*=2 inside i..N runs O(N log N)!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Square i=i*i", "2->4->16->256..", "2", "~4!!", "O(loglogN)"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 4 Logarithm Cheat Sheet & Study QR", "#4ECDC4")

        sync_step(
            0, "#4ECDC4", "Recap", "*=2,/=2 -> logN | N*logN -> NlogN | i*i -> loglogN",
            "1M input: N=1M vs NlogN=20M vs logN=20 vs loglogN=4!",
            "5. Logarithms in CS Master Summary",
            "Next Part 5: Growth Scale & 10^8 Ops/Sec TLE Rule!",
            "Halving/Doubling is O(log N) — massive speedup at 1M!",
        )

        ui["wait_until"](t0 + 13.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_04_logarithms_cs.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR LOG GUIDE", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 4: Logarithms in CS", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Halve/Double => O(log N) (20 @ 1M)\n"
            "• Base Disappears (Const Factor)\n"
            "• Balanced Trees & MergeSort\n"
            "• i=i*i & Sieve => O(log log N)",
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
            Transform(ui["right_hdr_lbl"], Text("Study Logarithms in CS Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Log Visualizer!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_04_logarithms_cs_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC04LogarithmsCSEnglish().render()
