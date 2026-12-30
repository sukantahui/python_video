"""Bengali DSA Tutorial (4K): Deque (Circular Modulo), Input/Output Restricted Variants, Monotonic Stack (Next Greater Element) & Monotonic Deque (Sliding Window Max)."""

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
    "seg_01_deque_intro",
    "seg_02_variants",
    "seg_03_monotonic_stack",
    "seg_04_sliding_max",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_deque_intro": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Deque, Monotonic Stack ও Monotonic Queue.", 0.00, 6.35),
        ("Double-Ended Queue (Deque): front ও rear দুই প্রান্ত থেকেই O(1) push ও pop!", 6.35, 18.48),
        ("Circular: front = (front-1+N)%N, rear = (rear+1)%N — Stack + Queue দুটোই হয়!", 18.48, 29.976),
    ],
    "seg_02_variants": [
        ("Input-Restricted Deque (1-end insert, 2-end delete) | Output-Restricted Deque!", 0.00, 16.23),
        ("Work-Stealing Schedulers ও Undo-Redo Buffer-এ Deque ব্যবহৃত হয়।", 16.23, 21.960),
    ],
    "seg_03_monotonic_stack": [
        ("Next Greater Element [4, 5, 2, 10, 8]: Brute Force O(N²) -> Stack O(N)!", 0.00, 16.20),
        ("Decreasing Stack-এ <= pop করে উত্তর: [5, 10, 10, -1, -1] (Amortized O(N))!", 16.20, 35.424),
    ],
    "seg_04_sliding_max": [
        ("Sliding Window Max (K=3) [1, 3, -1, -3, 5, 3, 6, 7]: Deque-তে index রাখুন!", 0.00, 15.90),
        ("Out-of-window popFront + smaller popBack -> [3, 3, 5, 5, 6, 7] in O(N)!", 15.90, 35.760),
    ],
    "seg_05_summary_qr": [
        ("Each element enters & leaves AT MOST ONCE -> Monotonic Stack/Deque = O(N)!", 0.00, 13.40),
        ("সম্পূর্ণ C code ও Circular Deque logic পেতে QR code scan বা codernaccotax.co.in দেখুন!", 13.40, 24.408),
    ],
}

DEQUE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Circular Deque Modulo Wrap O(1):", "#82AAFF"),
    ("front = (front - 1 + N) % N;  // pushFront", "#C3E88D"),
    ("rear  = (rear  + 1) % N;      // pushRear", "#7CE0F7"),
    ("// 2. Two Specialized Deque Variants:", "#7CE0F7"),
    ("Input-Restr : 1-End Push, 2-End Pop", "#C3E88D"),
    ("Output-Restr: 2-End Push, 1-End Pop", "#FFD166"),
    ("// 3. Monotonic Stack (Next Greater O(N)):", "#FFD166"),
    ("for (i=n-1; i>=0; i--) {", "#4ECDC4"),
    ("  while (st && top <= a[i]) pop();", "#82AAFF"),
    ("  nge[i] = st ? top : -1; push(a[i]); }", "#C3E88D"),
    ("// 4. Monotonic Deque (Window Max K=3):", "#C792EA"),
    ("if (dq.front <= i - K) popFront();", "#C792EA"),
    ("while (a[dq.back] <= a[i]) popBack();", "#F78C6C"),
    ("// 5. Every element pushed/popped <=1 -> O(N)!", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algo / Op", "Data / State Trace", "Out", "Cost", "Note"],
    ["pushFront", "front = (front - 1 + N) % N", "O(1)", "Circ", "Wrap Back"],
    ["pushRear", "rear  = (rear  + 1) % N", "O(1)", "Circ", "Wrap Fwd"],
    ["In-Restr", "Insert: Rear | Del: Front+Rear", "2-Del", "O(1)", "WorkSteal"],
    ["Out-Restr", "Insert: Both | Del: Front only", "2-Ins", "O(1)", "UndoBuf"],
    ["NGE Input", "[4, 5, 2, 10, 8] (Decreasing)", "--", "O(N^2)", "Brute"],
    ["NGE Stack", "[5, 10, 10, -1, -1]", "NGE", "O(N)!", "Amortized"],
    ["WinMax K=3", "[1,3,-1,-3,5,3,6,7] (Indices)", "Deque", "O(N)", "Idx<=i-K"],
    ["WinMax Out", "[3, 3, 5, 5, 6, 7]", "6 Max", "O(N)!", "dq.front"],
]


class DSADequeMonotonicBengali(Scene):
    """4K Bengali DSA Tutorial: Deque, Monotonic Stack (NGE) & Monotonic Deque (Sliding Max)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "06_dsa_deque_monotonic_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Deque & Monotonic Stack / Queue",
            "Circular Wrap-Around, Input/Output Restricted, NGE O(N) & Window Max",
            "Deque Modulo & Monotonic Patterns",
            "Deque & Monotonic Trace (Rows 1..9)",
            "Deque supports O(1) push & pop at BOTH front and rear!",
            "front = (front - 1 + N) % N  |  rear = (rear + 1) % N",
            "Combines Stack + Queue abilities in one circular buffer!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Deque", formula="front=(front-1+N)%N | rear=(rear+1)%N"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Monotonic Rule: Each element pushed & popped AT MOST ONCE!", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            DEQUE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Next Greater Element (NGE): O(N) Time, O(N) Stack Space\nSliding Window Max (K=3): Store INDICES in Monotonic Deque O(N)",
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
            col_widths=[0.96, 2.26, 0.64, 0.68, 0.88],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Deque & Circular Array Modulo ===
        t0, t_end = ui["start_voice"]("seg_01_deque_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 18.48)
        b_dq = make_range_box(cells, ("A", 2), ("E", 3), color="#7CE0F7")
        sync_step(
            1, "#7CE0F7", "Wrap", "(front - 1 + N) % N  |  (rear + 1) % N",
            "Modulo +N avoids negative index when front wraps backward from 0!",
            "Circular Deque: Both push/pop at front AND rear run in O(1)!",
            "One structure acts cleanly as both Stack AND Queue",
            "Always add +N before % N when decrementing front in C!",
            cells_specs=[(("C", 2), "O(1)", "#C3E88D", "#142A24", "#C3E88D", 6.8), (("C", 3), "O(1)", "#7CE0F7", "#10253A", "#7CE0F7", 6.8)],
            extra_anims=[Create(b_dq)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Input-Restricted & Output-Restricted ===
        t0, t_end = ui["start_voice"]("seg_02_variants")
        ui["set_status"]("Deque Variants: Input-Restricted & Output-Restricted", "#FFD166")

        b_var = make_range_box(cells, ("A", 4), ("E", 5), color="#FFD166")
        sync_step(
            4, "#FFD166", "Types", "In-Restr (1-Ins, 2-Del) | Out-Restr (2-Ins, 1-Del)",
            "Work-stealing thread pools pop local bottom, steal top!",
            "Input-Restricted (1-End Insert) vs Output-Restricted (1-End Del)",
            "Used in CPU Work-Stealing Schedulers & Undo-Redo Buffers",
            "Deque handles asymmetric producer-consumer queues cleanly!",
            extra_anims=[Transform(b_dq, b_var)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Monotonic Stack — Next Greater Element ===
        t0, t_end = ui["start_voice"]("seg_03_monotonic_stack")
        ui["set_status"]("Monotonic Stack: Next Greater Element in O(N)", "#C3E88D")

        ui["wait_until"](t0 + 16.20)
        b_nge = make_range_box(cells, ("A", 6), ("E", 7), color="#C3E88D")
        sync_step(
            9, "#C3E88D", "NGE", "[4, 5, 2, 10, 8]  ==>  [5, 10, 10, -1, -1]",
            "Walk Right->Left: Pop <= arr[i], peek top, then push arr[i]!",
            "Monotonic Decreasing Stack solves NGE in O(N) instead of O(N^2)!",
            "Output: [5, 10, 10, -1, -1] — each item pushed/popped <= 1x",
            "2N total stack ops across whole array -> Amortized O(N)!",
            cells_specs=[(("B", 7), "[5, 10, 10, -1, -1]", "#C3E88D", "#142A24", "#C3E88D", 6.8), (("D", 7), "O(N)!", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Transform(b_dq, b_nge)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Monotonic Deque — Sliding Window Maximum ===
        t0, t_end = ui["start_voice"]("seg_04_sliding_max")
        ui["set_status"]("Monotonic Deque: Sliding Window Maximum (K = 3)", "#C792EA")

        ui["wait_until"](t0 + 15.90)
        b_sw = make_range_box(cells, ("A", 8), ("E", 9), color="#C792EA")
        sync_step(
            12, "#C792EA", "WinMax", "K=3: [1,3,-1,-3,5,3,6,7] -> [3,3,5,5,6,7]",
            "Store INDICES: 1) popFront(<=i-K)  2) popBack(<=a[i])  3) front=Max",
            "Monotonic Deque outputs [3, 3, 5, 5, 6, 7] in O(N) single pass!",
            "Deque holds indices in decreasing value order for O(1) window max",
            "Removes stale front indices outside [i-K+1..i] window!",
            cells_specs=[(("B", 9), "[3, 3, 5, 5, 6, 7]", "#C792EA", "#231538", "#C792EA", 6.8), (("D", 9), "O(N)!", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Transform(b_dq, b_sw)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Amortized O(N) Proof & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Amortized O(N) Summary & Study QR", "#F78C6C")

        ui["wait_until"](t0 + 13.40)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_deque_monotonic_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR DEQUE & NGE NOTES", font="Consolas", font_size=6.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Deque & Monotonic Patterns", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Circular Deque O(1) Both Ends\n"
            "• Input / Output Restricted Deque\n"
            "• Next Greater Elem (Stack O(N))\n"
            "• Window Max K=3 (Deque O(N))",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/001_003_stacks-and-queues/3",
            font="Consolas",
            font_size=4.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_dq)),
            Transform(ui["right_hdr_lbl"], Text("Study Deque & Monotonic C Code", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "06_dsa_deque_monotonic_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSADequeMonotonicBengali().render()
