import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from dataclasses import dataclass
from manim import *

DATA = [35, 27, 89, 11, 72, 56, 10, 67, 23, 79, 11, 36, 80,12]

MAX_TREE_WIDTH = 12.4
MAX_TREE_HEIGHT = 4.5
TOP_Y = 2.05
DEFAULT_RADIUS = 0.32


@dataclass
class TreeNode:
    value: int
    depth: int
    pos: np.ndarray | None = None
    mobject: VGroup | None = None
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


def insert_logical(root: TreeNode | None, value: int, depth: int = 0) -> tuple[TreeNode, bool]:
    """Insert value into logical BST; returns (root, was_inserted)."""
    if root is None:
        return TreeNode(value=value, depth=depth), True
    if value == root.value:
        return root, False
    if value < root.value:
        root.left, inserted = insert_logical(root.left, value, depth + 1)
    else:
        root.right, inserted = insert_logical(root.right, value, depth + 1)
    return root, inserted


def assign_positions(root: TreeNode | None) -> float:
    """Assign non-overlapping inorder positions and return node radius."""
    if root is None:
        return DEFAULT_RADIUS

    ordered: list[TreeNode] = []

    def inorder(node: TreeNode | None) -> None:
        if node is None:
            return
        inorder(node.left)
        ordered.append(node)
        inorder(node.right)

    inorder(root)
    count = len(ordered)
    max_depth = max(node.depth for node in ordered)

    dx = min(1.1, MAX_TREE_WIDTH / max(1, count - 1))
    dy = min(1.1, MAX_TREE_HEIGHT / max(1, max_depth))
    radius = min(DEFAULT_RADIUS, dx * 0.38, dy * 0.38)

    for idx, node in enumerate(ordered):
        x = (idx - (count - 1) / 2.0) * dx
        y = TOP_Y - node.depth * dy
        node.pos = np.array([x, y, 0.0])

    return radius


def make_node_mobject(value: int, pos: np.ndarray, radius: float) -> VGroup:
    """Create a circle with centered value text."""
    circle = Circle(
        radius=radius,
        color=BLUE_C,
        fill_color=BLUE_E,
        fill_opacity=0.85,
        stroke_width=3,
    )
    font_size = max(14, int(24 * (radius / DEFAULT_RADIUS)))
    label = Text(str(value), font_size=font_size, color=WHITE)
    return VGroup(circle, label).move_to(pos)


def make_edge(parent_pos: np.ndarray, child_pos: np.ndarray, radius: float) -> Line:
    """Create a line connecting the rims of parent and child nodes."""
    direction = child_pos - parent_pos
    unit = direction / np.linalg.norm(direction)
    start = parent_pos + unit * radius
    end = child_pos - unit * radius
    return Line(start, end, color=GREY_B, stroke_width=2.5)


class BinaryTreeScene(Scene):
    def construct(self):
        # Precompute non-overlapping positions for all unique values in DATA
        logical_root: TreeNode | None = None
        for val in DATA:
            logical_root, _ = insert_logical(logical_root, val)
        radius = assign_positions(logical_root)

        title = Text("Binary Search Tree Construction", font_size=34, color=WHITE)
        title.to_edge(UP, buff=0.3)
        self.play(FadeIn(title), run_time=0.5)

        # Display the input data strip at the bottom, scaled to fit the frame
        array_items = VGroup(
            *[Text(str(val), font_size=22, color=GREY_A) for val in DATA]
        ).arrange(RIGHT, buff=0.32)
        array_box = SurroundingRectangle(array_items, color=GREY_D, buff=0.18, corner_radius=0.1)
        array_group = VGroup(array_box, array_items)
        if array_group.width > 13.0:
            array_group.scale_to_fit_width(13.0)
        array_group.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(array_group), run_time=0.5)

        status = Text("Starting...", font_size=24, color=YELLOW).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(status), run_time=0.2)

        # Map each unique value to its precomputed position
        pos_by_value: dict[int, np.ndarray] = {}

        def collect_positions(node: TreeNode | None) -> None:
            if node is None:
                return
            if node.pos is not None:
                pos_by_value[node.value] = node.pos
            collect_positions(node.left)
            collect_positions(node.right)

        collect_positions(logical_root)

        root: TreeNode | None = None

        for idx, value in enumerate(DATA):
            item_label = array_items[idx]
            highlight = SurroundingRectangle(item_label, color=YELLOW, buff=0.08)
            new_status = Text(f"Inserting {value}", font_size=24, color=YELLOW).next_to(
                title, DOWN, buff=0.2
            )
            self.play(
                Create(highlight),
                item_label.animate.set_color(YELLOW),
                Transform(status, new_status),
                run_time=0.35,
            )

            if root is None:
                pos = pos_by_value[value]
                node_mob = make_node_mobject(value, pos, radius)
                root = TreeNode(value=value, depth=0, pos=pos, mobject=node_mob)
                self.play(FadeIn(node_mob, scale=0.8), run_time=0.5)
                self.play(
                    FadeOut(highlight),
                    item_label.animate.set_color(GREEN_C),
                    run_time=0.25,
                )
                continue

            curr = root
            while True:
                self.play(curr.mobject[0].animate.set_stroke(YELLOW, width=5), run_time=0.2)
                self.play(curr.mobject[0].animate.set_stroke(BLUE_C, width=3), run_time=0.15)

                if value == curr.value:
                    dup_status = Text(
                        f"{value} is a duplicate (skipped)", font_size=24, color=ORANGE
                    ).next_to(title, DOWN, buff=0.2)
                    self.play(
                        Transform(status, dup_status),
                        curr.mobject[0].animate.set_stroke(ORANGE, width=5),
                        run_time=0.4,
                    )
                    self.wait(0.4)
                    self.play(
                        curr.mobject[0].animate.set_stroke(BLUE_C, width=3),
                        FadeOut(highlight),
                        item_label.animate.set_color(ORANGE),
                        run_time=0.3,
                    )
                    break

                go_left = value < curr.value
                next_node = curr.left if go_left else curr.right
                if next_node is not None:
                    curr = next_node
                    continue

                child_pos = pos_by_value[value]
                edge = make_edge(curr.pos, child_pos, radius)
                node_mob = make_node_mobject(value, child_pos, radius)
                new_node = TreeNode(
                    value=value, depth=curr.depth + 1, pos=child_pos, mobject=node_mob
                )

                if go_left:
                    curr.left = new_node
                else:
                    curr.right = new_node

                self.play(Create(edge), FadeIn(node_mob, scale=0.8), run_time=0.45)
                self.play(
                    FadeOut(highlight),
                    item_label.animate.set_color(GREEN_C),
                    run_time=0.25,
                )
                break

        done_status = Text("Binary Search Tree Complete", font_size=24, color=GREEN_C).next_to(
            title, DOWN, buff=0.2
        )
        self.play(Transform(status, done_status), run_time=0.4)
        self.wait(1.5)


if __name__ == "__main__":
    # Quality options: "low_quality" (480p15), "medium_quality" (720p30),
    # "high_quality" (1080p60), "production_quality" (1440p60), "fourk_quality" (4K60)
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        BinaryTreeScene().render()
