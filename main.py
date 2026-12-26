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
