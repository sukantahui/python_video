import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from manim import *


class MyVideo(Scene):
    def construct(self):
        c = Circle(color=BLUE, fill_opacity=0.5)
        self.play(Create(c))

        s = Square(color=GREEN, fill_opacity=0.5)
        self.play(Transform(c, s))
        self.play(Rotate(c, PI))

        label = Text("Manim Ready!", font_size=36).next_to(c, DOWN)
        self.play(FadeIn(label))
        self.wait(1)
