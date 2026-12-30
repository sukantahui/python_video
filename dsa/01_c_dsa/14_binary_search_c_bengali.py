"""Bengali C Language tutorial (4K): Binary Search Algorithm (Found + Not Found + O(log n))."""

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
    "seg_02_code",
    "seg_03_found",
    "seg_04_notfound",
    "seg_05_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.96),
        ("আজ আমরা C প্রোগ্রামিংয়ে Binary Search শিখবো।", 1.96, 5.05),
        ("Linear Search-এ প্রতিটি ঘর একে একে খুঁজতে হয়,", 5.05, 8.25),
        ("কিন্তু Binary Search-এর শর্ত—অ্যারেটি Sorted হতে হবে!", 8.25, 13.89),
        ("এখানে দুটি pointer থাকে: low = 0 এবং high = n - 1।", 13.89, 19.91),
        ("প্রতি ধাপে মাঝখানের mid বের করে অর্ধেক অ্যারে বাদ দিই।", 19.91, 24.696),
    ],
    "seg_02_code": [
        ("কোডে দেখুন, while লুপের শর্ত হলো low <= high।", 0.00, 4.89),
        ("মাঝের index হলো mid = low + (high - low) / 2—", 4.89, 10.53),
        ("এতে বড় সংখ্যায় integer overflow হয় না!", 10.53, 14.96),
        ("যদি arr[mid] == target হয়, সাথে সাথে mid রিটার্ন হয়।", 14.96, 19.48),
        ("target বড় হলে low = mid + 1 করে ডানে যাই;", 19.48, 23.68),
        ("ছোট হলে high = mid - 1 করে বাঁদিকে আসি।", 23.68, 27.096),
    ],
    "seg_03_found": [
        ("চলুন একটি সাজানো অ্যারেতে 23 খুঁজে দেখি:", 0.00, 3.55),
        ("সংখ্যাগুলো হলো 2, 5, 8, 12, 16, 23, 38, 56।", 3.55, 11.09),
        ("শুরুতে low = 0 ও high = 7, তাই mid = 3 (arr[3] = 12)।", 11.09, 18.06),
        ("23 > 12 হওয়ায় বাঁদিকের চারটি ঘর বাদ গেল, low = 4।", 18.06, 24.27),
        ("পরের ধাপে low = 4, high = 7 থেকে mid = 5,", 24.27, 28.34),
        ("আর arr[5] == 23 মিলে গেল! উত্তর: Index 5!", 28.34, 34.872),
    ],
    "seg_04_notfound": [
        ("এবার যদি target = 15 হয়, যা অ্যারেতে নেই?", 0.00, 3.69),
        ("প্রথমে mid = 3 (মান 12), তাই low = 4।", 3.69, 8.00),
        ("এরপর mid = 5 (মান 23), 15 < 23 বলে high = 4।", 8.00, 14.30),
        ("শেষে low = 4, high = 4-এ mid = 4 (মান 16)।", 14.30, 19.71),
        ("15 < 16 হওয়ায় high কমে হলো 3!", 19.71, 24.12),
        ("এখন low > high হওয়ায় লুপ ভেঙে -1 রিটার্ন হয়!", 24.12, 30.264),
    ],
    "seg_05_complexity": [
        ("প্রতিবার পরিসর অর্ধেক হওয়ায় Time Complexity O(log n)—", 0.00, 6.22),
        ("১০ লাখ সংখ্যায় মাত্র ২০ ধাপ!", 6.22, 9.82),
        ("Iterative-এ বাড়তি মেমরি নেই বলে Space হলো O(1),", 9.82, 16.38),
        ("আর recursive কোডে stack-এর জন্য O(log n)।", 16.38, 19.47),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in। ধন্যবাদ!", 19.47, 24.816),
    ],
}

BSEARCH_C_LINES: list[tuple[str, str]] = [
    ("int binarySearch(int arr[], int n, int target) {", "#82AAFF"),
    ("    int low = 0;", "#7CE0F7"),
    ("    int high = n - 1;", "#7CE0F7"),
    ("", "#E2E8F0"),
    ("    while (low <= high) {", "#C792EA"),
    ("        int mid = low + (high - low) / 2;", "#FFD166"),
    ("", "#E2E8F0"),
    ("        if (arr[mid] == target)", "#C3E88D"),
    ("            return mid;        // Element Found!", "#C3E88D"),
    ("", "#E2E8F0"),
    ("        else if (arr[mid] < target)", "#4ECDC4"),
    ("            low = mid + 1;     // Search Right half", "#4ECDC4"),
    ("        else", "#FF6B6B"),
    ("            high = mid - 1;    // Search Left half", "#FF6B6B"),
    ("    }", "#C792EA"),
    ("    return -1;                 // Not Found", "#F78C6C"),
    ("}", "#82AAFF"),
]

VALUES = [2, 5, 8, 12, 16, 23, 38, 56]
ARR_Y = 0.85


class BinarySearchCBengali(Scene):
    """4K Bengali C tutorial demonstrating Binary Search on a sorted array."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "14_binary_search_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Binary Search in C (Divide & Search)",
            "Prerequisite: Sorted Array  |  Divide Search Space in Half Each Step",
            "binary_search.c — Iterative Implementation",
            "Sorted Array Visualization & Pointer Trace",
            "Condition: Array MUST be Sorted (Ascending / Descending)",
            "n = 8   |   low = 0   |   high = 7   |   mid = ?",
            "Halving search space each step makes Binary Search super fast!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "Overflow-Safe Mid:  mid = low + (high - low) / 2",
            font="Consolas",
            font_size=9.4,
            color="#FFD166",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        code_mobs, code_ys = make_aligned_code_block(
            BSEARCH_C_LINES, LEFT_X, 1.48, row_step=0.195, font_size=8.3, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.19, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Time Complexity: Best O(1) | Avg/Worst O(log n)\nSpace Complexity: Iterative O(1) | Recursive O(log n)",
            font="Consolas",
            font_size=8.9,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.28,
            )

        # Right Panel: Target Banner + 8 Array Cells + Pointers + Comparison Card
        target_badge = RoundedRectangle(
            width=5.80, height=0.40, corner_radius=0.08, fill_color="#111D38", fill_opacity=0.96, stroke_color="#7CE0F7", stroke_width=1.5
        ).move_to(np.array([RIGHT_X, 1.88, 0.0]))
        target_lbl = Text(
            "Sorted Array (n = 8)   |   Target: ?",
            font="Consolas",
            font_size=11.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(target_badge.get_center())

        step_x = 0.74
        start_x = RIGHT_X - 3.5 * step_x
        cell_bgs: list[RoundedRectangle] = []
        cell_vals: list[Text] = []
        cell_idxs: list[Text] = []
        arr_grp = VGroup()
        for idx, v in enumerate(VALUES):
            cx = start_x + idx * step_x
            bg = RoundedRectangle(
                width=0.64, height=0.58, corner_radius=0.08, fill_color="#111D38", fill_opacity=0.96, stroke_color="#58C4DD", stroke_width=2.0
            ).move_to(np.array([cx, ARR_Y, 0.0])).set_z_index(4)
            vt = Text(str(v), font="Consolas", font_size=15.0, color="#FFFFFF", weight=BOLD).move_to(bg.get_center()).set_z_index(6)
            it = Text(f"[{idx}]", font="Consolas", font_size=9.5, color="#8D9EC4").move_to(np.array([cx, ARR_Y - 0.44, 0.0]))
            cell_bgs.append(bg)
            cell_vals.append(vt)
            cell_idxs.append(it)
            arr_grp.add(bg, vt, it)

        def idx_x(i: int) -> float:
            return start_x + i * step_x

        low_tag = Text("LOW", font="Consolas", font_size=9.5, color="#4ECDC4", weight=BOLD).move_to(np.array([idx_x(0), ARR_Y + 0.48, 0]))
        mid_tag = Text("MID", font="Consolas", font_size=9.5, color="#FFD166", weight=BOLD).move_to(np.array([idx_x(3), ARR_Y - 0.66, 0]))
        high_tag = Text("HIGH", font="Consolas", font_size=9.5, color="#FF6B6B", weight=BOLD).move_to(np.array([idx_x(7), ARR_Y + 0.48, 0]))

        cmp_card = RoundedRectangle(
            width=5.80, height=0.54, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.95, stroke_color="#FFD166", stroke_width=1.4
        ).move_to(np.array([RIGHT_X, -0.22, 0.0]))
        cmp_txt = Text(
            "Compare arr[mid] with target -> discard half each step!",
            font="Consolas",
            font_size=10.8,
            color="#EAEAF2",
            weight=BOLD,
        ).move_to(cmp_card.get_center())

        def set_target(txt: str, col: str = "#7CE0F7") -> None:
            nt = Text(txt, font="Consolas", font_size=11.5, color=col, weight=BOLD).move_to(target_badge.get_center())
            self.play(Transform(target_lbl, nt), target_badge.animate.set_stroke(col), run_time=0.35)

        def set_cmp(txt: str, col: str = "#FFD166") -> None:
            nt = Text(txt, font="Consolas", font_size=10.6, color=col, weight=BOLD).move_to(cmp_card.get_center())
            self.play(Transform(cmp_txt, nt), cmp_card.animate.set_stroke(col), run_time=0.35)

        def reset_cells() -> None:
            anims = []
            for bg, vt in zip(cell_bgs, cell_vals):
                anims.append(bg.animate.set_fill("#111D38", opacity=0.96).set_stroke("#58C4DD", width=2.0, opacity=1.0))
                anims.append(vt.animate.set_color("#FFFFFF").set_opacity(1.0))
            self.play(*anims, run_time=0.4)

        def show_range(lo: int, hi: int, mid: int, found_idx: int | None = None) -> None:
            anims = []
            for idx in range(len(VALUES)):
                if idx < lo or idx > hi:
                    anims.append(cell_bgs[idx].animate.set_fill("#0B1020", opacity=0.35).set_stroke("#2A3452", width=1.2, opacity=0.45))
                    anims.append(cell_vals[idx].animate.set_color("#56658A").set_opacity(0.45))
                elif found_idx is not None and idx == found_idx:
                    anims.append(cell_bgs[idx].animate.set_fill("#C3E88D", opacity=0.26).set_stroke("#C3E88D", width=3.0, opacity=1.0))
                    anims.append(cell_vals[idx].animate.set_color("#C3E88D").set_opacity(1.0))
                elif idx == mid:
                    anims.append(cell_bgs[idx].animate.set_fill("#FFD166", opacity=0.22).set_stroke("#FFD166", width=3.0, opacity=1.0))
                    anims.append(cell_vals[idx].animate.set_color("#FFD166").set_opacity(1.0))
                else:
                    anims.append(cell_bgs[idx].animate.set_fill("#111D38", opacity=0.96).set_stroke("#58C4DD", width=2.0, opacity=1.0))
                    anims.append(cell_vals[idx].animate.set_color("#FFFFFF").set_opacity(1.0))
            lo_y = ARR_Y + 0.48
            hi_y = ARR_Y + (0.68 if hi == lo else 0.48)
            mid_y = ARR_Y - 0.66
            anims.append(low_tag.animate.move_to(np.array([idx_x(max(0, min(7, lo))), lo_y, 0])))
            anims.append(high_tag.animate.move_to(np.array([idx_x(max(0, min(7, hi))), hi_y, 0])))
            anims.append(mid_tag.animate.move_to(np.array([idx_x(mid), mid_y, 0])))
            self.play(*anims, run_time=0.55)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], target_badge, target_lbl, arr_grp, cmp_card, cmp_txt)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(Create(code_hl), run_time=0.5)
        ui["wait_until"](t0 + 13.8)
        self.play(FadeIn(low_tag), FadeIn(high_tag), run_time=0.6)
        hl(1, "#7CE0F7")
        ui["wait_until"](t0 + 19.8)
        self.play(FadeIn(mid_tag), run_time=0.6)
        hl(5, "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Formula & Code Walkthrough ===
        t0, t_end = ui["start_voice"]("seg_02_code")
        ui["set_status"]("How C Code Works: Overflow-Safe Mid & Range Reduction", "#FFD166")
        hl(4, "#C792EA")
        ui["wait_until"](t0 + 4.8)
        hl(5, "#FFD166")
        self.play(Circumscribe(top_pill, color="#FFD166"), run_time=1.0)
        ui["wait_until"](t0 + 14.8)
        hl(8, "#C3E88D")
        set_cmp("arr[mid] == target  ->  Return mid immediately!", "#C3E88D")
        ui["wait_until"](t0 + 19.3)
        hl(11, "#4ECDC4")
        set_cmp("arr[mid] < target   ->  low = mid + 1 (Right Half)", "#4ECDC4")
        ui["wait_until"](t0 + 23.5)
        hl(13, "#FF6B6B")
        set_cmp("arr[mid] > target   ->  high = mid - 1 (Left Half)", "#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Found Case (target = 23) ===
        t0, t_end = ui["start_voice"]("seg_03_found")
        ui["set_status"]("Example 1: Searching target = 23 (Found Case)", "#C3E88D")
        set_target("Sorted Array (n = 8)   |   Target = 23", "#C3E88D")
        ui["wait_until"](t0 + 11.0)

        # Step 1: low=0, high=7, mid=3 (val=12)
        hl(5, "#FFD166")
        show_range(0, 7, 3)
        ui["set_mode_vars"]("Step 1: mid = 0 + (7 - 0)/2 = 3  ->  arr[3] = 12", "#FFD166", "low = 0   |   high = 7   |   mid = 3   |   target = 23")
        set_cmp("Compare: 12 < 23  ->  Discard Left [0..3], low = 4", "#4ECDC4")
        ui["set_trace"]("12 < 23 -> Target lies in Right half, set low = mid + 1 = 4", "#4ECDC4")
        ui["wait_until"](t0 + 18.0)
        hl(11, "#4ECDC4")
        ui["wait_until"](t0 + 24.2)

        # Step 2: low=4, high=7, mid=5 (val=23) -> FOUND!
        hl(8, "#C3E88D")
        show_range(4, 7, 5, found_idx=5)
        ui["set_mode_vars"]("Step 2: mid = 4 + (7 - 4)/2 = 5  ->  arr[5] == 23!", "#C3E88D", "low = 4   |   high = 7   |   mid = 5   |   FOUND!")
        set_cmp("MATCH!  arr[5] == 23  ->  return 5 (Only 2 checks!)", "#C3E88D")
        ui["set_trace"]("Target 23 FOUND at Index 5 in just 2 comparisons!", "#C3E88D")
        self.play(Circumscribe(cell_bgs[5], color="#C3E88D"), run_time=1.0)
        ui["wait_until"](t_end)

        # === SEGMENT 4: Not Found Case (target = 15) ===
        t0, t_end = ui["start_voice"]("seg_04_notfound")
        reset_cells()
        ui["set_status"]("Example 2: Searching target = 15 (Not Found -> -1)", "#FF6B6B")
        set_target("Sorted Array (n = 8)   |   Target = 15 (Absent)", "#FF6B6B")
        show_range(0, 7, 3)
        ui["set_mode_vars"]("Step 1: low=0, high=7, mid=3 -> arr[3]=12 < 15", "#FFD166", "low = 0   |   high = 7   |   mid = 3   |   low -> 4")
        set_cmp("12 < 15  ->  low = mid + 1 = 4", "#4ECDC4")
        ui["set_trace"]("12 < 15 -> Search Right half [4..7]", "#4ECDC4")
        ui["wait_until"](t0 + 8.0)

        # Step 2: low=4, high=7, mid=5 (val=23 > 15)
        show_range(4, 7, 5)
        hl(13, "#FF6B6B")
        ui["set_mode_vars"]("Step 2: low=4, high=7, mid=5 -> arr[5]=23 > 15", "#FF6B6B", "low = 4   |   high = 7   |   mid = 5   |   high -> 4")
        set_cmp("23 > 15  ->  high = mid - 1 = 4", "#FF6B6B")
        ui["set_trace"]("23 > 15 -> Search Left half [4..4]", "#FF6B6B")
        ui["wait_until"](t0 + 14.2)

        # Step 3: low=4, high=4, mid=4 (val=16 > 15)
        show_range(4, 4, 4)
        hl(13, "#FF6B6B")
        ui["set_mode_vars"]("Step 3: low=4, high=4, mid=4 -> arr[4]=16 > 15", "#FF6B6B", "low = 4   |   high = 4   |   mid = 4   |   high -> 3")
        set_cmp("16 > 15  ->  high = mid - 1 = 3  (low > high!)", "#FF6B6B")
        ui["wait_until"](t0 + 24.0)

        # Loop terminates: low=4 > high=3 -> return -1
        hl(15, "#F78C6C")
        self.play(
            cell_bgs[4].animate.set_fill("#0B1020", opacity=0.35).set_stroke("#2A3452", width=1.2, opacity=0.45),
            cell_vals[4].animate.set_color("#56658A").set_opacity(0.45),
            high_tag.animate.move_to(np.array([idx_x(3), ARR_Y + 0.48, 0])),
            run_time=0.55,
        )
        ui["set_mode_vars"]("Loop Stops: low (4) > high (3) -> return -1", "#F78C6C", "low = 4  >  high = 3   |   Element Not Found!")
        set_cmp("Terminated: low > high  ->  return -1 (Not Found)", "#F78C6C")
        ui["set_trace"]("15 is NOT in array! Binary Search returns -1 cleanly.", "#F78C6C")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Complexity Summary ===
        t0, t_end = ui["start_voice"]("seg_05_complexity")
        ui["set_status"]("Complexity Analysis: Logarithmic Speed O(log n)", "#7CE0F7")
        set_cmp("1,000,000 items -> Linear: 10^6 steps | Binary: ~20!", "#C3E88D")
        ui["set_mode_vars"]("Halving search space -> Time Complexity = O(log n)", "#7CE0F7", "Iterative Space: O(1)   |   Recursive Space: O(log n)")
        ui["set_trace"]("Visit www.codernaccotax.co.in for more C & DSA tutorials!", "#FFD166")
        self.play(Circumscribe(comp_box, color="#4ECDC4"), run_time=1.2)
        ui["wait_until"](t0 + 19.3)
        self.play(Circumscribe(ui["brand_ur"], color="#7CE0F7"), run_time=1.0)
        ui["wait_until"](t_end + 0.7)

        export_srt_copies(self, root_dir, "14_binary_search_c_bengali", ui["voice_spans"], SEGMENT_CUES)
