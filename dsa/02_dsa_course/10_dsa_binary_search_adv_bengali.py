"""Bengali DSA Tutorial (4K): Advanced Binary Search — Overflow-Safe Mid, Lower/Upper Bound, Rotated Sorted Array, Mountain Peak & Binary Search on Answer (Koko/Book Allocation)."""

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
    "seg_01_overflow_bounds",
    "seg_02_rotated_array",
    "seg_03_peak_mountain",
    "seg_04_bs_on_answer",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_overflow_bounds": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Advanced Binary Search.", 0.000, 10.082),
        ("Overflow-Safe mid = low + (high-low)/2 | Lower (>=) & Upper (>) Bound O(log N)!", 10.082, 31.896),
    ],
    "seg_02_rotated_array": [
        ("Rotated [4, 5, 6, 7, 0, 1, 2], Target=0: mid=3 (val 7) -> Left [4..7] sorted!", 0.00, 13.38),
        ("Target 0 নেই Left-এ -> Go Right -> Index 4-এ 0 মেলে in O(log N)!", 13.38, 31.752),
    ],
    "seg_03_peak_mountain": [
        ("Peak Element: mid < a[mid+1] হলে ডানে উঠুন (low=mid+1), নাহলে high=mid!", 0.00, 20.112),
    ],
    "seg_04_bs_on_answer": [
        ("Binary Search on Answer (Koko [3,6,7,11], H=8): Speed Range [1..11]!", 0.00, 15.60),
        ("Speed 3 -> 10 hrs (Invalid) | Speed 4 -> 8 hrs (Valid!) -> Min Speed = 4!", 15.60, 29.808),
    ],
    "seg_05_summary_qr": [
        ("Monotonic Predicate থাকলেই O(N log M) — Book Allocation ও Painter Partition!", 0.00, 15.70),
        ("সম্পূর্ণ C code পেতে QR code scan বা codernaccotax.co.in visit করুন!", 15.70, 23.688),
    ],
}

BS2_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Overflow-Safe Mid & Bounds O(log N):", "#82AAFF"),
    ("int mid = low + (high - low) / 2;", "#C3E88D"),
    ("Count(x) = upperBound(x) - lowerBound(x);", "#7CE0F7"),
    ("// 2. Rotated Sorted Array [4,5,6,7,0,1,2]:", "#FFD166"),
    ("if (a[low] <= a[mid]) { // Left Sorted!", "#FFD166"),
    ("  if (t>=a[low] && t<a[mid]) hi=m-1 else lo=m+1", "#4ECDC4"),
    ("// 3. Mountain Peak Element (Gradient BS):", "#82AAFF"),
    ("if (a[mid] < a[mid+1]) low = mid + 1;", "#82AAFF"),
    ("else high = mid; // Converges to Peak O(logN)", "#C3E88D"),
    ("// 4. Binary Search on Answer (Koko H=8):", "#C792EA"),
    ("while (low <= high) { // Speed [1..maxPile]", "#C792EA"),
    ("  if (hoursNeeded(mid) <= H) { ans=mid; hi=m-1; }", "#C3E88D"),
    ("  else low = mid + 1; }", "#FF6B6B"),
    ("// 5. Time: O(N log M) -> Book/Painter Alloc!", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Pattern", "Search Space / Trace", "Ans", "Cost", "Note"],
    ["Safe Mid", "low + (high - low) / 2", "NoOvf", "O(1)", "INT_MAX Safe"],
    ["Low/UpBnd", "first >= x  &  first > x", "Count", "O(lgN)", "up - low"],
    ["Rotated", "[4,5,6,7,0,1,2] T=0 m=3", "idx 4", "O(lgN)", "Half Sorted"],
    ["Peak Elem", "if a[m]<a[m+1]: low=m+1", "Peak", "O(lgN)", "No FullSort"],
    ["Koko Test1", "Piles[3,6,7,11] k=3 ->10h", "Fail", "Invalid", "10 > 8 hrs"],
    ["Koko Test2", "Piles[3,6,7,11] k=4 -> 8h", "k = 4", "Valid!", "Min Speed=4"],
    ["BookAlloc", "Split pages min(maxLoad)", "Monot.", "ONlgM", "Same Helper"],
    ["GoldenRule", "Monotonic F,F,F,T,T,T!", "Boundary", "O(lgM)", "BS on Ans"],
]


class DSABinarySearchAdvBengali(Scene):
    """4K Bengali DSA Tutorial: Advanced Binary Search & Search Space Optimization."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "10_dsa_binary_search_adv_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Binary Search on Answer & Rotated",
            "Safe Mid, Lower/Upper Bound, Rotated Search, Peak & Koko O(N log M)",
            "Predicate Binary Search Patterns",
            "Binary Search Trace (Rows 1..9)",
            "Never write (low + high) / 2 -> overflow! Use low + (high-low)/2",
            "LowerBound: first >= target  |  UpperBound: first > target",
            "Frequency of any key x = UpperBound(x) - LowerBound(x)!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Safe", formula="mid = low + (high - low) / 2"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Monotonic Space: [False, False, TRUE, TRUE, TRUE]", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            BS2_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Rotated & Peak: O(log N) Time | Koko / Book Alloc: O(N log M)\nWhenever answer validity is monotonic (F..T), use Binary Search!",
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
            col_widths=[0.96, 2.04, 0.72, 0.72, 0.98],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Overflow-Safe Mid & Bounds ===
        t0, t_end = ui["start_voice"]("seg_01_overflow_bounds")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 10.082)
        b_bnd = make_range_box(cells, ("A", 2), ("E", 3), color="#7CE0F7")
        sync_step(
            2, "#7CE0F7", "Bound", "Count(x) = upperBound(x) - lowerBound(x)",
            "lowerBound: first >= x | upperBound: first > x in O(log N)",
            "Overflow-Safe mid = low + (high-low)/2 -> Safe up to INT_MAX",
            "Count duplicates cleanly in O(log N) via upper - lower!",
            "Avoid O(N) linear scan on duplicate ranges!",
            extra_anims=[Create(b_bnd)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Rotated Sorted Array ===
        t0, t_end = ui["start_voice"]("seg_02_rotated_array")
        ui["set_status"]("Rotated Sorted Array Search: [4, 5, 6, 7, 0, 1, 2]", "#FFD166")

        ui["wait_until"](t0 + 13.38)
        b_rot = make_range_box(cells, ("A", 4), ("E", 4), color="#FFD166")
        sync_step(
            5, "#FFD166", "Rotat", "[4,5,6,7,0,1,2] T=0 -> m=3(7) -> Go Right -> idx 4!",
            "At EVERY step, at least one half (left or right) MUST be sorted!",
            "Left [4..7] is sorted, 0 is NOT in [4..7] -> discard Left!",
            "Search Right [0, 1, 2] -> lands cleanly on 0 at index 4!",
            "Finds target in rotated array in single O(log N) binary search!",
            cells_specs=[(("C", 4), "idx 4!", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Transform(b_bnd, b_rot)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Mountain Peak Element ===
        t0, t_end = ui["start_voice"]("seg_03_peak_mountain")
        ui["set_status"]("Peak Element Detection (Gradient Binary Search)", "#82AAFF")

        b_pk = make_range_box(cells, ("A", 5), ("E", 5), color="#82AAFF")
        sync_step(
            8, "#82AAFF", "Peak", "if (a[mid] < a[mid+1]) low = mid+1 else high = mid;",
            "Slope rising right? Peak lies right! Falling? Peak at/left of mid",
            "Peak Element: Climb uphill gradient without sorting array!",
            "Converges cleanly to a local peak in O(log N) time!",
            "Notice loop condition while (low < high) with high = mid!",
            extra_anims=[Transform(b_bnd, b_pk)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Binary Search on Answer (Koko H = 8) ===
        t0, t_end = ui["start_voice"]("seg_04_bs_on_answer")
        ui["set_status"]("Binary Search on Answer: Koko [3, 6, 7, 11], H = 8", "#C792EA")

        ui["wait_until"](t0 + 15.60)
        b_koko = make_range_box(cells, ("A", 6), ("E", 7), color="#C792EA")
        sync_step(
            11, "#C792EA", "Koko", "k=3 -> 10h (FAIL) | k=4 -> 8h (VALID -> Min=4!)",
            "Search speed k in [1..11]; test isPossible(k) in O(N) per guess",
            "k = 3 takes 1+2+3+4 = 10 hrs > 8 -> INVALID (increase speed!)",
            "k = 4 takes 1+2+2+3 = 8 hrs <= 8 -> VALID! Min speed = 4!",
            "Saves answer=4 and tries smaller speed with high = mid - 1!",
            cells_specs=[(("C", 6), "Fail", "#FF6B6B", "#3A151B", "#FF6B6B", 6.8), (("C", 7), "k = 4", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Transform(b_bnd, b_koko)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Book Allocation / Painter Partition & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Book Allocation / Painter Partition & Study QR", "#F78C6C")

        ui["wait_until"](t0 + 15.70)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_binary_search_adv_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR BINARY SEARCH+", font="Consolas", font_size=6.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Binary Search on Answer", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Overflow-Safe Mid & Bounds\n"
            "• Rotated Array Search O(log N)\n"
            "• Peak Element Gradient Search\n"
            "• Koko / Book Alloc O(N log M)",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/003_001_binary-search-and-search-space-optimization/3",
            font="Consolas",
            font_size=3.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_bnd)),
            Transform(ui["right_hdr_lbl"], Text("Study Advanced Binary Search", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "10_dsa_binary_search_adv_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSABinarySearchAdvBengali().render()
