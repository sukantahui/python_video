"""English DSA Course Part 2 (4K): Binary Heap, Priority Queue, O(n) Build-Heap, Heapify-Up/Down & Heap Sort."""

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
    "seg_01_heap_array",
    "seg_02_push_pop",
    "seg_03_build_heap",
    "seg_04_heap_sort",
    "seg_05_pq_topk_qr",
]

SEGMENT_CUES = {
    "seg_01_heap_array": [
        ("Welcome to Coder & AccoTax! DSA Part 2: Binary Heaps, Priority Queue & Sort.", 0.000, 10.000),
        ("Complete Binary Tree stored directly in a 1D array — zero pointers!", 10.000, 17.500),
        ("Left child = 2*i+1, Right child = 2*i+2, Parent = (i-1)/2 (idx 1 -> 3, 4)!", 17.500, 35.208),
    ],
    "seg_02_push_pop": [
        ("Max-Heap: Parent >= its 2 children! Root (index 0) holds the Maximum.", 0.000, 10.000),
        ("Push -> Heapify-Up O(log n) | Pop -> Swap root & last leaf, Heapify-Down!", 10.000, 33.672),
    ],
    "seg_03_build_heap": [
        ("Floyd's Bottom-Up Build-Heap converts any array to a Heap in O(n) time!", 0.000, 13.500),
        ("[10,20,15,40,50,100,25]: heapify idx 2->0 => [100,50,25,40,20,15,10]!", 13.500, 43.920),
    ],
    "seg_04_heap_sort": [
        ("Heap Sort: Swap root 100 to tail idx 6, shrink heap size & Heapify-Down!", 0.000, 16.000),
        ("Time = O(n log n), In-place Aux Space = O(1) — leaner than Merge Sort!", 16.000, 30.432),
    ],
    "seg_05_pq_topk_qr": [
        ("Priority Queue: Hospital triage & CPU scheduling pop highest priority first!", 0.000, 11.000),
        ("Top-K Largest elements keep a size-K Min-Heap -> O(n log K)!", 11.000, 23.500),
        ("Scan QR or visit codernaccotax.co.in for full C code & dry-run labs!", 23.500, 31.560),
    ],
}

HEAP_REF_LINES: list[tuple[str, str]] = [
    ("// 1. 0-Based Binary Heap Array Indexing:", "#82AAFF"),
    ("parent(i) = (i - 1) / 2   [No pointers!]", "#C3E88D"),
    ("left(i)   = 2*i + 1  | right(i) = 2*i + 2", "#7CE0F7"),
    ("// 2. Max-Heap Push & Pop  O(log n):", "#7CE0F7"),
    ("push(x): append & sift-up while a[p] < a[i]", "#C3E88D"),
    ("pop()  : swap root & last, heapifyDown(0)", "#FFD166"),
    ("// 3. Floyd Build-Heap  O(n) Linear Time:", "#FFD166"),
    ("for (i = n/2 - 1; i >= 0; i--) heapify(i);", "#4ECDC4"),
    ("Ex: [10,20,15,40,50,100,25] -> idx 2..0", "#82AAFF"),
    ("// 4. In-Place Heap Sort  O(n log n):", "#C792EA"),
    ("for (e = n-1; e > 0; e--) {", "#C792EA"),
    ("  swap(a[0], a[e]); heapifyDown(a, e, 0);", "#C3E88D"),
    ("// 5. Priority Queue & Top-K Stream:", "#F78C6C"),
    ("Top-K Largest -> Min-Heap size K: O(n log K)", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Step / Op", "Array State (idx 0..6)", "i", "L/R", "Cost"],
    ["Input[7]", "[10, 20, 15, 40, 50, 100, 25]", "1", "3/4", "Tree"],
    ["Heapify(2)", "[10, 20, 100, 40, 50, 15, 25]", "2", "5/6", "15<100"],
    ["Heapify(1)", "[10, 50, 100, 40, 20, 15, 25]", "1", "3/4", "20<50"],
    ["Heapify(0)", "[100, 50, 25, 40, 20, 15, 10]", "0", "1/2", "O(n)"],
    ["Push(x)", "Append end -> Heapify-Up", "last", "up", "O(logn)"],
    ["Pop Max", "Root <-> Last -> Heapify-Dn", "0", "dn", "O(logn)"],
    ["HeapSort", "Max->End(6), Shrink, Sift", "0..5", "inpl", "O(1)Spc"],
    ["Top-K PQ", "Min-Heap size K keeps top K", "K", "pq", "O(nlgK)"],
]


class DSAHeapsPQEnglish(Scene):
    """4K English DSA Course Part 2: Binary Heap, Priority Queue, O(n) Build-Heap & Heap Sort."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "02_dsa_heaps_pq_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "DSA 02: Heaps, PQ & Heap Sort",
            "0-Based Indexing, Heapify-Up/Down, O(n) Build-Heap & In-Place Heap Sort",
            "Heap Formulas & C Core Logic",
            "Live Heap Array Trace (idx 0..6)",
            "Rule: Complete Binary Tree stored cleanly in 1D Array!",
            "left(i) = 2*i + 1  |  right(i) = 2*i + 2  |  parent = (i-1)/2",
            "No left/right pointers needed -> better CPU cache locality!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Idx", formula="i=1 (20) -> L=2*1+1=3 (40), R=4 (50)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Max-Heap Invariant: a[parent(i)] >= a[i] for all nodes", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            HEAP_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Build-Heap: O(n) [NOT O(n log n)!] | Push/Pop: O(log n)\nHeap Sort: O(n log n) Time, O(1) Aux Space | Top-K: O(n log K)",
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
            col_widths=[0.96, 2.50, 0.56, 0.56, 0.84],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.7,
        )

        # === SEGMENT 1: 1D Array Heap & Child/Parent Index Math ===
        t0, t_end = ui["start_voice"]("seg_01_heap_array")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 17.5)
        b_row = make_range_box(cells, ("A", 2), ("E", 2), color="#7CE0F7")
        sync_step(
            2, "#7CE0F7", "Idx1", "i=1 (20) -> L=2*1+1=3 (40), R=4 (50)",
            "left(i) = 2*i + 1 | right(i) = 2*i + 2 | parent = (i-1)/2",
            "Node index 1 (val 20): left child idx 3, right child idx 4!",
            "parent(3) = (3-1)/2 = 1 -> zero pointer overhead in RAM",
            "Array layout gives super-fast CPU cache locality!",
            cells_specs=[(("A", 2), "Input[7]", "#7CE0F7", "#10253A", "#7CE0F7", 6.7), (("B", 2), "[10, 20, 15, 40, 50, 100, 25]", "#7CE0F7", "#10253A", "#7CE0F7", 6.6)],
            extra_anims=[Create(b_row)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Max-Heap Push (Up) & Pop (Down) ===
        t0, t_end = ui["start_voice"]("seg_02_push_pop")
        ui["set_status"]("Max-Heap Push (Heapify-Up) & Pop (Heapify-Down)", "#C3E88D")

        ui["wait_until"](t0 + 10.0)
        b_push = make_range_box(cells, ("A", 6), ("E", 7), color="#C3E88D")
        sync_step(
            4, "#C3E88D", "Push", "Append end -> Compare parent -> Sift-Up",
            "Max-Heap: Every parent >= its 2 children; Max at index 0!",
            "Push: Append at end & Heapify-Up while child > parent O(log n)",
            "Pop Max: Move last leaf to root & Heapify-Down O(log n)!",
            "Always swap with the LARGER child during Max-Heapify-Down!",
            cells_specs=[(("E", 6), "O(logn)", "#C3E88D", "#142A24", "#C3E88D", 6.7), (("E", 7), "O(logn)", "#FFD166", "#2A220A", "#FFD166", 6.7)],
            extra_anims=[Transform(b_row, b_push)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Floyd's O(n) Bottom-Up Build-Heap ===
        t0, t_end = ui["start_voice"]("seg_03_build_heap")
        ui["set_status"]("Floyd's Bottom-Up Build-Heap: O(n) Linear Time", "#FFD166")

        ui["wait_until"](t0 + 13.5)
        b_bh = make_range_box(cells, ("A", 3), ("E", 5), color="#FFD166")
        sync_step(
            7, "#FFD166", "O(n)", "Start i = n/2 - 1 = 2 down to 0!",
            "Skip leaves (n/2..n-1)! Bottom-up heapify takes O(n) total",
            "idx 2: swap 15<->100 | idx 1: 20<->50 | idx 0: 10 sinks!",
            "Result Max-Heap: [100, 50, 25, 40, 20, 15, 10]",
            "Bottom-Up Build-Heap builds any n-item heap in O(n) time!",
            cells_specs=[
                (("B", 3), "[10, 20, 100, 40, 50, 15, 25]", "#FFD166", "#2A220A", "#FFD166", 6.5),
                (("B", 4), "[10, 50, 100, 40, 20, 15, 25]", "#FFD166", "#2A220A", "#FFD166", 6.5),
                (("B", 5), "[100, 50, 25, 40, 20, 15, 10]", "#C3E88D", "#142A24", "#C3E88D", 6.5),
            ],
            extra_anims=[Transform(b_row, b_bh)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: In-Place Heap Sort ===
        t0, t_end = ui["start_voice"]("seg_04_heap_sort")
        ui["set_status"]("Heap Sort: O(n log n) Time & O(1) Auxiliary Space", "#C792EA")

        b_hs = make_range_box(cells, ("A", 8), ("E", 8), color="#C792EA")
        sync_step(
            11, "#C792EA", "Sort", "swap(a[0], a[6]) -> fix 100 -> heapify(6)",
            "Repeat n-1 times: Extract root to sorted tail & shrink heap!",
            "Swap root 100 <-> idx 6, then heapify-down remaining 6 items!",
            "Time = O(n log n) guaranteed | In-place Aux Space = O(1)",
            "Unlike Merge Sort O(n), Heap Sort needs only O(1) extra space!",
            cells_specs=[(("B", 8), "Max->End(6), Shrink, Sift", "#C792EA", "#231538", "#C792EA", 6.6), (("E", 8), "O(1)Spc", "#C3E88D", "#142A24", "#C3E88D", 6.7)],
            extra_anims=[Transform(b_row, b_hs)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Priority Queue, Top-K & QR Notes ===
        t0, t_end = ui["start_voice"]("seg_05_pq_topk_qr")
        ui["set_status"]("Priority Queue, Top-K Stream & Study QR", "#F78C6C")

        b_pq = make_range_box(cells, ("A", 9), ("E", 9), color="#F78C6C")
        sync_step(
            13, "#F78C6C", "Top-K", "Min-Heap size K keeps Top K largest items!",
            "If stream element x > minHeap.top(): pop min & push x!",
            "Hospital Triage & OS CPU Scheduling run on Priority Queues!",
            "Top-K Largest in n-item stream uses Min-Heap(K) -> O(n log K)",
            "Smallest of Top-K sits at Min-Heap root for O(1) check!",
            cells_specs=[(("B", 9), "Min-Heap size K keeps top K", "#F78C6C", "#381A18", "#F78C6C", 6.6), (("E", 9), "O(nlgK)", "#FFD166", "#2A220A", "#FFD166", 6.7)],
            extra_anims=[Transform(b_row, b_pq)],
        )

        ui["wait_until"](t0 + 23.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_heaps_pq_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR HEAPS & PQ NOTES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Binary Heaps & Priority Queue", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 0-Idx: 2i+1, 2i+2, (i-1)/2\n"
            "• Push/Pop: O(log n) Sift\n"
            "• Floyd Build-Heap: O(n)\n"
            "• HeapSort O(1) Spc | Top-K",
            font="Consolas",
            font_size=6.6,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/002_002_heaps-and-priority-queues/0",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_row)),
            Transform(ui["right_hdr_lbl"], Text("Study Heaps & PQ C Code", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for full C labs!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "02_dsa_heaps_pq_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        DSAHeapsPQEnglish().render()
