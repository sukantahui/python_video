import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from manim import *


class MoveArrow(Scene):
    def construct(self):
        # Create an arrow on the left side of the screen
        arrow = Arrow(start=LEFT * 3, end=LEFT * 0.5, color=YELLOW, buff=0)
        self.play(GrowArrow(arrow))

        # Move the arrow horizontally to the right
        self.play(arrow.animate.shift(RIGHT * 4))

        # Move the arrow up and slightly left, then back to the center
        self.play(arrow.animate.shift(UP * 1.5 + LEFT * 2))
        self.play(arrow.animate.move_to(ORIGIN))
        self.wait(1)
