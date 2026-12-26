import sys
from pathlib import Path
_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths
ROOT_DIR = setup_project_paths()

from pathlib import Path
import numpy as np
from PIL import Image
from manim import *
from intro_music import generate_portrait_music

CANVAS_W = 1920
CANVAS_H = 1080
PORTRAIT_RADIUS_PX = 452.0
INNER_SAMPLE_RADIUS_PX = 418.0
HEX_DX = 9.0
DOT_RADIUS_PX = 3.3


def sample_portrait_dots(image_path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sample hexagonal-lattice (x, y, rgb) dots from the circular portrait."""
    im = Image.open(image_path).convert("RGBA")
    iw, ih = im.size
    src = np.array(im)

    cx, cy = CANVAS_W / 2.0, CANVAS_H / 2.0
    dy = HEX_DX * np.sqrt(3.0) / 2.0
    ys_grid = np.arange(cy - INNER_SAMPLE_RADIUS_PX, cy + INNER_SAMPLE_RADIUS_PX + 1, dy)

    pts_x: list[np.ndarray] = []
    pts_y: list[np.ndarray] = []
    for row_idx, y in enumerate(ys_grid):
        offset = (HEX_DX * 0.5) if (row_idx % 2 == 1) else 0.0
        xs_row = np.arange(cx - INNER_SAMPLE_RADIUS_PX + offset, cx + INNER_SAMPLE_RADIUS_PX + 1, HEX_DX)
        mask = (xs_row - cx) ** 2 + (y - cy) ** 2 <= INNER_SAMPLE_RADIUS_PX**2
        pts_x.append(xs_row[mask])
        pts_y.append(np.full(mask.sum(), y))

    tx = np.concatenate(pts_x)
    ty = np.concatenate(pts_y)

    # Map canvas coordinates to source portrait pixel coordinates
    sx = np.clip(((tx - (cx - PORTRAIT_RADIUS_PX)) / (2.0 * PORTRAIT_RADIUS_PX) * (iw - 1)).astype(int), 0, iw - 1)
    sy = np.clip(((ty - (cy - PORTRAIT_RADIUS_PX)) / (2.0 * PORTRAIT_RADIUS_PX) * (ih - 1)).astype(int), 0, ih - 1)
    rgba = src[sy, sx]

    keep = rgba[:, 3] > 30
    return tx[keep], ty[keep], rgba[keep, :3].astype(np.float32)


def build_dot_kernel(radius: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Precompute anti-aliased circular disk offsets and weights."""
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
) -> np.ndarray:
    """Vectorized anti-aliased dot rendering onto a 1920x1080 RGBA canvas."""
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


class DotPortrait(Scene):
    def construct(self):
        root = ROOT_DIR
        music_path = generate_portrait_music(
            root / "media" / "audio" / "dot_portrait.wav",
            duration=10.7,
        )
        self.add_sound(str(music_path))

        tx, ty, rgb = sample_portrait_dots(root / "assets" / "sukanta_hui.png")
        kernel = build_dot_kernel(DOT_RADIUS_PX)
        count = len(tx)

        # Deterministic scattered starting positions across the entire 16:9 frame
        rng = np.random.default_rng(2026)
        sx = rng.uniform(30.0, CANVAS_W - 30.0, size=count)
        sy = rng.uniform(30.0, CANVAS_H - 30.0, size=count)

        # Per-dot stagger delay and gentle swirl amplitude so dots flow organically
        cx, cy = CANVAS_W / 2.0, CANVAS_H / 2.0
        dist_norm = np.sqrt((tx - cx) ** 2 + (ty - cy) ** 2) / INNER_SAMPLE_RADIUS_PX
        delays = np.clip(0.28 * dist_norm + rng.uniform(0.0, 0.14, size=count), 0.0, 0.40)

        dx_vec = tx - sx
        dy_vec = ty - sy
        swirl_sign = rng.choice([-1.0, 1.0], size=count)
        swirl_amp = rng.uniform(0.08, 0.24, size=count) * swirl_sign

        def render_at_alpha(alpha: float) -> np.ndarray:
            u = np.clip((alpha - delays) / (1.0 - delays), 0.0, 1.0)
            # Smoothstep easing per dot
            eased = u * u * (3.0 - 2.0 * u)
            arc = np.sin(np.pi * eased) * swirl_amp
            cur_x = sx + dx_vec * eased - dy_vec * arc
            cur_y = sy + dy_vec * eased + dx_vec * arc
            return splat_dots(cur_x, cur_y, rgb, kernel)

        # Initial scattered frame
        canvas = ImageMobject(render_at_alpha(0.0))
        canvas.height = config.frame_height
        canvas.move_to(ORIGIN)

        # Act 1: Scattered dots fade in gently
        self.play(FadeIn(canvas), run_time=1.2, rate_func=smooth)

        # Act 2: Scattered dots swirl and assemble into the dotted portrait
        def update_dots(mob: ImageMobject, alpha: float) -> None:
            mob.pixel_array[:, :, :] = render_at_alpha(alpha)

        self.play(
            UpdateFromAlphaFunc(canvas, update_dots),
            run_time=6.0,
            rate_func=linear,
        )

        # Act 3: Draw a crisp circular border around the assembled dotted portrait
        pixels_per_unit = CANVAS_H / config.frame_height
        rim_radius = 426.0 / pixels_per_unit
        rim = Circle(
            radius=rim_radius,
            color="#EAEAF2",
            fill_opacity=0.0,
            stroke_width=2.5,
            stroke_opacity=0.85,
        ).move_to(ORIGIN)

        self.play(Create(rim), run_time=1.0, rate_func=smooth)
        self.wait(2.5)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "preview": True}):
        DotPortrait().render()
