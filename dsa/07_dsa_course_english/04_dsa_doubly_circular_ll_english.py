"""English DSA Course Part 4 (4K): Doubly Linked List (O(1) Delete), Circular Linked List (Tail O(1)), 3-Pointer Reversal & Floyd's Cycle/Middle Detection."""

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
    "seg_01_doubly_intro",
    "seg_02_doubly_delete",
    "seg_03_circular_tail",
    "seg_04_reverse_floyd",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_doubly_intro": [
        ("Welcome to Coder & AccoTax! DSA Part 4: Doubly, Circular LL & Slow-Fast Ptr.", 0.000, 11.000),
        ("Doubly Linked List has 2 pointers: prev & next -> 2-way traverse + O(1) delete!", 11.000, 25.536),
    ],
    "seg_02_doubly_delete": [
        ("O(1) Delete node X: X->prev->next = X->next; X->next->prev = X->prev; free(X)!", 0.000, 20.500),
        ("No dangling pointers! Powers browser Back-Forward & LRU Cache.", 20.500, 28.344),
    ],
    "seg_03_circular_tail": [
        ("Circular Linked List: last node's next links back to head instead of NULL!", 0.000, 8.500),
        ("Keep tail pointer (tail->next = head) -> Begin/End insert O(1) & Round-Robin!", 8.500, 24.984),
    ],
    "seg_04_reverse_floyd": [
        ("3-Pointer Reversal flips curr->next = prev -> O(N) Time, O(1) Space!", 0.000, 17.500),
        ("Floyd's Tortoise & Hare: slow +1, fast +2 -> meet = Cycle, NULL = Middle!", 17.500, 34.344),
    ],
    "seg_05_summary_qr": [
        ("Summary: Doubly O(1) Delete | Circular Tail O(1) Ends | Floyd O(N) Time O(1) Space!", 0.000, 18.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & pointer diagrams!", 18.000, 26.736),
    ],
}

LL2_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Doubly Linked List Node (2 Pointers):", "#82AAFF"),
    ("struct DNode { int data; prev; next; };", "#C3E88D"),
    ("// 2. O(1) Delete Node X (No Search Needed!):", "#7CE0F7"),
    ("X->prev->next = X->next;", "#7CE0F7"),
    ("X->next->prev = X->prev;  free(X);", "#FFD166"),
    ("// 3. Circular Linked List (Tail Pointer):", "#4ECDC4"),
    ("tail->next == head  (Begin/End Insert = O(1))", "#4ECDC4"),
    ("// 4. Iterative 3-Pointer Reversal O(N)/O(1):", "#C792EA"),
    ("nxt = curr->next; curr->next = prev;", "#C792EA"),
    ("prev = curr; curr = nxt;", "#82AAFF"),
    ("// 5. Floyd's Slow(+1) & Fast(+2) Pointer:", "#F78C6C"),
    ("while (fast && fast->next) {", "#F78C6C"),
    ("  slow = slow->next; fast = fast->next->next;", "#C3E88D"),
    ("  if (slow == fast) return CYCLE_FOUND;", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Structure/Algo", "Pointer Links", "Time", "Space", "Use Case"],
    ["Singly LL", "head -> [10] -> [20] -> NULL", "Del O(n)", "O(1)", "Basic Stack"],
    ["Doubly LL", "NULL<-[10]<=>[20]<=>[30]->NULL", "2-Way", "ExtraPtr", "Back/Fwd"],
    ["Delete Node X", "X->prev->next = X->next; free(X)", "O(1)!", "O(1)", "LRU Cache"],
    ["Circular LL", "tail->next -> head (No NULL!)", "O(1)Ends", "O(1)", "Round-Robin"],
    ["3-Ptr Reverse", "NULL<-[10]<-[20]<-[30] (prev)", "O(N)", "O(1)", "In-Place"],
    ["Floyd Cycle", "slow +1 step, fast +2 steps", "O(N)", "O(1)", "Loop Check"],
    ["Find Middle", "When fast==NULL -> slow at mid", "O(N)", "O(1)", "1-Pass Mid"],
    ["Memory Rule", "Always free(X) & X = NULL", "Safe!", "No Leak", "DanglingFix"],
]


class DSADoublyCircularLLEnglish(Scene):
    """4K English DSA Course Part 4: Doubly/Circular Linked Lists, 3-Ptr Reversal & Floyd's Algorithm."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "04_dsa_doubly_circular_ll_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "DSA 04: Doubly & Circular LL",
            "prev/next Pointers, O(1) Delete, Tail Optimization, Reverse & Slow-Fast",
            "Pointer Rewiring & Floyd Logic",
            "Live Pointer Architecture (Rows 1..9)",
            "Singly LL scans from head; Doubly LL links prev <-> next!",
            "struct DNode { int data; DNode *prev, *next; };",
            "O(1) delete given node X pointer -> ideal for LRU Cache!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="DLL", formula="NULL <- [10] <-> [20] <-> [30] -> NULL"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Bidirectional: Traverse forward (next) & backward (prev)", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            LL2_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Doubly Delete: O(1) | Circular Tail Insert (Begin/End): O(1)\n3-Ptr Reversal & Floyd Cycle Detection: O(N) Time, O(1) Space!",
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
            col_widths=[1.08, 2.18, 0.70, 0.68, 0.78],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Doubly Linked List Architecture ===
        t0, t_end = ui["start_voice"]("seg_01_doubly_intro")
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
        b_dll = make_range_box(cells, ("A", 3), ("E", 3), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "DNode", "2 Pointers: prev <-> next (2-Way Traversal)",
            "Know pointer X? Delete X directly in O(1) without scanning!",
            "Doubly LL stores prev & next -> bidirectional navigation",
            "Costs 1 extra pointer per node, unlocks instant O(1) delete!",
            "Singly LL takes O(n) to find predecessor; Doubly takes O(1)!",
            cells_specs=[(("A", 3), "Doubly LL", "#C3E88D", "#142A24", "#C3E88D", 6.6)],
            extra_anims=[Create(b_dll)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: O(1) Doubly Node Deletion + LRU Cache ===
        t0, t_end = ui["start_voice"]("seg_02_doubly_delete")
        ui["set_status"]("O(1) Doubly Delete & Safe free(X) — LRU Cache", "#7CE0F7")

        b_del = make_range_box(cells, ("A", 4), ("E", 4), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "Del X", "X->prev->next=X->next; X->next->prev=X->prev;",
            "Step 1: Relink neighbor pointers | Step 2: free(X); X = NULL",
            "O(1) Delete node X: bypass X via prev/next, then free(X)!",
            "Removes [20] cleanly: [10] <-> [30] with zero dangling ptr",
            "Browser Back/Forward & LRU Cache use Doubly Linked Lists!",
            cells_specs=[(("C", 4), "O(1)!", "#C3E88D", "#142A24", "#C3E88D", 6.8), (("E", 4), "LRU Cache", "#7CE0F7", "#10253A", "#7CE0F7", 6.6)],
            extra_anims=[Transform(b_dll, b_del)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Circular Linked List (Tail Optimization) ===
        t0, t_end = ui["start_voice"]("seg_03_circular_tail")
        ui["set_status"]("Circular Linked List: Tail Pointer O(1) & Round-Robin", "#4ECDC4")

        b_cir = make_range_box(cells, ("A", 5), ("E", 5), color="#4ECDC4")
        sync_step(
            6, "#4ECDC4", "Tail", "tail->next points to head! (No NULL at end)",
            "Keep ONLY tail pointer -> head is tail->next -> O(1) both ends!",
            "Circular LL: tail->next == head -> Begin & End insert O(1)!",
            "No NULL sentinel at end; stop loop when curr == head again",
            "OS CPU Round-Robin scheduling cycles through tasks cleanly!",
            cells_specs=[(("C", 5), "O(1)Ends", "#4ECDC4", "#10292D", "#4ECDC4", 6.6), (("E", 5), "Round-Robin", "#4ECDC4", "#10292D", "#4ECDC4", 6.4)],
            extra_anims=[Transform(b_dll, b_cir)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: 3-Pointer Reversal & Floyd's Slow-Fast ===
        t0, t_end = ui["start_voice"]("seg_04_reverse_floyd")
        ui["set_status"]("3-Pointer Reversal & Floyd's Tortoise-Hare Cycle", "#C792EA")

        b_rev = make_range_box(cells, ("A", 6), ("E", 6), color="#C792EA")
        sync_step(
            8, "#C792EA", "Rev3", "nxt=curr->next; curr->next=prev; prev=curr;",
            "3-Pointer Iterative Reverse: O(N) Time, O(1) Extra Space",
            "3-Pointer Reversal flips every link in-place in 1 pass!",
            "Final prev becomes the new head: NULL <- [10] <- [20] <- [30]",
            "Avoid recursive reversal O(N) stack; use 3 pointers O(1)!",
            cells_specs=[(("C", 6), "O(N)", "#C792EA", "#231538", "#C792EA", 6.8), (("D", 6), "O(1)", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Transform(b_dll, b_rev)],
        )

        ui["wait_until"](t0 + 17.5)
        b_floyd = make_range_box(cells, ("A", 7), ("E", 8), color="#FF6B6B")
        sync_step(
            13, "#FF6B6B", "Floyd", "slow += 1; fast += 2; if (slow==fast) CYCLE!",
            "Cycle? fast catches slow | No cycle? fast==NULL -> slow=Mid!",
            "Floyd's Slow(+1) & Fast(+2): Cycle Detection + 1-Pass Middle!",
            "No visited Hash Set needed -> O(N) Time, O(1) Aux Space!",
            "When fast hits NULL, slow sits right at the middle node!",
            cells_specs=[(("B", 7), "slow +1 step, fast +2 steps", "#FF6B6B", "#3A151B", "#FF6B6B", 6.6), (("B", 8), "When fast==NULL -> slow at mid", "#FFD166", "#2A220A", "#FFD166", 6.5)],
            extra_anims=[Transform(b_dll, b_floyd)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Linked List Patterns Summary & Study QR", "#FFD166")

        ui["wait_until"](t0 + 17.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_doubly_circular_ll_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR LINKED LIST NOTES", font="Consolas", font_size=6.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Doubly, Circular & Floyd", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Doubly LL: prev/next & O(1) Del\n"
            "• Circular: tail->next == head\n"
            "• 3-Ptr In-Place List Reversal\n"
            "• Floyd Slow(+1)/Fast(+2) Algo",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/001_002_linked-list-structures/2",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_dll)),
            Transform(ui["right_hdr_lbl"], Text("Study Linked Lists C Code", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "04_dsa_doubly_circular_ll_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        DSADoublyCircularLLEnglish().render()
