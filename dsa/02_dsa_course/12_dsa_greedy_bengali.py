"""Bengali DSA Tutorial (4K): Greedy Algorithms (Activity Selection, Fractional Knapsack & Huffman Coding)."""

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
    "seg_01_greedy_choice",
    "seg_02_activity_selection",
    "seg_03_fractional_knapsack",
    "seg_04_huffman_coding",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_greedy_choice": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Greedy Algorithms — Activity, Knapsack ও Huffman।", 0.000, 8.340),
        ("Greedy Strategy: প্রতিটি step-এ Best Local Choice নেওয়া হয় (No Backtracking)!", 8.340, 18.180),
        ("2 Properties: Greedy Choice + Optimal Substructure | Sort/Min-Heap = O(n log n)!", 18.180, 27.528),
    ],
    "seg_02_activity_selection": [
        ("Activity Selection (Finish-sorted): A1[1,3], A2[2,5], A3[4,7], A4[6,9]।", 0.000, 11.968),
        ("Earliest Finish Rule: A1[1,3] Choose (finish=3) -> A2[2,5] Overlaps (2<3, Skip)!", 11.968, 20.899),
        ("A3[4,7] Choose (4>=3, finish=7) -> A4[6,9] Skip | Max = 2 Activities | O(n log n)!", 20.899, 40.464),
    ],
    "seg_03_fractional_knapsack": [
        ("Fractional Knapsack (W=50): (60,10)->r=6, (100,20)->r=5, (120,30)->r=4 (Sort Desc)!", 0.000, 16.171),
        ("Take 10kg(+60, rem=40) -> 20kg(+100, rem=20) -> 20/30 of Item3(+80) = Profit 240!", 16.171, 34.297),
        ("0/1 Knapsack-এ item ভাঙা যায় না, তাই সেখানে Dynamic Programming লাগে!", 34.297, 42.168),
    ],
    "seg_04_huffman_coding": [
        ("Huffman Prefix Coding: Freqs A:5, B:9, C:12, D:13, E:16, F:45 (Min-Heap Merge)!", 0.000, 15.548),
        ("Merge 5+9=14, 12+13=25, 14+16=30, 25+30=55, F:45+55=100 (Prefix-Free Tree)!", 15.548, 33.743),
        ("Frequent F = 1 bit (0), Rare A/B = 4 bits | Time Complexity = O(n log n)!", 33.743, 44.424),
    ],
    "seg_05_summary_qr": [
        ("Summary: Earliest Finish, Max Ratio, Min-Heap Merge = O(n log n) | Fail হলে DP!", 0.000, 18.730),
        ("পূর্ণাঙ্গ কোড ও CnatCode Problems পেতে QR Scan বা codernaccotax.co.in দেখুন!", 18.730, 26.904),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Activity Selection (Sort by end) O(n log n):", "#82AAFF"),
    ("sortByFinish(a, n); cnt = 1; lastEnd = a[0].end;", "#C3E88D"),
    ("if (a[i].start >= lastEnd) { cnt++; lastEnd=end; }", "#7CE0F7"),
    ("// 2. Fractional Knapsack (Desc val/wt ratio):", "#FFD166"),
    ("sortByRatioDesc(a, n); // (60/10=6 > 5 > 4)", "#C3E88D"),
    ("take = min(a[i].wt, W); // 10 + 20 + 20/30*30", "#7CE0F7"),
    ("val += take * (double)a[i].v / a[i].wt; W -= take;", "#4ECDC4"),
    ("// Note: 0/1 Knapsack cannot split -> needs DP!", "#FF6B6B"),
    ("// 3. Huffman Prefix Tree (Min-Heap) O(n log n):", "#C792EA"),
    ("while (h->size > 1) {", "#C792EA"),
    ("  l = extractMin(h); r = extractMin(h);", "#82AAFF"),
    ("  insert(h, merge(l->f + r->f, l, r)); // 5+9=14", "#FFD166"),
    ("} // Frequent F gets 1 bit ('0'); A,B get 4 bits", "#C3E88D"),
    ("// Greedy = Local Best, No Backtrack => O(n log n)", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algo", "Criterion", "Dry-Run Step", "Result", "Time"],
    ["Greedy", "Local Best", "No Backtrack", "OptSub", "O(nlogn)"],
    ["Act Pick", "Min Finish", "A1[1,3] end=3", "cnt = 1", "Sorted"],
    ["Act Skip", "2 < 3 Ovrlp", "A2[2,5] Skipped", "A3[4,7]", "O(nlogn)"],
    ["Act Max", "A4[6,9] Skp", "Choose {A1,A3}", "Max = 2", "O(nlogn)"],
    ["KnapSort", "Desc val/wt", "r = 6, 5, 4", "W = 50", "O(nlogn)"],
    ["FracKnap", "Full+20/30", "60 + 100 + 80", "240!", "0/1->DP"],
    ["Huffman", "MinHeap x2", "14,25,30,55,100", "F=1b,AB=4", "O(nlogn)"],
    ["Summary", "No Backtrk", "Fail? Use DP!", "Optimal", "O(nlogn)"],
]


class DSAGreedyBengali(Scene):
    """4K Bengali DSA Tutorial: Greedy Algorithms Mastery."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "12_dsa_greedy_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Greedy Algorithms Masterclass",
            "Activity Selection, Fractional Knapsack & Huffman Prefix Coding",
            "C Implementations (O(n log n))",
            "Greedy Criteria & Dry-Run Trace",
            "1. Greedy Paradigm: Best Local Choice (No Backtracking)",
            "Needs: 1) Greedy Choice Property  2) Optimal Substructure",
            "Sorting or Min-Heap yields optimal Greedy answer in O(n log n)!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Greedy", formula="Local Best Choice -> Global Optimum"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Greedy Choice + Optimal Substructure | 0/1 Knap -> DP!", color="#C3E88D"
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
            "Activity (Earliest Finish) | Knapsack (Max val/wt) | Huffman (Min-Heap)\nAll run in O(n log n). If local greedy fails global check, switch to DP!",
            font="Consolas",
            font_size=6.8,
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
            col_widths=[1.08, 1.12, 1.38, 0.92, 0.92],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.7,
        )

        # === SEGMENT 1: Greedy Choice (27.331s) ===
        t0, t_end = ui["start_voice"]("seg_01_greedy_choice")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 8.340)
        r_box = make_range_box(cells, ("A", 2), ("E", 2), color="#FFD166")
        sync_step(
            13, "#FFD166", "Rule", "Local Best -> No Backtrack => O(n log n)",
            "Needs Greedy Choice Property + Optimal Substructure",
            "1. Greedy: No Backtrack, O(n log n) via Sort/Heap",
            "Pick locally optimal option once and move forward!",
            "Greedy picks best local option without backtracking -> O(n log n)!",
            cells_specs=[((c, 2), v, "#FFD166", "#2A220A", "#FFD166", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("Greedy", "Local Best", "No Backtrack", "OptSub", "O(nlogn)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Activity Selection (41.588s) ===
        t0, t_end = ui["start_voice"]("seg_02_activity_selection")
        ui["set_status"]("Activity Selection: Sort by Finish Time O(n log n)", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 3), ("E", 4), color="#7CE0F7")
        sync_step(
            1, "#7CE0F7", "Act1", "A1[1,3] -> end=3 | A2[2,5]: 2 < 3 (Overlap!)",
            "Always pick Earliest Finish Time to leave room!",
            "2. Activity Selection: Pick A1[1,3], Skip A2[2,5]",
            "A1[1,3] chosen (lastEnd=3); A2[2,5] starts 2 < 3!",
            "Picked A1[1,3] (end=3); A2[2,5] starts at 2 < 3 -> Overlap!",
            cells_specs=[((c, 3), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("Act Pick", "Min Finish", "A1[1,3] end=3", "cnt = 1", "Sorted"))],
            extra_anims=[Transform(r_box, b2)],
        )

        ui["wait_until"](t0 + 20.899)
        b3 = make_range_box(cells, ("A", 5), ("E", 5), color="#C3E88D")
        sync_step(
            2, "#C3E88D", "ActMax", "A3[4,7] OK (4>=3) | A4[6,9] Skip => Max = 2!",
            "Selected {A1, A3}: Maximum 2 non-overlapping activities!",
            "2. Result: Max = 2 Activities ({A1, A3})",
            "A3(4>=3)->end=7 | A4(6<7)->Skip | Time = O(n log n)",
            "A3[4,7] Choose, A4[6,9] Skip => Max = 2 | O(n log n)!",
            cells_specs=[((c, 5), v, "#C3E88D", "#142A24", "#C3E88D", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("Act Max", "A4[6,9] Skp", "Choose {A1,A3}", "Max = 2", "O(nlogn)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Fractional Knapsack (43.339s) ===
        t0, t_end = ui["start_voice"]("seg_03_fractional_knapsack")
        ui["set_status"]("Fractional Knapsack: Sort Descending by Value/Weight Ratio", "#4ECDC4")

        b4 = make_range_box(cells, ("A", 6), ("E", 6), color="#4ECDC4")
        sync_step(
            4, "#4ECDC4", "Ratio", "W=50: r1=6(60/10), r2=5(100/20), r3=4(120/30)",
            "Sort descending by val/wt ratio: 6 > 5 > 4",
            "3. Fractional Knapsack (Cap=50): Sort val/wt",
            "Ratios: 60/10=6, 100/20=5, 120/30=4 (Descending)",
            "Sort descending by Value/Weight ratio: 6 > 5 > 4!",
            cells_specs=[((c, 6), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("KnapSort", "Desc val/wt", "r = 6, 5, 4", "W = 50", "O(nlogn)"))],
            extra_anims=[Transform(r_box, b4)],
        )

        ui["wait_until"](t0 + 16.171)
        b5 = make_range_box(cells, ("A", 7), ("E", 7), color="#C3E88D")
        sync_step(
            6, "#C3E88D", "Profit", "10kg(+60) + 20kg(+100) + 20/30(+80) = 240!",
            "0/1 Knapsack cannot take fractions -> requires DP!",
            "3. Max Profit = 240 | Note: 0/1 Needs DP!",
            "W: 50->40->20->0 | Profit: 60 + 100 + 80 = 240",
            "10kg + 20kg + 20/30 of Item3 = 240! (0/1 Knapsack needs DP)",
            cells_specs=[((c, 7), v, "#C3E88D", "#142A24", "#C3E88D", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("FracKnap", "Full+20/30", "60 + 100 + 80", "240!", "0/1->DP"))],
            extra_anims=[Transform(r_box, b5)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Huffman Prefix Coding (45.658s) ===
        t0, t_end = ui["start_voice"]("seg_04_huffman_coding")
        ui["set_status"]("Huffman Prefix Coding: Min-Heap Merge O(n log n)", "#C792EA")

        b6 = make_range_box(cells, ("A", 8), ("E", 8), color="#C792EA")
        sync_step(
            11, "#C792EA", "Huff", "Merge 5+9=14, 12+13=25, 14+16=30, 55, Root=100",
            "Frequent F(45) = 1 bit ('0'); Rare A(5)/B(9) = 4 bits!",
            "4. Huffman Tree: Merge 2 Smallest via Min-Heap",
            "Freqs A:5, B:9, C:12, D:13, E:16, F:45 -> Root=100",
            "Min-Heap merges: F gets 1 bit, A/B get 4 bits in O(n log n)!",
            cells_specs=[((c, 8), v, "#C792EA", "#231538", "#C792EA", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("Huffman", "MinHeap x2", "14,25,30,55,100", "F=1b,AB=4", "O(nlogn)"))],
            extra_anims=[Transform(r_box, b6)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR (27.651s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Greedy Summary & Study QR Code", "#FFD166")

        b7 = make_range_box(cells, ("A", 9), ("E", 9), color="#FFD166")
        sync_step(
            13, "#FFD166", "Recap", "Act(end) | FracKnap(val/wt) | Huff(heap) O(nlogn)",
            "If Greedy fails global optimum, switch to DP!",
            "5. Greedy Cheat Sheet: Fast O(n log n) Patterns",
            "Earliest Finish + Max Ratio + Min-Heap => O(n log n)",
            "When local greedy misses global optimum, switch to DP!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.7) for c, v in zip(("A", "B", "C", "D", "E"), ("Summary", "No Backtrk", "Fail? Use DP!", "Optimal", "O(nlogn)"))],
            extra_anims=[Transform(r_box, b7)],
        )

        ui["wait_until"](t0 + 18.730)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_greedy_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR GREEDY & DP", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Greedy Algorithms Mastery", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Activity Selection (Min Finish)\n"
            "• Fractional Knapsack (Max Ratio)\n"
            "• Huffman Prefix Tree (Min-Heap)\n"
            "• All O(n log n) | 0/1 -> Use DP",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/011_004_cnatcode-dynamic-programming-and-greedy/11",
            font="Consolas",
            font_size=3.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Greedy & Practice Online", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for CnatCode problems!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "12_dsa_greedy_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSAGreedyBengali().render()
