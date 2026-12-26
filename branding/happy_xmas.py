import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import numpy as np
from manim import *
from intro_music import generate_xmas_music
from youtube_intro_full import (
    CANVAS_H,
    CANVAS_W,
    DOT_RADIUS_PX,
    build_dot_kernel,
    sample_portrait_dots,
    splat_dots,
)

SANTA_CENTER = np.array([0.0, 0.72, 0.0])
SANTA_RADIUS_UNITS = 2.50


def make_xmas_tree(scale: float = 1.0) -> VGroup:
    """Build a colorful layered Christmas tree with ornaments and a star topper."""
    trunk = Rectangle(
        width=0.34,
        height=0.45,
        color="#7F4F24",
        fill_color="#7F4F24",
        fill_opacity=1.0,
        stroke_width=0,
    ).move_to(np.array([0.0, 0.22, 0.0]))

    tier1 = Polygon(
        [-1.05, 0.42, 0.0],
        [1.05, 0.42, 0.0],
        [0.0, 1.48, 0.0],
        color="#1B6B3A",
        fill_color="#1B6B3A",
        fill_opacity=1.0,
        stroke_width=0,
    )
    tier2 = Polygon(
        [-0.84, 1.08, 0.0],
        [0.84, 1.08, 0.0],
        [0.0, 2.08, 0.0],
        color="#238649",
        fill_color="#238649",
        fill_opacity=1.0,
        stroke_width=0,
    )
    tier3 = Polygon(
        [-0.60, 1.72, 0.0],
        [0.60, 1.72, 0.0],
        [0.0, 2.66, 0.0],
        color="#2D9E59",
        fill_color="#2D9E59",
        fill_opacity=1.0,
        stroke_width=0,
    )

    star = Star(
        n=5,
        outer_radius=0.22,
        inner_radius=0.09,
        color="#FFD166",
        fill_color="#FFD166",
        fill_opacity=1.0,
        stroke_width=0,
    ).move_to(np.array([0.0, 2.74, 0.0]))

    ornament_specs = [
        (-0.48, 0.68, "#E63946"),
        (0.05, 0.78, "#FFD166"),
        (0.52, 0.64, "#4CC9F0"),
        (-0.34, 1.32, "#FFD166"),
        (0.32, 1.28, "#E63946"),
        (-0.18, 1.92, "#4CC9F0"),
        (0.20, 1.88, "#FFFFFF"),
        (0.0, 2.26, "#FFD166"),
    ]
    ornaments = VGroup(
        *[
            Dot(
                point=np.array([x, y, 0.0]),
                radius=0.075,
                color=col,
            )
            for x, y, col in ornament_specs
        ]
    )

    tree = VGroup(trunk, tier1, tier2, tier3, star, ornaments)
    tree.scale(scale)
    return tree


def make_gift_box(w: float, h: float, box_col: str, ribbon_col: str) -> VGroup:
    """Create a small colorful gift box with cross ribbon."""
    box = Rectangle(
        width=w,
        height=h,
        color=box_col,
        fill_color=box_col,
        fill_opacity=1.0,
        stroke_width=0,
    )
    v_ribbon = Rectangle(
        width=w * 0.18,
        height=h,
        color=ribbon_col,
        fill_color=ribbon_col,
        fill_opacity=1.0,
        stroke_width=0,
    )
    h_ribbon = Rectangle(
        width=w,
        height=h * 0.22,
        color=ribbon_col,
        fill_color=ribbon_col,
        fill_opacity=1.0,
        stroke_width=0,
    )
    return VGroup(box, v_ribbon, h_ribbon)


def make_sledge(scale: float = 0.78) -> VGroup:
    """Build a festive red-and-gold Santa sleigh with gifts and two reindeer."""
    # Golden runners
    runner_base = Line(
        np.array([-1.05, 0.0, 0.0]),
        np.array([0.85, 0.0, 0.0]),
        color="#FFD166",
        stroke_width=5.0,
    )
    runner_curl = ArcBetweenPoints(
        np.array([0.85, 0.0, 0.0]),
        np.array([1.22, 0.36, 0.0]),
        angle=PI / 2.2,
        color="#FFD166",
        stroke_width=5.0,
    )
    strut1 = Line(np.array([-0.65, 0.0, 0.0]), np.array([-0.65, 0.28, 0.0]), color="#FFD166", stroke_width=4.0)
    strut2 = Line(np.array([0.45, 0.0, 0.0]), np.array([0.45, 0.28, 0.0]), color="#FFD166", stroke_width=4.0)

    # Sleigh crimson body & gold trim
    body = Polygon(
        [-0.95, 0.28, 0.0],
        [0.75, 0.28, 0.0],
        [0.98, 0.72, 0.0],
        [0.42, 0.70, 0.0],
        [0.25, 0.56, 0.0],
        [-0.55, 0.56, 0.0],
        [-0.85, 0.92, 0.0],
        [-1.06, 0.85, 0.0],
        color="#FFD166",
        fill_color="#D62828",
        fill_opacity=1.0,
        stroke_width=2.5,
    )

    # Gift boxes stacked inside the sleigh
    gift1 = make_gift_box(0.32, 0.30, "#2EC4B6", "#FFD166").move_to(np.array([-0.42, 0.70, 0.0]))
    gift2 = make_gift_box(0.28, 0.26, "#FFD166", "#E63946").move_to(np.array([-0.10, 0.68, 0.0]))
    gift3 = make_gift_box(0.24, 0.24, "#FF5D8F", "#FFFFFF").move_to(np.array([-0.26, 0.92, 0.0]))

    # Stylized leaping reindeer helper
    def make_reindeer(x_off: float, y_off: float, lead: bool = False) -> VGroup:
        torso = Ellipse(width=0.56, height=0.26, color="#BC7C4B", fill_color="#BC7C4B", fill_opacity=1.0, stroke_width=0)
        neck = Line(np.array([0.18, 0.06, 0.0]), np.array([0.32, 0.28, 0.0]), color="#BC7C4B", stroke_width=7.0)
        head = Ellipse(width=0.24, height=0.16, color="#C68B59", fill_color="#C68B59", fill_opacity=1.0, stroke_width=0).move_to(np.array([0.36, 0.30, 0.0]))
        leg_b = Line(np.array([-0.18, -0.05, 0.0]), np.array([-0.34, -0.28, 0.0]), color="#9E6236", stroke_width=4.0)
        leg_f = Line(np.array([0.18, -0.05, 0.0]), np.array([0.36, -0.24, 0.0]), color="#9E6236", stroke_width=4.0)
        antler1 = Line(np.array([0.30, 0.37, 0.0]), np.array([0.22, 0.56, 0.0]), color="#EAD2AC", stroke_width=2.5)
        antler2 = Line(np.array([0.26, 0.46, 0.0]), np.array([0.36, 0.54, 0.0]), color="#EAD2AC", stroke_width=2.5)
        parts = [torso, neck, head, leg_b, leg_f, antler1, antler2]
        if lead:
            nose = Dot(np.array([0.48, 0.30, 0.0]), radius=0.055, color="#FF2A38")
            parts.append(nose)
        deer = VGroup(*parts).move_to(np.array([x_off, y_off, 0.0]))
        return deer

    deer1 = make_reindeer(1.85, 0.42, lead=False)
    deer2 = make_reindeer(2.70, 0.52, lead=True)
    rein1 = Line(np.array([0.88, 0.55, 0.0]), np.array([1.72, 0.46, 0.0]), color="#FFD166", stroke_width=1.8)
    rein2 = Line(np.array([1.72, 0.46, 0.0]), np.array([2.58, 0.56, 0.0]), color="#FFD166", stroke_width=1.8)

    sledge = VGroup(
        runner_base,
        runner_curl,
        strut1,
        strut2,
        gift1,
        gift2,
        gift3,
        body,
        rein1,
        rein2,
        deer1,
        deer2,
    )
    sledge.scale(scale)
    return sledge


class HappyXmas(Scene):
    def construct(self):
        root = ROOT_DIR
        music_path = generate_xmas_music(
            root / "media" / "audio" / "happy_xmas.wav",
            duration=13.5,
        )
        self.add_sound(str(music_path))

        pixels_per_unit = CANVAS_H / config.frame_height
        cx = CANVAS_W / 2.0 + SANTA_CENTER[0] * pixels_per_unit
        cy = CANVAS_H / 2.0 - SANTA_CENTER[1] * pixels_per_unit
        outer_r_px = SANTA_RADIUS_UNITS * pixels_per_unit
        inner_r_px = outer_r_px * 0.96

        tx, ty, rgb = sample_portrait_dots(
            root / "assets" / "santa.png",
            cx=cx,
            cy=cy,
            outer_r_px=outer_r_px,
            inner_r_px=inner_r_px,
        )
        kernel = build_dot_kernel(DOT_RADIUS_PX)
        count = len(tx)

        rng = np.random.default_rng(1225)
        sx = rng.uniform(30.0, CANVAS_W - 30.0, size=count)
        sy = rng.uniform(30.0, CANVAS_H - 30.0, size=count)

        dist_norm = np.sqrt((tx - cx) ** 2 + (ty - cy) ** 2) / inner_r_px
        delays = np.clip(0.26 * dist_norm + rng.uniform(0.0, 0.14, size=count), 0.0, 0.38)
        dx_vec = tx - sx
        dy_vec = ty - sy
        swirl_amp = rng.uniform(0.08, 0.22, size=count) * rng.choice([-1.0, 1.0], size=count)

        def render_at_alpha(alpha: float) -> np.ndarray:
            u = np.clip((alpha - delays) / (1.0 - delays), 0.0, 1.0)
            eased = u * u * (3.0 - 2.0 * u)
            arc = np.sin(np.pi * eased) * swirl_amp
            cur_x = sx + dx_vec * eased - dy_vec * arc
            cur_y = sy + dy_vec * eased + dx_vec * arc
            return splat_dots(cur_x, cur_y, rgb, kernel)

        santa_canvas = ImageMobject(render_at_alpha(0.0))
        santa_canvas.height = config.frame_height
        santa_canvas.move_to(ORIGIN)
        santa_canvas.set_z_index(1)

        # Act 1 (0.0 - 1.0s): Scattered colorful Santa dots appear
        self.play(FadeIn(santa_canvas, rate_func=smooth), run_time=1.0)

        # Act 2 (1.0 - 4.6s): Dots swirl and assemble into colorful Santa
        def update_dots(mob: ImageMobject, alpha: float) -> None:
            mob.pixel_array[:, :, :] = render_at_alpha(alpha)

        self.play(
            UpdateFromAlphaFunc(santa_canvas, update_dots, rate_func=linear),
            run_time=3.6,
        )

        # Act 3 (4.6 - 6.2s): Golden rim, flanking XMAS trees with gifts, and stars
        rim = Circle(
            radius=SANTA_RADIUS_UNITS * 0.96,
            color="#FFD166",
            fill_opacity=0.0,
            stroke_width=3.0,
            stroke_opacity=0.90,
        ).move_to(SANTA_CENTER)
        rim.set_z_index(2)

        tree_left_main = make_xmas_tree(scale=1.05).move_to(np.array([-4.45, -0.55, 0.0]))
        tree_left_side = make_xmas_tree(scale=0.76).move_to(np.array([-5.75, -0.95, 0.0]))
        tree_right_main = make_xmas_tree(scale=1.00).move_to(np.array([4.45, -0.62, 0.0]))
        tree_right_side = make_xmas_tree(scale=0.74).move_to(np.array([5.72, -0.98, 0.0]))

        left_gift = make_gift_box(0.45, 0.40, "#E63946", "#FFD166").move_to(np.array([-3.75, -1.85, 0.0]))
        right_gift = make_gift_box(0.42, 0.36, "#2EC4B6", "#FFD166").move_to(np.array([3.78, -1.86, 0.0]))

        trees_group = VGroup(
            tree_left_side,
            tree_left_main,
            tree_right_side,
            tree_right_main,
            left_gift,
            right_gift,
        )

        sparkle_coords = [
            (-5.4, 2.7, "#FFD166"),
            (-3.6, 2.6, "#FFFFFF"),
            (-6.2, 1.5, "#2EC4B6"),
            (3.6, 2.9, "#FFD166"),
            (6.1, 1.5, "#FFFFFF"),
            (5.5, 3.1, "#E63946"),
        ]
        sparkles = VGroup(
            *[
                Star(
                    n=4,
                    outer_radius=0.14,
                    inner_radius=0.05,
                    color=col,
                    fill_color=col,
                    fill_opacity=0.9,
                    stroke_width=0,
                ).move_to(np.array([x, y, 0.0]))
                for x, y, col in sparkle_coords
            ]
        )

        self.play(
            Create(rim),
            LaggedStart(*[GrowFromEdge(t, DOWN) for t in trees_group], lag_ratio=0.14),
            LaggedStart(*[FadeIn(s, scale=0.4) for s in sparkles], lag_ratio=0.10),
            run_time=1.6,
            rate_func=smooth,
        )

        # Act 4 (6.2 - 8.8s): Santa's sledge glides across the sky and hovers above right trees
        sledge = make_sledge(scale=0.72)
        sledge.set_z_index(5)
        sledge_start = np.array([-8.8, 2.55, 0.0])
        sledge_end = np.array([4.85, 2.05, 0.0])
        sledge.move_to(sledge_start)
        self.add(sledge)

        flight_path = ArcBetweenPoints(sledge_start, sledge_end, angle=-PI / 5)
        self.play(
            MoveAlongPath(sledge, flight_path),
            run_time=2.6,
            rate_func=smooth,
        )

        # Act 5 (8.8 - 11.4s): "Happy XMAS" & "Warm Wishes from Coder & AccoTax"
        happy_word = Text("Happy", font_size=54, color="#FFD166", weight=BOLD)
        xmas_word = Text("XMAS", font_size=54, color="#E63946", weight=BOLD)
        greeting = VGroup(happy_word, xmas_word).arrange(RIGHT, buff=0.28)
        greeting.move_to(np.array([0.0, -2.38, 0.0]))

        wishes = Text(
            "Warm Wishes from Coder & AccoTax",
            font_size=24,
            color="#B1AFCB",
        ).next_to(greeting, DOWN, buff=0.22)

        self.play(Write(greeting), run_time=1.6)
        self.play(FadeIn(wishes, shift=UP * 0.14, rate_func=smooth), run_time=1.0)

        # Act 6 (11.4 - 13.5s): Gentle festive pulse on stars, rim, and hovering sledge
        self.play(
            sparkles.animate.scale(1.22),
            rim.animate.set_stroke(width=4.2),
            sledge.animate.shift(UP * 0.14),
            run_time=1.1,
            rate_func=there_and_back,
        )
        self.wait(1.0)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        HappyXmas().render()
