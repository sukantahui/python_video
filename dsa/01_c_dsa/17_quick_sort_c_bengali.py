"""Bengali C Language tutorial (4K): Quick Sort Algorithm (Lomuto Partition, Pivot & In-place)."""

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
    "seg_02_partition_algo",
    "seg_03_pass1_trace",
    "seg_04_recurse",
    "seg_05_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.04),
        ("আজ আমরা C প্রোগ্রামিংয়ে Quick Sort শিখবো।", 2.04, 5.02),
        ("এটিও Divide and Conquer পদ্ধতিতে কাজ করে,", 5.02, 8.07),
        ("তবে এর শক্তি হলো Partitioning এবং In-place sorting—", 8.07, 11.77),
        ("অর্থাৎ বাড়তি কোনো বড় অ্যারে লাগে না!", 11.77, 14.28),
        ("একটি Pivot-কে তার সঠিক অবস্থানে বসাই,", 14.28, 20.01),
        ("যাতে বাঁদিকে ছোট ও ডানদিকে বড় সংখ্যা থাকে।", 20.01, 23.952),
    ],
    "seg_02_partition_algo": [
        ("কোডে Lomuto Partition দেখুন: শেষ উপাদানটি pivot,", 0.00, 4.83),
        ("আর i pointer ছোট সংখ্যার সীমানা ধরে রাখে।", 4.83, 9.16),
        ("j শুরু থেকে শেষের আগে পর্যন্ত এগোয়।", 9.16, 12.14),
        ("arr[j] <= pivot হলে i বাড়িয়ে arr[i] ও arr[j] swap হয়।", 12.14, 21.26),
        ("শেষে arr[i+1] ও pivot swap করলে pivot পাকা বসে যায়!", 21.26, 28.920),
    ],
    "seg_03_pass1_trace": [
        ("চলুন [40, 90, 10, 80, 30, 50]-এ প্রথম Partition দেখি।", 0.00, 5.30),
        ("এখানে pivot = 50। প্রথমে 40 ছোট বলে i = 0 হলো;", 5.30, 9.82),
        ("90 বাদ গেল; 10 ছোট বলে 90-এর সাথে swap হলো।", 9.82, 14.62),
        ("80 বাদ; 30 ছোট বলে 90-এর সাথে swap হয়ে হলো:", 14.62, 18.59),
        ("[40, 10, 30, 80, 90, 50]।", 18.59, 24.59),
        ("শেষে 80 ও 50 swap হয়ে pivot 50 index 3-এ বসলো!", 24.59, 31.848),
    ],
    "seg_04_recurse": [
        ("এবার দুই ভাগে Recursion চলে!", 0.00, 1.73),
        ("বাঁদিকে [40, 10, 30]-এ pivot 30 নিলে", 1.73, 5.14),
        ("10 ছোট ও 40 বড় বলে হয় [10, 30, 40]।", 5.14, 10.04),
        ("এখানে 30 সঠিক স্থানে বসলো।", 10.04, 12.35),
        ("ডানদিকে [90, 80]-এ pivot 80 নিলে swap হয়ে হয় [80, 90]।", 12.35, 18.41),
        ("পুরো অ্যারে Sorted: 10, 30, 40, 50, 80, 90!", 18.41, 23.832),
    ],
    "seg_05_complexity": [
        ("Best ও Average ক্ষেত্রে Quick Sort-এর Time O(n log n)—", 0.00, 5.11),
        ("আর In-place বলে Space মাত্র O(log n)!", 5.11, 9.45),
        ("তবে সাজানো অ্যারেতে খারাপ pivot পড়লে Worst Case O(n^2);", 9.45, 15.65),
        ("তাই Randomized Pivot ব্যবহার করা হয়।", 15.65, 18.09),
        ("www.codernaccotax.co.in-এ আরও শিখুন। ধন্যবাদ!", 18.09, 24.504),
    ],
}

QUICK_C_LINES: list[tuple[str, str]] = [
    ("void swap(int* a, int* b) { int t=*a; *a=*b; *b=t; }", "#7CE0F7"),
    ("", "#E2E8F0"),
    ("int partition(int a[], int low, int high) {", "#82AAFF"),
    ("    int pivot = a[high];", "#FFD166"),
    ("    int i = low - 1;", "#4ECDC4"),
    ("    for (int j = low; j < high; j++) {", "#C792EA"),
    ("        if (a[j] <= pivot) {", "#C3E88D"),
    ("            i++;", "#4ECDC4"),
    ("            swap(&a[i], &a[j]);", "#C3E88D"),
    ("        }", "#C3E88D"),
    ("    }", "#C792EA"),
    ("    swap(&a[i + 1], &a[high]); // Place Pivot!", "#FFD166"),
    ("    return i + 1;", "#F78C6C"),
    ("}", "#82AAFF"),
    ("", "#E2E8F0"),
    ("void quickSort(int a[], int low, int high) {", "#82AAFF"),
    ("    if (low < high) {", "#C792EA"),
    ("        int pi = partition(a, low, high);", "#FFD166"),
    ("        quickSort(a, low, pi - 1);  // Left", "#7CE0F7"),
    ("        quickSort(a, pi + 1, high); // Right", "#7CE0F7"),
    ("    }", "#C792EA"),
    ("}", "#82AAFF"),
]

INIT_VALS = [40, 90, 10, 80, 30, 50]
ARR_Y = 0.86


class QuickSortCBengali(Scene):
    """4K Bengali C tutorial demonstrating Quick Sort with Lomuto Partition."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "17_quick_sort_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Quick Sort in C (Partition & Pivot)",
            "In-Place Sorting: Partition Elements Around Pivot -> Recurse",
            "quick_sort.c — Lomuto partition() & quickSort()",
            "Array Partitioning Trace (i, j & Pivot)",
            "In-Place Divide & Conquer  |  No Extra Array Needed!",
            "Input: [ 40, 90, 10, 80, 30, 50 ]   |   pivot = 50",
            "Goal: Everything <= pivot on Left, > pivot on Right!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "Lomuto Partition: pivot = a[high], i tracks <= pivot",
            font="Consolas",
            font_size=9.2,
            color="#FFD166",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        code_mobs, code_ys = make_aligned_code_block(
            QUICK_C_LINES, LEFT_X, 1.56, row_step=0.155, font_size=7.6, left_pad=2.92, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.155, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[2], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Time: Best/Avg O(n log n)  |  Worst O(n^2) [sorted input]\nSpace: O(log n) Stack (In-Place)  |  Stable: NO",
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

        # Right Panel: 6 Array Cells + Pivot Tag + i, j Pointers + Legend
        step_x = 0.94
        start_x = RIGHT_X - 2.5 * step_x
        slots_xs = [start_x + k * step_x for k in range(6)]
        cells: list[VGroup] = []
        arr_grp = VGroup()
        for idx, val in enumerate(INIT_VALS):
            bg = RoundedRectangle(
                width=0.78, height=0.64, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color="#58C4DD", stroke_width=2.1
            ).move_to(np.array([slots_xs[idx], ARR_Y, 0.0]))
            vt = Text(str(val), font="Consolas", font_size=16.5, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
            tile = VGroup(bg, vt).set_z_index(5)
            cells.append(tile)
            arr_grp.add(tile)
            it = Text(f"[{idx}]", font="Consolas", font_size=9.8, color="#8D9EC4").move_to(np.array([slots_xs[idx], ARR_Y - 0.52, 0.0]))
            arr_grp.add(it)

        piv_tag = Text("PIVOT", font="Consolas", font_size=9.8, color="#FFD166", weight=BOLD).move_to(np.array([slots_xs[5], ARR_Y + 0.52, 0.0]))
        i_tag = Text("i", font="Consolas", font_size=11.0, color="#4ECDC4", weight=BOLD).move_to(np.array([slots_xs[0] - 0.85, ARR_Y + 0.52, 0.0]))
        j_tag = Text("j", font="Consolas", font_size=11.0, color="#C792EA", weight=BOLD).move_to(np.array([slots_xs[0], ARR_Y + 0.78, 0.0]))

        rule_card = RoundedRectangle(
            width=5.86, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.95, stroke_color="#FFD166", stroke_width=1.4
        ).move_to(np.array([RIGHT_X, -0.22, 0.0]))
        rule_txt = Text(
            "Invariant: [low..i] <= pivot  |  [i+1..j-1] > pivot",
            font="Consolas",
            font_size=10.5,
            color="#EAEAF2",
            weight=BOLD,
        ).move_to(rule_card.get_center())

        def set_rule(txt: str, col: str = "#FFD166") -> None:
            nt = Text(txt, font="Consolas", font_size=10.4, color=col, weight=BOLD).move_to(rule_card.get_center())
            self.play(Transform(rule_txt, nt), rule_card.animate.set_stroke(col), run_time=0.35)

        def swap_cells(a: int, b: int) -> None:
            if a == b:
                self.play(Indicate(cells[a], color="#4ECDC4"), run_time=0.4)
                return
            pos_a = cells[a].get_center().copy()
            pos_b = cells[b].get_center().copy()
            self.play(
                cells[a].animate.move_to(pos_b),
                cells[b].animate.move_to(pos_a),
                run_time=0.65,
                path_arc=0.45,
            )
            cells[a], cells[b] = cells[b], cells[a]

        def lock_pivot(idx: int) -> None:
            self.play(
                cells[idx][0].animate.set_fill("#C3E88D", opacity=0.28).set_stroke("#C3E88D", width=3.0),
                cells[idx][1].animate.set_color("#C3E88D"),
                run_time=0.45,
            )

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], arr_grp, rule_card, rule_txt)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(Create(code_hl), FadeIn(piv_tag), cells[5][0].animate.set_stroke("#FFD166", width=3.0), run_time=0.6)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Partition Algorithm ===
        t0, t_end = ui["start_voice"]("seg_02_partition_algo")
        ui["set_status"]("Lomuto Partition Algorithm: Placing Pivot Exactly", "#FFD166")
        hl(3, "#FFD166")
        ui["wait_until"](t0 + 4.8)
        hl(4, "#4ECDC4")
        self.play(FadeIn(i_tag), run_time=0.4)
        ui["wait_until"](t0 + 9.0)
        hl(5, "#C792EA")
        self.play(FadeIn(j_tag), run_time=0.4)
        ui["wait_until"](t0 + 12.1)
        hl(8, "#C3E88D")
        set_rule("If a[j] <= pivot: i++ and swap(a[i], a[j])", "#C3E88D")
        ui["wait_until"](t0 + 21.1)
        hl(11, "#FFD166")
        set_rule("End of loop: swap(a[i+1], pivot) -> Pivot Locked!", "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Pass 1 Trace on [40, 90, 10, 80, 30, 50] ===
        t0, t_end = ui["start_voice"]("seg_03_pass1_trace")
        ui["set_status"]("Pass 1 Trace: Partition [40, 90, 10, 80, 30, 50] (pivot=50)", "#FFD166")
        ui["wait_until"](t0 + 5.2)

        # j=0: 40 <= 50 -> i=0
        hl(6, "#C3E88D")
        self.play(j_tag.animate.move_to(np.array([slots_xs[0], ARR_Y + 0.78, 0])), i_tag.animate.move_to(np.array([slots_xs[0], ARR_Y + 0.52, 0])), run_time=0.45)
        ui["set_mode_vars"]("j=0 (40 <= 50): i becomes 0, stays in place", "#4ECDC4", "i = 0   |   j = 0   |   pivot = 50")
        ui["wait_until"](t0 + 9.7)

        # j=1: 90 > 50 (skip)
        self.play(j_tag.animate.move_to(np.array([slots_xs[1], ARR_Y + 0.78, 0])), run_time=0.4)
        # j=2: 10 <= 50 -> i=1, swap(1, 2) -> [40, 10, 90, 80, 30, 50]
        self.play(j_tag.animate.move_to(np.array([slots_xs[2], ARR_Y + 0.78, 0])), i_tag.animate.move_to(np.array([slots_xs[1], ARR_Y + 0.52, 0])), run_time=0.4)
        hl(8, "#C3E88D")
        swap_cells(1, 2)
        ui["set_mode_vars"]("j=2 (10 <= 50): i=1, swap(90, 10)", "#C3E88D", "Array: [ 40, 10, 90, 80, 30, 50 ]   |   i = 1")
        ui["wait_until"](t0 + 14.5)

        # j=3: 80 > 50 (skip)
        self.play(j_tag.animate.move_to(np.array([slots_xs[3], ARR_Y + 0.78, 0])), run_time=0.35)
        # j=4: 30 <= 50 -> i=2, swap(2, 4) -> [40, 10, 30, 80, 90, 50]
        self.play(j_tag.animate.move_to(np.array([slots_xs[4], ARR_Y + 0.78, 0])), i_tag.animate.move_to(np.array([slots_xs[2], ARR_Y + 0.52, 0])), run_time=0.4)
        swap_cells(2, 4)
        ui["set_mode_vars"]("j=4 (30 <= 50): i=2, swap(90, 30)", "#C3E88D", "Array: [ 40, 10, 30, 80, 90, 50 ]   |   i = 2")
        ui["wait_until"](t0 + 24.4)

        # End loop: swap(i+1=3, high=5) -> [40, 10, 30, 50, 90, 80]
        hl(11, "#FFD166")
        swap_cells(3, 5)
        self.play(piv_tag.animate.move_to(np.array([slots_xs[3], ARR_Y + 0.52, 0])), run_time=0.35)
        lock_pivot(3)
        set_rule("Pivot 50 locked at index 3! Left <= 50, Right > 50", "#C3E88D")
        ui["set_mode_vars"]("Partition Done: [40, 10, 30] | 50 | [90, 80]", "#C3E88D", "pi = 3  ->  Recurse Left [0..2] & Right [4..5]")
        ui["set_trace"]("50 is in its FINAL sorted spot (index 3)!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Recursive Left & Right ===
        t0, t_end = ui["start_voice"]("seg_04_recurse")
        ui["set_status"]("Recursion: Sort Left [40, 10, 30] & Right [90, 80]", "#7CE0F7")
        hl(18, "#7CE0F7")
        self.play(FadeOut(i_tag), FadeOut(j_tag), FadeOut(piv_tag), run_time=0.35)
        ui["wait_until"](t0 + 5.1)

        # Left [40, 10, 30]: pivot = 30 -> swap 40 & 10 stays/moves, lock 30 at idx 1 -> [10, 30, 40]
        swap_cells(0, 1)  # [10, 40, 30]
        swap_cells(1, 2)  # [10, 30, 40]
        lock_pivot(1)
        lock_pivot(0)
        lock_pivot(2)
        ui["set_mode_vars"]("Left [40,10,30] (pivot=30) -> [10, 30, 40]", "#4ECDC4", "Index 0, 1, 2 sorted: [ 10, 30, 40 ]")
        ui["wait_until"](t0 + 12.3)

        # Right [90, 80]: pivot = 80 -> swap(4, 5) -> [80, 90]
        hl(19, "#7CE0F7")
        swap_cells(4, 5)
        lock_pivot(4)
        lock_pivot(5)
        set_rule("ALL Elements Locked: [ 10, 30, 40, 50, 80, 90 ]!", "#C3E88D")
        ui["set_mode_vars"]("Right [90,80] (pivot=80) -> [80, 90]  (Fully Sorted!)", "#C3E88D", "Final Sorted Array: 10, 30, 40, 50, 80, 90")
        ui["set_trace"]("Quick Sort Complete: 10, 30, 40, 50, 80, 90!", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Complexity ===
        t0, t_end = ui["start_voice"]("seg_05_complexity")
        ui["set_status"]("Complexity: O(n log n) Avg vs O(n^2) Worst Case", "#7CE0F7")
        ui["set_mode_vars"]("Avg: O(n log n) | Worst: O(n^2) -> Use Random Pivot!", "#FFD166", "Space: O(log n) In-Place Stack  |  Unstable Sort")
        ui["set_trace"]("Visit www.codernaccotax.co.in for more C & DSA tutorials!", "#FFD166")
        self.play(Circumscribe(comp_box, color="#4ECDC4"), run_time=1.2)
        ui["wait_until"](t0 + 18.0)
        self.play(Circumscribe(ui["brand_ur"], color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.7)

        export_srt_copies(self, root_dir, "17_quick_sort_c_bengali", ui["voice_spans"], SEGMENT_CUES)
