import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import numpy as np
from PIL import Image
from manim import *
from new_year_music import generate_new_year_music
from happy_new_year_2027 import (
    CANVAS_H,
    CANVAS_W,
    DOT_RADIUS_PX,
    HEX_DX,
    _color_2026,
    _color_2027,
    _pad_to_count,
    build_dot_kernel,
    make_firework,
    sample_text_dots,
    splat_dots,
)

DIGITS_CENTER_Y_PX = 345.0


class StarlingNewYear2027(Scene):
    def construct(self):
        self.camera.background_color = "#050816"
        root = ROOT_DIR
        music_path = generate_new_year_music(
            root / "media" / "audio" / "happy_new_year_2027.wav",
            duration=16.0,
        )
        self.add_sound(str(music_path))

        # Deep-sky outer twinkling stars
        star_rng = np.random.default_rng(2027)
        bg_stars = VGroup()
        star_colors = ["#E0FBFC", "#FFD166", "#C8B6FF", "#90E0EF", "#FFFFFF"]
        for i in range(52):
            sx_u = float(star_rng.uniform(-6.8, 6.8))
            sy_u = float(star_rng.uniform(-3.75, 3.75))
            if -3.8 < sx_u < 3.8 and -2.3 < sy_u < 2.8:
                continue
            r_dot = float(star_rng.uniform(0.014, 0.036))
            op = float(star_rng.uniform(0.28, 0.82))
            col = star_colors[i % len(star_colors)]
            if i % 7 == 0:
                st = Star(
                    n=4,
                    outer_radius=r_dot * 3.0,
                    inner_radius=r_dot * 0.9,
                    color=col,
                    fill_color=col,
                    fill_opacity=op,
                    stroke_width=0,
                )
            else:
                st = Dot(radius=r_dot, color=col, fill_opacity=op)
            st.move_to(np.array([sx_u, sy_u, 0.0]))
            bg_stars.add(st)
        bg_stars.set_z_index(0)
        self.add(bg_stars)

        # Sample hexagonal dots for "2026" and "2027"
        rng = np.random.default_rng(20262027)
        x6_raw, y6_raw = sample_text_dots("2026", font_size_px=325, center_y_px=DIGITS_CENTER_Y_PX, hex_dx=HEX_DX)
        x7_raw, y7_raw = sample_text_dots("2027", font_size_px=325, center_y_px=DIGITS_CENTER_Y_PX, hex_dx=HEX_DX)

        count = max(len(x6_raw), len(x7_raw))
        sx, sy = _pad_to_count(x6_raw, y6_raw, count, rng)
        tx_base, ty_base = _pad_to_count(x7_raw, y7_raw, count, rng)

        perm = rng.permutation(count)
        tx = tx_base[perm]
        ty = ty_base[perm]

        rgb_2026 = _color_2026(sx, sy)
        rgb_2027 = _color_2027(tx, ty, rng)

        scatter_palette = np.array(
            [
                [255, 209, 102],  # gold
                [76,  201, 240],  # cyan
                [255, 93,  143],  # coral rose
                [255, 243, 176],  # champagne
                [160, 196, 255],  # periwinkle
                [255, 159, 28],   # sunrise amber
                [255, 255, 255],  # diamond white
            ],
            dtype=np.float32,
        )
        rgb_scatter = scatter_palette[rng.integers(0, len(scatter_palette), size=count)]

        cx, cy = CANVAS_W / 2.0, DIGITS_CENTER_Y_PX
        base_theta = np.arctan2(sy - cy, sx - cx) + rng.uniform(-1.05, 1.05, size=count)
        rad_u = np.sqrt(rng.uniform(0.02, 1.0, size=count))
        burst_vx = np.cos(base_theta) * (760.0 * rad_u)
        burst_vy = np.sin(base_theta) * (410.0 * rad_u)
        swirl_angle = rng.uniform(0.65, 1.55, size=count) * rng.choice([-1.0, 1.0], size=count)

        tx_norm = np.clip((tx - tx.min()) / max(1.0, tx.max() - tx.min()), 0.0, 1.0)
        delays = np.clip(0.24 * tx_norm + rng.uniform(0.0, 0.14, size=count), 0.0, 0.38)
        kernel = build_dot_kernel(DOT_RADIUS_PX)

        def render_morph(alpha: float) -> np.ndarray:
            u_t = np.clip((alpha - delays) / (1.0 - delays), 0.0, 1.0)
            e_t = u_t * u_t * (3.0 - 2.0 * u_t)

            bx = (1.0 - e_t) * sx + e_t * tx
            by = (1.0 - e_t) * sy + e_t * ty

            tau = float(alpha) ** 0.78
            w_sc = float(np.sin(np.pi * tau) ** 1.12)

            if w_sc > 1e-4:
                ang = swirl_angle * w_sc
                ca = np.cos(ang)
                sa = np.sin(ang)
                ox = w_sc * (burst_vx * ca - burst_vy * sa)
                oy = w_sc * (burst_vx * sa + burst_vy * ca)
                raw_x = bx + ox
                raw_y = by + oy + (CANVAS_H / 2.0 - cy) * w_sc
                dx_c = raw_x - (CANVAS_W / 2.0)
                dy_c = raw_y - (CANVAS_H / 2.0)
                hw = (CANVAS_W / 2.0) - 42.0
                hh = (CANVAS_H / 2.0) - 42.0
                r_ell = np.sqrt((dx_c / hw) ** 2 + (dy_c / hh) ** 2) + 1e-6
                fac = np.where(
                    r_ell > 0.85,
                    (0.85 + 0.14 * np.tanh((r_ell - 0.85) / 0.35)) / r_ell,
                    1.0,
                )
                cur_x = (CANVAS_W / 2.0) + dx_c * fac
                cur_y = (CANVAS_H / 2.0) + dy_c * fac
            else:
                cur_x = bx
                cur_y = by

            w_col = min(1.0, 0.88 * w_sc)
            base_rgb = (1.0 - e_t[:, None]) * rgb_2026 + e_t[:, None] * rgb_2027
            cur_rgb = (1.0 - w_col) * base_rgb + w_col * rgb_scatter
            return splat_dots(cur_x, cur_y, cur_rgb, kernel)

        dot_canvas = ImageMobject(render_morph(0.0))
        dot_canvas.height = config.frame_height
        dot_canvas.move_to(ORIGIN)
        dot_canvas.set_z_index(3)

        farewell_label = Text(
            "GOODBYE  •  MEMORIES OF",
            font_size=22,
            color="#98A6C7",
            weight=MEDIUM,
        ).move_to(np.array([0.0, 2.75, 0.0]))
        farewell_label.set_z_index(4)

        # Act 1 (0.0 - 1.8s): Glowing dotted "2026" appears & holds
        self.play(
            FadeIn(dot_canvas, scale=0.96),
            FadeIn(farewell_label, shift=DOWN * 0.12),
            run_time=0.9,
            rate_func=smooth,
        )
        self.wait(0.9)

        # Act 2 & Act 3 (1.8 - 7.8s): Midnight shockwave, "2026" scatters into cosmic dot nebula, reforms into "2027"
        digits_center = np.array([0.0, (CANVAS_H / 2.0 - DIGITS_CENTER_Y_PX) / (CANVAS_H / config.frame_height), 0.0])
        shockwave = Circle(radius=0.35, color="#4CC9F0", stroke_width=3.5, stroke_opacity=0.85).move_to(digits_center)
        shockwave.set_z_index(2)

        def update_morph(mob: ImageMobject, alpha: float) -> None:
            mob.pixel_array[:, :, :] = render_morph(alpha)

        def update_shockwave(mob: Circle, alpha: float) -> None:
            u = min(1.0, alpha / 0.24)
            e = rush_from(u)
            mob.become(
                Circle(
                    radius=0.35 + 5.2 * e,
                    color="#4CC9F0",
                    stroke_width=3.5 * (1.0 - 0.6 * e),
                    stroke_opacity=max(0.0, 0.85 * (1.0 - e)),
                ).move_to(digits_center)
            )

        self.play(
            FadeOut(farewell_label, shift=UP * 0.15, rate_func=lambda t: smooth(min(1.0, t / 0.08))),
            UpdateFromAlphaFunc(shockwave, update_shockwave, rate_func=linear),
            UpdateFromAlphaFunc(dot_canvas, update_morph, rate_func=linear),
            run_time=6.0,
        )
        self.remove(shockwave)

        # Act 4 (7.8 - 11.4s): Radiant 2027 bloom + "HAPPY NEW YEAR" letter reveal + flanking fireworks
        bloom_ring = Ellipse(width=6.4, height=2.4, color="#FFD166", stroke_width=3.2, stroke_opacity=0.75).move_to(digits_center)
        bloom_ring.set_z_index(2)
        welcome_tag = Text(
            "WELCOME TO A BRIGHTER YEAR",
            font_size=21,
            color="#FFD166",
            weight=BOLD,
        ).move_to(np.array([0.0, 2.75, 0.0]))
        welcome_tag.set_z_index(4)

        self.play(
            bloom_ring.animate(run_time=0.6).scale(1.28).set_stroke(opacity=0.0),
            FadeIn(welcome_tag, shift=DOWN * 0.10, run_time=0.6),
            run_time=0.6,
            rate_func=smooth,
        )
        self.remove(bloom_ring)

        happy_txt = Text("HAPPY", font_size=52, color="#FFF3B0", weight=BOLD)
        new_txt = Text("NEW", font_size=52, color="#FFD166", weight=BOLD)
        year_txt = Text("YEAR", font_size=52, color="#4CC9F0", weight=BOLD)
        banner = VGroup(happy_txt, new_txt, year_txt).arrange(RIGHT, buff=0.34).move_to(np.array([0.0, -0.32, 0.0]))
        banner.set_z_index(4)

        divider_left = Line(np.array([-3.3, -0.90, 0.0]), np.array([-0.26, -0.90, 0.0]), color="#FFD166", stroke_width=2.0, stroke_opacity=0.75)
        divider_right = Line(np.array([0.26, -0.90, 0.0]), np.array([3.3, -0.90, 0.0]), color="#FFD166", stroke_width=2.0, stroke_opacity=0.75)
        divider_star = Star(n=4, outer_radius=0.14, inner_radius=0.05, color="#FFD166", fill_color="#FFD166", fill_opacity=0.95, stroke_width=0).move_to(np.array([0.0, -0.90, 0.0]))
        divider = VGroup(divider_left, divider_star, divider_right).set_z_index(4)

        all_letters = VGroup(*happy_txt, *new_txt, *year_txt)
        self.play(
            LaggedStart(*[FadeIn(ch, shift=UP * 0.16, scale=0.75) for ch in all_letters], lag_ratio=0.045),
            Create(divider_left),
            Create(divider_right),
            FadeIn(divider_star, scale=0.3),
            run_time=1.6,
            rate_func=smooth,
        )

        # Flanking dotted firework blossoms
        fw_left = make_firework(np.array([-4.95, 1.60, 0.0]), radius=1.15, primary_color="#FFD166", secondary_color="#FF5D8F", n_rays=16)
        fw_right = make_firework(np.array([4.95, 1.65, 0.0]), radius=1.12, primary_color="#4CC9F0", secondary_color="#FFF3B0", n_rays=16)
        fw_low_l = make_firework(np.array([-5.75, -0.25, 0.0]), radius=0.66, primary_color="#C8B6FF", secondary_color="#FFD166", n_rays=12)
        fw_low_r = make_firework(np.array([5.75, -0.25, 0.0]), radius=0.66, primary_color="#FF9F1C", secondary_color="#E0FBFC", n_rays=12)
        fireworks = VGroup(fw_left, fw_right, fw_low_l, fw_low_r).set_z_index(2)

        self.play(
            LaggedStart(
                GrowFromCenter(fw_left),
                GrowFromCenter(fw_right),
                GrowFromCenter(fw_low_l),
                GrowFromCenter(fw_low_r),
                lag_ratio=0.16,
            ),
            run_time=1.4,
            rate_func=smooth,
        )

        # Act 5 (11.4 - 14.0s): School wish + Starling International School golden emblem & motto
        wishes_line = Text(
            "Wishing Our Students, Parents & Educators a Bright Year Ahead",
            font_size=25,
            color="#DCE6F8",
        ).move_to(np.array([0.0, -1.46, 0.0]))
        wishes_line.set_z_index(4)

        self.play(FadeIn(wishes_line, shift=UP * 0.14), run_time=1.2, rate_func=smooth)

        logo_arr = np.array(Image.open(root / "assets" / "starling_logo.png").convert("RGBA"))
        logo_mob = ImageMobject(logo_arr).scale_to_fit_height(1.44)
        logo_halo = Circle(
            radius=0.84,
            color="#FFD166",
            fill_color="#FFD166",
            fill_opacity=0.08,
            stroke_width=0,
        )
        logo_badge = Group(logo_halo, logo_mob)
        logo_mob.move_to(logo_halo.get_center())

        from_label = Text("WARM WISHES FROM", font_size=16, color="#9FB2D4", weight=BOLD)
        school_name = Text("STARLING INTERNATIONAL SCHOOL", font_size=27, color="#FFD166", weight=BOLD)
        motto_line = Text("Always with you, Every step of the way", font_size=21, color="#FFF3B0", slant=ITALIC)
        text_col = VGroup(from_label, school_name, motto_line).arrange(DOWN, aligned_edge=LEFT, buff=0.11)

        footer_content = Group(logo_badge, text_col).arrange(RIGHT, buff=0.45)
        footer_card = RoundedRectangle(
            corner_radius=0.35,
            width=max(10.6, footer_content.width + 1.0),
            height=1.74,
            color="#FFD166",
            fill_color="#0A1228",
            fill_opacity=0.84,
            stroke_width=1.6,
            stroke_opacity=0.48,
        )
        footer_group = Group(footer_card, footer_content).move_to(np.array([0.0, -2.76, 0.0]))
        footer_content.move_to(footer_card.get_center())
        footer_group.set_z_index(4)

        self.play(FadeIn(footer_group, shift=UP * 0.16), run_time=1.4, rate_func=smooth)

        # Act 6 (14.0 - 16.0s): Gentle celebratory shimmer & calm hold
        self.play(
            fireworks.animate.scale(1.07),
            divider_star.animate.scale(1.35),
            logo_badge.animate.scale(1.05),
            run_time=1.0,
            rate_func=there_and_back,
        )
        self.wait(1.0)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        StarlingNewYear2027().render()
