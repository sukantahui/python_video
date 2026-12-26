import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
from manim import *
from intro_music import generate_intro_music
from logo_animation import SCALE, compute_logo_circles
from logo_assemble import OUTER_BLUE, make_shaded_circle


def make_soft_halo(radius: float) -> VGroup:
    """Create a subtle ambient radial glow behind the logo."""
    halo = VGroup()
    steps = 20
    for i in range(steps):
        t = i / (steps - 1)
        ring_r = radius * (0.4 + 1.05 * t)
        opacity = 0.045 * ((1.0 - t) ** 2)
        circle = Circle(
            radius=ring_r,
            color=OUTER_BLUE,
            fill_color=OUTER_BLUE,
            fill_opacity=opacity,
            stroke_width=0,
        )
        circle.set_z_index(-2)
        halo.add(circle)
    return halo


class YouTubeIntro(Scene):
    def construct(self):
        # Generate soothing ambient soundtrack in Python and attach it from t=0
        music_path = generate_intro_music(
            ROOT_DIR / "media" / "audio" / "youtube_intro.wav",
            duration=12.5,
        )
        self.add_sound(str(music_path))

        logo_specs = compute_logo_circles()
        total = len(logo_specs)

        # Soft ambient glow centered behind the logo
        outer_r = logo_specs[-1][0] * SCALE
        halo = make_soft_halo(outer_r).shift(UP * 0.65)

        # Build the logo circles already in their calm, final symmetry (lifted slightly)
        shaded_groups: list[VGroup] = []
        for idx, (radius, center) in enumerate(logo_specs):
            z_idx = total - 1 - idx
            shaded = make_shaded_circle(
                radius=radius * SCALE * 0.78,
                center=center * SCALE * 0.78 + UP * 0.65,
                z_index=z_idx,
                stroke_width=1.2,
                stroke_opacity=0.45,
            )
            shaded_groups.append(shaded)

        # Act 1: Ambient glow and innermost core emerge gently
        self.play(
            FadeIn(halo, run_time=2.0, rate_func=smooth),
            FadeIn(shaded_groups[0], scale=0.85, run_time=1.8, rate_func=smooth),
        )

        # Act 2: Remaining Fibonacci spheres bloom outward like slow ripples on still water
        ripple_anims = [
            FadeIn(group, scale=0.90, rate_func=smooth)
            for group in shaded_groups[1:]
        ]
        self.play(
            LaggedStart(*ripple_anims, lag_ratio=0.28),
            run_time=4.8,
        )

        # Act 3: Soft, unhurried brand reveal floating upward beneath the logo
        logo_group = VGroup(*shaded_groups)
        brand_title = Text(
            "Coder & AccoTax",
            font_size=46,
            color="#F2F2F8",
        ).next_to(logo_group, DOWN, buff=0.55)

        brand_sub = Text(
            "Code  ·  Accounts  ·  Tax",
            font_size=22,
            color="#9E9CBF",
        ).next_to(brand_title, DOWN, buff=0.22)

        self.play(
            LaggedStart(
                FadeIn(brand_title, shift=UP * 0.16, rate_func=smooth),
                FadeIn(brand_sub, shift=UP * 0.12, rate_func=smooth),
                lag_ratio=0.35,
            ),
            run_time=2.4,
        )

        # Act 4: Gentle breathing pulse on the halo before resting
        self.play(
            halo.animate.scale(1.06),
            run_time=1.8,
            rate_func=there_and_back,
        )
        self.wait(1.5)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        YouTubeIntro().render()
