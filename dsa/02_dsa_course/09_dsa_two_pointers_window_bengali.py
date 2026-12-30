"""Bengali DSA Tutorial (4K): Two Pointers (Pair Sum, Container Most Water, Dutch National Flag) & Sliding Window (Fixed, Variable, Difference Array)."""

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
    "seg_01_opposite_pointers",
    "seg_02_dutch_flag",
    "seg_03_fixed_window",
    "seg_04_variable_window",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_opposite_pointers": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Two Pointers ও Sliding Window.", 0.00, 9.47),
        ("Pair Sum (9) & Container Most Water (49): ছোট pointer সরিয়ে O(N²)->O(N)!", 9.47, 29.088),
    ],
    "seg_02_dutch_flag": [
        ("Dutch National Flag (0, 1, 2 Sort): 3 Pointers (low, mid, high) — Single Pass O(N)!", 0.00, 11.53),
        ("0 -> swap(low++, mid++), 1 -> mid++, 2 -> swap(mid, high--) in O(1) Space!", 11.53, 26.592),
    ],
    "seg_03_fixed_window": [
        ("Fixed Sliding Window (K=3): window += a[right] - a[left] -> O(N*K) -> O(N)!", 0.00, 22.272),
    ],
    "seg_04_variable_window": [
        ("Variable Window 'abcabcbb': Expand Right, Shrink Left on dup -> max len = 3 ('abc')!", 0.00, 19.00),
        ("Difference Array দিয়ে যেকোনো Range Update করা যায় মাত্র O(1)-এ!", 19.00, 29.112),
    ],
    "seg_05_summary_qr": [
        ("Sorted / Water -> Opposite Ptr | 3-Way -> DNF | Subarray -> Sliding Window O(N)!", 0.00, 14.90),
        ("সম্পূর্ণ C code পেতে QR code scan বা codernaccotax.co.in visit করুন!", 14.90, 23.016),
    ],
}

TP_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Converging Two Pointers O(N):", "#82AAFF"),
    ("PairSum: if(a[L]+a[R]<t) L++ else R--;", "#C3E88D"),
    ("Water  : move SHORTER height -> max = 49!", "#7CE0F7"),
    ("// 2. Dutch National Flag (0, 1, 2):", "#FFD166"),
    ("0: swap(L++,M++) | 1: M++ | 2: swap(M,H--)", "#FFD166"),
    ("// 3. Fixed Sliding Window (Size K = 3):", "#4ECDC4"),
    ("sum += a[right] - a[left];  // O(N) Single!", "#4ECDC4"),
    ("ans = max(ans, sum); left++; right++;", "#82AAFF"),
    ("// 4. Variable Window (Expand R, Shrink L):", "#C792EA"),
    ("while (dupInWindow) remove(s[L++]);", "#C792EA"),
    ("'abcabcbb' -> 'abc' len = 3 in O(N)!", "#C3E88D"),
    ("// 5. Difference Array Range Update:", "#F78C6C"),
    ("diff[L] += v; diff[R+1] -= v;  // O(1)!", "#F78C6C"),
    ("Final Prefix Sum rebuilds updated array", "#FFD166"),
]

SHEET_ROWS: list[list[str]] = [
    ["Pattern", "Example / Mechanics", "Ans", "Time", "Space"],
    ["Pair Sum", "Sorted [2,7,11,15] T=9", "0, 1", "O(N)", "O(1)"],
    ["Most Water", "[1,8,6,2,5,4,8,3,7] MoveMin", "49", "O(N)", "O(1)"],
    ["DNF 0/1/2", "3 Ptrs: low, mid, high", "Sorted", "O(N)", "O(1)"],
    ["Fixed Win", "K=3: sum += a[R] - a[L]", "NoLoop", "O(N)", "O(1)"],
    ["Var Win", "Expand R, Shrink L on dup", "Valid", "O(N)", "O(K)"],
    ["Uniq Str", "'abcabcbb' -> 'abc'", "3", "O(N)", "O(1)*"],
    ["Diff Arr", "diff[L]+=v; diff[R+1]-=v", "Batch", "O(1)Upd", "O(N)"],
    ["Summary", "Eliminate nested O(N^2)!", "Linear", "O(N)", "Optimal"],
]


class DSATwoPointersWindowBengali(Scene):
    """4K Bengali DSA Tutorial: Two Pointers & Sliding Window Mastery."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "09_dsa_two_pointers_window_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Two Pointers & Sliding Window",
            "Pair Sum, Container Water, Dutch Flag, Fixed/Variable Window & Diff Array",
            "Pointer Invariants & Window Rules",
            "Two-Pointer & Window Trace (Rows 1..9)",
            "Converging L/R pointers cut O(N^2) pairs cleanly to O(N)!",
            "Pair Sum + Container Water: Always shrink the smaller side",
            "Dutch Flag sorts 0s, 1s, 2s in 1 pass using low, mid, high!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="2-Ptr", formula="if (a[L]+a[R] < target) L++ else R--"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Window Pattern: Expand Right (R++) -> Shrink Left (L++)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            TP_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Both L & R move monotonically forward -> Total O(N) ops!\nDifference Array updates any [L..R] range in O(1) time!",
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
            col_widths=[1.02, 2.22, 0.72, 0.72, 0.74],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Opposite-End Two Pointers ===
        t0, t_end = ui["start_voice"]("seg_01_opposite_pointers")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 9.47)
        b_tp = make_range_box(cells, ("A", 2), ("E", 3), color="#7CE0F7")
        sync_step(
            2, "#7CE0F7", "Water", "Pair [2,7,11,15] T=9 -> 0,1 | MaxWater = 49",
            "Why move shorter pointer? Moving taller can ONLY reduce width!",
            "Pair Sum & Container Most Water: Opposite ends meet in O(N)",
            "idx 1 (8) & idx 8 (7): min(8, 7) * 7 = 49 max water!",
            "Shrink smaller height inwards -> never miss optimal container!",
            cells_specs=[(("C", 3), "49", "#7CE0F7", "#10253A", "#7CE0F7", 7.0)],
            extra_anims=[Create(b_tp)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Dutch National Flag (0, 1, 2 Sort) ===
        t0, t_end = ui["start_voice"]("seg_02_dutch_flag")
        ui["set_status"]("Dutch National Flag: 3-Way Partition O(N), O(1) Space", "#FFD166")

        b_dnf = make_range_box(cells, ("A", 4), ("E", 4), color="#FFD166")
        sync_step(
            4, "#FFD166", "DNF", "0: swap(L++,M++) | 1: M++ | 2: swap(M,H--)",
            "Do NOT increment mid after swapping with high — inspect swapped item!",
            "Dutch National Flag: [0..low-1]=0, [low..mid-1]=1, [high+1..]=2",
            "One pass with 3 pointers sorts 0s, 1s, 2s in O(N) & O(1)!",
            "0 swaps with low (both advance); 2 swaps with high (only H--)!",
            extra_anims=[Transform(b_tp, b_dnf)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Fixed Sliding Window (K = 3) ===
        t0, t_end = ui["start_voice"]("seg_03_fixed_window")
        ui["set_status"]("Fixed Sliding Window (K = 3): O(N * K) -> O(N)", "#4ECDC4")

        b_fw = make_range_box(cells, ("A", 5), ("E", 5), color="#4ECDC4")
        sync_step(
            6, "#4ECDC4", "FixW", "sum += a[right] - a[left];  left++; right++;",
            "Slide window 1 step right: add incoming right, drop outgoing left",
            "Fixed Window (K = 3): Reuse previous sum instead of K-loop!",
            "Drops O(N * K) brute force straight down to O(N) time",
            "Works identically for Max Sum, Avg, or Count inside K-window!",
            extra_anims=[Transform(b_tp, b_fw)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Variable Window & Difference Array ===
        t0, t_end = ui["start_voice"]("seg_04_variable_window")
        ui["set_status"]("Variable Window ('abcabcbb'->3) & Difference Array", "#C792EA")

        b_vw = make_range_box(cells, ("A", 6), ("E", 7), color="#C792EA")
        sync_step(
            10, "#C792EA", "VarW", "'abcabcbb' -> Expand R, Shrink L on dup -> len 3!",
            "Each char enters & leaves window <= 1 time -> O(N) total!",
            "Longest Unique Substring 'abcabcbb' = 'abc' (length 3)!",
            "Difference Array: diff[L] += v; diff[R+1] -= v in O(1)!",
            "One final Prefix Sum applies all batch range updates cleanly!",
            cells_specs=[(("C", 7), "3", "#C792EA", "#231538", "#C792EA", 7.0), (("D", 8), "O(1)Upd", "#F78C6C", "#381A18", "#F78C6C", 6.6)],
            extra_anims=[Transform(b_tp, b_vw)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Two Pointers & Window Summary + Study QR", "#F78C6C")

        ui["wait_until"](t0 + 14.90)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_two_pointers_window_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR 2-PTR & WINDOW", font="Consolas", font_size=6.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Two Pointers & Window", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Pair Sum & Most Water (O(N))\n"
            "• Dutch Flag 3-Way Partition\n"
            "• Fixed & Variable Window O(N)\n"
            "• Difference Array Range O(1)",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/003_002_two-pointer-and-fast-slow-mechanics/0",
            font="Consolas",
            font_size=4.1,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_tp)),
            Transform(ui["right_hdr_lbl"], Text("Study Two Pointers C Code", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "09_dsa_two_pointers_window_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSATwoPointersWindowBengali().render()
