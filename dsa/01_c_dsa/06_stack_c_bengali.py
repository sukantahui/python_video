"""Bengali C Language tutorial (4K): Stack Data Structure (push, pop, peek, Overflow & Underflow)."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import warnings
import av
import numpy as np
from manim import *
from digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_push",
    "seg_03_overflow",
    "seg_04_peek_pop",
    "seg_05_underflow",
    "seg_06_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.99),
        ("আজ আমরা C language-এ", 1.99, 3.81),
        ("Stack data structure এবং push, pop ও peek শিখবো।", 3.81, 8.35),
        ("Stack কাজ করে LIFO অর্থাৎ Last In, First Out নীতিতে—", 8.35, 12.83),
        ("যে উপাদানটি সবার শেষে ঢুকবে, সেটিই সবার আগে বেরোবে।", 12.83, 17.22),
        ("আমাদের 5-element array stack-এ শুরুতে top = -1 থাকে,", 17.22, 22.38),
        ("যা খালি অবস্থা বোঝায়।", 22.38, 24.456),
    ],
    "seg_02_push": [
        ("প্রথমে দেখুন push operation—নতুন মান ঢোকানো।", 0.00, 3.40),
        ("আগে চেক করা হয় top == MAX - 1 কি না।", 3.40, 7.15),
        ("যেহেতু top এখনো 4-এর কম,", 7.15, 9.61),
        ("তাই stack[++top] = val প্রথমে top বাড়িয়ে 0 করে,", 9.61, 14.60),
        ("তারপর 10 বসায়।", 14.60, 16.02),
        ("এভাবে 20, 30, 40 ও 50 বসলে top পৌঁছে যায় index 4-এ!", 16.02, 22.464),
    ],
    "seg_03_overflow": [
        ("এবার পূর্ণ Stack-এ আবার 60 push করতে গেলে কী হবে?", 0.00, 5.05),
        ("দেখুন, top এখন 4 যা MAX - 1-এর সমান!", 5.05, 9.27),
        ("তাই condition সত্য হয়ে Stack Overflow প্রিন্ট করে,", 9.27, 14.22),
        ("নতুন কোনো মান আর ঢুকতে পারে না।", 14.22, 16.824),
    ],
    "seg_04_peek_pop": [
        ("এবার দেখুন peek ও pop-এর পার্থক্য।", 0.00, 2.80),
        ("peek কেবল একদম উপরের মান 50 দেখে রিটার্ন করে,", 2.80, 6.45),
        ("কিন্তু top-কে বদলায় না—", 6.45, 8.42),
        ("ফলে 50 এখনো Stack-এ থাকে।", 8.42, 11.35),
        ("কিন্তু pop করলে stack[top--] প্রথমে 50 রিটার্ন করে,", 11.35, 15.14),
        ("তারপর top-কে 4 থেকে কমিয়ে 3 করে দেয়!", 15.14, 18.41),
        ("আরও একবার pop করলে 40 বেরিয়ে আসে।", 18.41, 21.360),
    ],
    "seg_05_underflow": [
        ("ধরুন একের পর এক সব উপাদান pop করে Stack খালি করা হলো,", 0.00, 4.81),
        ("অর্থাৎ top ফিরে এলো -1-এ।", 4.81, 8.20),
        ("এখন খালি Stack থেকে আবার pop করতে গেলে,", 8.20, 11.35),
        ("top == -1 শর্তে ধরা পড়ে যায় Stack Underflow", 11.35, 16.12),
        ("এবং function -1 রিটার্ন করে!", 16.12, 19.248),
    ],
    "seg_06_complexity": [
        ("তাহলে Stack-এ push, pop এবং peek—", 0.00, 3.20),
        ("তিনটি অপারেশনই loop ছাড়া সরাসরি top index ব্যবহার করে,", 3.20, 8.06),
        ("তাই সবগুলোর time complexity হলো মাত্র O(1)!", 8.06, 12.39),
        ("এটি Call Stack, Undo-Redo ও Expression Evaluation-এ কাজে লাগে।", 12.39, 19.93),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 19.93, 24.73),
        ("ধন্যবাদ!", 24.73, 25.968),
    ],
}

C_LINES: list[tuple[str, str]] = [
    ("#define MAX 5", "#C792EA"),
    ("int stack[MAX], top = -1;", "#FFD166"),
    ("void push(int val) {", "#82AAFF"),
    ("    if (top == MAX - 1) {", "#FF6B6B"),
    ('        printf("Stack Overflow!\\n");', "#F78C6C"),
    ("        return;", "#C792EA"),
    ("    }", "#FF6B6B"),
    ("    stack[++top] = val;", "#C3E88D"),
    ("}", "#82AAFF"),
    ("int pop() {", "#82AAFF"),
    ("    if (top == -1) {", "#FF6B6B"),
    ('        printf("Stack Underflow!\\n");', "#F78C6C"),
    ("        return -1;", "#C792EA"),
    ("    }", "#FF6B6B"),
    ("    return stack[top--];", "#4ECDC4"),
    ("}", "#82AAFF"),
    ("int peek() {", "#82AAFF"),
    ("    if (top == -1) return -1;", "#FF6B6B"),
    ("    return stack[top];", "#7CE0F7"),
    ("}", "#82AAFF"),
]

STACK_X = 2.02
SLOT_YS = [-0.46, -0.04, 0.38, 0.80, 1.22]


def make_stack_item(val: int, color: str = "#58C4DD") -> VGroup:
    """Build a crisp rounded block for a value stored inside stack[i]."""
    box = RoundedRectangle(
        width=1.42, height=0.36, corner_radius=0.07, fill_color="#132242", fill_opacity=0.96, stroke_color=color, stroke_width=2.0
    )
    txt = Text(str(val), font="Consolas", font_size=14.0, color="#FFFFFF", weight=BOLD).move_to(box.get_center())
    return VGroup(box, txt).set_z_index(5)


def make_top_pointer(idx: int, color: str = "#FFD166") -> VGroup:
    """Build the TOP pointer indicator pointing to stack slot idx (-1 to 4)."""
    y = -0.68 if idx < 0 else SLOT_YS[idx]
    pill = RoundedRectangle(
        width=1.08, height=0.26, corner_radius=0.06, fill_color="#111A30", fill_opacity=0.96, stroke_color=color, stroke_width=1.7
    ).move_to(np.array([3.68, y, 0.0]))
    txt = Text(f"top = {idx}", font="Consolas", font_size=10.0, color=color, weight=BOLD).move_to(pill.get_center())
    arr = Arrow(
        np.array([3.12, y, 0.0]),
        np.array([2.80, y, 0.0]),
        buff=0.02,
        color=color,
        stroke_width=2.4,
        max_tip_length_to_length_ratio=0.32,
    )
    return VGroup(pill, txt, arr).set_z_index(7)


class StackCBengali(Scene):
    """4K Bengali C-language tutorial covering Stack (push, pop, peek, Overflow & Underflow)."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "06_stack_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Stack in C (push, pop, peek)",
            "LIFO (Last In, First Out) — Array Implementation (MAX = 5)",
            "stack.c — Complete Array-Based Stack",
            "Live Stack Memory Bucket (top = -1)",
            "LIFO Rule: Last Element Pushed is Popped First!",
            "top = -1 (Empty)   |   Last Return: --",
            "All Stack operations (push, pop, peek) run in O(1) time!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel: 20-Line Indented C Code + Highlight Bar + Complexity Card ---
        code_mobs, code_ys = make_aligned_code_block(
            C_LINES,
            LEFT_X,
            1.90,
            row_step=0.178,
            font_size=9.2,
            left_pad=2.84,
            show_line_numbers=True,
        )

        code_hl = RoundedRectangle(
            width=5.82, height=0.17, corner_radius=0.04, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.1
        ).move_to(np.array([LEFT_X, code_ys[1], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.82, height=0.62, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([LEFT_X, -2.26, 0.0]))
        comp_txt = Text(
            "Time Complexity — push: O(1)  |  pop: O(1)  |  peek: O(1)\nSpace: O(MAX) array   |   Applications: Call Stack, Undo, Expr",
            font="Consolas",
            font_size=9.2,
            color="#C3E88D",
            line_spacing=1.20,
        ).move_to(comp_box.get_center())

        def hl_line(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.35,
            )

        # --- Right Panel: Vertical Stack Bucket + Slots + TOP Pointer + Info Box ---
        bucket_walls = VMobject(color="#4ECDC4", stroke_width=3.0)
        bucket_walls.set_points_as_corners([
            np.array([STACK_X - 0.80, 1.56, 0.0]),
            np.array([STACK_X - 0.80, -0.68, 0.0]),
            np.array([STACK_X + 0.80, -0.68, 0.0]),
            np.array([STACK_X + 0.80, 1.56, 0.0]),
        ]).set_z_index(4)

        idx_labels = VGroup()
        slot_guides = VGroup()
        for i, y in enumerate(SLOT_YS):
            lbl = Text(f"[{i}]", font="Consolas", font_size=10.5, color="#8D9EC4").move_to(np.array([0.88, y, 0.0]))
            guide = RoundedRectangle(
                width=1.42, height=0.36, corner_radius=0.07, fill_color="#0D1426", fill_opacity=0.6, stroke_color="#253358", stroke_width=1.0
            ).move_to(np.array([STACK_X, y, 0.0])).set_z_index(2)
            idx_labels.add(lbl)
            slot_guides.add(guide)

        top_ptr = make_top_pointer(-1, "#FFD166")

        info_card = RoundedRectangle(
            width=2.28, height=1.34, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.95, stroke_color="#3D4C7A", stroke_width=1.5
        ).move_to(np.array([5.42, 0.24, 0.0]))
        info_title = Text("LIFO Principle", font="Consolas", font_size=11.0, color="#7CE0F7", weight=BOLD).move_to(np.array([5.42, 0.72, 0.0]))
        info_sub = Text("Last In, First Out", font_size=10.2, color="#D2D8EE").move_to(np.array([5.42, 0.48, 0.0]))
        ret_lbl = Text("Returned: --", font="Consolas", font_size=11.2, color="#FFD166", weight=BOLD).move_to(np.array([5.42, 0.08, 0.0]))
        info_apps = Text("Call Stack | Undo/Redo", font="Consolas", font_size=8.8, color="#8D9EC4").move_to(np.array([5.42, -0.24, 0.0]))
        info_grp = VGroup(info_card, info_title, info_sub, ret_lbl, info_apps)

        stack_items: list[VGroup] = []

        def set_returned(txt: str, col: str = "#FFD166") -> None:
            self.play(Transform(ret_lbl, Text(txt, font="Consolas", font_size=11.2, color=col, weight=BOLD).move_to(ret_lbl.get_center())), run_time=0.3)

        def push_val(val: int, col: str = "#58C4DD", fast: bool = False) -> None:
            idx = len(stack_items)
            item = make_stack_item(val, color=col).move_to(np.array([STACK_X, 1.82, 0.0]))
            stack_items.append(item)
            self.play(FadeIn(item, scale=0.8), run_time=0.25 if fast else 0.4)
            self.play(
                item.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0.0])),
                Transform(top_ptr, make_top_pointer(idx, "#C3E88D")),
                run_time=0.45 if fast else 0.75,
            )

        def pop_val(fast: bool = False) -> int:
            idx = len(stack_items) - 1
            item = stack_items.pop()
            self.play(
                item.animate.move_to(np.array([5.42, 1.38, 0.0])),
                Transform(top_ptr, make_top_pointer(idx - 1, "#4ECDC4" if idx > 0 else "#FFD166")),
                run_time=0.45 if fast else 0.75,
            )
            self.play(FadeOut(item, shift=UP * 0.15), run_time=0.25 if fast else 0.35)
            self.remove(item)
            return idx

        # === SEGMENT 1: Intro (LIFO Concept & top = -1) ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.1,
        )
        self.play(
            Create(bucket_walls),
            FadeIn(slot_guides),
            FadeIn(idx_labels),
            FadeIn(top_ptr),
            FadeIn(info_grp),
            Create(code_hl),
            run_time=1.2,
        )
        ui["wait_until"](t0 + 17.0)
        self.play(Indicate(top_ptr, color="#FFD166"), run_time=1.0)
        ui["wait_until"](t_end)

        # === SEGMENT 2: push(10, 20, 30, 40, 50) ===
        t0, t_end = ui["start_voice"]("seg_02_push")
        ui["set_status"]("Operation 1: push(val) — Add Elements to Top (O(1))", color="#C3E88D")
        hl_line(3, "#FFD166")
        ui["wait_until"](t0 + 9.2)
        hl_line(7, "#C3E88D")
        push_val(10, "#C3E88D", fast=False)
        ui["set_mode_vars"]("push(10): ++top (0) -> stack[0] = 10", "#C3E88D", "top = 0   |   Count: 1 / 5")
        ui["set_trace"]("Pre-increment ++top moves from -1 to 0, then stores 10!", color="#C3E88D")

        ui["wait_until"](t0 + 15.6)
        for val, col in ((20, "#7CE0F7"), (30, "#58C4DD"), (40, "#4ECDC4"), (50, "#FFD166")):
            push_val(val, col, fast=True)
        ui["set_mode_vars"]("Pushed 20, 30, 40, 50  ->  top = 4 (Stack FULL!)", "#FFD166", "top = 4 (MAX - 1)   |   Count: 5 / 5")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Stack Overflow (try push(60)) ===
        t0, t_end = ui["start_voice"]("seg_03_overflow")
        ui["set_status"]("Edge Case 1: Stack Overflow (top == MAX - 1)", color="#FF6B6B")
        hl_line(3, "#FF6B6B")
        bad_item = make_stack_item(60, "#FF6B6B").move_to(np.array([STACK_X, 1.82, 0.0]))
        ov_tag = Text("OVERFLOW! top == 4", font="Consolas", font_size=11.0, color="#FF6B6B", weight=BOLD).move_to(np.array([5.42, 1.48, 0.0]))
        self.play(FadeIn(bad_item), FadeIn(ov_tag), run_time=0.7)

        ui["wait_until"](t0 + 9.0)
        hl_line(4, "#FF6B6B")
        self.play(Indicate(top_ptr, color="#FF6B6B"), bad_item.animate.shift(UP * 0.14).set_opacity(0.35), run_time=0.9)
        ui["set_mode_vars"]("top == MAX - 1 (4 == 4)  ->  Stack Overflow! push(60) rejected!", "#FF6B6B", "top = 4 (FULL)   |   60 Blocked!")
        ui["set_trace"]("Always check top == MAX - 1 before pushing to avoid overflow!", color="#FF6B6B")
        self.play(FadeOut(bad_item), FadeOut(ov_tag), run_time=0.45)
        self.remove(bad_item, ov_tag)
        ui["wait_until"](t_end)

        # === SEGMENT 4: peek() vs pop() ===
        t0, t_end = ui["start_voice"]("seg_04_peek_pop")
        ui["set_status"]("Operations 2 & 3: peek() Reads Top vs pop() Removes Top", color="#7CE0F7")
        hl_line(18, "#7CE0F7")
        peek_ring = SurroundingRectangle(stack_items[-1], color="#7CE0F7", buff=0.06, corner_radius=0.08)
        self.play(Create(peek_ring), run_time=0.55)
        set_returned("Peeked: 50", "#7CE0F7")
        ui["set_mode_vars"]("peek() returns stack[4] = 50 WITHOUT changing top!", "#7CE0F7", "top = 4 (unchanged)   |   Returned: 50")
        ui["set_trace"]("peek() only reads top element; stack size stays 5!", color="#7CE0F7")

        ui["wait_until"](t0 + 11.1)
        self.play(FadeOut(peek_ring), run_time=0.25)
        self.remove(peek_ring)
        hl_line(14, "#4ECDC4")
        pop_val(fast=False)
        set_returned("Popped: 50", "#4ECDC4")
        ui["set_mode_vars"]("pop() returns 50, then top-- decrements 4 -> 3!", "#4ECDC4", "top = 3   |   Popped: 50")
        ui["set_trace"]("pop() uses stack[top--]: reads value first, then decrements top!", color="#4ECDC4")

        ui["wait_until"](t0 + 18.1)
        pop_val(fast=False)
        set_returned("Popped: 40", "#4ECDC4")
        ui["set_mode_vars"]("Second pop() returns 40, top decrements 3 -> 2!", "#4ECDC4", "top = 2   |   Popped: 40")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Drain & Stack Underflow ===
        t0, t_end = ui["start_voice"]("seg_05_underflow")
        ui["set_status"]("Edge Case 2: Stack Underflow (top == -1)", color="#FFB86C")
        for val in (30, 20, 10):
            pop_val(fast=True)
            set_returned(f"Popped: {val}", "#FFB86C")
        hl_line(10, "#FF6B6B")
        ui["set_mode_vars"]("All items popped -> Stack is EMPTY (top = -1)", "#FFB86C", "top = -1 (EMPTY)   |   Count: 0 / 5")

        ui["wait_until"](t0 + 11.2)
        hl_line(11, "#FF6B6B")
        uf_tag = Text("UNDERFLOW! top == -1", font="Consolas", font_size=10.6, color="#FF6B6B", weight=BOLD).move_to(np.array([5.42, 1.48, 0.0]))
        self.play(FadeIn(uf_tag), Indicate(top_ptr, color="#FF6B6B"), run_time=0.85)
        set_returned("Return: -1", "#FF6B6B")
        ui["set_mode_vars"]("top == -1  ->  Stack Underflow! Returns -1 safely", "#FF6B6B", "top = -1 (UNDERFLOW)   |   Return: -1")
        ui["set_trace"]("Always check top == -1 before pop() or peek() to guard Underflow!", color="#FF6B6B")
        self.play(FadeOut(uf_tag), run_time=0.4)
        self.remove(uf_tag)
        ui["wait_until"](t_end)

        # === SEGMENT 6: Complexity & Outro ===
        t0, t_end = ui["start_voice"]("seg_06_complexity")
        ui["set_status"]("Summary: push, pop, peek = O(1) Time | LIFO Memory", color=GREEN_C)
        ui["set_mode_vars"]("No loops needed -> push(), pop(), peek() all take O(1)!", GREEN_C, "Space: O(MAX)   |   Call Stack, Undo-Redo, Infix-Postfix")
        ui["set_trace"]("Learn more at www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 19.5)
        self.play(
            Circumscribe(comp_box, color=GREEN_C),
            Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(ui["trace_box"], color=GREEN_C),
            run_time=1.3,
        )
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "06_stack_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        StackCBengali().render()
