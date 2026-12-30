"""Bengali C Language tutorial (4K): Binary Tree Traversals (Preorder, Inorder, Postorder, Level Order)."""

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
    "seg_02_preorder",
    "seg_03_inorder",
    "seg_04_postorder",
    "seg_05_levelorder",
    "seg_06_summary",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.03),
        ("আজ আমরা C প্রোগ্রামিংয়ে Binary Tree Traversal শিখবো।", 2.03, 5.50),
        ("Traversal মানে হলো গাছের প্রতিটি node ঠিক একবার visit করা।", 5.50, 10.72),
        ("এখানে 10 হলো Root, বাঁদিকে Left ও ডানদিকে Right Subtree।", 10.72, 16.11),
        ("আমাদের দুটি মূল পদ্ধতি আছে—", 16.11, 18.30),
        ("গভীরে যাওয়া DFS (Preorder, Inorder, Postorder)", 18.30, 22.77),
        ("এবং লেভেল ধরে চলা BFS বা Level Order।", 22.77, 26.36),
        ("C-তে প্রতিটি node-এ data, left এবং right pointer থাকে,", 26.36, 30.52),
        ("আর node NULL হলেই recursion থামে।", 30.52, 33.216),
    ],
    "seg_02_preorder": [
        ("প্রথমে Pre-order Traversal—", 0.00, 1.81),
        ("নিয়ম হলো Root, তারপর Left, শেষে Right।", 1.81, 4.64),
        ("'Pre' মানেই Root-কে সবার আগে print করতে হবে।", 4.64, 8.95),
        ("কোডে দেখুন, printf সবার উপরে।", 8.95, 11.42),
        ("চলুন trace করি: প্রথমে Root 10 print হলো।", 11.42, 15.01),
        ("এরপর বাঁদিকে 20, তারপর 40 ও 50 print হলো।", 15.01, 19.50),
        ("বাঁদিক শেষ হলে ডানদিকে 30 print হয়—", 19.50, 22.57),
        ("30-এর left NULL বলে ফিরে গিয়ে 60 print হয়।", 22.57, 26.09),
        ("উত্তর: 10, 20, 40, 50, 30, 60।", 26.09, 31.04),
        ("Tree copy করতে এটি কাজে লাগে।", 31.04, 33.360),
    ],
    "seg_03_inorder": [
        ("এবার In-order Traversal—", 0.00, 1.64),
        ("নিয়ম হলো Left, তারপর Root, শেষে Right।", 1.64, 4.68),
        ("'In' মানে Root থাকবে দুই ডাকের মাঝখানে।", 4.68, 8.46),
        ("কোডে দেখুন, printf ঠিক মাঝখানে।", 8.46, 11.57),
        ("Trace করি: আগে পুরো বাঁদিক—40, তারপর 20, তারপর 50।", 11.57, 17.38),
        ("এবার মাঝের মূল Root 10 print হলো।", 17.38, 20.34),
        ("শেষে ডানদিক—30-এর left NULL, তাই 30 ও তারপর 60।", 20.34, 25.28),
        ("উত্তর হলো: 40, 20, 50, 10, 30, 60।", 25.28, 30.33),
        ("Binary Search Tree-তে In-order করলে", 30.33, 31.91),
        ("সব সংখ্যা ছোট থেকে বড় সাজানো পাওয়া যায়!", 31.91, 35.520),
    ],
    "seg_04_postorder": [
        ("তৃতীয়টি হলো Post-order Traversal—", 0.00, 2.42),
        ("নিয়ম হলো Left, তারপর Right, একদম শেষে Root।", 2.42, 6.21),
        ("'Post' মানে Root যাবে সবার শেষে!", 6.21, 8.61),
        ("কোডে printf সবার নিচে।", 8.61, 10.57),
        ("Trace করুন: বাঁদিকে 40, তারপর 50, শেষে প্যারেন্ট 20।", 10.57, 15.91),
        ("ডানদিকে 30-এর left NULL বলে আগে 60, তারপর 30।", 15.91, 19.69),
        ("আর সবার শেষে Root 10 print হলো!", 19.69, 22.16),
        ("উত্তর: 40, 50, 20, 60, 30, 10।", 22.16, 26.18),
        ("পুরো Tree memory থেকে delete বা free করতে Post-order লাগে।", 26.18, 30.360),
    ],
    "seg_05_levelorder": [
        ("এবার চতুর্থ পদ্ধতি—Level Order বা Breadth-First Search!", 0.00, 3.17),
        ("এখানে Recursion নয়, উপর থেকে নিচে প্রতি লেভেলে", 3.17, 6.44),
        ("বাম থেকে ডানে যেতে FIFO Queue লাগে।", 6.44, 8.82),
        ("কোডে দেখুন: প্রথমে Root 10 Queue-তে ঢোকে।", 8.82, 12.59),
        ("Queue থেকে 10 dequeue ও print হয়ে 20, 30 Queue-তে বসে।", 12.59, 17.30),
        ("এরপর 20 বেরিয়ে print হয়, 40 ও 50 Queue-তে যায়।", 17.30, 22.23),
        ("তারপর 30 বেরিয়ে 60 Queue-তে দেয়,", 22.23, 25.20),
        ("এবং শেষে 40, 50, 60 print হয়।", 25.20, 28.77),
        ("উত্তর: 10, 20, 30, 40, 50, 60।", 28.77, 35.448),
    ],
    "seg_06_summary": [
        ("তাহলে চারটি উত্তর একসাথে দেখে নিন:", 0.00, 2.23),
        ("Pre-order, In-order, Post-order আর Level Order।", 2.23, 6.21),
        ("প্রতিটি node একবার visit হওয়ায় চারটিতেই Time O(n)।", 6.21, 12.46),
        ("Space হিসেবে DFS-এ recursion stack-এ লাগে O(h),", 12.46, 16.90),
        ("আর Level Order Queue-এ সবচেয়ে চওড়া লেভেলে O(w)।", 16.90, 22.36),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 22.36, 28.45),
        ("ধন্যবাদ!", 28.45, 29.760),
    ],
}

DFS_C_LINES: list[tuple[str, str]] = [
    ("struct Node { int data; struct Node *left, *right; };", "#7CE0F7"),
    ("", "#E2E8F0"),
    ("// 1. Preorder: Root -> Left -> Right", "#6B7C9E"),
    ("void preorder(struct Node* r) {", "#82AAFF"),
    ("    if (r == NULL) return;", "#C792EA"),
    ("    printf(\"%d \", r->data);   // Visit Root FIRST", "#FFD166"),
    ("    preorder(r->left);", "#E2E8F0"),
    ("    preorder(r->right);", "#E2E8F0"),
    ("}", "#82AAFF"),
    ("// 2. Inorder: Left -> Root -> Right", "#6B7C9E"),
    ("void inorder(struct Node* r) {", "#82AAFF"),
    ("    if (r == NULL) return;", "#C792EA"),
    ("    inorder(r->left);", "#E2E8F0"),
    ("    printf(\"%d \", r->data);   // Visit Root MIDDLE", "#4ECDC4"),
    ("    inorder(r->right);", "#E2E8F0"),
    ("}", "#82AAFF"),
    ("// 3. Postorder: Left -> Right -> Root", "#6B7C9E"),
    ("void postorder(struct Node* r) {", "#82AAFF"),
    ("    if (r == NULL) return;", "#C792EA"),
    ("    postorder(r->left);", "#E2E8F0"),
    ("    postorder(r->right);", "#E2E8F0"),
    ("    printf(\"%d \", r->data);   // Visit Root LAST", "#C792EA"),
    ("}", "#82AAFF"),
]

BFS_C_LINES: list[tuple[str, str]] = [
    ("// 4. Level Order Traversal (BFS using FIFO Queue)", "#6B7C9E"),
    ("void levelOrder(struct Node* root) {", "#82AAFF"),
    ("    if (root == NULL) return;", "#C792EA"),
    ("    struct Node* q[50];", "#7CE0F7"),
    ("    int f = 0, r = 0;", "#7CE0F7"),
    ("    q[r++] = root;              // Enqueue root", "#C3E88D"),
    ("", "#E2E8F0"),
    ("    while (f < r) {", "#C792EA"),
    ("        struct Node* curr = q[f++]; // Dequeue front", "#FFD166"),
    ("        printf(\"%d \", curr->data);", "#C3E88D"),
    ("", "#E2E8F0"),
    ("        if (curr->left != NULL)", "#E2E8F0"),
    ("            q[r++] = curr->left;    // Enqueue Left", "#7CE0F7"),
    ("        if (curr->right != NULL)", "#E2E8F0"),
    ("            q[r++] = curr->right;   // Enqueue Right", "#7CE0F7"),
    ("    }", "#C792EA"),
    ("}", "#82AAFF"),
]

NODE_RADIUS = 0.24
TREE_COORDS: dict[int, np.ndarray] = {
    10: np.array([RIGHT_X + 0.00, 1.74, 0.0]),
    20: np.array([RIGHT_X - 1.35, 1.08, 0.0]),
    30: np.array([RIGHT_X + 1.35, 1.08, 0.0]),
    40: np.array([RIGHT_X - 2.10, 0.42, 0.0]),
    50: np.array([RIGHT_X - 0.60, 0.42, 0.0]),
    60: np.array([RIGHT_X + 2.10, 0.42, 0.0]),
}
NULL_30L_POS = np.array([RIGHT_X + 0.60, 0.42, 0.0])


def make_tree_edge(p1: np.ndarray, p2: np.ndarray, color: str = "#3E5485", dashed: bool = False) -> VMobject:
    """Create a connecting edge between node circles outside NODE_RADIUS."""
    vec = p2 - p1
    dist = np.linalg.norm(vec)
    unit = vec / dist
    a = p1 + unit * NODE_RADIUS
    b = p2 - unit * NODE_RADIUS
    if dashed:
        return DashedLine(a, b, color=color, stroke_width=1.6, dash_length=0.07).set_z_index(2)
    return Line(a, b, color=color, stroke_width=2.3).set_z_index(2)


def make_tree_node(val: int, pos: np.ndarray, border: str = "#58C4DD") -> VGroup:
    """Build a dark Binary Tree node badge with numeric label."""
    circ = Circle(
        radius=NODE_RADIUS,
        fill_color="#111D38",
        fill_opacity=0.98,
        stroke_color=border,
        stroke_width=2.3,
    ).move_to(pos)
    lbl = Text(str(val), font="Consolas", font_size=14.5, color="#FFFFFF", weight=BOLD).move_to(pos)
    return VGroup(circ, lbl).set_z_index(5)


def make_output_row(center_x: float, y: float) -> tuple[VGroup, list[RoundedRectangle], list[Text]]:
    """Create 6 blank output slots with 'Output:' prefix label."""
    lbl = Text("Output:", font="Consolas", font_size=11.5, color="#9FB3E8", weight=BOLD).move_to(
        np.array([center_x - 2.38, y, 0.0])
    )
    boxes: list[RoundedRectangle] = []
    texts: list[Text] = []
    grp = VGroup(lbl)
    start_x = center_x - 1.48
    for i in range(6):
        bx = RoundedRectangle(
            width=0.66,
            height=0.38,
            corner_radius=0.07,
            fill_color="#0F172A",
            fill_opacity=0.95,
            stroke_color="#324370",
            stroke_width=1.5,
        ).move_to(np.array([start_x + i * 0.78, y, 0.0]))
        tx = Text("--", font="Consolas", font_size=13.0, color="#6B7C9E", weight=BOLD).move_to(bx.get_center())
        boxes.append(bx)
        texts.append(tx)
        grp.add(bx, tx)
    return grp.set_z_index(4), boxes, texts


class TreeTraversalsCBengali(Scene):
    """4K Bengali C tutorial for Binary Tree Traversals: Preorder, Inorder, Postorder, Level Order."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "12_tree_traversals_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Binary Tree Traversals in C",
            "Terminology + Preorder, Inorder, Postorder (DFS) & Level Order (BFS)",
            "tree_traversals.c — Recursive DFS (Pre / In / Post)",
            "Sample Binary Tree (Root, Subtrees & Traversal Orders)",
            "DFS (Pre/In/Post): Recursion Stack   |   BFS (Level): Queue",
            "Root = 10   |   Left Subtree: 20,40,50   |   Right: 30,60",
            "Traversal visits every node in the Binary Tree exactly once!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel: Top Summary Pill + Code Block + Complexity Card ---
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "DFS: Recursion Stack (Pre/In/Post) | BFS: FIFO Queue",
            font="Consolas",
            font_size=9.4,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        dfs_mobs, dfs_ys = make_aligned_code_block(
            DFS_C_LINES, LEFT_X, 1.58, row_step=0.148, font_size=7.4, left_pad=2.92, show_line_numbers=True
        )
        bfs_mobs, bfs_ys = make_aligned_code_block(
            BFS_C_LINES, LEFT_X, 1.50, row_step=0.192, font_size=8.4, left_pad=2.90, show_line_numbers=True
        )

        code_hl = RoundedRectangle(
            width=5.92, height=0.148, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, dfs_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "DFS (Pre/In/Post): Time O(n), Space O(h) [Rec Stack]\nBFS (Level Order): Time O(n), Space O(w) [Queue width]",
            font="Consolas",
            font_size=8.9,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl_dfs(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, dfs_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        def hl_bfs(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, bfs_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.25,
            )

        def set_right_hdr(text: str, col: str = "#9FB3E8") -> None:
            self.play(
                Transform(
                    ui["right_hdr_lbl"],
                    Text(text, font_size=14, color=col, weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2),
                ),
                run_time=0.35,
            )

        # --- Right Stage: Binary Tree + Rule/Queue Strip + Output Strip ---
        edges = VGroup(
            make_tree_edge(TREE_COORDS[10], TREE_COORDS[20]),
            make_tree_edge(TREE_COORDS[10], TREE_COORDS[30]),
            make_tree_edge(TREE_COORDS[20], TREE_COORDS[40]),
            make_tree_edge(TREE_COORDS[20], TREE_COORDS[50]),
            make_tree_edge(TREE_COORDS[30], TREE_COORDS[60]),
            make_tree_edge(TREE_COORDS[30], NULL_30L_POS, color="#3A476B", dashed=True),
        )
        null_bg = RoundedRectangle(
            width=0.58, height=0.26, corner_radius=0.06, fill_color="#0D1426", fill_opacity=0.92, stroke_color="#495A85", stroke_width=1.1
        ).move_to(NULL_30L_POS)
        null_lbl = Text("NULL", font="Consolas", font_size=9.0, color="#7384AB").move_to(NULL_30L_POS)
        null_tag = VGroup(null_bg, null_lbl).set_z_index(3)

        nodes: dict[int, VGroup] = {val: make_tree_node(val, pos) for val, pos in TREE_COORDS.items()}
        tree_grp = VGroup(edges, null_tag, *nodes.values())

        # Subtle intro callouts (Root badge, Left Subtree & Right Subtree guides)
        root_badge = Text("ROOT", font="Consolas", font_size=9.5, color="#FFD166", weight=BOLD).next_to(nodes[10], UP, buff=0.05)
        left_box = DashedVMobject(
            RoundedRectangle(width=2.26, height=1.28, corner_radius=0.14, color="#4ECDC4", stroke_width=1.4).move_to(
                np.array([RIGHT_X - 1.35, 0.75, 0.0])
            ),
            num_dashes=28,
        )
        left_lbl = Text("Left Subtree", font="Consolas", font_size=9.5, color="#4ECDC4", weight=BOLD).move_to(
            np.array([RIGHT_X - 2.38, 1.54, 0.0])
        )
        right_box = DashedVMobject(
            RoundedRectangle(width=2.26, height=1.28, corner_radius=0.14, color="#C792EA", stroke_width=1.4).move_to(
                np.array([RIGHT_X + 1.35, 0.75, 0.0])
            ),
            num_dashes=28,
        )
        right_lbl = Text("Right Subtree", font="Consolas", font_size=9.5, color="#C792EA", weight=BOLD).move_to(
            np.array([RIGHT_X + 2.38, 1.54, 0.0])
        )
        intro_overlays = VGroup(root_badge, left_box, left_lbl, right_box, right_lbl)

        # Middle-upper strip: Rule / Active Queue display (y = -0.08)
        mid_pill = RoundedRectangle(
            width=6.04, height=0.36, corner_radius=0.08, fill_color="#111D38", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([RIGHT_X, -0.08, 0.0]))
        mid_txt = Text(
            "DFS (Depth-First): Pre / In / Post   |   BFS: Level Order",
            font="Consolas",
            font_size=10.6,
            color="#B5F5EC",
            weight=BOLD,
        ).move_to(mid_pill.get_center())

        def set_mid_strip(txt: str, col: str = "#FFD166") -> None:
            nt = Text(txt, font="Consolas", font_size=10.8, color=col, weight=BOLD).move_to(mid_pill.get_center())
            self.play(Transform(mid_txt, nt), mid_pill.animate.set_stroke(col), run_time=0.3)

        # Middle-lower strip: Output slots (y = -0.54)
        out_grp, out_boxes, out_texts = make_output_row(RIGHT_X, -0.54)

        visit_ring = Circle(
            radius=NODE_RADIUS + 0.07, stroke_color="#FFD166", stroke_width=3.6, fill_opacity=0.0
        ).move_to(TREE_COORDS[10]).set_z_index(12)

        def reset_tree_and_output() -> None:
            anims = [
                nodes[v][0].animate.set_fill("#111D38", opacity=0.98).set_stroke("#58C4DD", width=2.3)
                for v in TREE_COORDS
            ]
            for bx, tx in zip(out_boxes, out_texts):
                anims.append(bx.animate.set_fill("#0F172A", opacity=0.95).set_stroke("#324370", width=1.5))
                anims.append(
                    Transform(tx, Text("--", font="Consolas", font_size=13.0, color="#6B7C9E", weight=BOLD).move_to(bx.get_center()))
                )
            self.play(*anims, run_time=0.45)

        def visit_node(val: int, slot_idx: int, col: str, code_line: int, is_bfs: bool = False, step_time: float = 0.55) -> None:
            pos = TREE_COORDS[val]
            bx = out_boxes[slot_idx]
            tx = out_texts[slot_idx]
            hl_y = bfs_ys[code_line] if is_bfs else dfs_ys[code_line]
            self.play(
                visit_ring.animate.move_to(pos).set_stroke(col),
                code_hl.animate.move_to(np.array([LEFT_X, hl_y, 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                nodes[val][0].animate.set_fill(col, opacity=0.26).set_stroke(col, width=3.0),
                bx.animate.set_fill(col, opacity=0.18).set_stroke(col, width=2.2),
                Transform(tx, Text(str(val), font="Consolas", font_size=13.5, color="#FFFFFF", weight=BOLD).move_to(bx.get_center())),
                run_time=step_time,
            )

        # === SEGMENT 1: Intro & Terminology ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, dfs_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], tree_grp)),
            FadeIn(VGroup(mid_pill, mid_txt, out_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(Create(code_hl), FadeIn(root_badge), run_time=0.7)
        ui["wait_until"](t0 + 10.6)
        self.play(FadeIn(left_box), FadeIn(left_lbl), FadeIn(right_box), FadeIn(right_lbl), run_time=0.9)
        ui["wait_until"](t0 + 18.1)
        self.play(Indicate(mid_pill, color="#4ECDC4"), run_time=0.9)
        ui["wait_until"](t0 + 26.2)
        self.play(FadeOut(intro_overlays), run_time=0.5)
        hl_dfs(0, "#7CE0F7")
        ui["wait_until"](t0 + 30.3)
        hl_dfs(4, "#C792EA")
        ui["wait_until"](t_end)

        # === SEGMENT 2: Preorder Traversal (Root -> Left -> Right) ===
        t0, t_end = ui["start_voice"]("seg_02_preorder")
        ui["set_status"]("1. Preorder Traversal (DFS): Root -> Left -> Right", "#FFD166")
        set_right_hdr("Preorder Trace: Root (10) -> Left -> Right", "#FFD166")
        set_mid_strip("Rule:  [1] Root (printf)  ->  [2] Left  ->  [3] Right", "#FFD166")
        ui["set_mode_vars"]("Preorder ('Pre' = Root FIRST): Root -> Left -> Right", "#FFD166", "Call: preorder(10)  |  Stack Depth: 1")
        ui["set_trace"]("Visit Root FIRST before descending into Left and Right!", "#FFD166")
        hl_dfs(5, "#FFD166")
        self.play(Create(visit_ring), run_time=0.4)
        ui["wait_until"](t0 + 11.3)

        # 10 -> 20 -> 40 -> 50 -> 30 -> 60
        visit_node(10, 0, "#FFD166", 5)
        ui["wait_until"](t0 + 14.9)
        visit_node(20, 1, "#FFD166", 5)
        visit_node(40, 2, "#FFD166", 5)
        ui["wait_until"](t0 + 17.6)
        visit_node(50, 3, "#FFD166", 5)
        ui["wait_until"](t0 + 19.6)
        visit_node(30, 4, "#FFD166", 5)
        ui["wait_until"](t0 + 22.7)
        hl_dfs(4, "#FF6B6B")
        self.play(Circumscribe(null_tag, color="#FF6B6B"), visit_ring.animate.set_stroke("#FFD166"), run_time=0.6)
        visit_node(60, 5, "#FFD166", 5)
        ui["set_mode_vars"]("Preorder Complete! Order: 10, 20, 40, 50, 30, 60", "#FFD166", "Use Case: Clone / Copy Tree & Prefix Expression")
        ui["set_trace"]("Preorder Output: 10  20  40  50  30  60  (Used to copy Trees)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Inorder Traversal (Left -> Root -> Right) ===
        t0, t_end = ui["start_voice"]("seg_03_inorder")
        reset_tree_and_output()
        ui["set_status"]("2. Inorder Traversal (DFS): Left -> Root -> Right", "#4ECDC4")
        set_right_hdr("Inorder Trace: Left -> Root -> Right", "#4ECDC4")
        set_mid_strip("Rule:  [1] Left  ->  [2] Root (printf)  ->  [3] Right", "#4ECDC4")
        ui["set_mode_vars"]("Inorder ('In' = Root MIDDLE): Left -> Root -> Right", "#4ECDC4", "Go as far LEFT as possible before printing Root!")
        ui["set_trace"]("printf sits BETWEEN inorder(left) and inorder(right)!", "#4ECDC4")
        hl_dfs(13, "#4ECDC4")
        ui["wait_until"](t0 + 11.4)

        # 40 -> 20 -> 50 -> 10 -> 30 -> 60
        self.play(visit_ring.animate.move_to(TREE_COORDS[20]).set_stroke("#7CE0F7"), run_time=0.45)
        visit_node(40, 0, "#4ECDC4", 13)
        visit_node(20, 1, "#4ECDC4", 13)
        visit_node(50, 2, "#4ECDC4", 13)
        ui["wait_until"](t0 + 17.3)
        visit_node(10, 3, "#4ECDC4", 13)
        ui["wait_until"](t0 + 20.4)
        self.play(Circumscribe(null_tag, color="#FF6B6B"), run_time=0.55)
        visit_node(30, 4, "#4ECDC4", 13)
        visit_node(60, 5, "#4ECDC4", 13)
        ui["set_mode_vars"]("Inorder Complete! Order: 40, 20, 50, 10, 30, 60", "#4ECDC4", "BST Property: Inorder yields SORTED ascending output!")
        ui["set_trace"]("Inorder Output: 40  20  50  10  30  60  (Sorted in BST!)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Postorder Traversal (Left -> Right -> Root) ===
        t0, t_end = ui["start_voice"]("seg_04_postorder")
        reset_tree_and_output()
        ui["set_status"]("3. Postorder Traversal (DFS): Left -> Right -> Root", "#C792EA")
        set_right_hdr("Postorder Trace: Left -> Right -> Root", "#C792EA")
        set_mid_strip("Rule:  [1] Left  ->  [2] Right  ->  [3] Root (printf)", "#C792EA")
        ui["set_mode_vars"]("Postorder ('Post' = Root LAST): Left -> Right -> Root", "#C792EA", "Children finish completely before Parent is printed!")
        ui["set_trace"]("printf sits LAST — both subtrees finish before Root!", "#C792EA")
        hl_dfs(21, "#C792EA")
        ui["wait_until"](t0 + 10.4)

        # 40 -> 50 -> 20 -> 60 -> 30 -> 10
        visit_node(40, 0, "#C792EA", 21)
        visit_node(50, 1, "#C792EA", 21)
        visit_node(20, 2, "#C792EA", 21)
        ui["wait_until"](t0 + 15.8)
        self.play(Circumscribe(null_tag, color="#FF6B6B"), run_time=0.55)
        visit_node(60, 3, "#C792EA", 21)
        visit_node(30, 4, "#C792EA", 21)
        ui["wait_until"](t0 + 19.6)
        visit_node(10, 5, "#C792EA", 21)
        ui["set_mode_vars"]("Postorder Complete! Order: 40, 50, 20, 60, 30, 10", "#C792EA", "Use Case: Safe tree delete / free() & Postfix expr!")
        ui["set_trace"]("Postorder Output: 40  50  20  60  30  10  (Safe free())", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Level Order Traversal (BFS using FIFO Queue) ===
        t0, t_end = ui["start_voice"]("seg_05_levelorder")
        reset_tree_and_output()
        ui["set_status"]("4. Level Order Traversal (BFS): FIFO Queue Level-by-Level", "#C3E88D")
        set_right_hdr("Level Order (BFS): Top->Bottom, Left->Right", "#C3E88D")
        self.play(
            Transform(ui["left_hdr_lbl"], Text("level_order.c — Iterative BFS (Queue)", font_size=14, color="#C3E88D", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeOut(dfs_mobs),
            FadeIn(bfs_mobs),
            code_hl.animate.stretch_to_fit_height(0.19).move_to(np.array([LEFT_X, bfs_ys[5], 0.0])).set_stroke("#C3E88D").set_fill("#C3E88D", opacity=0.18),
            run_time=0.65,
        )
        set_mid_strip("FIFO Queue: [   ]   (Enqueue root -> Dequeue & add kids)", "#C3E88D")
        ui["set_mode_vars"]("BFS Rule: Level by Level using a FIFO Queue (NO recursion)", "#C3E88D", "L0: {10}   |   L1: {20, 30}   |   L2: {40, 50, 60}")
        ui["set_trace"]("Dequeue front node, print it, then enqueue Left & Right children!", "#7CE0F7")
        ui["wait_until"](t0 + 8.7)

        # Enqueue 10 -> Queue: [10]
        set_mid_strip("FIFO Queue: [ 10 ]   (Enqueued Root 10)", "#7CE0F7")
        hl_bfs(5, "#7CE0F7")
        ui["wait_until"](t0 + 12.4)

        # Dequeue 10, enqueue 20, 30 -> Queue: [20, 30]
        visit_node(10, 0, "#C3E88D", 9, is_bfs=True)
        set_mid_strip("FIFO Queue: [ 20,  30 ]   (Dequeued 10 -> added kids)", "#C3E88D")
        hl_bfs(14, "#7CE0F7")
        ui["wait_until"](t0 + 17.2)

        # Dequeue 20, enqueue 40, 50 -> Queue: [30, 40, 50]
        visit_node(20, 1, "#C3E88D", 9, is_bfs=True)
        set_mid_strip("FIFO Queue: [ 30,  40,  50 ]   (Dequeued 20 -> +40, 50)", "#C3E88D")
        ui["wait_until"](t0 + 22.1)

        # Dequeue 30 (left NULL), enqueue 60 -> Queue: [40, 50, 60]
        visit_node(30, 2, "#C3E88D", 9, is_bfs=True)
        set_mid_strip("FIFO Queue: [ 40,  50,  60 ]   (Dequeued 30 -> +60)", "#C3E88D")
        ui["wait_until"](t0 + 25.1)

        # Dequeue 40, 50, 60
        visit_node(40, 3, "#C3E88D", 9, is_bfs=True, step_time=0.45)
        visit_node(50, 4, "#C3E88D", 9, is_bfs=True, step_time=0.45)
        visit_node(60, 5, "#C3E88D", 9, is_bfs=True, step_time=0.45)
        set_mid_strip("FIFO Queue: [ empty ]   (All Levels Completed!)", "#C3E88D")
        ui["set_mode_vars"]("Level Order Complete! Order: 10, 20, 30, 40, 50, 60", "#C3E88D", "Use Case: Shortest Path in unweighted trees, Level Print")
        ui["set_trace"]("Level Order Output: 10  20  30  40  50  60  (BFS complete!)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 6: All 4 Comparison + Complexity Summary ===
        t0, t_end = ui["start_voice"]("seg_06_summary")
        ui["set_status"]("Summary: All 4 Binary Tree Traversals & Complexities", "#7CE0F7")
        set_right_hdr("Comparison: Preorder, Inorder, Postorder & Level Order", "#7CE0F7")

        summary_rows = [
            ("1. PREORDER", "Root -> L -> R", "10  20  40  50  30  60", "Time O(n), Space O(h)", "#FFD166"),
            ("2. INORDER", "L -> Root -> R", "40  20  50  10  30  60", "Time O(n), Space O(h)", "#4ECDC4"),
            ("3. POSTORDER", "L -> R -> Root", "40  50  20  60  30  10", "Time O(n), Space O(h)", "#C792EA"),
            ("4. LEVEL ORDER", "BFS FIFO Queue", "10  20  30  40  50  60", "Time O(n), Space O(w)", "#C3E88D"),
        ]
        summary_cards = VGroup()
        for idx, (name, rule, seq, cx, col) in enumerate(summary_rows):
            cy = 1.62 - idx * 0.66
            card = RoundedRectangle(
                width=6.28, height=0.56, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color=col, stroke_width=1.6
            ).move_to(np.array([RIGHT_X, cy, 0.0]))
            t_name = Text(name, font="Consolas", font_size=10.2, color=col, weight=BOLD).move_to(np.array([RIGHT_X - 2.15, cy + 0.11, 0.0]))
            t_rule = Text(rule, font="Consolas", font_size=8.6, color="#9FB3E8").move_to(np.array([RIGHT_X - 2.15, cy - 0.12, 0.0]))
            t_seq = Text(seq, font="Consolas", font_size=11.4, color="#FFFFFF", weight=BOLD).move_to(np.array([RIGHT_X + 0.85, cy + 0.09, 0.0]))
            t_cx = Text(cx, font="Consolas", font_size=8.6, color=col).move_to(np.array([RIGHT_X + 0.85, cy - 0.14, 0.0]))
            summary_cards.add(VGroup(card, t_name, t_rule, t_seq, t_cx))

        self.play(
            FadeOut(VGroup(tree_grp, visit_ring, mid_pill, mid_txt, out_grp, code_hl)),
            LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in summary_cards], lag_ratio=0.18),
            run_time=1.3,
        )
        ui["wait_until"](t0 + 6.1)
        ui["set_mode_vars"]("Every traversal visits n nodes once -> Time O(n)", "#7CE0F7", "DFS Stack Space: O(h)  [Skewed: O(n), Balanced: O(log n)]")
        self.play(Circumscribe(comp_box, color="#4ECDC4"), run_time=1.2)
        ui["wait_until"](t0 + 16.8)
        ui["set_mode_vars"]("BFS Queue Space: O(w) where w = max width of tree", "#C3E88D", "Visit: www.codernaccotax.co.in  |  Subscribe Coder & AccoTax")
        ui["set_trace"]("Learn C & DSA step by step at www.codernaccotax.co.in!", "#FFD166")
        self.play(Circumscribe(ui["brand_ur"], color="#7CE0F7"), run_time=1.1)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "12_tree_traversals_c_bengali", ui["voice_spans"], SEGMENT_CUES)
