"""Bengali DSA Tutorial (4K): Bubble Sort (Early Exit), Selection Sort (Min Swaps), Omega(N log N) Bound, Counting Sort, Radix Sort (LSD) & Bucket Sort."""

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
    "seg_01_bubble_selection",
    "seg_02_selection_lowerbound",
    "seg_03_counting_sort",
    "seg_04_radix_sort",
    "seg_05_bucket_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_bubble_selection": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Bubble, Selection ও Linear Sorts.", 0.000, 10.061),
        ("Bubble Sort: swapped flag দিলে sorted array Best O(N), Stable!", 10.061, 24.816),
    ],
    "seg_02_selection_lowerbound": [
        ("Selection Sort: মাত্র N-1 swaps (EEPROM-এ সেরা!), Unstable O(N²)!", 0.00, 12.88),
        ("Comparison sorts কখনো Omega(N log N)-এর নিচে নামতে পারে না!", 12.88, 25.608),
    ],
    "seg_03_counting_sort": [
        ("Counting Sort [4, 2, 2, 8, 3, 3, 1]: Frequency + Prefix Count + Backward Fill!", 0.00, 12.53),
        ("Backward loop Duplicate order বাঁচিয়ে Stable থাকে -> Time O(N + K)!", 12.53, 28.272),
    ],
    "seg_04_radix_sort": [
        ("Radix Sort (LSD): ones -> tens -> hundreds digit ধরে Stable Counting Sort!", 0.00, 14.75),
        ("[170, 45, 75, 90, 802, 24, 2, 66] মাত্র 3 pass-এ sort -> O(d*(N + B))!", 14.75, 31.776),
    ],
    "seg_05_bucket_summary_qr": [
        ("Bucket Sort ([0, 1) floats): Insertion Sort দিয়ে Average O(N)!", 0.00, 11.08),
        ("সম্পূর্ণ C code ও radix trace পেতে QR code scan বা codernaccotax.co.in দেখুন!", 11.08, 20.016),
    ],
}

SORT_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Bubble Sort (Early Exit Adaptive):", "#82AAFF"),
    ("if (!swapped) break; // Best O(N), Stable!", "#C3E88D"),
    ("// 2. Selection Sort & Comparison Bound:", "#7CE0F7"),
    ("At most N-1 swaps (Unstable, Always O(N^2))", "#FFD166"),
    ("Decision Tree (N! leaves) => >= Ω(N log N)", "#FF6B6B"),
    ("// 3. Counting Sort O(N + K) [No Compare]:", "#4ECDC4"),
    ("count[a[i]]++; prefix += count; // Stable!", "#4ECDC4"),
    ("for (i=n-1; i>=0; i--) out[--cnt[a[i]]]=a[i];", "#82AAFF"),
    ("// 4. Radix Sort (LSD Digit-by-Digit):", "#C792EA"),
    ("for (exp=1; max/exp>0; exp*=10) countSort()", "#C792EA"),
    ("Digit = (val / exp) % 10  -> O(d*(N + B))!", "#C3E88D"),
    ("// 5. Bucket Sort ([0, 1) Uniform Floats):", "#F78C6C"),
    ("Distribute into N buckets -> InsertionSort", "#F78C6C"),
    ("Linear Avg O(N) | Worst O(N^2) if 1 bucket", "#FFD166"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algorithm", "Pass / Mechanics", "Time", "Space", "Stable?"],
    ["Bubble", "Adjacent swap + swapped flag", "O(N)/N^2", "O(1)", "Yes"],
    ["Selection", "Find min -> 1 swap per pass", "O(N^2)", "O(1)", "No"],
    ["LowerBound", "Comparison Decision Tree", ">=Ω(NlgN)", "--", "--"],
    ["Count In", "[4, 2, 2, 8, 3, 3, 1]", "Count", "O(N+K)", "Yes"],
    ["Count Pref", "cnt:[0,1,3,5,6,6,6,6,7]", "O(N+K)", "O(K)", "BackLoop"],
    ["Radix LSD", "[170,45,75,90,802,24,2,66]", "d=3", "O(N+B)", "Yes"],
    ["Radix Out", "[2,24,45,66,75,90,170,802]", "O(d(N+B))", "Linear", "Yes"],
    ["Bucket", "Uniform [0,1) -> N buckets", "Avg O(N)", "O(N+K)", "Yes"],
]


class DSAElemLinearSortsBengali(Scene):
    """4K Bengali DSA Tutorial: Bubble, Selection & Linear Sorts (Counting, Radix, Bucket)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "08_dsa_elem_linear_sorts_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Bubble, Selection & Linear Sorts",
            "Early Exit, Min Swaps, Omega(N log N) Bound, Counting, Radix & Bucket",
            "Elementary & Non-Comparison Sorts",
            "Comparison vs Linear Sort Matrix (Rows 1..9)",
            "Bubble Sort + swapped flag catches sorted arrays in O(N)!",
            "Comparison sorts need >= Ω(N log N); Counting/Radix break it!",
            "No element-to-element comparisons in Counting, Radix & Bucket!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Sort", formula="Compare Lower Bound = Ω(N log N)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Linear Sorts use Digit / Value Addressing instead of < / >", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            SORT_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Counting: backward loop keeps Stability! | Radix: O(d*(N+B))\nSelection: max N-1 swaps (best for Flash/EEPROM write wear)!",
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
                Transform(fbar["formula_lbl"], Text(formula, font="Consolas", font_size=10.2, color=col, weight=BOLD).move_to(fbar["f_anchor"], aligned_edge=LEFT)),
                fbar["outer"].animate.set_stroke(col),
                Transform(sbar["syn_lbl"], Text(syntax, font="Consolas", font_size=6.7, color=col, weight=BOLD).move_to(sbar["s_anchor"], aligned_edge=LEFT)),
                sbar["outer"].animate.set_stroke(col),
                sbar["tag_box"].animate.set_stroke(col),
                Transform(ui["mode_txt"], Text(mode_txt, font_size=13.5, color=col, weight=BOLD).move_to(ui["mode_pill"].get_center())),
                Transform(ui["vars_txt"], Text(vars_txt, font="Consolas", font_size=13.0, color="#EAEAF2").move_to(ui["vars_pill"].get_center())),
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
            col_widths=[0.96, 2.18, 0.80, 0.72, 0.76],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Bubble Sort ===
        t0, t_end = ui["start_voice"]("seg_01_bubble_selection")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 10.061)
        b_s = make_range_box(cells, ("A", 2), ("E", 2), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "Bubbl", "if (!swapped) break;  // Best Case O(N)!",
            "Bubble Sort pushes max element right per pass; Stable sort",
            "Bubble Sort: Stable | swapped flag gives O(N) Best Case!",
            "Worst/Avg = O(N^2) swaps | Space = O(1) in-place",
            "Stops early in Pass 1 if no adjacent swaps happen!",
            extra_anims=[Create(b_s)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Selection Sort & Lower Bound ===
        t0, t_end = ui["start_voice"]("seg_02_selection_lowerbound")
        ui["set_status"]("Selection Sort (N-1 Swaps) & Omega(N log N) Bound", "#FFD166")

        b_sel = make_range_box(cells, ("A", 3), ("E", 4), color="#FFD166")
        sync_step(
            4, "#FFD166", "Sel", "Selection: <= N-1 swaps (Unstable) | >= Ω(N log N)",
            "Comparison Decision Tree needs log2(N!) = Ω(N log N) compares!",
            "Selection Sort: Minimum writes (N-1 swaps), always O(N^2)",
            "No comparison-based algorithm can beat Ω(N log N) worst-case!",
            "To sort in O(N) linear time, avoid element-to-element < or >!",
            extra_anims=[Transform(b_s, b_sel)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Counting Sort ===
        t0, t_end = ui["start_voice"]("seg_03_counting_sort")
        ui["set_status"]("Counting Sort: Prefix Counts & Backward Stability", "#4ECDC4")

        ui["wait_until"](t0 + 12.53)
        b_cnt = make_range_box(cells, ("A", 5), ("E", 6), color="#4ECDC4")
        sync_step(
            7, "#4ECDC4", "Count", "for (i=n-1; i>=0; i--) out[--cnt[a[i]]] = a[i];",
            "Walking backward from n-1 down to 0 preserves Stability!",
            "Counting Sort: [4,2,2,8,3,3,1] -> [1,2,2,3,3,4,8] in O(N+K)!",
            "Prefix counts [0,1,3,5,6,6,6,6,7] map exact output positions",
            "Backward placement keeps duplicate keys in original order!",
            cells_specs=[(("E", 6), "Stable!", "#C3E88D", "#142A24", "#C3E88D", 6.7)],
            extra_anims=[Transform(b_s, b_cnt)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Radix Sort (LSD) ===
        t0, t_end = ui["start_voice"]("seg_04_radix_sort")
        ui["set_status"]("Radix Sort (LSD): Digit-by-Digit O(d * (N + B))", "#C792EA")

        ui["wait_until"](t0 + 14.75)
        b_rad = make_range_box(cells, ("A", 7), ("E", 8), color="#C792EA")
        sync_step(
            10, "#C792EA", "Radix", "exp=1, 10, 100 -> Digit = (val / exp) % 10",
            "Must use STABLE Counting Sort per digit pass (ones -> hundreds)!",
            "Radix LSD: 3 passes sort [170..802] -> [2,24,45,66,75,90,170,802]",
            "Handles huge K (like 802 or 10M 32-bit ints) in O(d*(N + B))!",
            "Because Counting Sort is stable, earlier digit order stays intact!",
            extra_anims=[Transform(b_s, b_rad)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Bucket Sort & QR ===
        t0, t_end = ui["start_voice"]("seg_05_bucket_summary_qr")
        ui["set_status"]("Bucket Sort [0, 1) Floats & Study QR", "#F78C6C")

        b_bk = make_range_box(cells, ("A", 9), ("E", 9), color="#F78C6C")
        sync_step(
            13, "#F78C6C", "Buckt", "Uniform [0, 1) -> N buckets -> InsertionSort O(N)",
            "Uniform distribution keeps each bucket tiny -> Avg O(N)!",
            "Bucket Sort scatters [0,1) floats cleanly into N linked buckets",
            "Sort small buckets with Insertion Sort -> Avg O(N), Worst O(N^2)",
            "All linear sorts trade O(N+K) extra RAM to beat Ω(N log N)!",
            extra_anims=[Transform(b_s, b_bk)],
        )

        ui["wait_until"](t0 + 11.08)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_elem_linear_sorts_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR SORTING NOTES", font="Consolas", font_size=6.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Elementary & Linear Sorts", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Bubble (O(N) Best) & Selection\n"
            "• Lower Bound Ω(N log N) Proof\n"
            "• Counting Sort Backward Stable\n"
            "• Radix (LSD) & Bucket Sort O(N)",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/009_003_heap-tree-and-non-comparison-sorts/2",
            font="Consolas",
            font_size=4.1,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_s)),
            Transform(ui["right_hdr_lbl"], Text("Study Linear Sorts C Code", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for full C code!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "08_dsa_elem_linear_sorts_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSAElemLinearSortsBengali().render()
