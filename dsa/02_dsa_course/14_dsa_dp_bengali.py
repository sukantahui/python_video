"""Bengali DSA Tutorial (4K): Dynamic Programming (Memoization, Tabulation, 1D DP, 2D LCS & 0/1 Knapsack)."""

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
    "seg_01_dp_memo_tab",
    "seg_02_1d_dp",
    "seg_03_2d_lcs",
    "seg_04_knapsack_01",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_dp_memo_tab": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো DP — Memo, Tabulation, 1D/2D & Knapsack।", 0.000, 10.208),
        ("Overlapping Subproblems: Fib O(2^n) -> Top-Down Memoization O(n) Cache!", 10.208, 23.378),
        ("Bottom-Up Tabulation: Iterative loop with 2 vars => Time O(n), Space O(1)!", 23.378, 33.816),
    ],
    "seg_02_1d_dp": [
        ("1D DP Climbing Stairs (n=4): dp[i] = dp[i-1] + dp[i-2] => [1, 2, 3, 5] Ways!", 0.000, 14.381),
        ("House Robber [2,7,9,3,1]: dp[i] = max(dp[i-1], nums[i] + dp[i-2])!", 14.381, 27.272),
        ("Running Max: 2 -> 7 -> 11 -> 11 -> 12 (Max Loot = 12) | Time O(n)!", 27.272, 38.256),
    ],
    "seg_03_2d_lcs": [
        ("2D LCS ('ABCDE', 'ACE'): Match => 1 + dp[i-1][j-1], else max(top, left)!", 0.000, 16.930),
        ("Table Fill -> Final LCS Length = 3 ('ACE') | Time & Space = O(M * N)!", 16.930, 31.488),
    ],
    "seg_04_knapsack_01": [
        ("0/1 Knapsack (W=4, wt=[1,3,4], val=[15,20,30]): Whole item or skip!", 0.000, 13.865),
        ("Item1(15) + Item2(20) = wt 4, Max Value 35! (Beats single wt 4 val 30!)", 13.865, 24.519),
        ("Reverse inner loop (w=W..wt[i]) solves in 1D Array => O(W) Space!", 24.519, 34.056),
    ],
    "seg_05_summary_qr": [
        ("DP Formula: 1) Define State  2) Recurrence  3) Base Case & Space Opt!", 0.000, 13.310),
        ("পূর্ণাঙ্গ কোড ও CnatCode DP Problems পেতে QR Scan বা codernaccotax.co.in দেখুন!", 13.310, 21.528),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Memo vs Bottom-Up Tabulation O(1) Sp:", "#82AAFF"),
    ("int a=0, b=1; // 2 vars avoid O(n) array/stack!", "#C3E88D"),
    ("for (int i=2; i<=n; i++) { c=a+b; a=b; b=c; }", "#7CE0F7"),
    ("// 2. 1D DP: Climb & House Robber O(n) / O(1):", "#FFD166"),
    ("cur = max(p1, a[i] + p2); p2 = p1; p1 = cur;", "#C3E88D"),
    ("// [2,7,9,3,1] => 2->7->11->11->12 (Loot = 12)", "#4ECDC4"),
    ("// 3. 2D String DP: LCS O(M * N):", "#C792EA"),
    ("if (s1[i-1] == s2[j-1]) dp[i][j] = 1+dp[i-1][j-1];", "#C792EA"),
    ("else dp[i][j] = max(dp[i-1][j], dp[i][j-1]);", "#82AAFF"),
    ("// 4. 0/1 Knapsack 1D Reverse Loop O(n*W) / O(W):", "#FFD166"),
    ("for (int i = 0; i < n; i++)", "#C3E88D"),
    ("  for (int w = W; w >= wt[i]; w--) // Reverse!", "#FF6B6B"),
    ("    dp[w] = max(dp[w], val[i] + dp[w - wt[i]]);", "#4ECDC4"),
    ("// 3 Steps: Define State -> Transition -> Base/Space", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Archetype", "Transition", "Dry-Run Trace", "Time", "Space"],
    ["Fib Memo", "Cache dp[n]", "O(2^n)->O(n)", "O(n)", "O(n)"],
    ["Fib Tab", "a, b -> c=a+b", "No Rec Stack", "O(n)", "O(1)"],
    ["ClimbStair", "dp[i-1]+dp[i-2]", "n=4: 1,2,3,5", "O(n)", "O(1)"],
    ["HouseRob", "max(p1,a[i]+p2)", "2->7->11->12", "O(n)", "O(1)"],
    ["2D LCS", "Match:1+diag", "'ABCDE','ACE'=3", "O(M*N)", "O(M*N)"],
    ["Knap 0/1", "wt=[1,3,4], W=4", "15+20 = 35!", "O(n*W)", "2D/1D"],
    ["Knap Opt", "Reverse w=W..wt", "No reuse bug", "O(n*W)", "O(W)"],
    ["3 Steps", "State+Trans+Opt", "Exp -> Poly!", "Optimal", "SpaceOpt"],
]


class DSADPBengali(Scene):
    """4K Bengali DSA Tutorial: Dynamic Programming Mastery."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "14_dsa_dp_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Dynamic Programming Masterclass",
            "Memoization vs Tabulation, 1D DP, 2D LCS & 0/1 Knapsack Optimization",
            "C DP Transitions & Space Opt",
            "DP State Table & Dry-Run Matrix",
            "1. DP Foundations: Overlapping Subproblems + Opt Sub",
            "Memoization = Top-Down Cache | Tabulation = Bottom-Up Loop",
            "Memoization takes O(n) space; 2-var Tabulation drops to O(1)!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="DP", formula="Fib O(2^n) => O(n) via Cache / Tab"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="3 Steps: Define State -> Recurrence -> Base + Space Opt", color="#C3E88D"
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
            "Memoization (Top-Down) caches recursion; Tabulation avoids call stack!\n0/1 Knapsack 1D reverse loop (w = W..wt[i]) cuts space O(nW) -> O(W)!",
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
            col_widths=[1.02, 1.24, 1.32, 0.92, 0.92],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Memo vs Tabulation (33.892s) ===
        t0, t_end = ui["start_voice"]("seg_01_dp_memo_tab")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 10.208)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#C3E88D")
        sync_step(
            2, "#C3E88D", "Tab", "Bottom-Up 2-Var Tabulation => Time O(n), Space O(1)",
            "Avoids recursion call stack completely!",
            "1. Memo O(n)/O(n) vs Tabulation O(n)/O(1)",
            "int a=0, b=1 -> c=a+b -> a=b; b=c (No Stack!)",
            "Memoization uses O(n); 2-var Tabulation takes O(1) Space!",
            cells_specs=[((c, 3), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Fib Tab", "a, b -> c=a+b", "No Rec Stack", "O(n)", "O(1)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: 1D DP Patterns (39.319s) ===
        t0, t_end = ui["start_voice"]("seg_02_1d_dp")
        ui["set_status"]("1D DP: Climbing Stairs & House Robber", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 4), ("E", 4), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "Stair", "ClimbStairs(n=4): 1, 2, 3, 5 => 5 Ways!",
            "dp[i] = dp[i-1] + dp[i-2] (Linear 1D transition)",
            "2. 1D DP Climbing Stairs (n = 4 -> 5 Ways)",
            "Ways: n=1->1, n=2->2, n=3->3, n=4->5",
            "Climbing Stairs (n=4): dp = [1, 2, 3, 5] => 5 Ways!",
            cells_specs=[((c, 4), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("ClimbStair", "dp[i-1]+dp[i-2]", "n=4: 1,2,3,5", "O(n)", "O(1)"))],
            extra_anims=[Transform(r_box, b2)],
        )

        ui["wait_until"](t0 + 14.381)
        b3 = make_range_box(cells, ("A", 5), ("E", 5), color="#C3E88D")
        sync_step(
            5, "#C3E88D", "Robber", "Rob [2,7,9,3,1]: max(p1, a[i]+p2) => Loot = 12",
            "Adjacent houses forbidden: 2 -> 7 -> 11 -> 11 -> 12!",
            "2. House Robber Max Loot = 12 (O(n) Time)",
            "dp = [2, 7, 11, 11, 12] | Space = O(1)",
            "House Robber [2,7,9,3,1] => Max Loot = 12 in O(n)!",
            cells_specs=[((c, 5), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("HouseRob", "max(p1,a[i]+p2)", "2->7->11->12", "O(n)", "O(1)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: 2D Grid DP LCS (32.363s) ===
        t0, t_end = ui["start_voice"]("seg_03_2d_lcs")
        ui["set_status"]("2D Grid DP: Longest Common Subsequence (LCS)", "#C792EA")

        b4 = make_range_box(cells, ("A", 6), ("E", 6), color="#C792EA")
        sync_step(
            7, "#C792EA", "LCS", "LCS('ABCDE','ACE'): Match=>1+diag | Else max(T,L)",
            "Table fill yields LCS Length = 3 ('ACE') in O(M * N)",
            "3. 2D String DP: LCS('ABCDE', 'ACE') = 3",
            "s1='ABCDE', s2='ACE' => Common 'ACE' (len = 3)",
            "Match adds 1+diag, mismatch takes max(top, left) => Len = 3!",
            cells_specs=[((c, 6), v, "#C792EA", "#231538", "#C792EA", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("2D LCS", "Match:1+diag", "'ABCDE','ACE'=3", "O(M*N)", "O(M*N)"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: 0/1 Knapsack (35.002s) ===
        t0, t_end = ui["start_voice"]("seg_04_knapsack_01")
        ui["set_status"]("0/1 Knapsack: Whole Items & 1D Reverse Space Opt", "#FFD166")

        b5 = make_range_box(cells, ("A", 7), ("E", 8), color="#FFD166")
        sync_step(
            11, "#FFD166", "Knap01", "W=4, wt=[1,3,4], val=[15,20,30] => 15+20 = 35!",
            "Reverse loop (w = W..wt[i]) drops Space to O(W)!",
            "4. 0/1 Knapsack: Max = 35 (wt 1+3) | 1D Reverse",
            "15 + 20 = 35 beats single wt 4 (30)! Space O(W)",
            "Item1(15)+Item2(20)=35! Reverse inner loop -> O(W) Space!",
            cells_specs=[((c, 7), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Knap 0/1", "wt=[1,3,4], W=4", "15+20 = 35!", "O(n*W)", "2D/1D"))],
            extra_anims=[Transform(r_box, b5)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR (22.126s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("DP 3-Step Formula & Study QR Code", "#4ECDC4")

        b6 = make_range_box(cells, ("A", 9), ("E", 9), color="#4ECDC4")
        sync_step(
            13, "#4ECDC4", "Recap", "1. State  2. Recurrence  3. Base Case & SpaceOpt",
            "DP converts Exponential O(2^n) to Polynomial!",
            "5. DP 3-Step Blueprint & Study Guide",
            "Define State -> Transition -> Base & Space Opt",
            "State -> Recurrence -> Base Case & Space Optimization!",
            cells_specs=[((c, 9), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("3 Steps", "State+Trans+Opt", "Exp -> Poly!", "Optimal", "SpaceOpt"))],
            extra_anims=[Transform(r_box, b6)],
        )

        ui["wait_until"](t0 + 13.310)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_dp_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR DP PATTERNS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Dynamic Programming Mastery", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Memo (Top-Down) vs Tabulation\n"
            "• 1D: Climb Stairs & House Robber\n"
            "• 2D String: LCS Length O(M*N)\n"
            "• 0/1 Knapsack 1D Reverse O(W)",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/008_002_2d-grid-and-knapsack-dp-patterns/8",
            font="Consolas",
            font_size=4.0,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study 1D/2D & Knapsack DP Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for DP CnatCode Labs!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "14_dsa_dp_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSADPBengali().render()
