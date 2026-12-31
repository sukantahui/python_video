import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from manim import *
from new_year_music import generate_new_year_music

CANVAS_W = 1920
CANVAS_H = 1080
HEX_DX = 6.8
DOT_RADIUS_PX = 2.7


def _load_bold_font(size_px: int) -> ImageFont.FreeTypeFont:
    """Load a crisp bold TrueType font for glyph dot sampling."""
    candidates = [
        Path("C:/Windows/Fonts/segoeuib.ttf"),
        Path("C:/Windows/Fonts/arialbd.ttf"),
        Path("C:/Windows/Fonts/tahomabd.ttf"),
    ]
    for path in candidates:
        if path.exists():
            return ImageFont.truetype(str(path), size_px)
    return ImageFont.load_default()


def build_dot_kernel(radius: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Precompute anti-aliased circular disk offsets and weights."""
    kr = int(np.ceil(radius)) + 1
    oy, ox = np.mgrid[-kr : kr + 1, -kr : kr + 1]
    dist = np.sqrt(ox**2 + oy**2)
    alpha = np.clip(radius + 0.65 - dist, 0.0, 1.0).astype(np.float32)
    mask = alpha > 0.01
    return ox[mask], oy[mask], alpha[mask]


def splat_dots(
    xs: np.ndarray,
    ys: np.ndarray,
    rgb: np.ndarray,
    kernel: tuple[np.ndarray, np.ndarray, np.ndarray],
) -> np.ndarray:
    """Vectorized anti-aliased dot splatting onto a 1920x1080 RGBA buffer."""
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


def sample_text_dots(
    text: str,
    font_size_px: int = 330,
    center_y_px: float = 375.0,
    hex_dx: float = HEX_DX,
) -> tuple[np.ndarray, np.ndarray]:
    """Rasterize bold text and sample hexagonal-lattice dot coordinates."""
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


def _pad_to_count(xs: np.ndarray, ys: np.ndarray, target_n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Pad dot array cleanly inside existing glyph coordinates up to target_n."""
    cur_n = len(xs)
    if cur_n >= target_n:
        return xs[:target_n].copy(), ys[:target_n].copy()
    extra_idx = rng.integers(0, cur_n, size=target_n - cur_n)
    jx = rng.uniform(-1.1, 1.1, size=target_n - cur_n)
    jy = rng.uniform(-1.1, 1.1, size=target_n - cur_n)
    return (
        np.concatenate([xs, xs[extra_idx] + jx]),
        np.concatenate([ys, ys[extra_idx] + jy]),
    )


def _color_2026(xs: np.ndarray, ys: np.ndarray) -> np.ndarray:
    """Cool twilight cyan-silver-lavender palette for retiring 2026."""
    nx = np.clip((xs - xs.min()) / max(1.0, xs.max() - xs.min()), 0.0, 1.0)
    ny = np.clip((ys - ys.min()) / max(1.0, ys.max() - ys.min()), 0.0, 1.0)
    c_left = np.array([136.0, 224.0, 245.0], dtype=np.float32)   # ice cyan
    c_mid = np.array([224.0, 234.0, 252.0], dtype=np.float32)    # frosted silver
    c_right = np.array([186.0, 168.0, 255.0], dtype=np.float32)  # twilight lavender
    rgb = np.where(
        nx[:, None] < 0.5,
        c_left * (1.0 - 2.0 * nx[:, None]) + c_mid * (2.0 * nx[:, None]),
        c_mid * (1.0 - 2.0 * (nx[:, None] - 0.5)) + c_right * (2.0 * (nx[:, None] - 0.5)),
    )
    rgb *= (1.08 - 0.16 * ny[:, None])
    return np.clip(rgb, 0.0, 255.0).astype(np.float32)


def _color_2027(xs: np.ndarray, ys: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Radiant festive champagne-gold-amber palette with diamond glints for 2027."""
    nx = np.clip((xs - xs.min()) / max(1.0, xs.max() - xs.min()), 0.0, 1.0)
    ny = np.clip((ys - ys.min()) / max(1.0, ys.max() - ys.min()), 0.0, 1.0)
    top_champagne = np.array([255.0, 246.0, 186.0], dtype=np.float32)
    mid_gold = np.array([255.0, 206.0, 84.0], dtype=np.float32)
    low_amber = np.array([247.0, 134.0, 32.0], dtype=np.float32)

    rgb = np.where(
        ny[:, None] < 0.45,
        top_champagne * (1.0 - ny[:, None] / 0.45) + mid_gold * (ny[:, None] / 0.45),
        mid_gold * (1.0 - (ny[:, None] - 0.45) / 0.55) + low_amber * ((ny[:, None] - 0.45) / 0.55),
    )
    # Subtle bright cyan/white highlight kiss on upper-right edge & random diamond dots
    sparkle_mask = rng.random(len(xs)) < 0.11
    rgb[sparkle_mask] = np.array([255.0, 253.0, 238.0], dtype=np.float32)
    # Subtle warm rose-gold tint toward far right '7'
    rose_mask = nx > 0.72
    rgb[rose_mask] = 0.86 * rgb[rose_mask] + 0.14 * np.array([255.0, 190.0, 120.0], dtype=np.float32)
    return np.clip(rgb, 0.0, 255.0).astype(np.float32)


def make_firework(
    center: np.ndarray,
    radius: float,
    primary_color: str,
    secondary_color: str,
    n_rays: int = 16,
) -> VGroup:
    """Build a festive dot-trail firework blossom with gentle gravity droop."""
    group = VGroup()
    for i in range(n_rays):
        ang = i * (2.0 * PI / n_rays)
        is_major = i % 2 == 0
        max_r = radius * (1.00 if is_major else 0.72)
        col = primary_color if is_major else secondary_color
        steps = 6 if is_major else 4
        for s in range(1, steps + 1):
            frac = s / steps
            r = max_r * frac
            droop = -0.14 * radius * (frac ** 2)
            pos = center + np.array([r * np.cos(ang), r * np.sin(ang) + droop, 0.0])
            dot_r = (0.018 + 0.024 * frac) if is_major else (0.014 + 0.016 * frac)
            dot_op = 0.35 + 0.60 * frac
            group.add(Dot(pos, radius=dot_r, color=col, fill_opacity=dot_op))
    halo = Circle(radius=radius * 0.16, color=primary_color, stroke_width=1.6, stroke_opacity=0.50).move_to(center)
    core = Dot(center, radius=0.068, color="#FFFFFF")
    group.add(halo, core)
    return group


def make_circular_logo(logo_path: Path, size_px: int = 180) -> np.ndarray:
    """Load Coder & AccoTax logo and circular-mask it cleanly."""
    im = Image.open(logo_path).convert("RGBA").resize((size_px, size_px), Image.LANCZOS)
    yy, xx = np.mgrid[0:size_px, 0:size_px]
    r = size_px / 2.0
    dist = np.sqrt((xx - r + 0.5) ** 2 + (yy - r + 0.5) ** 2)
    alpha_mask = np.clip(r - 1.5 - dist, 0.0, 1.0)
    arr = np.array(im).astype(np.float32)
    arr[:, :, 3] *= alpha_mask
    return np.clip(arr, 0, 255).astype(np.uint8)


class HappyNewYear2027(Scene):
    def construct(self):
        self.camera.background_color = "#050816"
        root = ROOT_DIR
        music_path = generate_new_year_music(
            root / "media" / "audio" / "happy_new_year_2027.wav",
            duration=16.0,
        )
        self.add_sound(str(music_path))

        # Subtle deep-sky background stars around the outer perimeter
        star_rng = np.random.default_rng(2027)
        bg_stars = VGroup()
        star_colors = ["#E0FBFC", "#FFD166", "#C8B6FF", "#90E0EF", "#FFFFFF"]
        for i in range(52):
            sx_u = float(star_rng.uniform(-6.8, 6.8))
            sy_u = float(star_rng.uniform(-3.75, 3.75))
            # Keep central typography box calm
            if -3.6 < sx_u < 3.6 and -2.1 < sy_u < 2.6:
                continue
            r_dot = float(star_rng.uniform(0.014, 0.036))
            op = float(star_rng.uniform(0.28, 0.82))
            col = star_colors[i % len(star_colors)]
            if i % 7 == 0:
                st = Star(n=4, outer_radius=r_dot * 3.0, inner_radius=r_dot * 0.9, color=col, fill_color=col, fill_opacity=op, stroke_width=0)
            else:
                st = Dot(radius=r_dot, color=col, fill_opacity=op)
            st.move_to(np.array([sx_u, sy_u, 0.0]))
            bg_stars.add(st)
        bg_stars.set_z_index(0)
        self.add(bg_stars)

        # Sample dense hexagonal dots for "2026" and "2027"
        rng = np.random.default_rng(20262027)
        x6_raw, y6_raw = sample_text_dots("2026", font_size_px=330, center_y_px=375.0, hex_dx=HEX_DX)
        x7_raw, y7_raw = sample_text_dots("2027", font_size_px=330, center_y_px=375.0, hex_dx=HEX_DX)

        count = max(len(x6_raw), len(x7_raw))
        sx, sy = _pad_to_count(x6_raw, y6_raw, count, rng)
        tx_base, ty_base = _pad_to_count(x7_raw, y7_raw, count, rng)

        # Shuffle target pairing so scattered dots stream across all digits organically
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

        # Precompute cosmic scatter vector & galactic swirl per dot (uniform 2D disk distribution)
        cx, cy = CANVAS_W / 2.0, 375.0
        base_theta = np.arctan2(sy - cy, sx - cx) + rng.uniform(-1.05, 1.05, size=count)
        rad_u = np.sqrt(rng.uniform(0.02, 1.0, size=count))
        burst_vx = np.cos(base_theta) * (760.0 * rad_u)
        burst_vy = np.sin(base_theta) * (410.0 * rad_u)
        swirl_angle = rng.uniform(0.65, 1.55, size=count) * rng.choice([-1.0, 1.0], size=count)

        # Left-to-right staggered assembly into "2027"
        tx_norm = np.clip((tx - tx.min()) / max(1.0, tx.max() - tx.min()), 0.0, 1.0)
        delays = np.clip(0.24 * tx_norm + rng.uniform(0.0, 0.14, size=count), 0.0, 0.38)

        kernel = build_dot_kernel(DOT_RADIUS_PX)

        def render_morph(alpha: float) -> np.ndarray:
            u_t = np.clip((alpha - delays) / (1.0 - delays), 0.0, 1.0)
            e_t = u_t * u_t * (3.0 - 2.0 * u_t)

            bx = (1.0 - e_t) * sx + e_t * tx
            by = (1.0 - e_t) * sy + e_t * ty

            # Smooth bell burst peaking around alpha = 0.40, exact 0 at alpha = 0 and alpha = 1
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
        ).move_to(np.array([0.0, 2.55, 0.0]))
        farewell_label.set_z_index(4)

        # Act 1 (0.0 - 1.8s): Glowing dotted "2026" appears & holds
        self.play(
            FadeIn(dot_canvas, scale=0.96),
            FadeIn(farewell_label, shift=DOWN * 0.12),
            run_time=0.9,
            rate_func=smooth,
        )
        self.wait(0.9)

        # Act 2 & Act 3 (1.8 - 7.8s): Midnight shockwave, "2026" scatters into cosmic dot galaxy, reforms into "2027"
        digits_center = np.array([0.0, (CANVAS_H / 2.0 - 375.0) / (CANVAS_H / config.frame_height), 0.0])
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
        ).move_to(np.array([0.0, 2.55, 0.0]))
        welcome_tag.set_z_index(4)

        self.play(
            bloom_ring.animate(run_time=0.6).scale(1.28).set_stroke(opacity=0.0),
            FadeIn(welcome_tag, shift=DOWN * 0.10, run_time=0.6),
            run_time=0.6,
            rate_func=smooth,
        )

        happy_txt = Text("HAPPY", font_size=54, color="#FFF3B0", weight=BOLD)
        new_txt = Text("NEW", font_size=54, color="#FFD166", weight=BOLD)
        year_txt = Text("YEAR", font_size=54, color="#4CC9F0", weight=BOLD)
        banner = VGroup(happy_txt, new_txt, year_txt).arrange(RIGHT, buff=0.34).move_to(np.array([0.0, -0.58, 0.0]))
        banner.set_z_index(4)

        divider_left = Line(np.array([-3.3, -1.18, 0.0]), np.array([-0.26, -1.18, 0.0]), color="#FFD166", stroke_width=2.0, stroke_opacity=0.75)
        divider_right = Line(np.array([0.26, -1.18, 0.0]), np.array([3.3, -1.18, 0.0]), color="#FFD166", stroke_width=2.0, stroke_opacity=0.75)
        divider_star = Star(n=4, outer_radius=0.14, inner_radius=0.05, color="#FFD166", fill_color="#FFD166", fill_opacity=0.95, stroke_width=0).move_to(np.array([0.0, -1.18, 0.0]))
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

        # Flanking fireworks blossom in upper-left & upper-right sky
        fw_left = make_firework(np.array([-4.95, 1.45, 0.0]), radius=1.18, primary_color="#FFD166", secondary_color="#FF5D8F", n_rays=18)
        fw_right = make_firework(np.array([4.95, 1.55, 0.0]), radius=1.15, primary_color="#4CC9F0", secondary_color="#FFF3B0", n_rays=18)
        fw_top_l = make_firework(np.array([-5.75, -0.35, 0.0]), radius=0.68, primary_color="#C8B6FF", secondary_color="#FFD166", n_rays=12)
        fw_top_r = make_firework(np.array([5.75, -0.35, 0.0]), radius=0.68, primary_color="#FF9F1C", secondary_color="#E0FBFC", n_rays=12)
        fireworks = VGroup(fw_left, fw_right, fw_top_l, fw_top_r).set_z_index(2)

        self.play(
            LaggedStart(
                GrowFromCenter(fw_left),
                GrowFromCenter(fw_right),
                GrowFromCenter(fw_top_l),
                GrowFromCenter(fw_top_r),
                lag_ratio=0.16,
            ),
            run_time=1.4,
            rate_func=smooth,
        )

        # Act 5 (11.4 - 14.0s): Warm wish line + Coder & AccoTax branded footer
        wishes_line = Text(
            "Wishing You a Year of Joy, Creativity, Code & Success",
            font_size=27,
            color="#DCE6F8",
        ).move_to(np.array([0.0, -1.78, 0.0]))
        wishes_line.set_z_index(4)

        self.play(FadeIn(wishes_line, shift=UP * 0.14), run_time=1.2, rate_func=smooth)

        logo_arr = make_circular_logo(root / "assets" / "coder_accotax_logo.png", size_px=160)
        logo_mob = ImageMobject(logo_arr).scale_to_fit_height(0.62)
        logo_ring = Circle(radius=0.33, color="#FFD166", stroke_width=2.0, stroke_opacity=0.85)
        logo_badge = Group(logo_ring, logo_mob)
        logo_mob.move_to(logo_ring.get_center())

        brand_text = Text(
            "Warm Wishes from Coder & AccoTax   •   www.codernaccotax.co.in",
            font_size=21,
            color="#B8C7E0",
        )
        footer_content = Group(logo_badge, brand_text).arrange(RIGHT, buff=0.28)
        footer_pill = RoundedRectangle(
            corner_radius=0.38,
            width=footer_content.width + 0.72,
            height=0.86,
            color="#FFD166",
            fill_color="#0B132B",
            fill_opacity=0.82,
            stroke_width=1.4,
            stroke_opacity=0.45,
        )
        footer_group = Group(footer_pill, footer_content).move_to(np.array([0.0, -2.85, 0.0]))
        footer_content.move_to(footer_pill.get_center())
        footer_group.set_z_index(4)

        self.play(FadeIn(footer_group, shift=UP * 0.16), run_time=1.4, rate_func=smooth)

        # Act 6 (14.0 - 16.0s): Gentle celebratory shimmer & calm hold
        self.play(
            fireworks.animate.scale(1.07),
            divider_star.animate.scale(1.35),
            run_time=1.0,
            rate_func=there_and_back,
        )
        self.wait(1.0)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        HappyNewYear2027().render()
