"""Bengali C Language tutorial (4K): Singly Linked List — Memory Model, InsertFront, InsertEnd, Delete & 3-Pointer Reversal."""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import warnings
import av
import numpy as np
from manim import *
from digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_insert_front",
    "seg_03_insert_end",
    "seg_04_delete",
    "seg_05_reverse",
    "seg_06_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.13),
        ("আজ আমরা C language-এ Singly Linked List শিখবো।", 2.13, 5.95),
        ("Array-তে memory পাশাপাশি থাকে,", 5.95, 8.37),
        ("তাই মাঝখানে insert বা delete করতে অনেক element সরাতে হয়।", 8.37, 12.62),
        ("কিন্তু Linked List-এ প্রতিটি Node heap memory-তে", 12.62, 17.66),
        ("আলাদা জায়গায় থাকে এবং দুটি অংশ নিয়ে গঠিত:", 17.66, 20.47),
        ("data ও পরের Node-এর address বা next pointer।", 20.47, 23.63),
        ("সবার প্রথম Node-টিকে ধরে রাখে head pointer,", 23.63, 27.12),
        ("আর শেষ Node-এর next থাকে NULL।", 27.12, 29.976),
    ],
    "seg_02_insert_front": [
        ("প্রথমে দেখুন insertFront operation—যেমন শুরুতে 10 যোগ করা।", 0.00, 5.06),
        ("প্রথমে malloc দিয়ে Node n তৈরি করে data-তে 10 রাখা হয়।", 5.06, 9.74),
        ("তারপর n-এর next-এ বর্তমান head-এর address বসানো হয়,", 9.74, 13.56),
        ("এবং শেষে head pointer-টিকে n-এ নিয়ে আসা হয়।", 13.56, 17.20),
        ("কোনো loop না লাগায় insertFront-এর complexity মাত্র O(1)!", 17.20, 22.680),
    ],
    "seg_03_insert_end": [
        ("এবার দেখুন insertEnd—যেমন শেষে 40 যোগ করা।", 0.00, 4.71),
        ("নতুন Node n তৈরি করে তার next অংশে NULL রাখা হয়।", 4.71, 8.77),
        ("এরপর temporary pointer t দিয়ে", 8.77, 11.66),
        ("head থেকে এগিয়ে শেষ Node পর্যন্ত যেতে হয়,", 11.66, 14.68),
        ("যতক্ষণ না t-এর next হয় NULL।", 14.68, 17.76),
        ("শেষ Node-এ পৌঁছে t->next-কে নতুন Node n-এর সাথে", 17.76, 21.96),
        ("যুক্ত করে দিলেই কাজ শেষ!", 21.96, 24.240),
    ],
    "seg_04_delete": [
        ("এবার মাঝখান থেকে Node 20 delete করার নিয়ম দেখুন।", 0.00, 4.57),
        ("এখানে pointer p দিয়ে head থেকে এগিয়ে", 4.57, 6.69),
        ("ঠিক আগের Node 10-এ থামতে হয়।", 6.69, 10.29),
        ("এরপর del pointer-এ 20-কে ধরে,", 10.29, 12.94),
        ("10-এর next-কে সরাসরি পরের Node 30-এর সাথে জুড়ে দেওয়া হয়।", 12.94, 17.17),
        ("সবশেষে free ফাংশন দিয়ে Node 20-এর memory মুক্ত করা হয়!", 17.17, 21.936),
    ],
    "seg_05_reverse": [
        ("এবার সবচেয়ে জনপ্রিয় ইন্টারভিউ প্রশ্ন—", 0.00, 2.50),
        ("3-Pointer পদ্ধতিতে Linked List Reverse করা।", 2.50, 5.54),
        ("তিনটি pointer লাগে: prev=NULL, curr=head আর next।", 5.54, 11.60),
        ("প্রথম কাজ হলো next-এ পরের Node বাঁচিয়ে রাখা,", 11.60, 15.58),
        ("তারপর curr-এর next ঘুরিয়ে prev-এর দিকে দেওয়া,", 15.58, 18.86),
        ("এবং prev ও curr-কে এক ধাপ এগিয়ে নেওয়া।", 18.86, 21.62),
        ("এভাবে curr যখন NULL হয়, prev থাকে নতুন প্রথম Node 40-তে—", 21.62, 26.44),
        ("তাই head = prev করলেই পুরো list উল্টে যায়!", 26.44, 30.048),
    ],
    "seg_06_complexity": [
        ("তাহলে Linked List-এ শুরুতে insert হয় O(1) সময়ে,", 0.00, 4.56),
        ("আর শেষে insert, delete ও reverse করতে সময় লাগে O(n)", 4.56, 9.96),
        ("এবং extra space মাত্র O(1)!", 9.96, 12.70),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 12.70, 18.59),
        ("ধন্যবাদ!", 18.59, 19.872),
    ],
}

C_LINES: list[tuple[str, str]] = [
    ("typedef struct Node { int data; struct Node* next; } Node;", "#7CE0F7"),
    ("Node* head = NULL;", "#FFD166"),
    ("void insertFront(int val) {", "#82AAFF"),
    ("    Node* n = malloc(sizeof(Node));", "#E2E8F0"),
    ("    n->data = val; n->next = head;", "#C3E88D"),
    ("    head = n;", "#4ECDC4"),
    ("}", "#82AAFF"),
    ("void insertEnd(int val) {", "#82AAFF"),
    ("    Node* n = malloc(sizeof(Node));", "#E2E8F0"),
    ("    n->data = val; n->next = NULL;", "#E2E8F0"),
    ("    Node* t = head;", "#FFD166"),
    ("    while (t->next != NULL) t = t->next;", "#C792EA"),
    ("    t->next = n;", "#C3E88D"),
    ("}", "#82AAFF"),
    ("void deleteNode(int key) {", "#82AAFF"),
    ("    Node* p = head;", "#FFD166"),
    ("    while (p->next->data != key) p = p->next;", "#C792EA"),
    ("    Node* del = p->next; p->next = del->next;", "#FF6B6B"),
    ("    free(del);", "#F78C6C"),
    ("}", "#82AAFF"),
    ("void reverseList() {", "#82AAFF"),
    ("    Node *prev = NULL, *curr = head, *next = NULL;", "#4ECDC4"),
    ("    while (curr != NULL) {", "#C792EA"),
    ("        next = curr->next; curr->next = prev;", "#FFD166"),
    ("        prev = curr; curr = next;", "#C3E88D"),
    ("    }", "#C792EA"),
    ("    head = prev;", "#4ECDC4"),
    ("}", "#82AAFF"),
]

SLOT_XS = [0.85, 2.23, 3.61, 4.99]
ROW_Y = 0.34
NULL_RIGHT_X = 6.18
REV_NULL_LEFT_X = 0.72
REV_SLOT_XS = [2.08, 3.46, 4.84]
REV_NULL_RIGHT_X = 6.10


def make_ll_node(val: int, addr: str, pos: np.ndarray, color: str = "#58C4DD") -> VGroup:
    """Create a 2-compartment [data | next] C Node box with heap address tag below."""
    outer = RoundedRectangle(
        width=1.02, height=0.50, corner_radius=0.07, fill_color="#111D38", fill_opacity=0.96, stroke_color=color, stroke_width=2.0
    ).move_to(pos)
    div = Line(pos + np.array([0.08, 0.25, 0]), pos + np.array([0.08, -0.25, 0]), color=color, stroke_width=1.5)
    val_txt = Text(str(val), font="Consolas", font_size=14.0, color="#FFFFFF", weight=BOLD).move_to(pos + np.array([-0.21, 0.0, 0]))
    dot = Dot(pos + np.array([0.30, 0.0, 0]), radius=0.055, color=color)
    addr_txt = Text(addr, font="Consolas", font_size=8.6, color="#8D9EC4").move_to(pos + np.array([0.0, -0.37, 0]))
    return VGroup(outer, div, val_txt, dot, addr_txt).set_z_index(5)


def make_null_pill(pos: np.ndarray, color: str = "#8D9EC4") -> VGroup:
    """Build a crisp NULL terminator pill."""
    bg = RoundedRectangle(
        width=0.66, height=0.36, corner_radius=0.07, fill_color="#171E34", fill_opacity=0.95, stroke_color=color, stroke_width=1.6
    ).move_to(pos)
    txt = Text("NULL", font="Consolas", font_size=10.5, color=color, weight=BOLD).move_to(pos)
    return VGroup(bg, txt).set_z_index(5)


def make_link_arrow(src_node_pos: np.ndarray, dst_pos: np.ndarray, is_null_dst: bool = False, color: str = "#7CE0F7", reversed_dir: bool = False) -> Arrow:
    """Connect a node's next-dot (or left side when reversed) cleanly to neighbor."""
    if not reversed_dir:
        start = src_node_pos + np.array([0.36, 0.0, 0])
        end = dst_pos + np.array([-0.35 if is_null_dst else -0.52, 0.0, 0])
    else:
        start = src_node_pos + np.array([-0.52, 0.0, 0])
        end = dst_pos + np.array([0.35 if is_null_dst else 0.52, 0.0, 0])
    return Arrow(start, end, buff=0.02, color=color, stroke_width=2.5, max_tip_length_to_length_ratio=0.26).set_z_index(4)


def make_ptr_tag(name: str, target_pos: np.ndarray, color: str = "#FFD166", above: bool = True, y_off: float = 0.72) -> VGroup:
    """Create a labeled pointer badge with an arrow pointing cleanly to target_pos without hitting address tags."""
    sign = 1.0 if above else -1.0
    pill_pos = target_pos + np.array([0.0, sign * y_off, 0])
    w = max(len(name) * 0.11 + 0.34, 0.64)
    bg = RoundedRectangle(
        width=w, height=0.28, corner_radius=0.06, fill_color="#111A30", fill_opacity=0.96, stroke_color=color, stroke_width=1.6
    ).move_to(pill_pos)
    txt = Text(name, font="Consolas", font_size=10.2, color=color, weight=BOLD).move_to(pill_pos)
    a_start = pill_pos + np.array([0.0, -sign * 0.15, 0])
    end_off = 0.27 if above else -0.47
    a_end = target_pos + np.array([0.0, end_off, 0])
    arr = Arrow(a_start, a_end, buff=0.02, color=color, stroke_width=2.2, max_tip_length_to_length_ratio=0.28)
    return VGroup(bg, txt, arr).set_z_index(8)


class SinglyLinkedListCBengali(Scene):
    """4K Bengali C-language tutorial covering Singly Linked List operations and 3-pointer reversal."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "singly_linked_list_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Singly Linked List in C",
            "Dynamic Heap Nodes, Insert, Delete & 3-Pointer Reversal",
            "singly_linked_list.c — Complete C Implementation",
            "Array vs Linked List — Heap Memory & Pointers",
            "Singly Linked List: Non-Contiguous Nodes [data | next]",
            "head -> [20] -> [30] -> NULL",
            "Each Node holds data + address of next Node (last->next = NULL)",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel: 28-Line C Code + Highlight Bar + Complexity Card ---
        code_mobs = VGroup()
        code_ys: list[float] = []
        for idx, (ln, col) in enumerate(C_LINES):
            y = 1.98 - idx * 0.143
            code_ys.append(y)
            t = Text(ln, font="Consolas", font_size=8.0, color=col)
            t.move_to(np.array([LEFT_X - 2.86 + t.width / 2.0, y, 0.0]))
            code_mobs.add(t)

        code_hl = RoundedRectangle(
            width=5.92, height=0.145, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "insertFront: O(1)   |   insertEnd / delete / reverse: O(n)\nAuxiliary Space: O(1) extra pointers   |   Heap malloc/free",
            font="Consolas",
            font_size=9.1,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl_line(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.35,
            )

        def set_right_hdr(text: str, col: str = "#9FB3E8") -> None:
            self.play(
                Transform(
                    ui["right_hdr_lbl"],
                    Text(text, font_size=14, color=col, weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2),
                ),
                run_time=0.4,
            )

        # === SEGMENT 1: Intro (Array vs Linked List + Node Structure) ===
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

        # Array comparison banner (top of right panel, fades out before insertFront)
        arr_lbl = Text("Array (Contiguous): [10][20][30] -> Insert needs O(n) shift!", font="Consolas", font_size=10.2, color="#FF6B6B").move_to(
            np.array([RIGHT_X, 1.72, 0.0])
        )
        arr_cells = VGroup(*[
            VGroup(
                RoundedRectangle(width=0.66, height=0.36, corner_radius=0.05, fill_color="#2A121C", fill_opacity=0.9, stroke_color="#FF6B6B", stroke_width=1.4).move_to(np.array([2.25 + i * 0.68, 1.24, 0])),
                Text(str(v), font="Consolas", font_size=11, color="#FFD2D2", weight=BOLD).move_to(np.array([2.25 + i * 0.68, 1.24, 0])),
                Text(f"{1000 + i*4}", font="Consolas", font_size=8, color="#8D9EC4").move_to(np.array([2.25 + i * 0.68, 0.96, 0])),
            )
            for i, v in enumerate((10, 20, 30))
        ])
        self.play(FadeIn(arr_lbl), FadeIn(arr_cells), Create(code_hl), run_time=0.8)

        ui["wait_until"](t0 + 12.2)
        hl_line(0, "#7CE0F7")
        # Build initial 2-node list [20] -> [30] -> NULL
        p20 = np.array([SLOT_XS[1], ROW_Y, 0.0])
        p30 = np.array([SLOT_XS[2], ROW_Y, 0.0])
        p_null = np.array([SLOT_XS[3], ROW_Y, 0.0])
        n20 = make_ll_node(20, "0x204", p20, "#58C4DD")
        n30 = make_ll_node(30, "0x308", p30, "#58C4DD")
        null_box = make_null_pill(p_null)
        e_20_30 = make_link_arrow(p20, p30)
        e_30_null = make_link_arrow(p30, p_null, is_null_dst=True)
        head_ptr = make_ptr_tag("head", p20, "#FFD166", above=True, y_off=0.68)

        self.play(FadeOut(VGroup(arr_lbl, arr_cells)), FadeIn(n20), FadeIn(n30), FadeIn(null_box), run_time=0.9)
        self.play(Create(e_20_30), Create(e_30_null), FadeIn(head_ptr), run_time=0.9)
        ui["wait_until"](t_end)

        # === SEGMENT 2: insertFront(10) ===
        t0, t_end = ui["start_voice"]("seg_02_insert_front")
        ui["set_status"]("Operation 1: insertFront(10) — Constant O(1) Time", color="#C3E88D")
        set_right_hdr("insertFront(10) — Heap Node + Head Update", "#C3E88D")
        hl_line(2, "#C3E88D")

        p10_tmp = np.array([SLOT_XS[0], 1.24, 0.0])
        p10_final = np.array([SLOT_XS[0], ROW_Y, 0.0])
        n10 = make_ll_node(10, "0x100", p10_tmp, "#C3E88D")
        n_ptr = make_ptr_tag("n", p10_tmp, "#C3E88D", above=True, y_off=0.58)
        hl_line(3, "#E2E8F0")
        self.play(FadeIn(n10, scale=0.75), FadeIn(n_ptr), run_time=0.85)
        ui["set_mode_vars"]("1. malloc allocates Node n (data = 10 at 0x100)", "#C3E88D", "n = 0x100   |   head = 0x204")

        ui["wait_until"](t0 + 9.4)
        hl_line(4, "#C3E88D")
        e_10_20 = Arrow(p10_tmp + np.array([0.36, 0, 0]), p20 + np.array([-0.42, 0.22, 0]), buff=0.02, color="#C3E88D", stroke_width=2.6).set_z_index(4)
        self.play(Create(e_10_20), run_time=0.7)
        ui["set_mode_vars"]("2. n->next = head  (links 10 -> 20)", "#C3E88D", "0x100->next = 0x204")

        ui["wait_until"](t0 + 13.4)
        hl_line(5, "#4ECDC4")
        self.play(FadeOut(e_10_20), FadeOut(n_ptr), n10.animate.move_to(p10_final + np.array([0.0, -0.06, 0])), run_time=0.65)
        self.remove(e_10_20, n_ptr)
        # Re-snap n10 cleanly to ROW_Y and move head_ptr to p10_final
        e_10_20 = make_link_arrow(p10_final, p20, color="#7CE0F7")
        self.play(
            Transform(n10, make_ll_node(10, "0x100", p10_final, "#58C4DD")),
            Create(e_10_20),
            Transform(head_ptr, make_ptr_tag("head", p10_final, "#FFD166", above=True, y_off=0.68)),
            run_time=0.85,
        )
        ui["set_mode_vars"]("3. head = n  ->  List: [10] -> [20] -> [30] -> NULL (O(1)!)", "#4ECDC4", "head -> [10] -> [20] -> [30] -> NULL")
        ui["set_trace"]("insertFront updates only 2 pointers — O(1) without any loop!", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: insertEnd(40) ===
        t0, t_end = ui["start_voice"]("seg_03_insert_end")
        ui["set_status"]("Operation 2: insertEnd(40) — Traverse to Tail O(n)", color="#FFD166")
        set_right_hdr("insertEnd(40) — Traverse t -> NULL, Link Tail", "#FFD166")
        ui["set_trace"]("insertEnd traverses t from head until t->next == NULL", color="#FFD166")
        hl_line(8, "#E2E8F0")

        p40_tmp = np.array([SLOT_XS[3], 1.24, 0.0])
        p40_final = np.array([SLOT_XS[3], ROW_Y, 0.0])
        p_null_end = np.array([NULL_RIGHT_X, ROW_Y, 0.0])
        n40 = make_ll_node(40, "0x412", p40_tmp, "#FFD166")
        n_ptr = make_ptr_tag("n", p40_tmp, "#FFD166", above=True, y_off=0.58)
        self.play(FadeIn(n40, scale=0.75), FadeIn(n_ptr), run_time=0.85)
        ui["set_mode_vars"]("1. malloc Node n (40) with n->next = NULL", "#FFD166", "n = 0x412 (n->next = NULL)")

        ui["wait_until"](t0 + 8.6)
        hl_line(10, "#FFD166")
        t_ptr = make_ptr_tag("t", p10_final, "#4ECDC4", above=False, y_off=0.88)
        self.play(FadeIn(t_ptr), run_time=0.5)
        hl_line(11, "#C792EA")
        self.play(Transform(t_ptr, make_ptr_tag("t", p20, "#4ECDC4", above=False, y_off=0.88)), run_time=0.65)
        self.play(Transform(t_ptr, make_ptr_tag("t", p30, "#4ECDC4", above=False, y_off=0.88)), run_time=0.65)
        ui["set_mode_vars"]("2. Traverse t from head until t->next == NULL (at Node 30)", "#C792EA", "t = 0x308 (t->next == NULL!)")

        ui["wait_until"](t0 + 17.6)
        hl_line(12, "#C3E88D")
        self.play(FadeOut(e_30_null), FadeOut(n_ptr), null_box.animate.move_to(p_null_end), run_time=0.55)
        self.remove(e_30_null, n_ptr)
        e_30_40 = make_link_arrow(p30, p40_final, color="#7CE0F7")
        e_40_null = make_link_arrow(p40_final, p_null_end, is_null_dst=True, color="#7CE0F7")
        self.play(
            Transform(n40, make_ll_node(40, "0x412", p40_final, "#58C4DD")),
            Create(e_30_40),
            Create(e_40_null),
            run_time=0.85,
        )
        self.play(FadeOut(t_ptr), run_time=0.35)
        self.remove(t_ptr)
        ui["set_mode_vars"]("3. t->next = n  ->  [10] -> [20] -> [30] -> [40] -> NULL", "#C3E88D", "head -> [10] -> [20] -> [30] -> [40] -> NULL")
        ui["set_trace"]("insertEnd traverses n nodes to reach tail -> O(n) time!", color="#FFD166")
        ui["wait_until"](t_end)

        # === SEGMENT 4: deleteNode(20) ===
        t0, t_end = ui["start_voice"]("seg_04_delete")
        ui["set_status"]("Operation 3: deleteNode(20) — Bypass & free(del)", color="#FF6B6B")
        set_right_hdr("deleteNode(20) — Find Predecessor p, Bypass & Free", "#FF6B6B")
        ui["set_trace"]("Stop p right before key 20, re-link 10 -> 30, then free(20)", color="#FF6B6B")
        hl_line(15, "#FFD166")

        p_ptr = make_ptr_tag("p", p10_final, "#FFD166", above=False, y_off=0.88)
        self.play(FadeIn(p_ptr), run_time=0.5)
        hl_line(16, "#C792EA")
        ui["set_mode_vars"]("1. Stop p right BEFORE key 20  (p at Node 10)", "#FFD166", "p->next->data == 20  ->  stop at p = 10")

        ui["wait_until"](t0 + 10.1)
        hl_line(17, "#FF6B6B")
        del_ptr = make_ptr_tag("del", p20, "#FF6B6B", above=True, y_off=0.68)
        self.play(
            FadeIn(del_ptr),
            Transform(n20, make_ll_node(20, "0x204", p20, "#FF6B6B")),
            run_time=0.7,
        )
        bypass = CurvedArrow(
            p10_final + np.array([0.36, -0.06, 0]),
            p30 + np.array([-0.52, -0.18, 0]),
            angle=1.45,
            color="#4ECDC4",
            stroke_width=2.8,
        ).set_z_index(6)
        self.play(FadeOut(e_10_20), Create(bypass), run_time=0.75)
        self.remove(e_10_20)
        ui["set_mode_vars"]("2. del = p->next (20);   p->next = del->next (10 -> 30)", "#4ECDC4", "Bypassed Node 20: 0x100->next = 0x308")

        ui["wait_until"](t0 + 17.0)
        hl_line(18, "#F78C6C")
        self.play(FadeOut(VGroup(n20, del_ptr, e_20_30)), run_time=0.6)
        self.remove(n20, del_ptr, e_20_30)
        # Slide 30, 40, NULL cleanly into REV_SLOT_XS + REV_NULL_RIGHT_X? Or keep neatly centered!
        # Let's slide 10, 30, 40 into REV_SLOT_XS (`[2.08, 3.46, 4.84]`) & NULL at `6.10`, and prep NULL on left for reverse!
        p10_r, p30_r, p40_r = [np.array([x, ROW_Y, 0.0]) for x in REV_SLOT_XS]
        p_null_r = np.array([REV_NULL_RIGHT_X, ROW_Y, 0.0])
        self.play(FadeOut(bypass), FadeOut(e_30_40), FadeOut(e_40_null), FadeOut(p_ptr), run_time=0.3)
        self.remove(bypass, e_30_40, e_40_null, p_ptr)
        self.play(
            Transform(n10, make_ll_node(10, "0x100", p10_r, "#58C4DD")),
            Transform(n30, make_ll_node(30, "0x308", p30_r, "#58C4DD")),
            Transform(n40, make_ll_node(40, "0x412", p40_r, "#58C4DD")),
            null_box.animate.move_to(p_null_r),
            Transform(head_ptr, make_ptr_tag("head", p10_r, "#FFD166", above=True, y_off=0.68)),
            run_time=0.7,
        )
        e_10_30 = make_link_arrow(p10_r, p30_r)
        e_30_40 = make_link_arrow(p30_r, p40_r)
        e_40_null = make_link_arrow(p40_r, p_null_r, is_null_dst=True)
        self.play(Create(e_10_30), Create(e_30_40), Create(e_40_null), run_time=0.45)
        ui["set_mode_vars"]("3. free(del) frees 0x204  ->  [10] -> [30] -> [40] -> NULL", "#C3E88D", "head -> [10] -> [30] -> [40] -> NULL")
        ui["set_trace"]("Always save del pointer & bypass before calling free(del)!", color="#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 5: 3-Pointer Reversal (prev, curr, next) ===
        t0, t_end = ui["start_voice"]("seg_05_reverse")
        ui["set_status"]("Operation 4: reverseList() — Iterative 3-Pointer Flip", color="#4ECDC4")
        set_right_hdr("reverseList() — 3 Pointers (prev, curr, next)", "#4ECDC4")
        ui["set_trace"]("Save next = curr->next first, then flip curr->next = prev!", color="#4ECDC4")
        hl_line(21, "#4ECDC4")

        p_null_l = np.array([REV_NULL_LEFT_X, ROW_Y, 0.0])
        null_left = make_null_pill(p_null_l)
        prev_ptr = make_ptr_tag("prev", p_null_l, "#4ECDC4", above=False, y_off=0.88)
        curr_ptr = make_ptr_tag("curr", p10_r, "#FFD166", above=False, y_off=0.88)
        next_ptr = make_ptr_tag("next", p30_r, "#7CE0F7", above=False, y_off=0.88)
        self.play(FadeIn(null_left), FadeIn(prev_ptr), FadeIn(curr_ptr), run_time=0.75)
        ui["set_mode_vars"]("Init: prev = NULL,  curr = head (10),  next = NULL", "#4ECDC4", "prev=NULL  curr=10  next=NULL")

        # Iteration 1: curr = 10 -> link flips to NULL
        ui["wait_until"](t0 + 11.4)
        hl_line(23, "#FFD166")
        self.play(FadeIn(next_ptr), run_time=0.4)
        self.play(FadeOut(e_10_30), run_time=0.25)
        self.remove(e_10_30)
        e_10_null_rev = make_link_arrow(p10_r, p_null_l, is_null_dst=True, color="#C3E88D", reversed_dir=True)
        self.play(Create(e_10_null_rev), run_time=0.55)
        hl_line(24, "#C3E88D")
        self.play(
            Transform(prev_ptr, make_ptr_tag("prev", p10_r, "#4ECDC4", above=False, y_off=0.88)),
            Transform(curr_ptr, make_ptr_tag("curr", p30_r, "#FFD166", above=False, y_off=0.88)),
            run_time=0.6,
        )
        ui["set_mode_vars"]("Step 1: next=30, 10->next=NULL, prev=10, curr=30", "#FFD166", "NULL <- [10]   [30] -> [40] -> NULL")

        # Iteration 2: curr = 30 -> link flips to 10
        hl_line(23, "#FFD166")
        self.play(Transform(next_ptr, make_ptr_tag("next", p40_r, "#7CE0F7", above=False, y_off=0.88)), run_time=0.4)
        self.play(FadeOut(e_30_40), run_time=0.25)
        self.remove(e_30_40)
        e_30_10_rev = make_link_arrow(p30_r, p10_r, color="#C3E88D", reversed_dir=True)
        self.play(Create(e_30_10_rev), run_time=0.55)
        hl_line(24, "#C3E88D")
        self.play(
            Transform(prev_ptr, make_ptr_tag("prev", p30_r, "#4ECDC4", above=False, y_off=0.88)),
            Transform(curr_ptr, make_ptr_tag("curr", p40_r, "#FFD166", above=False, y_off=0.88)),
            run_time=0.6,
        )
        ui["set_mode_vars"]("Step 2: next=40, 30->next=10, prev=30, curr=40", "#FFD166", "NULL <- [10] <- [30]   [40] -> NULL")

        # Iteration 3: curr = 40 -> link flips to 30, curr becomes NULL
        hl_line(23, "#FFD166")
        self.play(Transform(next_ptr, make_ptr_tag("next", p_null_r, "#7CE0F7", above=False, y_off=0.88)), run_time=0.4)
        self.play(FadeOut(e_40_null), run_time=0.25)
        self.remove(e_40_null)
        e_40_30_rev = make_link_arrow(p40_r, p30_r, color="#C3E88D", reversed_dir=True)
        self.play(Create(e_40_30_rev), run_time=0.55)
        hl_line(24, "#C3E88D")
        self.play(
            Transform(prev_ptr, make_ptr_tag("prev", p40_r, "#4ECDC4", above=False, y_off=0.88)),
            Transform(curr_ptr, make_ptr_tag("curr", p_null_r, "#FFD166", above=False, y_off=0.88)),
            run_time=0.6,
        )

        # Finalize: head = prev (40)
        ui["wait_until"](t0 + 25.0)
        hl_line(26, "#4ECDC4")
        self.play(
            Transform(head_ptr, make_ptr_tag("head", p40_r, "#FFD166", above=True, y_off=0.68)),
            FadeOut(VGroup(curr_ptr, next_ptr, null_box)),
            run_time=0.75,
        )
        self.remove(curr_ptr, next_ptr, null_box)
        ui["set_mode_vars"]("head = prev (40)  ->  Reversed: [40] -> [30] -> [10] -> NULL!", "#C3E88D", "head -> [40] -> [30] -> [10] -> NULL")
        ui["set_trace"]("3-Pointer Reversal flips all links in-place in O(n) & O(1) space!", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 6: Complexity & Outro ===
        t0, t_end = ui["start_voice"]("seg_06_complexity")
        ui["set_status"]("Summary: O(1) Front Insert | O(n) End/Delete/Reverse | O(1) Space", color=GREEN_C)
        ui["set_mode_vars"]("insertFront: O(1)  |  insertEnd, delete, reverse: O(n)", GREEN_C, "In-place Pointer Space: O(1)  |  Dynamic Heap Memory")
        ui["set_trace"]("Learn more at www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 11.5)
        self.play(
            Circumscribe(comp_box, color=GREEN_C),
            Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(ui["trace_box"], color=GREEN_C),
            run_time=1.3,
        )
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "singly_linked_list_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        SinglyLinkedListCBengali().render()
