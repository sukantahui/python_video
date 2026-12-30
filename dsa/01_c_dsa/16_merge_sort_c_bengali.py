"""Bengali C Language tutorial (4K): Merge Sort Algorithm (Divide & Conquer + Stability)."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import warnings
import av
import numpy as np
from manim import *
from digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_divide",
    "seg_03_merge_sub",
    "seg_04_final_merge",
    "seg_05_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.94),
        ("আজ আমরা C প্রোগ্রামিংয়ে Merge Sort শিখবো।", 1.94, 5.29),
        ("এটি Divide and Conquer পদ্ধতিতে কাজ করে—", 5.29, 8.23),
        ("বড় সমস্যাকে ছোট ছোট ভাগে ভেঙে সমাধান করা।", 8.23, 12.06),
        ("প্রথমে অ্যারেটি মাঝখান থেকে ভাগ হয়,", 12.06, 15.57),
        ("যতক্ষণ না প্রতি ভাগে মাত্র ১টি সংখ্যা থাকে।", 15.57, 18.91),
        ("একটি সংখ্যা সবসময়ই Sorted! এরপর শুরু Merge ধাপ।", 18.91, 24.792),
    ],
    "seg_02_divide": [
        ("উদাহরণ দেখুন: অ্যারে হলো 38, 27, 43, 3, 9, 82।", 0.00, 6.71),
        ("C কোডে mid বের করে Merge Sort বাঁদিকে ও ডানদিকে কল হয়।", 6.71, 11.44),
        ("প্রথমে [38, 27, 43] ও [3, 9, 82] দুই ভাগে ভাঙলো।", 11.44, 16.89),
        ("তারপর আরও ভেঙে প্রতিটি একা ১টি উপাদানে ভাগ হলো।", 16.89, 23.51),
        ("যখন l >= r (size = 1), recursion আর না ভেঙে ফিরে আসে।", 23.51, 31.224),
    ],
    "seg_03_merge_sub": [
        ("এবার শুরু Merge ফাংশন—ছোট ভাগ সাজিয়ে জোড়া লাগানো!", 0.00, 5.04),
        ("দুটি অস্থায়ী অ্যারে L ও R বানিয়ে", 5.04, 8.39),
        ("i ও j pointer দিয়ে ছোট সংখ্যাটি বেছে নিই।", 8.39, 12.97),
        ("প্রথমে 38 ও 27 মিলে হলো 27, 38—", 12.97, 17.17),
        ("তারপর 43 যুক্ত হয়ে হলো [27, 38, 43]।", 17.17, 22.08),
        ("ডানদিকে 3, 9, 82 মিলে সাজানো ভাগ হলো [3, 9, 82]!", 22.08, 29.592),
    ],
    "seg_04_final_merge": [
        ("এবার সবচেয়ে বড় Merge: [27, 38, 43] ও [3, 9, 82]।", 0.00, 7.09),
        ("27 ও 3-এর মধ্যে ছোট 3 বসলো,", 7.09, 11.89),
        ("তারপর 27 ও 9-এর মধ্যে 9 বসলো।", 11.89, 14.38),
        ("এরপর 82-এর চেয়ে ছোট বলে 27, 38, 43 একে একে বসলো।", 14.38, 22.61),
        ("শেষে বাকি 82 কপি হয়ে Sorted অ্যারে হলো:", 22.61, 25.72),
        ("3, 9, 27, 38, 43, 82!", 25.72, 29.688),
    ],
    "seg_05_complexity": [
        ("Merge Sort Best, Average ও Worst—সব ক্ষেত্রেই O(n log n)!", 0.00, 8.32),
        ("এটি একটি Stable sort—সমান সংখ্যার আসল ক্রম বজায় রাখে।", 8.32, 15.07),
        ("তবে অস্থায়ী অ্যারের জন্য বাড়তি Space লাগে O(n)।", 15.07, 22.01),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in। ধন্যবাদ!", 22.01, 27.792),
    ],
}

MERGE_C_LINES: list[tuple[str, str]] = [
    ("void merge(int a[], int l, int m, int r) {", "#82AAFF"),
    ("    int n1 = m - l + 1, n2 = r - m;", "#7CE0F7"),
    ("    int L[n1], R[n2];", "#7CE0F7"),
    ("    for (int i=0; i<n1; i++) L[i] = a[l+i];", "#E2E8F0"),
    ("    for (int j=0; j<n2; j++) R[j] = a[m+1+j];", "#E2E8F0"),
    ("    int i = 0, j = 0, k = l;", "#FFD166"),
    ("    while (i < n1 && j < n2) {", "#C792EA"),
    ("        if (L[i] <= R[j]) a[k++] = L[i++];", "#C3E88D"),
    ("        else              a[k++] = R[j++];", "#4ECDC4"),
    ("    }", "#C792EA"),
    ("    while (i < n1) a[k++] = L[i++];", "#E2E8F0"),
    ("    while (j < n2) a[k++] = R[j++];", "#E2E8F0"),
    ("}", "#82AAFF"),
    ("void mergeSort(int a[], int l, int r) {", "#82AAFF"),
    ("    if (l >= r) return;        // Base: size 1", "#FF6B6B"),
    ("    int m = l + (r - l) / 2;", "#FFD166"),
    ("    mergeSort(a, l, m);        // Divide Left", "#7CE0F7"),
    ("    mergeSort(a, m + 1, r);    // Divide Right", "#7CE0F7"),
    ("    merge(a, l, m, r);         // Conquer!", "#C3E88D"),
    ("}", "#82AAFF"),
]


def make_chunk_box(vals: list[int], center_xy: tuple[float, float], border: str = "#58C4DD", box_w: float = 0.44, box_h: float = 0.36) -> VGroup:
    """Build a compact horizontal array chunk badge centered at center_xy."""
    cx, cy = center_xy
    step = box_w + 0.04
    start_x = cx - ((len(vals) - 1) * step) / 2.0
    grp = VGroup()
    for idx, v in enumerate(vals):
        bx = RoundedRectangle(
            width=box_w, height=box_h, corner_radius=0.06, fill_color="#111D38", fill_opacity=0.96, stroke_color=border, stroke_width=1.7
        ).move_to(np.array([start_x + idx * step, cy, 0.0]))
        tx = Text(str(v), font="Consolas", font_size=12.0, color="#FFFFFF", weight=BOLD).move_to(bx.get_center())
        grp.add(VGroup(bx, tx))
    return grp.set_z_index(5)


class MergeSortCBengali(Scene):
    """4K Bengali C tutorial demonstrating Merge Sort Divide & Conquer steps."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "16_merge_sort_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Merge Sort in C (Divide & Conquer)",
            "Split Array to Size 1 -> Merge Sorted Subarrays via 2 Pointers",
            "merge_sort.c — merge() & mergeSort()",
            "Divide Tree (Top-Down) & Merge Trace (Bottom-Up)",
            "Paradigm: Divide & Conquer  |  Base Case: size == 1",
            "Input: [ 38, 27, 43, 3, 9, 82 ]   |   n = 6",
            "Split to single elements, then merge two sorted halves!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "Divide: T(n) = 2T(n/2) + O(n)  |  Stable Sorting",
            font="Consolas",
            font_size=9.4,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        code_mobs, code_ys = make_aligned_code_block(
            MERGE_C_LINES, LEFT_X, 1.54, row_step=0.168, font_size=7.9, left_pad=2.90, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.165, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[13], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Time: Best / Avg / Worst = O(n log n)  (Always!)\nSpace: O(n) Auxiliary Arrays L[] & R[]  |  Stable: YES",
            font="Consolas",
            font_size=8.8,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.28,
            )

        # Right Panel Divide & Conquer Tree Layout
        # Level 0 (Input): y = 1.80
        l0 = make_chunk_box([38, 27, 43, 3, 9, 82], (RIGHT_X, 1.80), "#7CE0F7")
        # Level 1 (Halves): y = 1.22
        l1_left = make_chunk_box([38, 27, 43], (RIGHT_X - 1.55, 1.22), "#FFD166")
        l1_right = make_chunk_box([3, 9, 82], (RIGHT_X + 1.55, 1.22), "#FFD166")
        e_0_l = Line(np.array([RIGHT_X - 0.6, 1.60, 0]), np.array([RIGHT_X - 1.55, 1.42, 0]), color="#3E5485", stroke_width=2.0)
        e_0_r = Line(np.array([RIGHT_X + 0.6, 1.60, 0]), np.array([RIGHT_X + 1.55, 1.42, 0]), color="#3E5485", stroke_width=2.0)

        # Level 2 (Pairs / Singles): y = 0.64
        l2_ll = make_chunk_box([38, 27], (RIGHT_X - 2.25, 0.64), "#4ECDC4")
        l2_lr = make_chunk_box([43], (RIGHT_X - 0.85, 0.64), "#4ECDC4")
        l2_rl = make_chunk_box([3, 9], (RIGHT_X + 0.85, 0.64), "#4ECDC4")
        l2_rr = make_chunk_box([82], (RIGHT_X + 2.25, 0.64), "#4ECDC4")

        # Level 3 (Sorted subarrays after merge): y = 0.08
        l3_leaves = VGroup(
            make_chunk_box([38], (RIGHT_X - 2.58, 0.08), "#C792EA", box_w=0.40, box_h=0.32),
            make_chunk_box([27], (RIGHT_X - 1.92, 0.08), "#C792EA", box_w=0.40, box_h=0.32),
            make_chunk_box([43], (RIGHT_X - 0.85, 0.08), "#C792EA", box_w=0.40, box_h=0.32),
            make_chunk_box([3], (RIGHT_X + 0.52, 0.08), "#C792EA", box_w=0.40, box_h=0.32),
            make_chunk_box([9], (RIGHT_X + 1.18, 0.08), "#C792EA", box_w=0.40, box_h=0.32),
            make_chunk_box([82], (RIGHT_X + 2.25, 0.08), "#C792EA", box_w=0.40, box_h=0.32),
        )

        # Merged Final Strip at y = -0.50 (below leaves, above mode_pill)
        merged_lbl = Text("Merged:", font="Consolas", font_size=11.0, color="#C3E88D", weight=BOLD).move_to(np.array([RIGHT_X - 2.25, -0.50, 0]))
        final_slots = make_chunk_box([0, 0, 0, 0, 0, 0], (RIGHT_X + 0.45, -0.50), "#324370", box_w=0.52, box_h=0.38)
        for cell in final_slots:
            cell[1].become(Text("--", font="Consolas", font_size=12.0, color="#6B7C9E", weight=BOLD).move_to(cell[0].get_center()))

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], l0)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(Create(code_hl), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Divide Phase ===
        t0, t_end = ui["start_voice"]("seg_02_divide")
        ui["set_status"]("Phase 1 — DIVIDE: Split recursively until size == 1", "#FFD166")
        hl(15, "#FFD166")
        ui["wait_until"](t0 + 11.4)
        hl(16, "#7CE0F7")
        self.play(Create(e_0_l), Create(e_0_r), FadeIn(l1_left, shift=DOWN * 0.1), FadeIn(l1_right, shift=DOWN * 0.1), run_time=0.9)
        ui["set_mode_vars"]("Divide: Split [38..82] at mid -> [38,27,43] | [3,9,82]", "#FFD166", "l = 0, r = 5 -> m = 2   |   Left [0..2], Right [3..5]")
        ui["wait_until"](t0 + 16.8)
        self.play(FadeIn(l2_ll), FadeIn(l2_lr), FadeIn(l2_rl), FadeIn(l2_rr), run_time=0.8)
        self.play(FadeIn(l3_leaves, shift=DOWN * 0.08), run_time=0.9)
        hl(14, "#FF6B6B")
        ui["set_mode_vars"]("Base Case Reached: l >= r (Each block has size 1!)", "#FF6B6B", "Every single element [38],[27],[43],[3],[9],[82] is sorted!")
        ui["set_trace"]("A single-element array is ALWAYS sorted! Now Merge upward.", "#4ECDC4")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Merge Subarrays ===
        t0, t_end = ui["start_voice"]("seg_03_merge_sub")
        ui["set_status"]("Phase 2 — CONQUER: Merge pairs into sorted subarrays", "#4ECDC4")
        hl(7, "#C3E88D")
        ui["set_mode_vars"]("Merge: Use temp L[], R[] and two pointers i, j", "#4ECDC4", "Compare L[i] <= R[j] -> pick smaller element first!")
        ui["wait_until"](t0 + 12.8)

        # Update l2_ll [38, 27] -> [27, 38], then l1_left -> [27, 38, 43]
        sorted_l2_ll = make_chunk_box([27, 38], (RIGHT_X - 2.25, 0.64), "#C3E88D")
        self.play(Transform(l2_ll, sorted_l2_ll), run_time=0.8)
        ui["wait_until"](t0 + 17.1)

        sorted_l1_left = make_chunk_box([27, 38, 43], (RIGHT_X - 1.55, 1.22), "#C3E88D")
        self.play(Transform(l1_left, sorted_l1_left), run_time=0.8)
        ui["set_trace"]("Left half sorted: [27, 38, 43]!", "#C3E88D")
        ui["wait_until"](t0 + 22.0)

        sorted_l2_rl = make_chunk_box([3, 9], (RIGHT_X + 0.85, 0.64), "#C3E88D")
        sorted_l1_right = make_chunk_box([3, 9, 82], (RIGHT_X + 1.55, 1.22), "#C3E88D")
        self.play(Transform(l2_rl, sorted_l2_rl), run_time=0.6)
        self.play(Transform(l1_right, sorted_l1_right), run_time=0.7)
        ui["set_mode_vars"]("Two Sorted Halves Ready: [27, 38, 43] & [3, 9, 82]", "#C3E88D", "L[] = {27, 38, 43}   |   R[] = {3, 9, 82}")
        ui["set_trace"]("Both halves sorted! Ready for the final merge step.", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Final Two-Pointer Merge ===
        t0, t_end = ui["start_voice"]("seg_04_final_merge")
        ui["set_status"]("Final Merge: Combine [27, 38, 43] & [3, 9, 82]", "#C3E88D")
        self.play(FadeIn(merged_lbl), FadeIn(final_slots), run_time=0.6)

        def fill_final(slot_i: int, val: int, col: str, code_ln: int, msg: str) -> None:
            hl(code_ln, col)
            cell = final_slots[slot_i]
            self.play(
                cell[0].animate.set_fill(col, opacity=0.22).set_stroke(col, width=2.2),
                Transform(cell[1], Text(str(val), font="Consolas", font_size=12.5, color="#FFFFFF", weight=BOLD).move_to(cell[0].get_center())),
                run_time=0.45,
            )
            ui["set_trace"](msg, col)

        ui["wait_until"](t0 + 7.0)
        fill_final(0, 3, "#4ECDC4", 8, "Compare 27 vs 3 -> pick 3 (j = 1)")
        ui["wait_until"](t0 + 11.8)
        fill_final(1, 9, "#4ECDC4", 8, "Compare 27 vs 9 -> pick 9 (j = 2)")
        ui["wait_until"](t0 + 14.3)
        fill_final(2, 27, "#C3E88D", 7, "Compare 27 vs 82 -> pick 27 (i = 1)")
        fill_final(3, 38, "#C3E88D", 7, "Compare 38 vs 82 -> pick 38 (i = 2)")
        fill_final(4, 43, "#C3E88D", 7, "Compare 43 vs 82 -> pick 43 (i = 3)")
        ui["wait_until"](t0 + 22.5)
        fill_final(5, 82, "#FFD166", 11, "Copy remaining R[2] = 82 -> Fully Sorted!")
        ui["set_mode_vars"]("Merge Sort Complete! Output: [3, 9, 27, 38, 43, 82]", "#C3E88D", "Final Array: 3, 9, 27, 38, 43, 82  (Sorted!)")
        self.play(Circumscribe(final_slots, color="#C3E88D"), run_time=0.9)
        ui["wait_until"](t_end)

        # === SEGMENT 5: Complexity ===
        t0, t_end = ui["start_voice"]("seg_05_complexity")
        ui["set_status"]("Complexity: Guaranteed O(n log n) Time & O(n) Space", "#7CE0F7")
        ui["set_mode_vars"]("log n split levels * O(n) merge/level = O(n log n)", "#7CE0F7", "Stable Sort: Preserves equal-element order | Space O(n)")
        ui["set_trace"]("Learn more C & DSA at www.codernaccotax.co.in!", "#FFD166")
        self.play(Circumscribe(comp_box, color="#4ECDC4"), run_time=1.2)
        ui["wait_until"](t0 + 21.8)
        self.play(Circumscribe(ui["brand_ur"], color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.7)

        export_srt_copies(self, root_dir, "16_merge_sort_c_bengali", ui["voice_spans"], SEGMENT_CUES)
