import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
from manim import *
from intro_music import generate_showcase_music
from logo_animation import SCALE, compute_logo_circles
from logo_assemble import make_shaded_circle


class LogoShowcase(Scene):
    def construct(self):
        music_path = generate_showcase_music(
            ROOT_DIR / "media" / "audio" / "logo_showcase.wav",
            duration=15.1,
        )
        self.add_sound(str(music_path))

        # [(1, c1), (1, c1), (2, c2), ..., (21, c21)]
        logo_specs = compute_logo_circles()
        total = len(logo_specs)

        # Act 1: Ripple concentric wireframe rings outward from the center
        wireframes: list[Circle] = []
        for idx, (radius, _) in enumerate(logo_specs):
            z_idx = total - 1 - idx
            ring = Circle(
                radius=radius * SCALE,
                color=WHITE,
                fill_opacity=0.0,
                stroke_width=1.6,
                stroke_opacity=0.85,
            ).move_to(ORIGIN)
            ring.set_z_index(z_idx)
            wireframes.append(ring)

        self.play(
            LaggedStart(
                *[GrowFromCenter(ring) for ring in wireframes],
                lag_ratio=0.14,
            ),
            run_time=2.4,
        )
        self.wait(0.4)

        # Act 2: Swirl each ring along a curved arc into its Fibonacci tangent position
        swirl_anims = []
        for idx, (radius, center) in enumerate(logo_specs):
            z_idx = total - 1 - idx
            target_ring = Circle(
                radius=radius * SCALE,
                color=WHITE,
                fill_opacity=0.0,
                stroke_width=1.5,
                stroke_opacity=0.82,
            ).move_to(center * SCALE)
            target_ring.set_z_index(z_idx)
            swirl_anims.append(
                Transform(
                    wireframes[idx],
                    target_ring,
                    path_arc=PI / 2,
                    rate_func=smooth,
                )
            )

        self.play(
            LaggedStart(*reversed(swirl_anims), lag_ratio=0.12),
            run_time=3.2,
        )
        self.wait(0.3)

        # Act 3: Bloom the navy-to-silver radial shading from the inner core outward
        fill_groups: list[VGroup] = []
        fill_anims = []
        for idx, (radius, center) in enumerate(logo_specs):
            z_idx = total - 1 - idx
            shaded = make_shaded_circle(
                radius=radius * SCALE,
                center=center * SCALE,
                z_index=z_idx,
                stroke_width=1.5,
            )
            fill_layers = shaded[0]
            fill_groups.append(fill_layers)
            fill_anims.append(FadeIn(fill_layers, rate_func=smooth))

        # Pulse a subtle outer aura ring as the color wave finishes
        outer_radius = logo_specs[-1][0] * SCALE
        aura = Circle(
            radius=outer_radius,
            color="#9694B9",
            fill_opacity=0.0,
            stroke_width=3.0,
            stroke_opacity=0.7,
        ).move_to(ORIGIN)

        self.play(
            LaggedStart(*fill_anims, lag_ratio=0.15),
            run_time=2.6,
        )
        self.play(
            aura.animate.scale(1.18).set_stroke(opacity=0.0),
            run_time=0.9,
            rate_func=rush_from,
        )
        self.remove(aura)

        # Act 4: Lift logo and reveal "Coder & AccoTax" and "Since 1998"
        assembled_logo = VGroup(
            *[VGroup(fill_groups[i], wireframes[i]) for i in range(total)]
        )
        self.play(
            assembled_logo.animate.scale(0.76).shift(UP * 0.88),
            run_time=1.0,
            rate_func=smooth,
        )

        brand_text = Text("Coder & AccoTax", font_size=48, color=WHITE, weight=BOLD)
        accent_line = Line(
            LEFT * (brand_text.width * 0.52),
            RIGHT * (brand_text.width * 0.52),
            color="#9694B9",
            stroke_width=2.5,
        ).next_to(assembled_logo, DOWN, buff=0.26)
        brand_text.next_to(accent_line, DOWN, buff=0.24)

        since_text = Text("Since 1998", font_size=24, color="#B1AFCB")
        since_text.next_to(brand_text, DOWN, buff=0.20)

        self.play(
            Create(accent_line),
            Write(brand_text),
            run_time=1.5,
        )
        self.play(
            FadeIn(since_text, shift=UP * 0.14, rate_func=smooth),
            run_time=0.7,
        )
        self.wait(2.1)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        LogoShowcase().render()
