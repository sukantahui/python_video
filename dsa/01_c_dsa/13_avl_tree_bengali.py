"""Bengali tutorial (4K): AVL Tree — Balance Factor, All 4 Rotations (LL, RR, LR, RL), Subtree Transfer & Complexity."""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[2]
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
    make_table_group,
    make_table_row_hl,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_rr_rotation",
    "seg_03_ll_rotation",
    "seg_04_lr_rotation",
    "seg_05_rl_rotation",
    "seg_06_full_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.96),
        ("আজ আমরা শিখবো AVL Tree—", 1.96, 4.20),
        ("একটি self-balancing Binary Search Tree।", 4.20, 6.74),
        ("সাধারণ BST-তে sorted data যেমন 10, 20,", 6.74, 10.88),
        ("30 পরপর insert করলে tree-টি একদিকে হেলে skewed হয়ে যায়,", 10.88, 15.28),
        ("ফলে search করতে O(n) সময় লাগে।", 15.28, 17.77),
        ("এই সমস্যা সমাধানে প্রতিটি node-এ Balance Factor থাকে—", 17.77, 21.76),
        ("যা হলো height of left subtree", 21.76, 23.87),
        ("minus height of right subtree।", 23.87, 25.93),
        ("এর মান হতে হবে কেবল -1, 0 অথবা +1।", 25.93, 30.336),
    ],
    "seg_02_rr_rotation": [
        ("যখন কোনো node-এর Balance Factor +2 বা -2 হয়,", 0.00, 4.63),
        ("তখন rotation করে tree-কে আবার balance করা হয়।", 4.63, 7.93),
        ("প্রথমে দেখুন Right-Right বা RR case:", 7.93, 11.04),
        ("10, তারপর 20, এবং ডানদিকে 30 insert করলে", 11.04, 15.53),
        ("10-এর Balance Factor হয় -2!", 15.53, 18.12),
        ("এখন 10-এর উপর Left Rotation করলে 20 হয়ে যাবে নতুন root,", 18.12, 22.60),
        ("আর 10 চলে আসবে বাঁদিকে!", 22.60, 24.696),
    ],
    "seg_03_ll_rotation": [
        ("এবার দ্বিতীয় case—Left-Left বা LL rotation দেখুন।", 0.00, 4.19),
        ("ধরুন root 30, তার বাঁদিকে 20,", 4.19, 7.32),
        ("এবং আরও বাঁদিকে 10 insert করা হলো।", 7.32, 9.90),
        ("এখানে 30-এর Balance Factor হয়ে যায় +2!", 9.90, 12.99),
        ("এবার root 30-কে ডানদিকে অর্থাৎ", 12.99, 15.49),
        ("Right Rotation করলে 20 উপরে উঠে root হবে", 15.49, 18.65),
        ("এবং 30 যাবে ডানদিকে!", 18.65, 20.640),
    ],
    "seg_04_lr_rotation": [
        ("এবার আসি double rotation-এ।", 0.00, 2.34),
        ("তৃতীয় হলো Left-Right বা LR case:", 2.34, 5.63),
        ("ধরুন 30-এর বাঁদিকে 10, এবং 10-এর ডানদিকে 20 insert হলো।", 5.63, 10.58),
        ("এখানে 30-এর Balance Factor +2 কিন্তু child 10-এর -1!", 10.58, 16.11),
        ("প্রথমে child 10-এ Left Rotation করে", 16.11, 18.74),
        ("এটিকে LL রূপে আনা হয়,", 18.74, 20.69),
        ("তারপর root 30-তে Right Rotation করলে", 20.69, 22.67),
        ("20 হয়ে যায় নতুন root!", 22.67, 25.944),
    ],
    "seg_05_rl_rotation": [
        ("চতুর্থ হলো Right-Left বা RL case—", 0.00, 3.39),
        ("এটি LR-এর ঠিক বিপরীত।", 3.39, 5.70),
        ("10-এর ডানদিকে 30 এবং তার বাঁদিকে 20 insert হলে", 5.70, 10.10),
        ("10-এ -2 আর 30-তে +1 তৈরি হয়।", 10.10, 14.04),
        ("প্রথমে child 30-তে Right Rotation,", 14.04, 16.81),
        ("এবং তারপর root 10-এ Left Rotation করলে", 16.81, 20.31),
        ("tree সম্পূর্ণ balance হয়ে যায়!", 20.31, 22.440),
    ],
    "seg_06_full_complexity": [
        ("এবার একটি বড় উদাহরণে দেখুন:", 0.00, 2.21),
        ("10, 20, 30, 40, 50", 2.21, 6.15),
        ("এবং 25 পরপর insert করলে", 6.15, 8.92),
        ("rotation ও subtree transfer হয়ে", 8.92, 11.18),
        ("পুরো tree-টি height 3-তে balance থাকে!", 11.18, 13.82),
        ("ফলে AVL Tree-তে search, insert ও delete সব operation-এর", 13.82, 20.31),
        ("worst-case time complexity হয় O(log n)", 20.31, 23.55),
        ("এবং space O(log n)!", 23.55, 25.26),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 25.26, 30.22),
        ("ধন্যবাদ!", 30.22, 31.344),
    ],
}

ROT_ROWS = [
    ("Case", "Node BF", "Child BF", "Rotation Action"),
    ("LL", "+2", ">= 0", "Right Rotate (Root)"),
    ("RR", "-2", "<= 0", "Left Rotate (Root)"),
    ("LR", "+2", "-1", "Left(Child) -> Right(Root)"),
    ("RL", "-2", "+1", "Right(Child) -> Left(Root)"),
]

PSEUDO_LINES = [
    ("node = bst_insert(root, key)", "#E2E8F0"),
    ("bf = height(L) - height(R)", "#7CE0F7"),
    ("if bf > +1 and key < L.key:  return rotR(root)     # LL", "#C3E88D"),
    ("if bf < -1 and key > R.key:  return rotL(root)     # RR", "#C3E88D"),
    ("if bf > +1 and key > L.key:  L=rotL(L); rotR(root) # LR", "#FFD166"),
    ("if bf < -1 and key < R.key:  R=rotR(R); rotL(root) # RL", "#FFD166"),
    ("return root", "#F78C6C"),
]


def bf_color(bf: int) -> str:
    """Return semantic color for an AVL Balance Factor."""
    if bf == 0:
        return "#C3E88D"
    if abs(bf) == 1:
        return "#7CE0F7"
    return "#FF6B6B"


def make_avl_node(key: int, bf: int, pos: np.ndarray, side: str = "R", radius: float = 0.24, ring_col: str | None = None) -> VGroup:
    """Create an AVL node circle + key text + outer BF badge (never blocking edges)."""
    col = ring_col or ("#FF6B6B" if abs(bf) >= 2 else "#58C4DD")
    fill_col = "#2A121C" if abs(bf) >= 2 else "#111D38"
    circ = Circle(radius=radius, color=col, fill_color=fill_col, fill_opacity=0.96, stroke_width=2.3).move_to(pos)
    lbl = Text(str(key), font="Consolas", font_size=13.5 if radius >= 0.23 else 11.8, color="#FFFFFF", weight=BOLD).move_to(pos)

    bf_str = f"BF:{bf:+d}" if bf != 0 else "BF:0"
    bcol = bf_color(bf)
    dx = -0.44 if side == "L" else 0.44
    badge_pos = pos + np.array([dx, 0.14, 0.0])
    badge_bg = RoundedRectangle(
        width=0.56, height=0.23, corner_radius=0.06, fill_color="#0A1120", fill_opacity=0.96, stroke_color=bcol, stroke_width=1.4
    ).move_to(badge_pos)
    badge_txt = Text(bf_str, font="Consolas", font_size=8.8, color=bcol, weight=BOLD).move_to(badge_pos)
    return VGroup(circ, lbl, badge_bg, badge_txt).set_z_index(6)


def make_tree_edge(p1: np.ndarray, p2: np.ndarray, radius: float = 0.24, color: str = "#4E68A3") -> Line:
    """Connect two node centers cleanly clipped at circle borders."""
    vec = p2 - p1
    dist = float(np.linalg.norm(vec))
    if dist < 1e-4:
        return Line(p1, p2, color=color, stroke_width=2.4).set_z_index(2)
    u = vec / dist
    return Line(p1 + u * radius, p2 - u * radius, color=color, stroke_width=2.4).set_z_index(2)


class AVLTreeBengali(Scene):
    """4K Bengali tutorial covering AVL Tree self-balancing, LL/RR/LR/RL rotations & complexity."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "13_avl_tree_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "AVL Tree (Self-Balancing BST)",
            "Height-Balanced Binary Search Tree: BF in {-1, 0, +1}",
            "AVL Balance Factor & Rotation Rules",
            "Skewed BST vs AVL Self-Balancing",
            "BF(u) = Height(Left) - Height(Right)   |   Valid: {-1, 0, +1}",
            "Nodes: None   |   Status: Ready",
            "Imbalanced node (|BF| = 2) restores balance via Rotations!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel: Formula Pill + 4-Case Rotation Table + Pseudocode + Complexity ---
        formula_pill = RoundedRectangle(
            width=5.78, height=0.56, corner_radius=0.09, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.4
        ).move_to(np.array([LEFT_X, 1.84, 0.0]))
        formula_txt = Text(
            "BF(u) = Height(Left) - Height(Right)\nBalanced: BF in {-1, 0, +1}   |   Rotate if |BF| = 2",
            font="Consolas",
            font_size=10.3,
            color="#7CE0F7",
            line_spacing=1.18,
        ).move_to(formula_pill.get_center())

        rot_tbl, row_ys = make_table_group(
            ROT_ROWS,
            LEFT_X,
            1.22,
            col_offsets=[-2.36, -1.35, -0.35, 1.48],
            row_step=0.33,
            font_size=10.2,
            row_height=0.27,
        )

        code_box = RoundedRectangle(
            width=5.78, height=1.50, corner_radius=0.09, fill_color="#0D1426", fill_opacity=0.96, stroke_color="#384973", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -1.16, 0.0]))
        code_mobs = VGroup()
        code_ys: list[float] = []
        for idx, (ln, col) in enumerate(PSEUDO_LINES):
            y = -0.56 - idx * 0.195
            code_ys.append(y)
            t = Text(ln, font="Consolas", font_size=8.6, color=col)
            t.move_to(np.array([LEFT_X - 2.72 + t.width / 2.0, y, 0.0]))
            code_mobs.add(t)
        code_hl = RoundedRectangle(
            width=5.64, height=0.18, corner_radius=0.04, fill_color="#FFD166", fill_opacity=0.16, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.78, height=0.58, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.32, 0.0]))
        comp_txt = Text(
            "Time (Search / Insert / Delete): O(log n) worst-case\nHeight <= 1.44·log2(n+2)   |   Space: O(log n)",
            font="Consolas",
            font_size=9.8,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        # Helper to manage active tree on right canvas (flat scene list so Manim never leaves ghosts)
        live_nodes: dict[int, VGroup] = {}
        live_edges: list[Line] = []

        def clear_tree() -> None:
            nonlocal live_nodes, live_edges
            all_mobs = list(live_nodes.values()) + list(live_edges)
            if all_mobs:
                self.play(FadeOut(Group(*all_mobs)), run_time=0.32)
                self.remove(*all_mobs)
            live_nodes = {}
            live_edges = []

        def set_right_hdr(text: str, col: str = "#9FB3E8") -> None:
            self.play(
                Transform(
                    ui["right_hdr_lbl"],
                    Text(text, font_size=14, color=col, weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2),
                ),
                run_time=0.4,
            )

        def build_tree_instant(
            node_specs: list[tuple[int, int, tuple[float, float], str, str | None]],
            edge_specs: list[tuple[int, int, str]],
            radius: float = 0.24,
            run_time: float = 0.75,
        ) -> None:
            nonlocal live_nodes, live_edges
            clear_tree()
            pos_map: dict[int, np.ndarray] = {}
            new_nodes: dict[int, VGroup] = {}
            new_edges: list[Line] = []

            for key, bf, (x, y), side, rcol in node_specs:
                p = np.array([x, y, 0.0])
                pos_map[key] = p
                m = make_avl_node(key, bf, p, side=side, radius=radius, ring_col=rcol)
                new_nodes[key] = m
            for pk, ck, ecol in edge_specs:
                e = make_tree_edge(pos_map[pk], pos_map[ck], radius=radius, color=ecol)
                new_edges.append(e)

            live_nodes = new_nodes
            live_edges = new_edges
            anims = [FadeIn(m) for m in new_nodes.values()] + [Create(e) for e in new_edges]
            self.play(*anims, run_time=run_time)

        def add_node_to_tree(
            key: int,
            bf: int,
            pos: tuple[float, float],
            side: str,
            parent_key: int | None,
            parent_pos: tuple[float, float] | None,
            updated_bfs: dict[int, tuple[int, str, str | None]],
            pos_lookup: dict[int, tuple[float, float]],
            radius: float = 0.24,
            edge_col: str = "#4E68A3",
            node_col: str | None = None,
        ) -> None:
            p = np.array([pos[0], pos[1], 0.0])
            nm = make_avl_node(key, bf, p, side=side, radius=radius, ring_col=node_col)
            live_nodes[key] = nm
            anims = [FadeIn(nm, scale=0.7)]
            if parent_key is not None and parent_pos is not None:
                e = make_tree_edge(np.array([parent_pos[0], parent_pos[1], 0.0]), p, radius=radius, color=edge_col)
                live_edges.append(e)
                anims.append(Create(e))
            for uk, (ubf, uside, ucol) in updated_bfs.items():
                up = np.array([pos_lookup[uk][0], pos_lookup[uk][1], 0.0])
                anims.append(Transform(live_nodes[uk], make_avl_node(uk, ubf, up, side=uside, radius=radius, ring_col=ucol)))
            self.play(*anims, run_time=0.85)

        def animate_rotation_to(
            new_specs: list[tuple[int, int, tuple[float, float], str, str | None]],
            new_edges: list[tuple[int, int, str]],
            arc_start: tuple[float, float],
            arc_end: tuple[float, float],
            arc_angle: float,
            rot_label: str,
            rot_col: str = "#FFD166",
            radius: float = 0.24,
        ) -> None:
            """Draw curved rotation guide arrow, smoothly move nodes to rotated positions, and update edges."""
            nonlocal live_edges
            rot_arc = CurvedArrow(
                np.array([arc_start[0], arc_start[1], 0.0]),
                np.array([arc_end[0], arc_end[1], 0.0]),
                angle=arc_angle,
                color=rot_col,
                stroke_width=3.2,
                tip_length=0.18,
            ).set_z_index(9)
            rot_pill = RoundedRectangle(
                width=max(len(rot_label) * 0.11 + 0.45, 2.2),
                height=0.34,
                corner_radius=0.08,
                fill_color="#172445",
                fill_opacity=0.96,
                stroke_color=rot_col,
                stroke_width=1.6,
            ).move_to(np.array([RIGHT_X, 1.92, 0.0])).set_z_index(9)
            rot_txt = Text(rot_label, font="Consolas", font_size=11.0, color=rot_col, weight=BOLD).move_to(rot_pill.get_center()).set_z_index(10)

            self.play(Create(rot_arc), FadeIn(VGroup(rot_pill, rot_txt)), run_time=0.7)
            if live_edges:
                self.play(*[FadeOut(e) for e in live_edges], run_time=0.25)
                self.remove(*live_edges)
                live_edges = []

            pos_map: dict[int, np.ndarray] = {}
            move_anims = []
            for key, bf, (nx, ny), side, rcol in new_specs:
                np_pos = np.array([nx, ny, 0.0])
                pos_map[key] = np_pos
                target_node = make_avl_node(key, bf, np_pos, side=side, radius=radius, ring_col=rcol)
                move_anims.append(Transform(live_nodes[key], target_node))
            self.play(*move_anims, run_time=1.15)

            built_edges = [make_tree_edge(pos_map[pk], pos_map[ck], radius=radius, color=ecol) for pk, ck, ecol in new_edges]
            live_edges = built_edges
            self.play(
                *[Create(e) for e in built_edges],
                FadeOut(rot_arc),
                FadeOut(VGroup(rot_pill, rot_txt)),
                run_time=0.55,
            )
            self.remove(rot_arc, rot_pill, rot_txt)

        # === SEGMENT 1: Intro — Why AVL Tree & Balance Factor ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], formula_pill, formula_txt, rot_tbl, code_box, code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.2,
        )

        # Show skewed Normal BST problem: 10 -> 20 -> 30 chain
        skew_pos = {10: (2.15, 1.56), 20: (3.35, 0.72), 30: (4.55, -0.12)}
        build_tree_instant(
            [(10, -2, skew_pos[10], "L", "#FF6B6B")],
            [],
            radius=0.24,
            run_time=0.55,
        )
        ui["wait_until"](t0 + 6.5)
        add_node_to_tree(20, 0, skew_pos[20], "R", 10, skew_pos[10], {10: (-1, "L", "#FFB86C")}, skew_pos, edge_col="#FF6B6B", node_col="#FFB86C")
        add_node_to_tree(30, 0, skew_pos[30], "R", 20, skew_pos[20], {10: (-2, "L", "#FF6B6B"), 20: (-1, "R", "#FFB86C")}, skew_pos, edge_col="#FF6B6B", node_col="#FF6B6B")
        skew_warn = Text("Normal BST Skewed! Search = O(n)", font="Consolas", font_size=11.5, color="#FF6B6B", weight=BOLD).move_to(
            np.array([4.65, 1.56, 0.0])
        )
        self.play(FadeIn(skew_warn), run_time=0.45)
        ui["set_mode_vars"]("Normal BST on sorted keys becomes skewed chain (Height = n)!", "#FF6B6B", "10 -> 20 -> 30   |   Search degraded to O(n)!")
        ui["set_trace"]("AVL maintains |BF| <= 1 so height stays O(log n)!", color="#7CE0F7")

        ui["wait_until"](t0 + 18.0)
        self.play(FadeOut(skew_warn), Create(code_hl), code_hl.animate.move_to(np.array([LEFT_X, code_ys[1], 0.0])), run_time=0.6)
        self.play(Indicate(formula_pill, color="#4ECDC4"), run_time=1.0)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Case 1 (RR -> Left Rotation) ===
        t0, t_end = ui["start_voice"]("seg_02_rr_rotation")
        ui["set_status"]("Case 1: Right-Right (RR) Imbalance -> Single Left Rotation", color="#C3E88D")
        set_right_hdr("RR Case: Insert 10, 20, 30 -> Left Rotation", "#C3E88D")
        rot_hl = make_table_row_hl(LEFT_X, row_ys[1], color="#C3E88D", height=0.27)
        self.play(Create(rot_hl), code_hl.animate.move_to(np.array([LEFT_X, code_ys[3], 0.0])), run_time=0.45)

        rr_pos_pre = {10: (2.25, 1.56), 20: (3.35, 0.72), 30: (4.45, -0.12)}
        build_tree_instant(
            [
                (10, -1, rr_pos_pre[10], "L", "#7CE0F7"),
                (20, 0, rr_pos_pre[20], "R", "#58C4DD"),
            ],
            [(10, 20, "#4E68A3")],
            run_time=0.65,
        )
        ui["set_mode_vars"]("Insert 30 into Right-Right subtree of 10 -> 10.BF = -2!", "#FF6B6B", "10(BF:-2) -> 20(BF:-1) -> 30(BF:0)  |  Case: RR")
        ui["wait_until"](t0 + 6.8)
        add_node_to_tree(
            30, 0, rr_pos_pre[30], "R", 20, rr_pos_pre[20],
            {10: (-2, "L", "#FF6B6B"), 20: (-1, "R", "#7CE0F7")},
            rr_pos_pre,
            edge_col="#FF6B6B",
            node_col="#FFD166",
        )
        self.play(Indicate(live_nodes[10], color="#FF6B6B"), run_time=0.8)

        ui["wait_until"](t0 + 14.0)
        rr_pos_post = {20: (3.35, 1.56), 10: (2.05, 0.56), 30: (4.65, 0.56)}
        animate_rotation_to(
            [
                (20, 0, rr_pos_post[20], "R", "#C3E88D"),
                (10, 0, rr_pos_post[10], "L", "#C3E88D"),
                (30, 0, rr_pos_post[30], "R", "#C3E88D"),
            ],
            [(20, 10, "#C3E88D"), (20, 30, "#C3E88D")],
            arc_start=(3.10, 1.35),
            arc_end=(1.95, 1.05),
            arc_angle=0.85,
            rot_label="Left Rotate (10)",
            rot_col="#C3E88D",
        )
        ui["set_mode_vars"]("Left Rotation lifts 20 to Root, 10 moves Left -> Balanced!", "#C3E88D", "Root: 20 (BF:0)   |   Left: 10 (0)   Right: 30 (0)")
        ui["set_trace"]("RR Imbalance fixed by ONE Left Rotation in O(1) time!", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Case 2 (LL -> Right Rotation) ===
        t0, t_end = ui["start_voice"]("seg_03_ll_rotation")
        ui["set_status"]("Case 2: Left-Left (LL) Imbalance -> Single Right Rotation", color="#7CE0F7")
        set_right_hdr("LL Case: Insert 30, 20, 10 -> Right Rotation", "#7CE0F7")
        self.play(
            Transform(rot_hl, make_table_row_hl(LEFT_X, row_ys[0], color="#7CE0F7", height=0.27)),
            code_hl.animate.move_to(np.array([LEFT_X, code_ys[2], 0.0])),
            run_time=0.45,
        )

        ll_pos_pre = {30: (4.45, 1.56), 20: (3.35, 0.72), 10: (2.25, -0.12)}
        build_tree_instant(
            [
                (30, 1, ll_pos_pre[30], "R", "#7CE0F7"),
                (20, 0, ll_pos_pre[20], "L", "#58C4DD"),
            ],
            [(30, 20, "#4E68A3")],
            run_time=0.65,
        )
        ui["set_mode_vars"]("Insert 10 into Left-Left subtree of 30 -> 30.BF = +2!", "#FF6B6B", "30(BF:+2) -> 20(BF:+1) -> 10(BF:0)  |  Case: LL")
        ui["wait_until"](t0 + 5.8)
        add_node_to_tree(
            10, 0, ll_pos_pre[10], "L", 20, ll_pos_pre[20],
            {30: (2, "R", "#FF6B6B"), 20: (1, "L", "#7CE0F7")},
            ll_pos_pre,
            edge_col="#FF6B6B",
            node_col="#FFD166",
        )
        self.play(Indicate(live_nodes[30], color="#FF6B6B"), run_time=0.8)

        ui["wait_until"](t0 + 11.8)
        ll_pos_post = {20: (3.35, 1.56), 10: (2.05, 0.56), 30: (4.65, 0.56)}
        animate_rotation_to(
            [
                (20, 0, ll_pos_post[20], "R", "#7CE0F7"),
                (10, 0, ll_pos_post[10], "L", "#7CE0F7"),
                (30, 0, ll_pos_post[30], "R", "#7CE0F7"),
            ],
            [(20, 10, "#7CE0F7"), (20, 30, "#7CE0F7")],
            arc_start=(3.60, 1.35),
            arc_end=(4.75, 1.05),
            arc_angle=-0.85,
            rot_label="Right Rotate (30)",
            rot_col="#7CE0F7",
        )
        ui["set_mode_vars"]("Right Rotation lifts 20 to Root, 30 moves Right -> Balanced!", "#7CE0F7", "Root: 20 (BF:0)   |   Left: 10 (0)   Right: 30 (0)")
        ui["set_trace"]("LL Imbalance fixed by ONE Right Rotation in O(1) time!", color="#7CE0F7")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Case 3 (LR Double Rotation: Left(10) -> Right(30)) ===
        t0, t_end = ui["start_voice"]("seg_04_lr_rotation")
        ui["set_status"]("Case 3: Left-Right (LR) Zig-Zag -> Left(Child) + Right(Root)", color="#FFD166")
        set_right_hdr("LR Case: 30 -> 10 -> 20 (2-Step Double Rotation)", "#FFD166")
        self.play(
            Transform(rot_hl, make_table_row_hl(LEFT_X, row_ys[2], color="#FFD166", height=0.27)),
            code_hl.animate.move_to(np.array([LEFT_X, code_ys[4], 0.0])),
            run_time=0.45,
        )

        lr_pos_pre = {30: (4.30, 1.56), 10: (2.35, 0.72), 20: (3.45, -0.12)}
        build_tree_instant(
            [
                (30, 1, lr_pos_pre[30], "R", "#7CE0F7"),
                (10, 0, lr_pos_pre[10], "L", "#58C4DD"),
            ],
            [(30, 10, "#4E68A3")],
            run_time=0.65,
        )
        ui["wait_until"](t0 + 5.8)
        add_node_to_tree(
            20, 0, lr_pos_pre[20], "R", 10, lr_pos_pre[10],
            {30: (2, "R", "#FF6B6B"), 10: (-1, "L", "#FFD166")},
            lr_pos_pre,
            edge_col="#FF6B6B",
            node_col="#FFD166",
        )
        ui["set_mode_vars"]("30.BF = +2 and Left Child 10.BF = -1  ->  Left-Right (LR)!", "#FF6B6B", "30(+2) -> 10(-1) -> 20(0)  |  Step 1: Left Rotate(10)")

        ui["wait_until"](t0 + 12.2)
        lr_pos_mid = {30: (4.45, 1.56), 20: (3.35, 0.72), 10: (2.25, -0.12)}
        animate_rotation_to(
            [
                (30, 2, lr_pos_mid[30], "R", "#FF6B6B"),
                (20, 1, lr_pos_mid[20], "L", "#FFD166"),
                (10, 0, lr_pos_mid[10], "L", "#7CE0F7"),
            ],
            [(30, 20, "#FFD166"), (20, 10, "#FFD166")],
            arc_start=(3.20, 0.45),
            arc_end=(2.10, 0.25),
            arc_angle=0.80,
            rot_label="Step 1: Left Rotate (10) -> LL",
            rot_col="#FFD166",
        )
        ui["set_mode_vars"]("Now reduced to straight LL! Step 2: Right Rotate Root (30)", "#FFD166", "30(+2) -> 20(+1) -> 10(0)  |  Step 2: Right Rotate(30)")

        ui["wait_until"](t0 + 18.2)
        lr_pos_post = {20: (3.35, 1.56), 10: (2.05, 0.56), 30: (4.65, 0.56)}
        animate_rotation_to(
            [
                (20, 0, lr_pos_post[20], "R", "#C3E88D"),
                (10, 0, lr_pos_post[10], "L", "#C3E88D"),
                (30, 0, lr_pos_post[30], "R", "#C3E88D"),
            ],
            [(20, 10, "#C3E88D"), (20, 30, "#C3E88D")],
            arc_start=(3.60, 1.35),
            arc_end=(4.75, 1.05),
            arc_angle=-0.85,
            rot_label="Step 2: Right Rotate (30)",
            rot_col="#C3E88D",
        )
        ui["set_trace"]("LR Double Rotation = Left(Child) then Right(Root)!", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Case 4 (RL Double Rotation: Right(30) -> Left(10)) ===
        t0, t_end = ui["start_voice"]("seg_05_rl_rotation")
        ui["set_status"]("Case 4: Right-Left (RL) Zig-Zag -> Right(Child) + Left(Root)", color="#FFD166")
        set_right_hdr("RL Case: 10 -> 30 -> 20 (2-Step Double Rotation)", "#FFD166")
        self.play(
            Transform(rot_hl, make_table_row_hl(LEFT_X, row_ys[3], color="#FFD166", height=0.27)),
            code_hl.animate.move_to(np.array([LEFT_X, code_ys[5], 0.0])),
            run_time=0.45,
        )

        rl_pos_pre = {10: (2.40, 1.56), 30: (4.35, 0.72), 20: (3.25, -0.12)}
        build_tree_instant(
            [
                (10, -1, rl_pos_pre[10], "L", "#7CE0F7"),
                (30, 0, rl_pos_pre[30], "R", "#58C4DD"),
            ],
            [(10, 30, "#4E68A3")],
            run_time=0.65,
        )
        ui["wait_until"](t0 + 5.2)
        add_node_to_tree(
            20, 0, rl_pos_pre[20], "L", 30, rl_pos_pre[30],
            {10: (-2, "L", "#FF6B6B"), 30: (1, "R", "#FFD166")},
            rl_pos_pre,
            edge_col="#FF6B6B",
            node_col="#FFD166",
        )
        ui["set_mode_vars"]("10.BF = -2 and Right Child 30.BF = +1  ->  Right-Left (RL)!", "#FF6B6B", "10(-2) -> 30(+1) -> 20(0)  |  Step 1: Right Rotate(30)")

        ui["wait_until"](t0 + 11.2)
        rl_pos_mid = {10: (2.25, 1.56), 20: (3.35, 0.72), 30: (4.45, -0.12)}
        animate_rotation_to(
            [
                (10, -2, rl_pos_mid[10], "L", "#FF6B6B"),
                (20, -1, rl_pos_mid[20], "R", "#FFD166"),
                (30, 0, rl_pos_mid[30], "R", "#7CE0F7"),
            ],
            [(10, 20, "#FFD166"), (20, 30, "#FFD166")],
            arc_start=(3.60, 0.45),
            arc_end=(4.60, 0.25),
            arc_angle=-0.80,
            rot_label="Step 1: Right Rotate (30) -> RR",
            rot_col="#FFD166",
        )
        ui["set_mode_vars"]("Reduced to straight RR! Step 2: Left Rotate Root (10)", "#FFD166", "10(-2) -> 20(-1) -> 30(0)  |  Step 2: Left Rotate(10)")

        ui["wait_until"](t0 + 16.5)
        rl_pos_post = {20: (3.35, 1.56), 10: (2.05, 0.56), 30: (4.65, 0.56)}
        animate_rotation_to(
            [
                (20, 0, rl_pos_post[20], "R", "#C3E88D"),
                (10, 0, rl_pos_post[10], "L", "#C3E88D"),
                (30, 0, rl_pos_post[30], "R", "#C3E88D"),
            ],
            [(20, 10, "#C3E88D"), (20, 30, "#C3E88D")],
            arc_start=(3.10, 1.35),
            arc_end=(1.95, 1.05),
            arc_angle=0.85,
            rot_label="Step 2: Left Rotate (10)",
            rot_col="#C3E88D",
        )
        ui["set_trace"]("RL Double Rotation = Right(Child) then Left(Root)!", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 6: Full 6-Node Insertion [10,20,30,40,50,25] with Subtree Transfer & Complexity ===
        t0, t_end = ui["start_voice"]("seg_06_full_complexity")
        ui["set_status"]("Multi-Node Build [10,20,30,40,50,25] & Complexity O(log n)", color=GREEN_C)
        set_right_hdr("Live Multi-Node AVL Tree + Subtree Transfer", GREEN_C)
        self.play(
            FadeOut(rot_hl),
            code_hl.animate.move_to(np.array([LEFT_X, code_ys[6], 0.0])),
            run_time=0.45,
        )

        # Step A: Balanced [10, 20, 30] -> insert 40, 50 -> RR on 30 -> [20(10, 40(30, 50))]
        full_p1 = {20: (2.75, 1.66), 10: (1.55, 0.94), 30: (3.95, 0.94), 40: (4.95, 0.22), 50: (5.85, -0.44)}
        build_tree_instant(
            [
                (20, -1, full_p1[20], "L", "#7CE0F7"),
                (10, 0, full_p1[10], "L", "#C3E88D"),
                (30, -1, full_p1[30], "R", "#7CE0F7"),
                (40, 0, full_p1[40], "R", "#58C4DD"),
            ],
            [(20, 10, "#4E68A3"), (20, 30, "#4E68A3"), (30, 40, "#4E68A3")],
            radius=0.21,
            run_time=0.75,
        )
        ui["set_mode_vars"]("Insert 50 -> 30.BF = -2 (RR) -> Rotate Left(30)!", "#FFD166", "Keys: [10, 20, 30, 40, 50]   |   Height Balanced!")
        add_node_to_tree(
            50, 0, full_p1[50], "R", 40, full_p1[40],
            {30: (-2, "R", "#FF6B6B"), 40: (-1, "R", "#7CE0F7"), 20: (-2, "L", "#7CE0F7")},
            full_p1,
            radius=0.21,
            edge_col="#FF6B6B",
            node_col="#FFD166",
        )

        # Rotate 30 -> 40(30, 50), then insert 25
        full_p2 = {20: (2.35, 1.66), 10: (1.15, 0.94), 40: (4.35, 0.94), 30: (3.45, 0.22), 50: (5.35, 0.22), 25: (2.75, -0.44)}
        animate_rotation_to(
            [
                (20, -1, full_p2[20], "L", "#7CE0F7"),
                (10, 0, full_p2[10], "L", "#C3E88D"),
                (40, 0, full_p2[40], "R", "#C3E88D"),
                (30, 0, full_p2[30], "L", "#C3E88D"),
                (50, 0, full_p2[50], "R", "#C3E88D"),
            ],
            [(20, 10, "#4E68A3"), (20, 40, "#4E68A3"), (40, 30, "#C3E88D"), (40, 50, "#C3E88D")],
            arc_start=(4.65, 0.65),
            arc_end=(3.60, 0.60),
            arc_angle=0.80,
            rot_label="Left Rotate (30)",
            rot_col="#C3E88D",
            radius=0.21,
        )

        ui["wait_until"](t0 + 7.2)
        add_node_to_tree(
            25, 0, full_p2[25], "L", 30, full_p2[30],
            {30: (1, "L", "#7CE0F7"), 40: (1, "R", "#7CE0F7"), 20: (-2, "L", "#FF6B6B")},
            full_p2,
            radius=0.21,
            edge_col="#FFD166",
            node_col="#FFD166",
        )
        ui["set_mode_vars"]("Insert 25 -> 20.BF = -2, 40.BF = +1 (RL!) -> Transfer 25 to 20.R!", "#FFD166", "Subtree [25] transfers cleanly from 30.L to 20.R!")

        ui["wait_until"](t0 + 13.5)
        full_p3 = {30: (3.35, 1.66), 20: (1.95, 0.84), 40: (4.75, 0.84), 10: (1.15, -0.04), 25: (2.75, -0.04), 50: (5.55, -0.04)}
        animate_rotation_to(
            [
                (30, 0, full_p3[30], "R", "#C3E88D"),
                (20, 0, full_p3[20], "L", "#C3E88D"),
                (40, -1, full_p3[40], "R", "#7CE0F7"),
                (10, 0, full_p3[10], "L", "#C3E88D"),
                (25, 0, full_p3[25], "R", "#FFD166"),
                (50, 0, full_p3[50], "R", "#C3E88D"),
            ],
            [(30, 20, "#C3E88D"), (30, 40, "#C3E88D"), (20, 10, "#4E68A3"), (20, 25, "#FFD166"), (40, 50, "#4E68A3")],
            arc_start=(3.95, 1.35),
            arc_end=(2.40, 1.15),
            arc_angle=0.75,
            rot_label="RL(20) + Subtree [25] Transfer",
            rot_col="#FFD166",
            radius=0.22,
        )
        ui["set_mode_vars"]("Balanced Height = 3!  Search / Insert / Delete = O(log n)", GREEN_C, "Root: 30 (BF:0)   |   All |BF| <= 1   |   Height = 3")
        ui["set_trace"]("Learn more at www.codernaccotax.co.in", color=GREEN_C)

        ui["wait_until"](t0 + 23.0)
        self.play(Circumscribe(comp_box, color=GREEN_C), Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"), Circumscribe(ui["trace_box"], color=GREEN_C), run_time=1.3)
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "13_avl_tree_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        AVLTreeBengali().render()
