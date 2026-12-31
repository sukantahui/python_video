"""Portrait (1080x1920) New Year 2027 greeting animation for Coder & AccoTax."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import numpy as np
from PIL import Image, ImageDraw
from manim import *
from greetings.new_year_music import generate_coder_new_year_music
from greetings.happy_new_year_2027 import (
    _color_2026,
    _color_2027,
    _load_bold_font,
    _pad_to_count,
    build_dot_kernel,
    make_firework,
    make_shaded_circle_fast,
)
from logo_animation import compute_logo_circles

CANVAS_W = 1080
CANVAS_H = 1920
DIGITS_CENTER_Y_PX = 630.0
HEX_DX = 6.2
DOT_RADIUS_PX = 2.5


def splat_dots_portrait(
    xs: np.ndarray,
    ys: np.ndarray,
    rgb: np.ndarray,
    kernel: tuple[np.ndarray, np.ndarray, np.ndarray],
) -> np.ndarray:
    """Vectorized anti-aliased dot splatting onto a 1080x1920 RGBA buffer."""
    k_ox, k_oy, k_w = kernel
    color_acc = np.zeros((CANVAS_H * CANVAS_W, 3), dtype=np.float32)
    alpha_acc = np.zeros(CANVAS_H * CANVAS_W, dtype=np.float32)

    ix = np.rint(xs).astype(np.int32)
    iy = np.rint(ys).astype(np.int32)

    for dx_k, dy_k, w in zip(k_ox, k_oy, k_w):
        px = ix + dx_k
        py = iy + dy_k
        valid = (px >= 0) & (px < CANVAS_W) & (py >= 0) & (py < CANVAS_H)
        flat = py[valid] * CANVAS_W + px[valid]
        np.add.at(color_acc, flat, rgb[valid] * w)
        np.add.at(alpha_acc, flat, w)

    norm = np.maximum(alpha_acc, 1.0)[:, None]
    out_rgb = np.clip(color_acc / norm, 0, 255).astype(np.uint8)
    out_a = np.clip(alpha_acc * 255.0, 0, 255).astype(np.uint8)
    return np.dstack([out_rgb.reshape(CANVAS_H, CANVAS_W, 3), out_a.reshape(CANVAS_H, CANVAS_W)])


def sample_text_dots_portrait(
    text: str,
    font_size_px: int = 340,
    center_y_px: float = DIGITS_CENTER_Y_PX,
    hex_dx: float = HEX_DX,
) -> tuple[np.ndarray, np.ndarray]:
    """Rasterize bold text on 1080x1920 and sample hexagonal-lattice dot coordinates."""
    img = Image.new("L", (CANVAS_W, CANVAS_H), 0)
    draw = ImageDraw.Draw(img)
    font = _load_bold_font(font_size_px)
    draw.text((CANVAS_W / 2.0, center_y_px), text, fill=255, font=font, anchor="mm")
    mask_arr = np.array(img)

    ys_nz, xs_nz = np.where(mask_arr >= 120)
    x_min, x_max = int(xs_nz.min()), int(xs_nz.max())
    y_min, y_max = int(ys_nz.min()), int(ys_nz.max())

    dy = hex_dx * np.sqrt(3.0) / 2.0
    ys_grid = np.arange(y_min, y_max + 1, dy)

    pts_x: list[np.ndarray] = []
    pts_y: list[np.ndarray] = []
    for row_idx, y in enumerate(ys_grid):
        offset = (hex_dx * 0.5) if (row_idx % 2 == 1) else 0.0
        xs_row = np.arange(x_min + offset, x_max + 1, hex_dx)
        iy = np.clip(np.rint(y).astype(int), 0, CANVAS_H - 1)
        ix = np.clip(np.rint(xs_row).astype(int), 0, CANVAS_W - 1)
        keep = mask_arr[iy, ix] >= 120
        if np.any(keep):
            pts_x.append(xs_row[keep])
            pts_y.append(np.full(int(keep.sum()), y))

    return np.concatenate(pts_x), np.concatenate(pts_y)


class HappyNewYear2027Portrait(Scene):
    """Vertical 1080x1920 New Year 2027 wish with Coder & AccoTax Fibonacci logo."""

    def __init__(self, *args, **kwargs):
        # Preserve portrait preview overrides (e.g. -r 540,960), otherwise enforce 1080x1920 @ 60fps.
        if config.pixel_width >= config.pixel_height:
            config.pixel_width = CANVAS_W
            config.pixel_height = CANVAS_H
            config.frame_rate = 60
        config.frame_width = 8.0
        config.frame_height = 8.0 * (config.pixel_height / config.pixel_width)
        super().__init__(*args, **kwargs)

    def construct(self):
        self.camera.background_color = "#050816"
        root = ROOT_DIR
        music_path = generate_coder_new_year_music(
            root / "media" / "audio" / "happy_new_year_2027_coder.wav",
            duration=21.0,
        )
        self.add_sound(str(music_path))

        # Deep-sky background stars framing the portrait perimeter
        star_rng = np.random.default_rng(2027)
        bg_stars = VGroup()
        star_colors = ["#E0FBFC", "#FFD166", "#C8B6FF", "#90E0EF", "#FFFFFF"]
        for i in range(64):
            sx_u = float(star_rng.uniform(-3.75, 3.75))
            sy_u = float(star_rng.uniform(-6.75, 6.75))
            if -3.25 < sx_u < 3.25 and -5.35 < sy_u < 4.50:
                continue
            r_dot = float(star_rng.uniform(0.015, 0.036))
            op = float(star_rng.uniform(0.30, 0.85))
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

        # Sample hexagonal-lattice dots for "2026" and "2027" on 1080x1920
        rng = np.random.default_rng(20262027)
        x6_raw, y6_raw = sample_text_dots_portrait("2026")
        x7_raw, y7_raw = sample_text_dots_portrait("2027")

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
        # Portrait galaxy spread: balanced horizontally to avoid edge bunching, tall vertically
        burst_vx = np.cos(base_theta) * (290.0 * rad_u)
        burst_vy = np.sin(base_theta) * (620.0 * rad_u)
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
                hw = (CANVAS_W / 2.0) - 36.0
                hh = (CANVAS_H / 2.0) - 48.0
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
            return splat_dots_portrait(cur_x, cur_y, cur_rgb, kernel)

        dot_canvas = ImageMobject(render_morph(0.0))
        dot_canvas.height = config.frame_height
        dot_canvas.move_to(ORIGIN)
        dot_canvas.set_z_index(3)

        farewell_label = Text(
            "GOODBYE  •  MEMORIES OF",
            font_size=22,
            color="#98A6C7",
            weight=MEDIUM,
        ).move_to(np.array([0.0, 4.10, 0.0]))
        farewell_label.set_z_index(4)

        # Act 1 (0.0 - 1.8s): Dotted "2026" appears & holds
        self.play(
            FadeIn(dot_canvas, scale=0.96),
            FadeIn(farewell_label, shift=DOWN * 0.12),
            run_time=0.9,
            rate_func=smooth,
        )
        self.wait(0.9)

        # Act 2 & Act 3 (1.8 - 7.8s): Midnight shockwave -> cosmic scatter -> "2027"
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
                    radius=0.35 + 4.2 * e,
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

        # Act 4 (7.8 - 11.4s): Radiant 2027 bloom + "HAPPY NEW YEAR" + 6 portrait fireworks
        bloom_ring = Ellipse(width=5.8, height=2.2, color="#FFD166", stroke_width=3.2, stroke_opacity=0.75).move_to(digits_center)
        bloom_ring.set_z_index(2)
        welcome_tag = Text(
            "WELCOME TO A BRIGHTER YEAR",
            font_size=21,
            color="#FFD166",
            weight=BOLD,
        ).move_to(np.array([0.0, 4.10, 0.0]))
        welcome_tag.set_z_index(4)

        self.play(
            bloom_ring.animate(run_time=0.6).scale(1.24).set_stroke(opacity=0.0),
            FadeIn(welcome_tag, shift=DOWN * 0.10, run_time=0.6),
            run_time=0.6,
            rate_func=smooth,
        )
        self.remove(bloom_ring)

        happy_txt = Text("HAPPY", font_size=44, color="#FFF3B0", weight=BOLD)
        new_txt = Text("NEW", font_size=44, color="#FFD166", weight=BOLD)
        year_txt = Text("YEAR", font_size=44, color="#4CC9F0", weight=BOLD)
        banner = VGroup(happy_txt, new_txt, year_txt).arrange(RIGHT, buff=0.26).move_to(np.array([0.0, -0.15, 0.0]))
        if banner.width > 6.8:
            banner.scale_to_fit_width(6.8)
        banner.set_z_index(4)

        divider_y = -0.85
        divider_left = Line(np.array([-2.75, divider_y, 0.0]), np.array([-0.24, divider_y, 0.0]), color="#FFD166", stroke_width=2.0, stroke_opacity=0.75)
        divider_right = Line(np.array([0.24, divider_y, 0.0]), np.array([2.75, divider_y, 0.0]), color="#FFD166", stroke_width=2.0, stroke_opacity=0.75)
        divider_star = Star(n=4, outer_radius=0.14, inner_radius=0.05, color="#FFD166", fill_color="#FFD166", fill_opacity=0.95, stroke_width=0).move_to(np.array([0.0, divider_y, 0.0]))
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

        fw_top_l = make_firework(np.array([-2.50, 5.45, 0.0]), radius=0.92, primary_color="#FFD166", secondary_color="#FF5D8F", n_rays=16)
        fw_top_r = make_firework(np.array([2.50, 5.55, 0.0]), radius=0.90, primary_color="#4CC9F0", secondary_color="#FFF3B0", n_rays=16)
        fw_mid_l = make_firework(np.array([-2.95, 0.72, 0.0]), radius=0.56, primary_color="#C8B6FF", secondary_color="#FFD166", n_rays=12)
        fw_mid_r = make_firework(np.array([2.95, 0.72, 0.0]), radius=0.56, primary_color="#FF9F1C", secondary_color="#E0FBFC", n_rays=12)
        fw_bot_l = make_firework(np.array([-2.60, -6.05, 0.0]), radius=0.52, primary_color="#4CC9F0", secondary_color="#FFD166", n_rays=12)
        fw_bot_r = make_firework(np.array([2.60, -6.05, 0.0]), radius=0.52, primary_color="#FF5D8F", secondary_color="#FFF3B0", n_rays=12)
        fireworks = VGroup(fw_top_l, fw_top_r, fw_mid_l, fw_mid_r, fw_bot_l, fw_bot_r).set_z_index(2)

        self.play(
            LaggedStart(
                GrowFromCenter(fw_top_l),
                GrowFromCenter(fw_top_r),
                GrowFromCenter(fw_mid_l),
                GrowFromCenter(fw_mid_r),
                GrowFromCenter(fw_bot_l),
                GrowFromCenter(fw_bot_r),
                lag_ratio=0.12,
            ),
            run_time=1.4,
            rate_func=smooth,
        )

        # Act 5 (11.4 - 18.8s): Wish lines + Coder & AccoTax Fibonacci Logo Assemble card
        wishes_line = Text(
            "Wishing You a Year of Joy,\nCreativity, Code & Success",
            font_size=25,
            color="#DCE6F8",
            line_spacing=1.28,
        ).move_to(np.array([0.0, -1.78, 0.0]))
        wishes_line.set_z_index(4)

        footer_y = -4.05
        footer_card = RoundedRectangle(
            corner_radius=0.35,
            width=6.9,
            height=2.22,
            color="#FFD166",
            fill_color="#0A1228",
            fill_opacity=0.84,
            stroke_width=1.6,
            stroke_opacity=0.48,
        ).move_to(np.array([0.0, footer_y, 0.0]))
        footer_card.set_z_index(4)

        self.play(
            FadeIn(wishes_line, shift=UP * 0.14),
            FadeIn(footer_card, shift=UP * 0.14),
            run_time=1.2,
            rate_func=smooth,
        )

        from_label = Text("WARM WISHES FROM", font_size=15, color="#9FB2D4", weight=BOLD)
        brand_title = Text("CODER & ACCOTAX", font_size=27, color="#FFD166", weight=BOLD)
        site_line = Text("www.codernaccotax.co.in", font_size=19, color="#FFF3B0")
        text_col = VGroup(from_label, brand_title, site_line).arrange(DOWN, aligned_edge=LEFT, buff=0.12)

        target_logo_r = 0.64
        target_scale = target_logo_r / 21.0
        placeholder_logo = Circle(radius=target_logo_r)
        Group(placeholder_logo, text_col).arrange(RIGHT, buff=0.38).move_to(footer_card.get_center())
        logo_target_center = placeholder_logo.get_center()
        text_col.set_z_index(12)

        # Stage 5B (12.6 - 14.2s): 8 Fibonacci circles appear in ascending horizontal lineup
        logo_specs = compute_logo_circles()
        total = len(logo_specs)
        lineup_scale = 0.023
        temp_row = VGroup(*[Circle(radius=r * lineup_scale) for r, _ in logo_specs]).arrange(RIGHT, buff=0.16).move_to(footer_card.get_center())

        lineup_groups: list[VGroup] = []
        for idx, (radius, _) in enumerate(logo_specs):
            z_idx = 10 + (total - 1 - idx)
            shaded = make_shaded_circle_fast(
                radius=radius * lineup_scale,
                center=temp_row[idx].get_center(),
                z_index=z_idx,
                stroke_width=1.2,
            )
            lineup_groups.append(shaded)

        lineup_anims = [
            AnimationGroup(
                Create(shaded[1]),
                FadeIn(shaded[0], rate_func=rush_into),
                lag_ratio=0.18,
            )
            for shaded in lineup_groups
        ]
        self.play(LaggedStart(*lineup_anims, lag_ratio=0.16), run_time=1.6)

        # Stage 5C (14.2 - 17.4s): Swirl Fibonacci circles (21 down to 1) into spiral logo
        assemble_anims = []
        for idx in range(total - 1, -1, -1):
            radius, center = logo_specs[idx]
            z_idx = 10 + (total - 1 - idx)
            target_circle = make_shaded_circle_fast(
                radius=radius * target_scale,
                center=logo_target_center + center * target_scale,
                z_index=z_idx,
                stroke_width=1.3,
            )
            assemble_anims.append(
                Transform(
                    lineup_groups[idx],
                    target_circle,
                    path_arc=PI / 2,
                    rate_func=smooth,
                )
            )
        self.play(LaggedStart(*assemble_anims, lag_ratio=0.18), run_time=3.2)

        # Stage 5D (17.4 - 18.8s): Golden rim + Coder & AccoTax brand reveal
        assembled_logo = VGroup(*lineup_groups)
        gold_rim = Circle(
            radius=target_logo_r + 0.04,
            color="#FFD166",
            stroke_width=2.0,
            stroke_opacity=0.85,
        ).move_to(logo_target_center)
        gold_rim.set_z_index(18)

        self.play(
            Create(gold_rim),
            FadeIn(text_col, shift=LEFT * 0.22),
            run_time=1.4,
            rate_func=smooth,
        )

        # Act 6 (18.8 - 21.0s): Gentle celebratory shimmer & calm hold
        self.play(
            fireworks.animate.scale(1.07),
            divider_star.animate.scale(1.35),
            assembled_logo.animate.scale(1.04),
            gold_rim.animate.scale(1.04),
            run_time=1.0,
            rate_func=there_and_back,
        )
        self.wait(1.2)


if __name__ == "__main__":
    with tempconfig({"pixel_width": CANVAS_W, "pixel_height": CANVAS_H, "frame_rate": 60, "preview": True}):
        HappyNewYear2027Portrait().render()
