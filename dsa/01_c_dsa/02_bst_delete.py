"""Manim animation demonstrating BST deletion of a node with two child subtrees,
synchronized to an automated English voiceover explaining the deletion rule.

Demonstrates Case 3 deletion in a Binary Search Tree (BST):
  - Target node (50) has both left (30) and right (70) children, and both
    children have their own subtrees (including grandchildren).
  - Explains the BST invariant and why 50 cannot simply be removed.
  - Finds the Inorder Successor (leftmost node in the right subtree: 60).
  - Preserves the successor's right child (65).
  - Copies 60 into node 50, removes old 60, and promotes 65 to 70.left.
  - Walks through the sorted inorder traversal to verify BST validity.
"""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from dataclasses import dataclass
from pathlib import Path
import time
from manim import *
from bst_voiceover import generate_voiceover_clips, load_existing_clips

MAX_TREE_WIDTH = 12.2
TOP_Y = 1.70
LEVEL_DY = 1.22
NODE_RADIUS = 0.34


@dataclass
class BSTNode:
    value: int
    depth: int
    pos: np.ndarray | None = None
    mobject: VGroup | None = None
    parent_edge: Line | None = None
    left: "BSTNode | None" = None
    right: "BSTNode | None" = None


def build_sample_bst() -> BSTNode:
    """Build a 12-node BST where node 50 has multi-level left and right subtrees."""
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 65, 90]

    def insert(node: BSTNode | None, val: int, depth: int = 0) -> BSTNode:
        if node is None:
            return BSTNode(value=val, depth=depth)
        if val < node.value:
            node.left = insert(node.left, val, depth + 1)
        else:
            node.right = insert(node.right, val, depth + 1)
        return node

    root: BSTNode | None = None
    for v in values:
        root = insert(root, v)
    assert root is not None
    return root


def assign_inorder_positions(root: BSTNode) -> dict[int, BSTNode]:
    """Assign non-overlapping (x, y) coordinates via inorder indexing."""
    ordered: list[BSTNode] = []

    def inorder(node: BSTNode | None) -> None:
        if node is None:
            return
        inorder(node.left)
        ordered.append(node)
        inorder(node.right)

    inorder(root)
    count = len(ordered)
    dx = min(1.12, MAX_TREE_WIDTH / max(1, count - 1))

    nodes_by_val: dict[int, BSTNode] = {}
    for idx, node in enumerate(ordered):
        x = (idx - (count - 1) / 2.0) * dx
        y = TOP_Y - node.depth * LEVEL_DY
        node.pos = np.array([x, y, 0.0])
        nodes_by_val[node.value] = node

    return nodes_by_val


def make_node_mobject(value: int, pos: np.ndarray) -> VGroup:
    """Create a circle with centered integer label."""
    circle = Circle(
        radius=NODE_RADIUS,
        color=BLUE_C,
        fill_color=BLUE_E,
        fill_opacity=0.88,
        stroke_width=3,
    )
    label = Text(str(value), font_size=24, color=WHITE)
    return VGroup(circle, label).move_to(pos)


def make_edge(parent_pos: np.ndarray, child_pos: np.ndarray) -> Line:
    """Create a connecting line between parent and child circle rims."""
    direction = child_pos - parent_pos
    unit = direction / np.linalg.norm(direction)
    return Line(
        parent_pos + unit * NODE_RADIUS,
        child_pos - unit * NODE_RADIUS,
        color=GREY_B,
        stroke_width=2.6,
    )


class BSTDeleteTwoChildren(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        clips = load_existing_clips(root_dir / "media" / "audio" / "bst_voiceover_aiawaaz")
        if clips is None:
            clips = generate_voiceover_clips(root_dir / "media" / "audio" / "bst_voiceover")
        clip_map = {seg_id: (wav_path, dur) for seg_id, wav_path, dur, _ in clips}

        bst_root = build_sample_bst()
        nodes = assign_inorder_positions(bst_root)

        title = Text("BST Deletion: Node With Subtrees Having Children", font_size=32, color=WHITE)
        title.to_edge(UP, buff=0.28)
        status = Text("Initial Binary Search Tree", font_size=24, color="#B1AFCB")
        status.next_to(title, DOWN, buff=0.18)

        # Build visual edges and nodes
        all_edges = VGroup()
        all_nodes = VGroup()

        def create_visuals(node: BSTNode | None) -> None:
            if node is None or node.pos is None:
                return
            node.mobject = make_node_mobject(node.value, node.pos)
            all_nodes.add(node.mobject)
            for child in (node.left, node.right):
                if child is not None and child.pos is not None:
                    edge = make_edge(node.pos, child.pos)
                    child.parent_edge = edge
                    all_edges.add(edge)
                    create_visuals(child)

        create_visuals(bst_root)

        def start_voice(seg_id: str) -> float:
            """Attach segment audio at current scene time and return its end timestamp."""
            wav_path, dur = clip_map[seg_id]
            self.add_sound(str(wav_path))
            return self.renderer.time + dur + 0.45

        def finish_voice(end_time: float) -> None:
            """Pad remaining speech duration before advancing to the next segment."""
            rem = end_time - self.renderer.time
            if rem > 0.05:
                self.wait(rem)

        def set_status(msg: str, color: str = YELLOW, run_time: float = 0.5) -> None:
            new_s = Text(msg, font_size=24, color=color).next_to(title, DOWN, buff=0.18)
            self.play(Transform(status, new_s), run_time=run_time)

        # --- Segment 1: Intro & Initial Tree ---
        t_end = start_voice("seg_01_intro")
        self.play(FadeIn(title), FadeIn(status), run_time=1.0)
        self.play(Create(all_edges), FadeIn(all_nodes, scale=0.9), run_time=2.5)
        # Gently pulse depth layers so viewer sees children and grandchildren
        for depth_vals in ([50], [30, 70], [20, 40, 60, 80], [10, 25, 35, 65, 90]):
            self.play(
                *[nodes[v].mobject[0].animate.set_stroke("#9694B9", width=5) for v in depth_vals],
                run_time=0.55,
            )
            self.play(
                *[nodes[v].mobject[0].animate.set_stroke(BLUE_C, width=3) for v in depth_vals],
                run_time=0.35,
            )
        finish_voice(t_end)

        # --- Segment 2: Target 50 & BST Rule ---
        t_end = start_voice("seg_02_target")
        target = nodes[50]
        left_subtree_vals = [30, 20, 40, 10, 25, 35]
        right_subtree_vals = [70, 60, 80, 65, 90]

        set_status("Step 1: Delete node 50 (children 30 & 70 also have children)", color="#FF6B6B")
        self.play(
            target.mobject[0].animate.set_stroke("#FF6B6B", width=6).set_fill("#8B1E24", opacity=0.9),
            run_time=1.0,
        )
        self.wait(1.2)

        # Highlight left subtree, then right subtree, and show BST rule
        rule_text = Text("BST Rule: Left Subtree < Node < Right Subtree", font_size=22, color="#EAEAF2")
        rule_text.to_edge(DOWN, buff=0.38)
        rule_box = SurroundingRectangle(rule_text, color=GREY_C, buff=0.18, corner_radius=0.1)

        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(TEAL_C, width=5) for v in left_subtree_vals],
            FadeIn(rule_box),
            Write(rule_text),
            run_time=2.0,
        )
        self.wait(2.2)
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(PURPLE_B, width=5) for v in right_subtree_vals],
            run_time=2.0,
        )
        finish_voice(t_end)

        # Reset subtree borders cleanly
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(BLUE_C, width=3) for v in left_subtree_vals + right_subtree_vals],
            run_time=0.5,
        )

        # --- Segment 3: Deletion Rule & Finding Inorder Successor (70 -> 60) ---
        t_end = start_voice("seg_03_rule")
        set_status("Rule: Replace with Inorder Successor (right once -> leftmost)", color="#FFD166")
        rule2 = Text("Inorder Successor = Smallest value in right subtree", font_size=22, color="#FFD166")
        rule2.to_edge(DOWN, buff=0.38)
        rule2_box = SurroundingRectangle(rule2, color="#FFD166", buff=0.18, corner_radius=0.1)
        self.play(Transform(rule_text, rule2), Transform(rule_box, rule2_box), run_time=0.8)

        pointer = Circle(radius=NODE_RADIUS + 0.09, color="#FFD166", stroke_width=4).move_to(target.pos)
        self.play(Create(pointer), run_time=0.6)
        self.wait(2.0)

        node_70 = nodes[70]
        successor = nodes[60]
        child_65 = nodes[65]

        self.play(pointer.animate.move_to(node_70.pos), run_time=1.3)
        self.wait(1.0)
        self.play(pointer.animate.move_to(successor.pos), run_time=1.3)
        self.play(
            successor.mobject[0].animate.set_stroke("#FFD166", width=5).set_fill("#7A5C00", opacity=0.9),
            run_time=0.7,
        )
        finish_voice(t_end)

        # --- Segment 4: Inspecting Successor's Right Child (65) ---
        t_end = start_voice("seg_04_child65")
        set_status("Successor 60 has no left child, but has right child 65", color="#4ECDC4")
        rule3 = Text("Keep successor's right child (65) attached when moving 60", font_size=22, color="#4ECDC4")
        rule3.to_edge(DOWN, buff=0.38)
        rule3_box = SurroundingRectangle(rule3, color="#4ECDC4", buff=0.18, corner_radius=0.1)
        self.play(Transform(rule_text, rule3), Transform(rule_box, rule3_box), run_time=0.8)

        self.play(
            child_65.mobject[0].animate.set_stroke("#4ECDC4", width=6),
            child_65.parent_edge.animate.set_stroke("#4ECDC4", width=4.5),
            run_time=1.5,
        )
        finish_voice(t_end)

        # --- Segment 5: Copy 60 into Node 50 ---
        t_end = start_voice("seg_05_copy")
        set_status("Step 2: Copy successor 60 into target node 50", color=GREEN_C)

        moving_label = successor.mobject[1].copy()
        target_label_new = Text("60", font_size=24, color=WHITE).move_to(target.pos)
        self.play(
            FadeOut(target.mobject[1]),
            Transform(moving_label, target_label_new),
            run_time=1.8,
        )
        target.mobject.remove(target.mobject[1])
        target.mobject.add(moving_label)
        self.play(
            target.mobject[0].animate.set_stroke(GREEN_C, width=5).set_fill(BLUE_E, opacity=0.88),
            FadeOut(pointer),
            run_time=0.8,
        )
        # Briefly show left (< 60) and right (> 60) validity
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(TEAL_C, width=4) for v in left_subtree_vals],
            *[nodes[v].mobject[0].animate.set_stroke(GREEN_C, width=4) for v in right_subtree_vals],
            run_time=1.4,
        )
        finish_voice(t_end)

        # --- Segment 6: Delete Old 60 & Promote 65 to 70.left ---
        t_end = start_voice("seg_06_relink")
        set_status("Step 3: Remove old 60 and promote 65 to 70.left", color="#FFD166")
        assert successor.pos is not None
        assert node_70.pos is not None
        assert successor.parent_edge is not None
        assert child_65.parent_edge is not None

        new_edge_70_to_65 = make_edge(node_70.pos, successor.pos)
        self.play(
            FadeOut(successor.mobject, scale=0.6),
            FadeOut(successor.parent_edge),
            FadeOut(child_65.parent_edge),
            run_time=1.2,
        )
        self.play(
            child_65.mobject.animate.move_to(successor.pos),
            Create(new_edge_70_to_65),
            run_time=1.5,
        )
        self.play(
            *[nodes[v].mobject[0].animate.set_stroke(BLUE_C, width=3) for v in left_subtree_vals + [50, 70, 80, 65, 90]],
            run_time=0.7,
        )
        finish_voice(t_end)

        # --- Segment 7: Verify Sorted Inorder Traversal ---
        t_end = start_voice("seg_07_verify")
        set_status("Deletion Complete — Valid BST Preserved!", color=GREEN_C)

        inorder_vals = [10, 20, 25, 30, 35, 40, 60, 65, 70, 80, 90]
        inorder_text = Text(
            "Inorder: 10, 20, 25, 30, 35, 40, 60, 65, 70, 80, 90",
            font_size=22,
            color=GREEN_C,
        ).to_edge(DOWN, buff=0.38)
        inorder_box = SurroundingRectangle(inorder_text, color=GREEN_D, buff=0.18, corner_radius=0.1)

        self.play(
            Transform(rule_text, inorder_text),
            Transform(rule_box, inorder_box),
            run_time=1.0,
        )

        # Pulse each node in sorted inorder order as it is read aloud
        for val in inorder_vals:
            mob = target.mobject if val == 60 else nodes[val].mobject
            self.play(mob[0].animate.set_stroke(GREEN_C, width=6), run_time=0.32)
            self.play(mob[0].animate.set_stroke(BLUE_C, width=3), run_time=0.22)

        finish_voice(t_end)
        self.wait(1.2)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        BSTDeleteTwoChildren().render()
