"""YouTube Channel Intro Animation for Coder & AccoTax (Side-by-Side Logo + Dotted Portrait).

Documented / Commented by: CNAT

Overview:
    Renders a standard-length 8.5-second 4K (2160p60) YouTube intro video combining:
      1. The Fibonacci-circle Coder & AccoTax logo (left, radii 1..21).
      2. A particle-assembled dotted portrait of Sukanta Hui from ``assets/sukanta_hui.png`` (right).
      3. Brand typography ("Coder & AccoTax", "Since 1998 · Code · Accounts · Tax",
         and "www.codernaccotax.co.in").
      4. A smooth transition from dotted portrait to the normal photo.
      5. A scatter-and-dissolve exit on the portrait while the logo centers itself.
      6. A synchronized 8.5-second felt-piano soundtrack generated via ``intro_music``.

Timeline (8.5s total):
    - Act 1 (0.0s - 1.5s): Ambient halo and all 8 Fibonacci logo circles bloom on the left.
    - Act 2 (1.5s - 3.6s): Scattered dots fade in and swirl into Sukanta Hui's portrait.
    - Act 3 (3.6s - 4.4s): Rim, divider, brand title, tagline, and website badge reveal.
    - Act 4 (4.4s - 5.9s): Dotted portrait blends smoothly into the normal photo.
    - Act 5 (5.9s - 7.7s): Photo breaks back into dots and scatters out while logo centers.
    - Act 6 (7.7s - 8.5s): Calm center halo pulse and resting hold before the video starts.

Usage:
    manim --disable_caching -p youtube_intro_full.py YouTubeIntroFull
"""

import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import warnings
import av
import numpy as np
from PIL import Image
from manim import *
from intro_music import generate_standard_intro_music
from logo_animation import compute_logo_circles
from logo_assemble import OUTER_BLUE, make_shaded_circle

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

# Virtual RGBA canvas dimensions used for vectorized portrait dot splatting (16:9).
CANVAS_W = 1600
CANVAS_H = 900

# Equal Manim-unit radius and symmetric positions for the left logo and right portrait.
SIDE_RADIUS_UNITS = 2.25
LOGO_CENTER = np.array([-2.75, 0.75, 0.0])
PORTRAIT_CENTER = np.array([2.75, 0.75, 0.0])

# Hexagonal lattice spacing and rendered dot radius (in virtual canvas pixels).
HEX_DX = 5.8
DOT_RADIUS_PX = 2.1


def make_soft_halo(radius: float) -> VGroup:
    """Create a subtle ambient radial glow behind the logo.

    Commented by CNAT:
        Uses 18 concentric filled circles with quadratically decaying opacity
        so the glow melts smoothly into the black background without hard edges.

    Args:
        radius: Base outer radius (in Manim units) that scales the glow spread.

    Returns:
        VGroup of concentric translucent circles placed behind the logo (z_index=-2).
    """
    halo = VGroup()
    steps = 18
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


def sample_portrait_dots(
    image_path: Path,
    cx: float,
    cy: float,
    outer_r_px: float,
    inner_r_px: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sample hexagonal-lattice (x, y, rgb) dots positioned around (cx, cy).

    Commented by CNAT:
        Hexagonal packing (alternating half-step row offsets with dy = dx * sqrt(3)/2)
        avoids random clumping/gaps while keeping clear spacing between dots. Sampling
        inside ``inner_r_px`` (< ``outer_r_px``) trims the source image's outer white rim.

    Args:
        image_path: Path to the RGBA source portrait image.
        cx: Target circle center X coordinate on the virtual canvas (pixels).
        cy: Target circle center Y coordinate on the virtual canvas (pixels).
        outer_r_px: Full portrait radius used to map canvas coords to source image pixels.
        inner_r_px: Effective sampling radius to exclude edge artifacts.

    Returns:
        Tuple of ``(tx, ty, rgb)`` float arrays for all opaque sampled dots.
    """
    im = Image.open(image_path).convert("RGBA")
    iw, ih = im.size
    src = np.array(im)

    dy = HEX_DX * np.sqrt(3.0) / 2.0
    ys_grid = np.arange(cy - inner_r_px, cy + inner_r_px + 1, dy)

    pts_x: list[np.ndarray] = []
    pts_y: list[np.ndarray] = []
    for row_idx, y in enumerate(ys_grid):
        offset = (HEX_DX * 0.5) if (row_idx % 2 == 1) else 0.0
        xs_row = np.arange(cx - inner_r_px + offset, cx + inner_r_px + 1, HEX_DX)
        mask = (xs_row - cx) ** 2 + (y - cy) ** 2 <= inner_r_px**2
        pts_x.append(xs_row[mask])
        pts_y.append(np.full(mask.sum(), y))

    tx = np.concatenate(pts_x)
    ty = np.concatenate(pts_y)

    # Map virtual canvas coordinates back to source image pixel coordinates.
    sx = np.clip(((tx - (cx - outer_r_px)) / (2.0 * outer_r_px) * (iw - 1)).astype(int), 0, iw - 1)
    sy = np.clip(((ty - (cy - outer_r_px)) / (2.0 * outer_r_px) * (ih - 1)).astype(int), 0, ih - 1)
    rgba = src[sy, sx]

    # Discard transparent pixels outside the circular portrait mask.
    keep = rgba[:, 3] > 30
    return tx[keep], ty[keep], rgba[keep, :3].astype(np.float32)


def make_normal_portrait_mobject(image_path: Path, radius_units: float, center: np.ndarray) -> ImageMobject:
    """Load the smooth normal portrait masked cleanly to match the dotted circle.

    Commented by CNAT:
        Resizes ``assets/sukanta_hui.png`` (Sukanta Hui) and masks out the outer white rim so its
        scale and position match the sampled dot lattice pixel-for-pixel.
    """
    size = 900
    im = Image.open(image_path).convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    arr = np.array(im)

    yy, xx = np.mgrid[0:size, 0:size]
    c = (size - 1) / 2.0
    dist = np.sqrt((xx - c) ** 2 + (yy - c) ** 2)
    # Match outer_r_px * 1.02 mapping while keeping inside SIDE_RADIUS_UNITS rim.
    mask_r = (size / 2.0) * (0.99 / 1.02)
    soft_alpha = np.clip(mask_r + 1.0 - dist, 0.0, 1.0)
    arr[:, :, 3] = (arr[:, :, 3].astype(np.float32) * soft_alpha).astype(np.uint8)

    mob = ImageMobject(arr)
    mob.height = 2.0 * radius_units * 1.02
    mob.move_to(center)
    mob.set_z_index(7)
    return mob


def build_dot_kernel(radius: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Precompute anti-aliased circular disk offsets and weights.

    Commented by CNAT:
        Precomputing the small (5x5 / 7x7) disk mask once lets ``splat_dots`` stamp
        thousands of smooth circular dots per frame using fast NumPy indexing.

    Args:
        radius: Circle radius in virtual canvas pixels.

    Returns:
        Tuple of ``(ox, oy, alpha)`` 1D arrays for active kernel pixels.
    """
    kr = int(np.ceil(radius)) + 1
    oy, ox = np.mgrid[-kr : kr + 1, -kr : kr + 1]
    dist = np.sqrt(ox**2 + oy**2)
    alpha = np.clip(radius + 0.6 - dist, 0.0, 1.0).astype(np.float32)
    mask = alpha > 0.01
    return ox[mask], oy[mask], alpha[mask]


def splat_dots(
    xs: np.ndarray,
    ys: np.ndarray,
    rgb: np.ndarray,
    kernel: tuple[np.ndarray, np.ndarray, np.ndarray],
    dot_alpha: np.ndarray | None = None,
) -> np.ndarray:
    """Vectorized anti-aliased dot rendering onto a 1600x900 RGBA canvas.

    Commented by CNAT:
        Accumulates weighted RGB and alpha per pixel, then divides RGB by total alpha
        (when > 1e-5) so fading or overlapping dots keep true brightness without
        double-darkening.

    Args:
        xs: Current X positions of all dots (pixels).
        ys: Current Y positions of all dots (pixels).
        rgb: Per-dot RGB colors in [0, 255] shape ``(N, 3)``.
        kernel: Output from ``build_dot_kernel``.
        dot_alpha: Optional per-dot opacity in [0, 1] used during fade-out.

    Returns:
        RGBA image array of shape ``(CANVAS_H, CANVAS_W, 4)`` with dtype ``uint8``.
    """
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
        weights = w if dot_alpha is None else (w * dot_alpha[valid])
        np.add.at(color_acc, flat, rgb[valid] * weights[:, None] if dot_alpha is not None else rgb[valid] * w)
        np.add.at(alpha_acc, flat, weights)

    norm = np.where(alpha_acc > 1e-5, alpha_acc, 1.0)[:, None]
    out_rgb = np.clip(color_acc / norm, 0, 255).astype(np.uint8)
    out_a = np.clip(alpha_acc * 255.0, 0, 255).astype(np.uint8)
    return np.dstack([out_rgb.reshape(CANVAS_H, CANVAS_W, 3), out_a.reshape(CANVAS_H, CANVAS_W)])


class YouTubeIntroFull(Scene):
    """Side-by-side YouTube channel intro scene for Coder & AccoTax.

    Commented by CNAT:
        Builds the Fibonacci logo first, assembles the dotted portrait beside it,
        displays brand text, then dissolves the portrait while centering the logo.
    """

    def construct(self):
        """Build and animate all eight acts of the channel intro."""
        root = ROOT_DIR

        # Generate and attach the crisp 8.5s felt-piano soundtrack from t = 0.
        music_path = generate_standard_intro_music(
            root / "media" / "audio" / "youtube_intro_full.wav",
            duration=8.5,
        )
        self.add_sound(str(music_path))

        # --- Left side: Fibonacci logo spheres (radii 1, 1, 2, 3, 5, 8, 13, 21) ---
        logo_specs = compute_logo_circles()
        total = len(logo_specs)
        logo_scale = SIDE_RADIUS_UNITS / 21.0

        halo = make_soft_halo(SIDE_RADIUS_UNITS * 1.25).move_to(LOGO_CENTER)
        shaded_groups: list[VGroup] = []
        for idx, (radius, center) in enumerate(logo_specs):
            # Larger circles stay behind smaller inner circles (z_index 0..7).
            z_idx = total - 1 - idx
            shaded = make_shaded_circle(
                radius=radius * logo_scale,
                center=center * logo_scale + LOGO_CENTER,
                z_index=z_idx,
                stroke_width=1.2,
                stroke_opacity=0.50,
            )
            shaded_groups.append(shaded)

        # --- Right side: Dotted portrait particle swarm ---
        pixels_per_unit = CANVAS_H / config.frame_height
        cx = CANVAS_W / 2.0 + PORTRAIT_CENTER[0] * pixels_per_unit
        cy = CANVAS_H / 2.0 - PORTRAIT_CENTER[1] * pixels_per_unit
        outer_r_px = SIDE_RADIUS_UNITS * pixels_per_unit
        inner_r_px = outer_r_px * 0.935

        tx, ty, rgb = sample_portrait_dots(
            root / "assets" / "sukanta_hui.png",
            cx=cx,
            cy=cy,
            outer_r_px=outer_r_px * 1.02,
            inner_r_px=inner_r_px,
        )
        kernel = build_dot_kernel(DOT_RADIUS_PX)
        count = len(tx)

        # Seeded scatter coordinates & per-dot swirl offsets for reproducible motion.
        rng = np.random.default_rng(2026)
        sx = rng.uniform(30.0, CANVAS_W - 30.0, size=count)
        sy = rng.uniform(30.0, CANVAS_H - 30.0, size=count)

        dist_norm = np.sqrt((tx - cx) ** 2 + (ty - cy) ** 2) / inner_r_px
        delays = np.clip(0.26 * dist_norm + rng.uniform(0.0, 0.14, size=count), 0.0, 0.38)
        dx_vec = tx - sx
        dy_vec = ty - sy
        swirl_amp = rng.uniform(0.08, 0.22, size=count) * rng.choice([-1.0, 1.0], size=count)

        def render_at_alpha(alpha: float) -> np.ndarray:
            """Interpolate scattered dots along curved swirl arcs at progress alpha."""
            u = np.clip((alpha - delays) / (1.0 - delays), 0.0, 1.0)
            eased = u * u * (3.0 - 2.0 * u)
            arc = np.sin(np.pi * eased) * swirl_amp
            cur_x = sx + dx_vec * eased - dy_vec * arc
            cur_y = sy + dy_vec * eased + dx_vec * arc
            return splat_dots(cur_x, cur_y, rgb, kernel)

        # Place particle canvas above the logo so incoming scattered dots drift cleanly in foreground.
        portrait_canvas = ImageMobject(render_at_alpha(0.0))
        portrait_canvas.height = config.frame_height
        portrait_canvas.move_to(ORIGIN)
        portrait_canvas.set_z_index(8)

        # Act 1 (0.0 - 1.5s): Ambient halo, logo core & outer Fibonacci circles bloom quickly
        self.play(
            FadeIn(halo, rate_func=smooth),
            FadeIn(shaded_groups[0], scale=0.85, rate_func=smooth),
            run_time=0.4,
        )
        self.play(
            LaggedStart(
                *[FadeIn(g, scale=0.90, rate_func=smooth) for g in shaded_groups[1:]],
                lag_ratio=0.18,
            ),
            run_time=1.1,
        )

        # Act 2 (1.5 - 3.6s): Scattered dots fade in and swirl crisply into the portrait
        def update_dots(mob: ImageMobject, alpha: float) -> None:
            mob.pixel_array[:, :, :] = render_at_alpha(alpha)

        self.play(FadeIn(portrait_canvas, rate_func=smooth), run_time=0.3)
        self.play(
            UpdateFromAlphaFunc(portrait_canvas, update_dots, rate_func=linear),
            run_time=1.8,
        )

        # Act 3 (3.6 - 4.4s): Portrait rim, divider, title, tagline, and website badge reveal together
        portrait_rim = Circle(
            radius=SIDE_RADIUS_UNITS,
            color="#EAEAF2",
            fill_opacity=0.0,
            stroke_width=2.0,
            stroke_opacity=0.80,
        ).move_to(PORTRAIT_CENTER)
        portrait_rim.set_z_index(9)

        divider = Line(
            np.array([0.0, LOGO_CENTER[1] - 1.5, 0.0]),
            np.array([0.0, LOGO_CENTER[1] + 1.5, 0.0]),
            color="#9694B9",
            stroke_width=2.0,
            stroke_opacity=0.65,
        )

        brand_title = Text(
            "Coder & AccoTax",
            font_size=48,
            color="#F2F2F8",
            weight=BOLD,
        ).move_to(np.array([0.0, -2.14, 0.0]))

        brand_sub = Text(
            "Since 1998  ·  Code · Accounts · Tax",
            font_size=22,
            color="#B1AFCB",
        ).next_to(brand_title, DOWN, buff=0.18)

        website_txt = Text(
            "www.codernaccotax.co.in",
            font_size=20,
            color="#7CE0F7",
            weight=BOLD,
        )
        website_pill = RoundedRectangle(
            width=website_txt.width + 0.50,
            height=website_txt.height + 0.20,
            corner_radius=0.20,
            fill_color="#0E1C33",
            fill_opacity=0.88,
            stroke_color="#4692B8",
            stroke_width=1.5,
        )
        website_badge = VGroup(website_pill, website_txt.move_to(website_pill.get_center())).next_to(
            brand_sub, DOWN, buff=0.20
        )

        self.play(
            Create(portrait_rim),
            GrowFromCenter(divider),
            LaggedStart(
                FadeIn(brand_title, shift=UP * 0.14, rate_func=smooth),
                FadeIn(brand_sub, shift=UP * 0.10, rate_func=smooth),
                FadeIn(website_badge, shift=UP * 0.08, rate_func=smooth),
                lag_ratio=0.20,
            ),
            run_time=0.8,
            rate_func=smooth,
        )

        # Act 4 (4.4 - 5.9s): Dotted portrait blends smoothly into the normal portrait
        normal_portrait = make_normal_portrait_mobject(
            root / "assets" / "sukanta_hui.png",
            radius_units=SIDE_RADIUS_UNITS,
            center=PORTRAIT_CENTER,
        )
        self.play(FadeIn(normal_portrait, rate_func=smooth), run_time=1.0)
        self.play(FadeOut(portrait_canvas, rate_func=smooth), run_time=0.5)

        # Act 5 (5.9 - 7.7s): Break back into dots, scatter out, and center logo smoothly
        portrait_canvas.set_opacity(1.0)
        self.play(
            FadeIn(portrait_canvas, rate_func=smooth),
            FadeOut(normal_portrait, rate_func=smooth),
            run_time=0.3,
        )

        # Random outward targets and inward-to-outward stagger for gradual dissolution.
        ex = rng.uniform(30.0, CANVAS_W - 30.0, size=count)
        ey = rng.uniform(30.0, CANVAS_H - 30.0, size=count)
        out_delays = np.clip(0.24 * (1.0 - dist_norm) + rng.uniform(0.0, 0.14, size=count), 0.0, 0.36)
        out_dx = ex - tx
        out_dy = ey - ty
        out_swirl = rng.uniform(0.08, 0.22, size=count) * rng.choice([-1.0, 1.0], size=count)

        def update_scatter_out(mob: ImageMobject, alpha: float) -> None:
            """Scatter assembled dots outward while fading each dot's alpha to zero."""
            u = np.clip((alpha - out_delays) / (1.0 - out_delays), 0.0, 1.0)
            eased = u * u * (3.0 - 2.0 * u)
            arc = np.sin(np.pi * eased) * out_swirl
            cur_x = tx + out_dx * eased - out_dy * arc
            cur_y = ty + out_dy * eased + out_dx * arc
            dot_a = np.clip(1.0 - eased * 1.15, 0.0, 1.0).astype(np.float32)
            mob.pixel_array[:, :, :] = splat_dots(cur_x, cur_y, rgb, kernel, dot_alpha=dot_a)

        logo_with_halo = VGroup(halo, *shaded_groups)
        center_shift = np.array([-LOGO_CENTER[0], 0.0, 0.0])

        self.play(
            UpdateFromAlphaFunc(portrait_canvas, update_scatter_out, rate_func=linear),
            logo_with_halo.animate.shift(center_shift),
            FadeOut(portrait_rim, rate_func=smooth),
            FadeOut(divider, rate_func=smooth),
            run_time=1.5,
            rate_func=smooth,
        )
        self.remove(portrait_canvas)

        # Act 6 (7.7 - 8.5s): Calm halo pulse in center and resting hold.
        self.play(
            halo.animate.scale(1.06),
            run_time=0.6,
            rate_func=there_and_back,
        )
        self.wait(0.2)


if __name__ == "__main__":
    with tempconfig(
        {
            "quality": "fourk_quality",
            "disable_caching": True,
            "disable_caching_warning": True,
            "preview": True,
        }
    ):
        YouTubeIntroFull().render()
