import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from manim import *

# Radii in build order (Fibonacci sequence)
RADII_ASC = [1, 1, 2, 3, 5, 8, 13, 21]
SCALE = 3.4 / 21.0


def compute_logo_circles() -> list[tuple[int, np.ndarray]]:
    """Return [(radius, center), ...] ordered from smallest (1) to largest (21).

    Starting from the largest circle (r=21) centered at ORIGIN, each smaller circle
    is internally tangent to the previous one, rotating 90 degrees clockwise per step:
    UP -> RIGHT -> DOWN -> LEFT.
    """
    radii_desc = list(reversed(RADII_ASC))
    # Manim coordinates: +Y is UP, +X is RIGHT
    tangent_dirs = [UP, RIGHT, DOWN, LEFT]

    center = np.array([0.0, 0.0, 0.0])
    desc_specs: list[tuple[int, np.ndarray]] = [(radii_desc[0], center.copy())]

    for i in range(1, len(radii_desc)):
        direction = tangent_dirs[(i - 1) % 4]
        offset = (radii_desc[i - 1] - radii_desc[i]) * direction
        center = center + offset
        desc_specs.append((radii_desc[i], center.copy()))

    return list(reversed(desc_specs))


class LogoAnimation(Scene):
    def construct(self):
        circle_specs = compute_logo_circles()

        circles = VGroup()
        for idx, (radius, center) in enumerate(circle_specs):
            circle = Circle(
                radius=radius * SCALE,
                color=WHITE,
                fill_opacity=0,
                stroke_width=2.5,
            ).move_to(center * SCALE)
            # Rotate start angle slightly on the second r=1 so both draws remain visible
            if idx == 1:
                circle.rotate(PI, about_point=circle.get_center())
            circles.add(circle)

        # Animate drawing each wireframe circle very slowly from 1, 1, 2, 3, 5, 8, 13, 21
        run_times = [2.0, 2.0, 2.2, 2.6, 3.0, 3.2, 3.6, 4.0]
        for circle, run_t in zip(circles, run_times):
            self.play(Create(circle), run_time=run_t, rate_func=smooth)

        # Hold on the finished wireframe logo
        self.wait(2.0)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        LogoAnimation().render()
