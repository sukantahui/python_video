"""Bengali C Language tutorial (4K): Insertion Sort (Shift vs Swap, Adaptive O(n) & Online)."""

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
    "seg_02_code_shift",
    "seg_03_trace_early",
    "seg_04_trace_late",
    "seg_05_complexity_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.83),
        ("আজ আমরা C প্রোগ্রামিংয়ে Insertion Sort শিখবো।", 1.83, 5.17),
        ("হাতে তাস সাজানোর মতোই এর কাজ—", 5.17, 7.47),
        ("অ্যারেটি দুটি ভাগে থাকে: বাঁদিকে Sorted ও ডানদিকে Unsorted।", 7.47, 13.05),
        ("শুরুতে প্রথম উপাদানটিকে একাই Sorted ধরা হয়।", 13.05, 16.63),
        ("এরপর Unsorted দিক থেকে key তুলে বাঁদিকে ঠিক জায়গায় বসাই।", 16.63, 23.184),
    ],
    "seg_02_code_shift": [
        ("এবার C কোড ও Shift বনাম Swap পার্থক্য বুঝে নিই।", 0.00, 4.07),
        ("লুপ চলে i = 1 থেকে n পর্যন্ত।", 4.07, 7.24),
        ("প্রথমে key = a[i]-তে বর্তমান মানটি আলাদা তুলে রাখা হয়।", 7.24, 11.95),
        ("তারপর while লুপে বাঁদিকের বড় উপাদানগুলো এক ঘর ডানদিকে shift হয়,", 11.95, 18.37),
        ("কোনো swap নয়!", 18.37, 19.90),
        ("Swap-এ 3 writes লাগে, কিন্তু shift-এ মাত্র 1 write—", 19.90, 24.23),
        ("তাই মেমোরি ও cache-এ Insertion Sort অনেক দ্রুত।", 24.23, 28.13),
        ("শেষে ফাঁকা জায়গায় key বসিয়ে দেওয়া হয়।", 28.13, 31.056),
    ],
    "seg_03_trace_early": [
        ("চলুন [29, 10, 14, 37, 13] অ্যারেতে লাইভ ট্রেস দেখি।", 0.00, 6.96),
        ("শুরুতে 29 বাঁদিকে Sorted।", 6.96, 9.74),
        ("Pass 1: i = 1, key হলো 10।", 9.74, 14.28),
        ("বাঁদিকের 29, 10-এর চেয়ে বড়—তাই 29 ডানদিকে shift হলো,", 14.28, 19.97),
        ("আর 10 বসলো index 0-তে: [10, 29]।", 19.97, 24.53),
        ("Pass 2: i = 2, key হলো 14।", 24.53, 28.68),
        ("29 বড় বলে ডানদিকে shift হলো;", 28.68, 31.99),
        ("10 ছোট হওয়ায় লুপ থামলো—", 31.99, 34.61),
        ("14 বসলো index 1-এ; এখন Sorted: [10, 14, 29]।", 34.61, 40.824),
    ],
    "seg_04_trace_late": [
        ("Pass 3 দেখুন: i = 3, key হলো 37।", 0.00, 4.48),
        ("29 ছোট হওয়ায় প্রথম তুলনাতেই while লুপ থেমে গেল—", 4.48, 11.15),
        ("একটিও shift লাগলো না! একেই বলে Adaptive ধর্ম।", 11.15, 13.70),
        ("এবার শেষ Pass 4: i = 4, key হলো 13।", 13.70, 19.09),
        ("37, 29 এবং 14—তিনজনই 13-এর চেয়ে বড় বলে ডানদিকে shift হলো।", 19.09, 25.78),
        ("10-এর পর ফাঁকা index 1-এ 13 বসলো।", 25.78, 29.38),
        ("পুরো অ্যারে Sorted: [10, 13, 14, 29, 37]!", 29.38, 35.040),
    ],
    "seg_05_complexity_qr": [
        ("এখন Complexity ও বৈশিষ্ট্য দেখে নিই।", 0.00, 2.48),
        ("অ্যারে সাজানো থাকলে Best Case Time O(n)—while লুপ চলে না!", 2.48, 9.17),
        ("উল্টো সাজানো থাকলে Worst Case O(n^2)।", 9.17, 13.35),
        ("এটি In-place বলে Space মাত্র O(1),", 13.35, 16.97),
        ("এবং ক্রম বজায় রাখে বলে Stable ও Online algorithm।", 16.97, 22.09),
        ("পূর্ণ C কোড ও কুইজের জন্য QR কোড স্ক্যান করুন,", 22.09, 27.28),
        ("অথবা codernaccotax.co.in ভিজিট করুন। ধন্যবাদ!", 27.28, 33.000),
    ],
}

INSERTION_C_LINES: list[tuple[str, str]] = [
    ("void insertionSort(int a[], int n) {", "#82AAFF"),
    ("    for (int i = 1; i < n; i++) {", "#C792EA"),
    ("        int key = a[i];      // Pick card to insert", "#FFD166"),
    ("        int j = i - 1;", "#4ECDC4"),
    ("        // Shift > key right (1 write, NOT 3 in swap!)", "#8D9EC4"),
    ("        while (j >= 0 && a[j] > key) {", "#F78C6C"),
    ("            a[j + 1] = a[j]; // Shift right", "#C3E88D"),
    ("            j--;", "#4ECDC4"),
    ("        }", "#F78C6C"),
    ("        a[j + 1] = key;      // Place key into gap", "#FFD166"),
    ("    }", "#C792EA"),
    ("}", "#82AAFF"),
    ("", "#E2E8F0"),
    ("int main(void) {", "#82AAFF"),
    ("    int a[] = {29, 10, 14, 37, 13};", "#EAEAF2"),
    ("    int n = sizeof(a) / sizeof(a[0]);", "#EAEAF2"),
    ("    insertionSort(a, n);", "#FFD166"),
    ("    // Best O(n) | Avg/Worst O(n^2) | Space O(1)", "#8D9EC4"),
    ("    return 0;", "#82AAFF"),
    ("}", "#82AAFF"),
]

INIT_VALS = [29, 10, 14, 37, 13]
ARR_Y = 0.62


class InsertionSortCBengali(Scene):
    """4K Bengali C tutorial demonstrating Insertion Sort, Shift vs Swap, and Adaptive O(n)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "15_insertion_sort_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Insertion Sort in C (Shift & Adaptive)",
            "Sorted Left vs Unsorted Right | Key Insertion Mechanics",
            "insertion_sort.c — Shift-Based In-Place Sort",
            "Playing Card Analogy & Live Array Trace",
            "Shift-based Sorting -> In-Place & Adaptive O(n)",
            "Input: [ 29, 10, 14, 37, 13 ]   |   n = 5",
            "Insert each key into its sorted position on the left!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left Panel
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "Shift vs Swap: a[j+1] = a[j] takes 1 write (Swap takes 3!)",
            font="Consolas",
            font_size=8.6,
            color="#FFD166",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        code_mobs, code_ys = make_aligned_code_block(
            INSERTION_C_LINES, LEFT_X, 1.56, row_step=0.165, font_size=7.6, left_pad=2.92, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.165, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Best: O(n) [Sorted]  |  Avg/Worst: O(n^2)  |  Space: O(1)\nStable: YES (a[j] > key)  |  In-Place & Online: YES",
            font="Consolas",
            font_size=8.4,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.26,
            )

        # Right Panel: 5 Array Slots + Key Register + Gap Boxes + Pointers + Rule Card
        step_x = 1.10
        slots_xs = [RIGHT_X + (k - 2) * step_x for k in range(5)]
        slot_centers = [np.array([sx, ARR_Y, 0.0]) for sx in slots_xs]

        arr_bg_grp = VGroup()
        cells: list[VGroup | None] = []
        for idx, val in enumerate(INIT_VALS):
            ghost = DashedVMobject(
                RoundedRectangle(
                    width=0.92, height=0.68, corner_radius=0.09, stroke_color="#324370", stroke_width=1.5
                ).move_to(slot_centers[idx]),
                num_dashes=18,
            ).set_z_index(2)
            idx_lbl = Text(f"[{idx}]", font="Consolas", font_size=9.5, color="#8D9EC4").move_to(
                np.array([slots_xs[idx], ARR_Y - 0.50, 0.0])
            )
            arr_bg_grp.add(ghost, idx_lbl)

            col = "#C3E88D" if idx == 0 else "#58C4DD"
            fill_c = "#142A24" if idx == 0 else "#111D38"
            bg = RoundedRectangle(
                width=0.92, height=0.68, corner_radius=0.09, fill_color=fill_c, fill_opacity=0.96, stroke_color=col, stroke_width=2.3
            ).move_to(slot_centers[idx])
            vt = Text(str(val), font="Consolas", font_size=18.0, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
            tile = VGroup(bg, vt).set_z_index(6)
            cells.append(tile)
            arr_bg_grp.add(tile)

        # Key register slot above array (left side) + Zone status (right side)
        key_slot_pos = np.array([RIGHT_X - 1.38, 1.56, 0.0])
        key_slot = RoundedRectangle(
            width=0.98, height=0.68, corner_radius=0.10, fill_color="#1A180D", fill_opacity=0.92, stroke_color="#FFD166", stroke_width=1.8
        ).move_to(key_slot_pos).set_z_index(3)
        key_lbl = Text("KEY:(idle)", font="Consolas", font_size=9.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 2.45, 1.56, 0.0])
        )
        zone_lbl = Text("Sorted [0..0] | Unsorted [1..4]", font="Consolas", font_size=8.8, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.15, 1.56, 0.0])
        )

        # Sorted / Unsorted vertical boundary
        boundary_line = Line(
            np.array([slots_xs[0] + step_x * 0.5, ARR_Y + 0.44, 0.0]),
            np.array([slots_xs[0] + step_x * 0.5, ARR_Y - 0.44, 0.0]),
            color="#C3E88D",
            stroke_width=2.6,
        ).set_z_index(7)

        # i & j pointers
        i_ptr = Text("i", font="Consolas", font_size=11.0, color="#C792EA", weight=BOLD).move_to(
            np.array([slots_xs[1], ARR_Y - 0.78, 0.0])
        )
        j_ptr = Text("j", font="Consolas", font_size=11.0, color="#4ECDC4", weight=BOLD).move_to(
            np.array([slots_xs[0], ARR_Y - 0.78, 0.0])
        )

        rule_card = RoundedRectangle(
            width=5.86, height=0.58, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([RIGHT_X, -0.58, 0.0]))
        rule_txt = Text(
            "Left = Sorted Cards  |  Right = Unsorted Cards",
            font="Consolas",
            font_size=10.2,
            color="#EAEAF2",
            weight=BOLD,
        ).move_to(rule_card.get_center())

        def set_rule(txt: str, col: str = "#FFD166") -> None:
            nt = Text(txt, font="Consolas", font_size=9.8, color=col, weight=BOLD).move_to(rule_card.get_center())
            self.play(Transform(rule_txt, nt), rule_card.animate.set_stroke(col), run_time=0.30)

        def set_zone(txt: str, col: str = "#C3E88D") -> None:
            nt = Text(txt, font="Consolas", font_size=9.5, color=col, weight=BOLD).move_to(np.array([RIGHT_X + 1.58, 1.56, 0.0]))
            self.play(Transform(zone_lbl, nt), run_time=0.25)

        def set_key_lbl(txt: str) -> None:
            nt = Text(txt, font="Consolas", font_size=9.2, color="#FFD166", weight=BOLD).move_to(np.array([RIGHT_X - 2.45, 1.56, 0.0]))
            self.play(Transform(key_lbl, nt), run_time=0.22)

        def pick_key(idx: int, val: int) -> VGroup:
            tile = cells[idx]
            assert tile is not None
            cells[idx] = None
            hl(2, "#FFD166")
            target = tile.copy().move_to(key_slot_pos)
            target[0].set_fill("#2E240B", opacity=0.98).set_stroke("#FFD166", width=2.8)
            target[1].set_color("#FFD166")
            self.play(
                Transform(tile, target),
                i_ptr.animate.move_to(np.array([slots_xs[idx], ARR_Y - 0.78, 0.0])),
                Transform(key_lbl, Text(f"a[{idx}]={val}", font="Consolas", font_size=9.2, color="#FFD166", weight=BOLD).move_to(np.array([RIGHT_X - 2.45, 1.56, 0.0]))),
                run_time=0.52,
            )
            return tile

        def shift_right(j: int) -> None:
            tile = cells[j]
            assert tile is not None
            cells[j + 1] = tile
            cells[j] = None
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[6], 0.0])).set_stroke("#C3E88D").set_fill("#C3E88D", opacity=0.18),
                j_ptr.animate.move_to(np.array([slots_xs[j], ARR_Y - 0.78, 0.0])),
                tile.animate.move_to(slot_centers[j + 1]),
                run_time=0.50,
            )

        def place_key(tile: VGroup, dest: int, new_sorted_end: int) -> None:
            cells[dest] = tile
            hl(9, "#C3E88D")
            b_x = slots_xs[new_sorted_end] + step_x * 0.5 if new_sorted_end < 4 else slots_xs[4] + step_x * 0.56
            target = tile.copy().move_to(slot_centers[dest])
            target[0].set_fill("#142A24", opacity=0.96).set_stroke("#C3E88D", width=2.5)
            target[1].set_color("#FFFFFF")
            z_txt = f"Sorted [0..{new_sorted_end}] (ALL!)" if new_sorted_end == 4 else f"Sorted [0..{new_sorted_end}] | Unsorted [{new_sorted_end+1}..4]"
            self.play(
                Transform(tile, target),
                boundary_line.animate.move_to(np.array([b_x, ARR_Y, 0.0])),
                Transform(zone_lbl, Text(z_txt, font="Consolas", font_size=8.8, color="#C3E88D", weight=BOLD).move_to(np.array([RIGHT_X + 1.15, 1.56, 0.0]))),
                run_time=0.52,
            )

        # === SEGMENT 1: Intro & Card Analogy ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], arr_bg_grp, key_slot, key_lbl, zone_lbl, boundary_line, rule_card, rule_txt)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        ui["wait_until"](t0 + 7.6)
        self.play(Circumscribe(cells[0], color="#C3E88D"), Circumscribe(boundary_line, color="#C3E88D"), run_time=1.0)
        ui["set_mode_vars"]("Invariant: Left [0..i-1] is ALWAYS kept sorted!", "#C3E88D", "29 is already sorted by itself (1 element = sorted)")
        ui["wait_until"](t0 + 16.8)
        self.play(Circumscribe(key_slot, color="#FFD166"), run_time=0.9)
        ui["wait_until"](t_end)

        # === SEGMENT 2: C Code & Shift vs Swap ===
        t0, t_end = ui["start_voice"]("seg_02_code_shift")
        ui["set_status"]("Insertion Sort in C: Shift vs Swap Mechanics", "#FFD166")
        hl(1, "#C792EA")
        ui["wait_until"](t0 + 7.2)
        hl(2, "#FFD166")
        set_rule("Step 1: key = a[i] stores value safely in register", "#FFD166")
        ui["wait_until"](t0 + 12.0)
        hl(5, "#F78C6C")
        ui["set_mode_vars"]("while (j >= 0 && a[j] > key) -> Shift bigger right!", "#F78C6C", "a[j + 1] = a[j] overwrites right slot (no temp swap)")
        ui["wait_until"](t0 + 19.9)
        hl(6, "#C3E88D")
        set_rule("Swap = 3 Writes  |  Shift = ONLY 1 Write (~3x fewer!)", "#C3E88D")
        ui["set_trace"]("Fewer memory writes -> Fast L1 CPU Cache performance!", "#C3E88D")
        ui["wait_until"](t0 + 28.1)
        hl(9, "#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Live Trace Pass 1 (i=1, key=10) & Pass 2 (i=2, key=14) ===
        t0, t_end = ui["start_voice"]("seg_03_trace_early")
        ui["set_status"]("Live Trace Pass 1 & 2: Shifting Larger Elements Right", "#7CE0F7")
        self.play(FadeIn(i_ptr), FadeIn(j_ptr), run_time=0.35)
        ui["set_mode_vars"]("Input: [29, 10, 14, 37, 13] | Start Pass 1 (i=1)", "#7CE0F7", "Sorted = [29]  |  Unsorted = [10, 14, 37, 13]")

        # Pass 1: key = 10
        ui["wait_until"](t0 + 9.8)
        k1 = pick_key(1, 10)
        set_rule("Pass 1: key = 10 | Compare a[0]=29 > 10 -> TRUE!", "#FFD166")
        ui["wait_until"](t0 + 16.2)
        shift_right(0)
        ui["set_mode_vars"]("29 shifted right to [1] -> j becomes -1 (stop)", "#C3E88D", "Gap is now at index [0]")
        ui["wait_until"](t0 + 20.0)
        place_key(k1, 0, 1)
        set_rule("Pass 1 Done: Placed 10 at [0] -> [10, 29 | 14, 37, 13]", "#C3E88D")
        ui["set_trace"]("Sorted Prefix: [ 10, 29 ]  (1 shift)", "#C3E88D")

        # Pass 2: key = 14
        ui["wait_until"](t0 + 24.6)
        k2 = pick_key(2, 14)
        set_rule("Pass 2: key = 14 | Check a[1]=29 > 14 -> TRUE!", "#FFD166")
        ui["wait_until"](t0 + 28.7)
        shift_right(1)
        ui["wait_until"](t0 + 32.0)
        self.play(
            code_hl.animate.move_to(np.array([LEFT_X, code_ys[5], 0.0])).set_stroke("#F78C6C").set_fill("#F78C6C", opacity=0.18),
            j_ptr.animate.move_to(np.array([slots_xs[0], ARR_Y - 0.78, 0.0])),
            run_time=0.40,
        )
        set_rule("Check a[0]=10 > 14 -> FALSE! While-loop stops early", "#7CE0F7")
        ui["wait_until"](t0 + 34.6)
        place_key(k2, 1, 2)
        ui["set_mode_vars"]("Pass 2 Done: Placed 14 at [1] -> [10, 14, 29]", "#C3E88D", "Only 1 shift needed because 10 <= 14!")
        ui["set_trace"]("Sorted Prefix: [ 10, 14, 29 ]  (2 shifts total)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Live Trace Pass 3 (Adaptive i=3, key=37) & Pass 4 (i=4, key=13) ===
        t0, t_end = ui["start_voice"]("seg_04_trace_late")
        ui["set_status"]("Live Trace Pass 3 (Adaptive 0 Shifts!) & Final Pass 4", "#C792EA")

        # Pass 3: key = 37 -> 0 shifts!
        k3 = pick_key(3, 37)
        self.play(
            code_hl.animate.move_to(np.array([LEFT_X, code_ys[5], 0.0])).set_stroke("#C3E88D").set_fill("#C3E88D", opacity=0.18),
            j_ptr.animate.move_to(np.array([slots_xs[2], ARR_Y - 0.78, 0.0])),
            run_time=0.38,
        )
        set_rule("Pass 3: a[2]=29 > 37 is FALSE! -> 0 Shifts!", "#C3E88D")
        ui["wait_until"](t0 + 8.0)
        place_key(k3, 3, 3)
        ui["set_mode_vars"]("ADAPTIVE: Already-in-order items take O(1) per pass!", "#C3E88D", "Sorted Prefix: [10, 14, 29, 37]")
        ui["set_trace"]("Sorted Prefix: [ 10, 14, 29, 37 ]  (0 shifts in Pass 3!)", "#C3E88D")

        # Pass 4: key = 13 -> shift 37, 29, 14
        ui["wait_until"](t0 + 13.8)
        k4 = pick_key(4, 13)
        set_rule("Pass 4: key = 13 | Compare backward & shift > 13", "#FFD166")
        ui["wait_until"](t0 + 19.2)
        shift_right(3)
        shift_right(2)
        shift_right(1)
        ui["set_mode_vars"]("Shifted 37, 29, 14 right -> Stop at a[0]=10 (< 13)", "#F78C6C", "Gap opened at index [1]")
        ui["wait_until"](t0 + 25.8)
        place_key(k4, 1, 4)
        set_key_lbl("KEY = Done!")
        set_rule("ALL SORTED: [ 10, 13, 14, 29, 37 ]", "#C3E88D")
        ui["set_trace"]("Final Output: 10, 13, 14, 29, 37  (Total: 5 shifts!)", "#C3E88D")
        self.play(*[Circumscribe(c, color="#C3E88D") for c in cells if c is not None], run_time=0.9)
        ui["wait_until"](t_end)

        # === SEGMENT 5: Complexity, Properties & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_complexity_qr")
        ui["set_status"]("Complexity O(n) Best / O(n^2) Worst + Website Notes & QR", "#7CE0F7")
        self.play(
            FadeOut(VGroup(arr_bg_grp, key_slot, key_lbl, zone_lbl, boundary_line, i_ptr, j_ptr, rule_card, rule_txt, code_hl)),
            run_time=0.55,
        )
        set_right_hdr_text = Text("Study Shift vs Swap & Practice Quiz Online", font_size=14, color="#7CE0F7", weight=BOLD).move_to(
            ui["right_hdr"].get_center()
        ).set_z_index(2)

        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(3)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(5)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_insertion_sort_notes.png")).set_z_index(6)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR SORTING NOTES", font="Consolas", font_size=8.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(5)

        notes_hdr = Text("Insertion Sort in C — Key Takeaways", font_size=13.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(5)
        notes_pts = Text(
            "• Shift (1 write) beats Swap (3 writes)\n"
            "• Best Case: O(n) — Adaptive on sorted data\n"
            "• Worst Case: O(n^2)  |  Space: O(1) In-Place\n"
            "• Stable (a[j] > key) & Online streaming",
            font="Consolas",
            font_size=8.3,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(5)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(5)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/009_001_bubble-selection-insertion-sort/2",
            font="Consolas",
            font_size=7.3,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(6)

        self.play(
            Transform(ui["right_hdr_lbl"], set_right_hdr_text),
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
        ui["set_mode_vars"]("Best: O(n) Adaptive  |  Worst: O(n^2)  |  Space: O(1)", "#C3E88D", "Used in Hybrid Sorts (Timsort / Introsort) for small n!")
        ui["wait_until"](t0 + 13.0)
        ui["set_trace"]("Scan QR or visit link above for full C code & 25+ MCQs!", "#FFD166")
        ui["wait_until"](t0 + 22.0)
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.2)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "15_insertion_sort_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        InsertionSortCBengali().render()
