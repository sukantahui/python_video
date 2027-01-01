"""English Complexity Series Part 9 (4K): Space Complexity, Auxiliary Space & Recursion Call Stack."""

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
    "seg_01_space_vs_aux",
    "seg_02_in_place_arrays",
    "seg_03_recursion_stack",
    "seg_04_fib_vs_mergesort",
    "seg_05_mle_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_space_vs_aux": [
        ("Welcome to Coder & AccoTax! Complexity Part 9: Space & Call Stack!", 0.000, 11.000),
        ("Total Space (Input + Extra) vs Auxiliary Space (extra temporary RAM)!", 11.000, 24.456),
    ],
    "seg_02_in_place_arrays": [
        ("Array Reverse: Copy => Aux O(N) | 2-Pointer Swap => Aux O(1) In-Place!", 0.000, 19.500),
        ("Allocating a 2D N x N DP Matrix takes O(N^2) Auxiliary Space!", 19.500, 31.104),
    ],
    "seg_03_recursion_stack": [
        ("Recursion Trap: Even with no extra arrays, Call Stack holds stack frames!", 0.000, 13.500),
        ("Linear Fact / DFS = O(N) Stack Space | Rec Binary Search = O(log N)!", 13.500, 28.608),
    ],
    "seg_04_fib_vs_mergesort": [
        ("Fib Trick: Time O(2^N), yet only 1 path sits on Stack => Space O(N)!", 0.000, 19.500),
        ("Merge Sort = O(N) Temp Array | In-Place Quick Sort = O(log N) Avg Stack!", 19.500, 31.800),
    ],
    "seg_05_mle_summary_qr": [
        ("RAM Math: 1M ints ≈ 4 MB | Depth > 10^5 risks Stack Overflow!", 0.000, 21.500),
        ("Scan QR or visit codernaccotax.co.in for the full Space Complexity Chart!", 21.500, 30.816),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. In-Place Two-Pointer Reverse -> O(1) Aux:", "#C3E88D"),
    ("while (l < r) swap(a[l++], a[r--]); // O(1) Aux", "#C3E88D"),
    ("// 2. Copy Array / 2D Matrix -> O(N) / O(N^2):", "#7CE0F7"),
    ("int b[N];          // O(N) Auxiliary Space", "#7CE0F7"),
    ("int dp[N][N];      // O(N^2) Auxiliary Space", "#FF6B6B"),
    ("// 3. Recursion Call Stack Uses Hidden Memory!", "#FFD166"),
    ("int fact(int n) { return n<=1 ? 1 : n*fact(n-1); }", "#FFD166"),
    ("// N active stack frames => O(N) Space!", "#FFD166"),
    ("int bsearch(l, r) { ... bsearch(l, mid-1); }", "#82AAFF"),
    ("// Tree height log2(N) frames => O(log N) Space!", "#82AAFF"),
    ("// 4. Fib: Time O(2^N), Max Stack Depth = O(N)!", "#C792EA"),
    ("int fib(int n) { return fib(n-1) + fib(n-2); }", "#C792EA"),
    ("// Merge Sort = O(N) temp | Quick Sort = O(log N)", "#4ECDC4"),
    ("// Depth > 10^5 risks Stack Overflow (8-64 MB)!", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algorithm", "Total Space", "Aux Space", "Stack / Heap", "In-Place?"],
    ["2-Ptr Reverse", "O(N) Input", "O(1)", "2 ints only", "YES"],
    ["Array Copy", "O(N) + O(N)", "O(N)", "New Array", "NO"],
    ["2D Matrix", "O(N^2)", "O(N^2)", "N*N Grid", "NO"],
    ["Rec Fact/DFS", "O(N) CallStk", "O(N)", "N Frames", "NO"],
    ["Rec BinSearch", "O(N) + O(logN)", "O(log N)", "log N Frames", "Yes(log)"],
    ["Naive Fib", "Time O(2^N)", "O(N)", "Max Depth N", "NO"],
    ["Merge Sort", "O(N) Input", "O(N)", "Temp + logN", "NO"],
    ["Quick Sort", "O(N) Input", "O(log N)", "Avg Stack", "YES"],
]


class TC09SpaceCallStackEnglish(Scene):
    """4K English Complexity Part 9: Space Complexity & Call Stack Depth."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_09_space_call_stack_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 9: Space & Call Stack",
            "Total vs Auxiliary Space, In-Place O(1), Recursion Stack Depth & MLE Limits",
            "Variables, Arrays & Call Stack",
            "Space, Auxiliary & Stack Depth Matrix",
            "1. Total Space vs Auxiliary (Extra) Space",
            "Total = Input + Extra | Auxiliary = Temporary work memory only!",
            "Avoid MLE & Stack Overflow by counting heap AND recursion frames!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Space", formula="Aux Space = Extra Heap Memory + Max Call Stack Depth"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="1 int = 4B | 10^6 ints ≈ 4 MB | Stack Limit ≈ 8-64 MB", color="#7CE0F7"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#7CE0F7", fill_opacity=0.18, stroke_color="#7CE0F7", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Recursion WITHOUT arrays is NOT O(1) space!\nSpace = max active stack frames along any single root-to-leaf path!",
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
            col_widths=[1.08, 1.16, 1.00, 1.18, 1.00],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.4,
        )

        # === SEGMENT 1: Total vs Auxiliary ===
        t0, t_end = ui["start_voice"]("seg_01_space_vs_aux")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )
        ui["wait_until"](t0 + 11.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 4), color="#C3E88D")
        self.play(Create(r_box), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: In-Place O(1) vs O(N^2) ===
        t0, t_end = ui["start_voice"]("seg_02_in_place_arrays")
        ui["set_status"]("In-Place Swaps O(1) vs Extra Copies O(N) & Matrices O(N^2)", "#C3E88D")
        sync_step(
            1, "#C3E88D", "AuxO(1)", "2-Ptr Reverse: O(1) Aux | 2D Grid: O(N^2) Aux",
            "In-place mutates input using only O(1) scalar variables!",
            "2. In-Place O(1) vs O(N) Array & O(N^2) Grid",
            "while(l<r) swap = O(1) Aux | int dp[N][N] = O(N^2) Aux",
            "Two-pointer swap uses O(1) extra RAM; 2D matrix uses O(N^2)!",
            cells_specs=[((c, 2), v, "#C3E88D", "#142A24", "#C3E88D", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("2-Ptr Reverse", "O(N) Input", "O(1)", "2 ints only", "YES"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Call Stack Depth ===
        t0, t_end = ui["start_voice"]("seg_03_recursion_stack")
        ui["set_status"]("Hidden Recursion Stack Frames: O(N) Chain vs O(log N) Split", "#FFD166")
        b3 = make_range_box(cells, ("A", 5), ("E", 6), color="#FFD166")
        sync_step(
            7, "#FFD166", "Stack", "DFS/Fact: O(N) stack | BinSearch: O(log N) stack",
            "Every unreturned recursive call occupies a stack frame!",
            "3. Call Stack Depth: O(N) Linear vs O(log N)",
            "DFS / Fact depth = N => O(N) | Halving recursion = O(log N)",
            "Each pending recursive call sits on the Call Stack until return!",
            cells_specs=[((c, 5), v, "#FFD166", "#2A220A", "#FFD166", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Rec Fact/DFS", "O(N) CallStk", "O(N)", "N Frames", "NO"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Fib Stack vs Merge Sort ===
        t0, t_end = ui["start_voice"]("seg_04_fib_vs_mergesort")
        ui["set_status"]("Fibonacci Space O(N) Trick & Merge vs Quick Sort Space", "#C792EA")
        b4 = make_range_box(cells, ("A", 7), ("E", 9), color="#C792EA")
        sync_step(
            11, "#C792EA", "FibStk", "Fib: Time 2^N, Active Path Only => Space O(N)!",
            "Left branch frames pop BEFORE right branch frames push!",
            "4. Fib O(N) Stack | Merge O(N) vs Quick O(log N)",
            "Merge temp array = O(N) | Quick Sort avg stack = O(log N)",
            "Space counts simultaneous active memory, so Fib space is O(N)!",
            cells_specs=[((c, 7), v, "#C792EA", "#231538", "#C792EA", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Naive Fib", "Time O(2^N)", "O(N)", "Max Depth N", "NO"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: MLE & QR ===
        t0, t_end = ui["start_voice"]("seg_05_mle_summary_qr")
        ui["set_status"]("Memory Limit Sizing & Recursion Stack Overflow Prevention", "#FF6B6B")
        sync_step(
            13, "#FF6B6B", "RAM", "1M ints=4MB | Depth > 10^5 => Stack Overflow!",
            "Switch deep DFS/recursion to iterative loop if N > 10^5!",
            "5. Judge Memory Math & Stack Overflow Guard",
            "Next Part 10: Amortized Analysis (Dynamic Array 2x, Deque)!",
            "Calculate bytes = N * 4 and check recursion depth against 10^5!",
        )

        ui["wait_until"](t0 + 21.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_09_space_call_stack.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR SPACE CHART", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 9: Space & Stack", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Aux Space = Extra Heap + Stack\n"
            "• Recursive Depth = Hidden Space\n"
            "• Fib Time 2^N -> Space Only O(N)\n"
            "• 1M ints = 4MB; Depth > 10^5 risky",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_004_space-complexity-and-memory-hierarchy/10",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Space & Memory Hierarchy", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Space & Stack Guide!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_09_space_call_stack_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC09SpaceCallStackEnglish().render()
