"""English DSA Course Part 5 (4K): Array Memory Layout, Dynamic Array (realloc), Row/Column-Major 2D Matrix, Sparse 3-Tuple, Prefix Sum & Kadane's Algorithm."""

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
    "seg_01_memory_address",
    "seg_02_dynamic_realloc",
    "seg_03_matrix_sparse",
    "seg_04_prefix_kadane",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_memory_address": [
        ("Welcome to Coder & AccoTax! DSA Part 5: Array Memory, Dynamic Array & Matrix.", 0.000, 13.500),
        ("Base 1000 + 3*4 = 1012 -> O(1) Access! malloc=Garbage, calloc=Zero.", 13.500, 39.624),
    ],
    "seg_02_dynamic_realloc": [
        ("Dynamic Array doubles capacity 2->4->8 -> Amortized O(1) push!", 0.000, 11.000),
        ("Always assign realloc() to temp & check NULL before updating p!", 11.000, 27.600),
    ],
    "seg_03_matrix_sparse": [
        ("C/Python 2D Row-Major Order: Row-by-row loop maximizes L1 CPU Cache hits!", 0.000, 19.500),
        ("When mostly zero, store Sparse Matrix as 3-Tuple (Row, Col, Val)!", 19.500, 29.904),
    ],
    "seg_04_prefix_kadane": [
        ("Prefix Sum [3,1,4,1,5,9] -> [3,4,8,9,14,23] -> sum(2..4) = 14-4 = 10 O(1)!", 0.000, 27.000),
        ("Kadane's Max Subarray resets negative runs to 0 -> [4,-1,2,1] = 6 in O(N)!", 27.000, 42.120),
    ],
    "seg_05_summary_qr": [
        ("a[i] == *(a+i) == i[a]! Always call free(p) and set p = NULL.", 0.000, 15.500),
        ("Scan QR or visit codernaccotax.co.in for C code & array exercises!", 15.500, 25.320),
    ],
}

ARR_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Contiguous Address Math O(1):", "#82AAFF"),
    ("Addr(arr[3]) = 1000 + 3 * 4 = 1012 bytes", "#C3E88D"),
    ("malloc(n*4) = Garbage | calloc(n,4) = Zeros", "#7CE0F7"),
    ("// 2. Dynamic Vector & Safe realloc():", "#7CE0F7"),
    ("Cap: 2 -> 4 -> 8  (Amortized O(1) push)", "#C3E88D"),
    ("tmp = realloc(p, sz); if(tmp) p = tmp;", "#FFD166"),
    ("// 3. 2D Row-Major & Sparse 3-Tuple:", "#FFD166"),
    ("Addr(A[r][c]) = Base + (r*Cols + c) * sz", "#4ECDC4"),
    ("Sparse: store ONLY (row, col, nonZeroVal)", "#82AAFF"),
    ("// 4. Prefix Sum O(1) & Kadane O(N):", "#C792EA"),
    ("pref = [3, 4, 8, 9, 14, 23] -> 14-4 = 10!", "#C792EA"),
    ("Kadane: cur = max(x, cur+x); best=max(..) -> 6", "#C3E88D"),
    ("// 5. C Pointer Equivalence & Cleanup:", "#F78C6C"),
    ("a[i] == *(a+i) == i[a]; free(p); p = NULL;", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Topic / Step", "Input / Formula", "Result", "Cost", "Note"],
    ["Address[3]", "1000 + 3 * 4 bytes", "1012", "O(1)", "Contiguous"],
    ["Alloc Mem", "malloc vs calloc(n,4)", "0-Init", "O(n)", "calloc=0"],
    ["Vector Cap", "Double: 2 -> 4 -> 8", "Amort.", "O(1)*", "tmp=realloc"],
    ["Row-Major", "Base+(r*Cols+c)*4", "L1 Hit", "Fast", "C / Python"],
    ["Sparse 3T", "(Row, Col, Val) tuples", "No 0s", "RAM", "Saves Space"],
    ["PrefixSum", "[3,1,4,1,5,9] -> 14-4", "10", "O(1)Q", "2..4 Range"],
    ["KadaneMax", "[-2,1,-3,4,-1,2,1,-5,4]", "6", "O(N)", "[4,-1,2,1]"],
    ["Ptr Rule", "a[i] == *(a+i)", "i[a]", "Safe", "p = NULL"],
]


class DSAArraysMatrixEnglish(Scene):
    """4K English DSA Course Part 5: Array Memory Layout, Dynamic Arrays, Row-Major, Sparse, Prefix Sum & Kadane."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "05_dsa_arrays_matrix_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "DSA 05: Arrays, Prefix & Kadane",
            "Contiguous RAM, Safe realloc, Row-Major L1 Cache, 3-Tuple & O(N) Algos",
            "Array Formulas & Memory Safety",
            "Array & Matrix Trace (Rows 1..9)",
            "Random Access O(1) works because array blocks sit contiguously!",
            "Addr(arr[i]) = Base + i * sizeof(type)  |  1000 + 3*4 = 1012",
            "calloc zero-initializes bytes; malloc leaves old RAM garbage!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="RAM", formula="Base 1000 + 3 * 4 bytes = 1012 (O(1))"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="malloc = uninitialized  |  calloc = zeroed  |  realloc = resize", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            ARR_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Prefix Sum Range Query: O(1)  |  Kadane Max Subarray: O(N)\nC Equivalence: a[i] == *(a + i) == i[a]; free(p); p = NULL;",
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
            col_widths=[1.02, 1.88, 0.72, 0.76, 1.04],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Physical Address & malloc vs calloc ===
        t0, t_end = ui["start_voice"]("seg_01_memory_address")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.5)
        b_mem = make_range_box(cells, ("A", 2), ("E", 3), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "Idx3", "1000 + 3 * 4 bytes = 1012  (Direct O(1)!)",
            "malloc keeps garbage bytes | calloc initializes all bytes to 0",
            "Contiguous RAM: index 3 at 1012 -> O(1) Random Access!",
            "malloc(n*sizeof(int)) fast garbage | calloc(n, size) zeroed",
            "Direct address arithmetic avoids O(n) pointer chasing!",
            cells_specs=[(("C", 2), "1012", "#C3E88D", "#142A24", "#C3E88D", 6.8), (("C", 3), "0-Init", "#7CE0F7", "#10253A", "#7CE0F7", 6.7)],
            extra_anims=[Create(b_mem)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Dynamic Array (2->4->8) & Safe realloc() ===
        t0, t_end = ui["start_voice"]("seg_02_dynamic_realloc")
        ui["set_status"]("Dynamic Vector Growth (2->4->8) & Safe realloc()", "#FFD166")

        b_vec = make_range_box(cells, ("A", 4), ("E", 4), color="#FFD166")
        sync_step(
            5, "#FFD166", "Vec", "tmp = realloc(p, sz); if (tmp != NULL) p = tmp;",
            "Doubling capacity (2->4->8) gives Amortized O(1) append!",
            "Dynamic Vector doubles capacity on full -> Amortized O(1)",
            "NEVER overwrite p before NULL check — leaks old block on OOM",
            "Use tmp = realloc(p, newSize); if (tmp) p = tmp; for safety!",
            cells_specs=[(("B", 4), "Double: 2 -> 4 -> 8", "#FFD166", "#2A220A", "#FFD166", 6.6)],
            extra_anims=[Transform(b_mem, b_vec)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Row-Major Order (L1 Cache) & Sparse 3-Tuple ===
        t0, t_end = ui["start_voice"]("seg_03_matrix_sparse")
        ui["set_status"]("2D Row-Major Cache Locality & Sparse 3-Tuple", "#4ECDC4")

        b_mat = make_range_box(cells, ("A", 5), ("E", 6), color="#4ECDC4")
        sync_step(
            7, "#4ECDC4", "2DMat", "Addr(A[r][c]) = Base + (r*Cols + c)*4  [Row-Major]",
            "C/Python store rows contiguously -> Row loop hits L1 Cache!",
            "Row-Major: Traverse rows outer, columns inner -> L1 Cache Hit",
            "Sparse Matrix (mostly 0s) saves huge RAM via 3-Tuple list",
            "3-Tuple stores ONLY (row, col, value) for non-zero cells!",
            cells_specs=[(("C", 5), "L1 Hit", "#C3E88D", "#142A24", "#C3E88D", 6.7), (("B", 6), "(Row, Col, Val) tuples", "#82AAFF", "#121D35", "#82AAFF", 6.6)],
            extra_anims=[Transform(b_mem, b_mat)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Prefix Sum (O(1) Query) & Kadane (O(N)) ===
        t0, t_end = ui["start_voice"]("seg_04_prefix_kadane")
        ui["set_status"]("Prefix Sum O(1) Range Query & Kadane's O(N) Max Subarray", "#C792EA")

        b_pref = make_range_box(cells, ("A", 7), ("E", 7), color="#C792EA")
        sync_step(
            10, "#C792EA", "Pref", "pref=[3,4,8,9,14,23] -> sum(2..4)=14-4=10",
            "Build Prefix Sum in O(N), then answer ANY range sum in O(1)!",
            "Prefix Sum: [3,1,4,1,5,9] -> sum(idx 2..4) = 14 - 4 = 10!",
            "pref[R] - pref[L-1] computes subrange sums in O(1) time!",
            "Zero loop needed per query after building prefix array!",
            cells_specs=[(("C", 7), "10", "#C792EA", "#231538", "#C792EA", 7.0)],
            extra_anims=[Transform(b_mem, b_pref)],
        )

        ui["wait_until"](t0 + 27.0)
        b_kad = make_range_box(cells, ("A", 8), ("E", 8), color="#C3E88D")
        sync_step(
            11, "#C3E88D", "Kadane", "[-2,1,-3,4,-1,2,1,-5,4] -> [4,-1,2,1] = 6!",
            "Reset cur = 0 whenever running sum turns negative (O(N) Time)",
            "Kadane's Max Subarray: [4, -1, 2, 1] sums to 6 in O(N)!",
            "Track cur & best in 1 pass -> beats O(N^2) brute force cleanly",
            "Negative prefix only hurts future sums, so drop and reset!",
            cells_specs=[(("C", 8), "6", "#C3E88D", "#142A24", "#C3E88D", 7.0)],
            extra_anims=[Transform(b_mem, b_kad)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Pointer Equivalence & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("C Pointer Equivalence & Safe Cleanup + Study QR", "#F78C6C")

        b_ptr = make_range_box(cells, ("A", 9), ("E", 9), color="#F78C6C")
        sync_step(
            13, "#F78C6C", "Ptr", "a[i] == *(a + i) == i[a]; free(p); p = NULL;",
            "Subscript operator [] is just syntactic sugar over pointer math!",
            "a[i], *(a+i), and i[a] resolve to identical address!",
            "Always set p = NULL after free(p) to stop dangling pointers",
            "Prevents use-after-free crashes and double-free bugs in C!",
            extra_anims=[Transform(b_mem, b_ptr)],
        )

        ui["wait_until"](t0 + 15.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_arrays_matrix_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR ARRAYS & MATRIX", font="Consolas", font_size=6.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Arrays, Prefix & Kadane", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Base+i*size & calloc vs malloc\n"
            "• Safe realloc() & Vector 2x\n"
            "• Row-Major L1 Cache & Sparse 3T\n"
            "• Prefix Sum O(1) & Kadane O(N)",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/001_001_array-ds-and-matrix-algorithms/0",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_mem)),
            Transform(ui["right_hdr_lbl"], Text("Study Arrays & Matrix Code", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "05_dsa_arrays_matrix_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        DSAArraysMatrixEnglish().render()
