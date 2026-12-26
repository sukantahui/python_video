import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from manim import *
from logo_animation import RADII_ASC, SCALE, compute_logo_circles

LINEUP_SCALE = 11.4 / (2 * sum(RADII_ASC))

OUTER_BLUE = ManimColor("#2E3C7C")
INNER_GLOW = ManimColor("#EAEAF2")
GRADIENT_STEPS = 56


def make_shaded_circle(
    radius: float,
    center: np.ndarray,
    z_index: int = 0,
    stroke_width: float = 1.4,
    stroke_opacity: float = 0.8,
) -> VGroup:
    """Create a circle with a radial navy-to-silver gradient fill and thin white border."""
    layers = VGroup()
    for step in range(GRADIENT_STEPS):
        # frac goes from 1.0 (outer edge, dark navy) down to ~0.04 (center, bright glow)
        t = step / (GRADIENT_STEPS - 1)
        frac = 1.0 - t * 0.96
        color = interpolate_color(OUTER_BLUE, INNER_GLOW, t**1.35)
        ring = Circle(
            radius=radius * frac,
            color=color,
            fill_color=color,
            fill_opacity=1.0,
            stroke_width=0,
        ).move_to(center)
        ring.set_z_index(z_index)
        layers.add(ring)

    border = Circle(
        radius=radius,
        color=WHITE,
        fill_opacity=0.0,
        stroke_width=stroke_width,
        stroke_opacity=stroke_opacity,
    ).move_to(center)
    border.set_z_index(z_index)

    group = VGroup(layers, border)
    group.set_z_index(z_index)
    return group


class LogoAssemble(Scene):
    def construct(self):
        # [(1, c1), (1, c1), (2, c2), ..., (21, c21)]
        logo_specs = compute_logo_circles()
        total = len(logo_specs)

        # Stage 1: Build the colored circles one after another in a horizontal row
        lineup_groups: list[VGroup] = []
        temp_row = VGroup(
            *[
                Circle(radius=radius * LINEUP_SCALE)
                for radius, _ in logo_specs
            ]
        ).arrange(RIGHT, buff=0.14).move_to(ORIGIN)

        for idx, (radius, _) in enumerate(logo_specs):
            z_idx = total - 1 - idx
            pos = temp_row[idx].get_center()
            shaded = make_shaded_circle(
                radius=radius * LINEUP_SCALE,
                center=pos,
                z_index=z_idx,
                stroke_width=1.4,
            )
            lineup_groups.append(shaded)

        for idx, shaded in enumerate(lineup_groups):
            fill_layers, border = shaded[0], shaded[1]
            run_t = 0.75 if idx < 4 else 1.0
            self.play(
                AnimationGroup(
                    Create(border),
                    FadeIn(fill_layers, rate_func=rush_into),
                    lag_ratio=0.15,
                ),
                run_time=run_t,
            )

        self.wait(0.8)

        # Stage 2: Move each circle one by one (21 down to 1) to form the final logo
        for idx in range(total - 1, -1, -1):
            radius, center = logo_specs[idx]
            z_idx = total - 1 - idx
            target = make_shaded_circle(
                radius=radius * SCALE,
                center=center * SCALE,
                z_index=z_idx,
                stroke_width=1.5,
            )
            self.play(Transform(lineup_groups[idx], target), run_time=1.3, rate_func=smooth)

        # Stage 3: Lift the completed logo slightly and reveal the brand name
        assembled_logo = VGroup(*lineup_groups)
        self.play(
            assembled_logo.animate.scale(0.82).shift(UP * 0.65),
            run_time=1.0,
            rate_func=smooth,
        )

        brand_text = Text("Coder & AccoTax", font_size=52, color=WHITE, weight=BOLD)
        brand_text.next_to(assembled_logo, DOWN, buff=0.45)
        self.play(Write(brand_text), run_time=1.8)

        self.wait(2.5)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        LogoAssemble().render()
