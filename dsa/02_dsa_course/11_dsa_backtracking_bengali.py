"""Bengali DSA Tutorial (4K): Recursion & Backtracking (Call Stack, Subsets, Permutations & N-Queens Pruning)."""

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
    "seg_01_recursion_base",
    "seg_02_backtrack_subsets",
    "seg_03_permutations",
    "seg_04_nqueens_pruning",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_recursion_base": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Recursion ও Backtracking — Call Stack থেকে N-Queens।", 0.000, 8.295),
        ("Recursion: Base Case (n <= 1) না থাকলে Stack Overflow! fact(4)->fact(3)->fact(2)->fact(1).", 8.295, 21.808),
        ("Unwind: 2 x 1 = 2 -> 3 x 2 = 6 -> 4 x 6 = 24 | Auxiliary Space = O(n)!", 21.808, 32.880),
    ],
    "seg_02_backtrack_subsets": [
        ("Backtracking 3-Step Rule: Choose -> Explore -> Unchoose | [1,2,3]-এর 2^3 = 8 Subsets!", 0.000, 11.948),
        ("Include a[k] -> Recurse(k+1) -> pop_back() (Unchoose) -> Exclude Branch Explore!", 11.948, 22.476),
        ("[1,2,3] থেকে [] পর্যন্ত 8 Subsets তৈরি | Time = O(n*2^n), Stack Depth = O(n)!", 22.476, 34.296),
    ],
    "seg_03_permutations": [
        ("Permutations-এ Order গুরুত্বপূর্ণ: [1,2,3] -> 3! = 6 Permutations (Depth 0:3, 1:2, 2:1)!", 0.000, 10.391),
        ("Boolean used[i]=1 (Choose) -> Recurse -> pop() & used[i]=0 (Unchoose Reset)!", 10.391, 21.824),
        ("সব 6 Permutations তৈরি হয় | Time Complexity = O(n * n!)!", 21.824, 27.576),
    ],
    "seg_04_nqueens_pruning": [
        ("N-Queens (4x4): Row 0 Col 0 -> Row 1 Col 2 নিলে Row 2 সব Attacked -> Prune & Backtrack!", 0.000, 14.400),
        ("Next Choice: Row 0 Col 1 -> R1 C3 -> R2 C0 -> R3 C2 = Valid Solution [1, 3, 0, 2]!", 14.400, 24.597),
        ("O(1) Safety Check: col[c], diag1[r-c+N-1] ও anti-diag2[r+c] Arrays!", 24.597, 31.944),
    ],
    "seg_05_summary_qr": [
        ("Summary: Base Case -> Choose/Explore/Unchoose -> Prune! Subsets O(2^n), Perm O(n!)!", 0.000, 16.443),
        ("পূর্ণাঙ্গ কোড ও CnatCode Problems পেতে QR Scan বা codernaccotax.co.in দেখুন!", 16.443, 24.624),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Recursion & Call Stack O(n):", "#82AAFF"),
    ("if (n <= 1) return 1; // Base stops Overflow", "#C3E88D"),
    ("return n * fact(n - 1); // Unwinds 2->6->24", "#7CE0F7"),
    ("// 2. Backtracking Subsets O(n * 2^n):", "#7CE0F7"),
    ("for (int k = i; k < n; k++) {", "#C3E88D"),
    ("  p[len] = a[k]; subsets(k+1, p, len+1);", "#FFD166"),
    ("} // Return automatically unchooses!", "#4ECDC4"),
    ("// 3. Permutations with used[i] O(n * n!):", "#C792EA"),
    ("if (!used[i]) { used[i]=1; p[len]=a[i];", "#C792EA"),
    ("  perm(len+1); used[i]=0; } // Reset flag", "#82AAFF"),
    ("// 4. N-Queens Constraint Pruning (4x4):", "#FFD166"),
    ("safe = !col[c] && !d1[r-c+N-1] && !d2[r+c];", "#C3E88D"),
    ("if (safe(r,c)) { place(); nq(r+1); unplace(); }", "#4ECDC4"),
    ("// Prune dead branches immediately! Space O(N)", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Pattern", "Example", "Branch/Rule", "Time", "Space"],
    ["CallStack", "fact(4)", "4->3->2->1", "O(n)", "O(n)"],
    ["Unwind", "Base n<=1", "2*1->3*2->24", "O(n)", "O(n)"],
    ["Subsets", "[1,2,3]", "Inc / Exc", "O(n*2^n)", "O(n)"],
    ["SubCount", "2^3 = 8", "[1,2,3]..[]", "8 Sets", "Depth 3"],
    ["Permute", "[1,2,3]", "used[i]=1->0", "O(n*n!)", "O(n)"],
    ["N-Queens", "R0C0->R1C2", "R2 Attacked!", "Pruned", "Backtrk"],
    ["NQ Valid", "4x4 Grid", "[1,3,0,2]", "Pruned!", "O(1)Chk"],
    ["Template", "3 Steps", "Ch->Ex->Unch", "BaseFirst", "O(depth)"],
]


class DSABacktrackingBengali(Scene):
    """4K Bengali DSA Tutorial: Recursion & Backtracking Mastery."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "11_dsa_backtracking_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Recursion & Backtracking Masterclass",
            "Call Stack, Subsets, Permutations & N-Queens Constraint Pruning",
            "C Templates & Backtrack Rules",
            "State Space & Complexity Trace",
            "1. Recursion: Base Case (n <= 1) stops Stack Overflow!",
            "Template: Choose -> Explore -> Unchoose | Space = O(depth)",
            "Without a Base Case, infinite recursion causes Stack Overflow!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Stack", formula="fact(4) = 4 * fact(3) -> 24"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Rule: Choose -> Explore -> Unchoose | Prune invalid!", color="#C3E88D"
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
            "Subsets: O(n*2^n) | Permutations: O(n*n!) | Call Stack Aux: O(depth)\nAlways unchoose (pop / used[i]=0) and prune early using O(1) checks!",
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
            col_widths=[1.12, 1.24, 1.24, 0.94, 0.88],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.8,
        )

        # === SEGMENT 1: Recursion & Call Stack (33.892s) ===
        t0, t_end = ui["start_voice"]("seg_01_recursion_base")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 8.295)
        r_box = make_range_box(cells, ("A", 2), ("E", 2), color="#FFD166")
        sync_step(
            1, "#FFD166", "Base", "fact(4)->fact(3)->fact(2)->fact(1) == 1",
            "Base Case (n <= 1) returns 1 and stops recursion!",
            "1. Call Stack Push: fact(4) down to fact(1)",
            "4 active frames on stack -> Aux Space O(n)",
            "Base Case n <= 1 returns 1 and starts stack unwind!",
            cells_specs=[((c, 2), v, "#FFD166", "#2A220A", "#FFD166", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("CallStack", "fact(4)", "4->3->2->1", "O(n)", "O(n)"))],
            extra_anims=[Create(r_box)],
        )

        ui["wait_until"](t0 + 21.808)
        b2 = make_range_box(cells, ("A", 3), ("E", 3), color="#4ECDC4")
        sync_step(
            2, "#4ECDC4", "Unwind", "2*1=2 -> 3*2=6 -> 4*6=24 (Final Result = 24)",
            "Stack frames pop cleanly: Time O(n), Aux Space O(n)",
            "1. Stack Unwind Returns: 2 -> 6 -> 24",
            "fact(1)=1 -> fact(2)=2 -> fact(3)=6 -> fact(4)=24",
            "Stack unwind complete: fact(4) = 24 | Aux Space = O(n)!",
            cells_specs=[((c, 3), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("Unwind", "Base n<=1", "2*1->3*2->24", "O(n)", "O(n)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Backtracking Subsets (35.249s) ===
        t0, t_end = ui["start_voice"]("seg_02_backtrack_subsets")
        ui["set_status"]("Backtracking 3-Step Rule: Choose -> Explore -> Unchoose", "#7CE0F7")

        b3 = make_range_box(cells, ("A", 4), ("E", 5), color="#7CE0F7")
        sync_step(
            5, "#7CE0F7", "Subsets", "Subsets([1,2,3]): Choose -> Explore -> Unchoose",
            "2 choices per element => 2^3 = 8 total subsets!",
            "2. Backtracking Template on [1, 2, 3] (8 Subsets)",
            "Include a[k] -> Recurse(k+1) -> pop_back() Unchoose",
            "Choose -> Explore -> pop_back (Unchoose) for exclude branch!",
            cells_specs=[((c, 4), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("Subsets", "[1,2,3]", "Inc / Exc", "O(n*2^n)", "O(n)"))],
            extra_anims=[Transform(r_box, b3)],
        )

        ui["wait_until"](t0 + 22.476)
        sync_step(
            6, "#C3E88D", "8 Sets", "[1,2,3], [1,2], [1,3], [1], [2,3], [2], [3], []",
            "Time Complexity O(n * 2^n) | Recursion Depth O(n)",
            "2. All 8 Subsets Generated: O(n * 2^n)",
            "Count = 2^3 = 8 | Call Stack Depth = 3 = O(n)",
            "All 8 Subsets from [1,2,3] to [] generated in O(n * 2^n)!",
            cells_specs=[((c, 5), v, "#C3E88D", "#142A24", "#C3E88D", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("SubCount", "2^3 = 8", "[1,2,3]..[]", "8 Sets", "Depth 3"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Permutations (28.342s) ===
        t0, t_end = ui["start_voice"]("seg_03_permutations")
        ui["set_status"]("Permutations: Order Matters (3! = 6) with used[i]", "#C792EA")

        b4 = make_range_box(cells, ("A", 6), ("E", 6), color="#C792EA")
        sync_step(
            8, "#C792EA", "Permute", "Permute([1,2,3]): Depth0=3, D1=2, D2=1 -> 6",
            "Choose used[i]=1 -> Recurse -> Reset used[i]=0!",
            "3. Permutations: 3! = 6 Orderings (O(n * n!))",
            "[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]",
            "Resetting used[i] = 0 unchooses cleanly for all 6 perms!",
            cells_specs=[((c, 6), v, "#C792EA", "#231538", "#C792EA", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("Permute", "[1,2,3]", "used[i]=1->0", "O(n*n!)", "O(n)"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: N-Queens & Constraint Pruning (32.831s) ===
        t0, t_end = ui["start_voice"]("seg_04_nqueens_pruning")
        ui["set_status"]("N-Queens (4x4): Dead Branch Pruning & O(1) Checks", "#FF6B6B")

        b5 = make_range_box(cells, ("A", 7), ("E", 7), color="#FF6B6B")
        sync_step(
            13, "#FF6B6B", "Prune", "R0 C0 -> R1 C2 => Row 2 ALL 4 Cols Attacked!",
            "Prune dead branch immediately instead of brute force!",
            "4. N-Queens (4x4): Row 2 Attacked -> Prune!",
            "R0=C0, R1=C2 leaves 0 safe cols in R2 -> Backtrack",
            "All Row 2 cols attacked -> Prune dead branch & Backtrack!",
            cells_specs=[((c, 7), v, "#FF6B6B", "#3A151B", "#FF6B6B", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("N-Queens", "R0C0->R1C2", "R2 Attacked!", "Pruned", "Backtrk"))],
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 14.400)
        b6 = make_range_box(cells, ("A", 8), ("E", 8), color="#C3E88D")
        sync_step(
            12, "#C3E88D", "Solved", "R0 C1 -> R1 C3 -> R2 C0 -> R3 C2 => [1, 3, 0, 2]",
            "O(1) Safety Check: !col[c] && !d1[r-c+N-1] && !d2[r+c]",
            "4. Valid 4-Queens Solution = [1, 3, 0, 2]!",
            "col[c], diag1[r-c+N-1], diag2[r+c] => O(1) safe!",
            "Valid placement [1, 3, 0, 2] & O(1) Diagonal Check!",
            cells_specs=[((c, 8), v, "#C3E88D", "#142A24", "#C3E88D", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("NQ Valid", "4x4 Grid", "[1,3,0,2]", "Pruned!", "O(1)Chk"))],
            extra_anims=[Transform(r_box, b6)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & Study QR (25.308s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary & CnatCode Backtracking Guide", "#FFD166")

        b7 = make_range_box(cells, ("A", 9), ("E", 9), color="#FFD166")
        sync_step(
            4, "#FFD166", "Recap", "Base Case -> Choose/Explore/Unchoose -> Prune!",
            "Subsets O(2^n) | Permutations O(n!) | Space O(depth)",
            "5. Backtracking Blueprint & Study Notes",
            "Always restore state on return & prune early!",
            "Base Case + State Reset + Early Pruning = Mastery!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.8) for c, v in zip(("A", "B", "C", "D", "E"), ("Template", "3 Steps", "Ch->Ex->Unch", "BaseFirst", "O(depth)"))],
            extra_anims=[Transform(r_box, b7)],
        )

        ui["wait_until"](t0 + 16.443)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_backtracking_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR BACKTRACKING", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Recursion & Backtracking", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Base Case & Call Stack Unwind\n"
            "• Subsets: Choose/Explore/Unchoose\n"
            "• Permutations with used[i] Reset\n"
            "• N-Queens & O(1) Diag Pruning",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/011_005_cnatcode-graphs-trees-and-backtracking/11",
            font="Consolas",
            font_size=3.8,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Backtracking & Practice", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "11_dsa_backtracking_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSABacktrackingBengali().render()
