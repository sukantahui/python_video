"""YouTube Channel End Screen / Outro Animation for Coder & AccoTax.

Creates a 20.0-second 4K (2160p60) YouTube outro designed to match
``youtube_intro_full.py`` and the channel's Fibonacci circle branding:
  1. Blooms the shaded 8-circle Fibonacci Coder & AccoTax logo at top-center.
  2. Displays "Coder & AccoTax" and "Since 1998  ·  Code · Accounts · Tax".
  3. Reveals two symmetric 16:9 YouTube End-Screen placeholders
     ("WATCH NEXT" on left, "RECOMMENDED PLAYLIST" on right) leaving clear
     zones for YouTube's clickable end-screen cards.
  4. Animates a pulsing "SUBSCRIBE" call-to-action pill and creator strip with
     Sukanta Hui's circular portrait (``assets/sukanta_hui.png``).
  5. Pairs with a bespoke 20.0s soothing felt-piano closing cadence.

Usage:
    manim --disable_caching -p youtube_end.py YouTubeEnd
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
from manim import *
from intro_music import _render_piano_track
from logo_animation import compute_logo_circles
from logo_assemble import make_shaded_circle
from youtube_intro_full import make_normal_portrait_mobject, make_soft_halo

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

# Layout constants (16:9 frame: x in [-7.11, +7.11], y in [-4.0, +4.0])
LOGO_RADIUS = 0.96
LOGO_CENTER = np.array([0.0, 1.15, 0.0])
CARD_W = 4.10
CARD_H = CARD_W * 9.0 / 16.0  # Exact 16:9 YouTube End Screen aspect ratio
LEFT_CARD_CENTER = np.array([-4.45, 0.32, 0.0])
RIGHT_CARD_CENTER = np.array([4.45, 0.32, 0.0])


def generate_outro_music(output_path: Path, duration: float = 20.0) -> Path:
    """Synthesize a calm 20.0s felt-piano closing progression ending on Cmaj9."""
    notes = [
        # Bar 1 (0.0 - 4.0s): Fmaj9 — warm reflective landing from video end
        (87.31,  0.15, 0.28, -0.22),  # F2
        (130.81, 0.70, 0.23, -0.08),  # C3
        (220.00, 1.30, 0.22,  0.08),  # A3
        (261.63, 1.95, 0.22, -0.05),  # C4
        (329.63, 2.65, 0.24,  0.18),  # E4
        (392.00, 3.35, 0.21,  0.04),  # G4
        # Bar 2 (4.0 - 8.2s): G6 — uplifting expansion as cards draw in
        (98.00,  4.05, 0.28, -0.20),  # G2
        (146.83, 4.65, 0.23, -0.06),  # D3
        (246.94, 5.25, 0.22,  0.10),  # B3
        (293.66, 5.90, 0.23, -0.04),  # D4
        (329.63, 6.55, 0.24,  0.16),  # E4
        (392.00, 7.25, 0.22,  0.02),  # G4
        # Bar 3 (8.2 - 12.6s): Am9 — gentle engagement highlight for Subscribe CTA
        (110.00, 8.25, 0.29, -0.22),  # A2
        (164.81, 8.85, 0.23, -0.08),  # E3
        (246.94, 9.45, 0.22,  0.08),  # B3
        (261.63, 10.10, 0.23, -0.04), # C4
        (329.63, 10.75, 0.24,  0.15), # E4
        (392.00, 11.45, 0.23,  0.20), # G4
        # Bar 4 (12.6 - 19.5s): Cmaj9 final cadence — peaceful lingering resolution
        (130.81, 12.70, 0.30, -0.18), # C3
        (196.00, 13.30, 0.23, -0.05), # G3
        (246.94, 13.95, 0.21,  0.06), # B3
        (293.66, 14.60, 0.22, -0.04), # D4
        (329.63, 15.30, 0.24,  0.12), # E4
        (392.00, 16.05, 0.20,  0.00), # G4
        (523.25, 16.85, 0.16,  0.05), # C5 delicate bell-like top note
    ]
    return _render_piano_track(notes, output_path, duration=duration, fade_out_s=2.8)


def make_corner_brackets(rect: RoundedRectangle, length: float = 0.28, color: str = "#7C8CE0") -> VGroup:
    """Create sleek illuminated L-brackets around a 16:9 end-screen card."""
    corners = [
        (rect.get_corner(UL), RIGHT, DOWN),
        (rect.get_corner(UR), LEFT, DOWN),
        (rect.get_corner(DL), RIGHT, UP),
        (rect.get_corner(DR), LEFT, UP),
    ]
    brackets = VGroup()
    for pt, hx, vy in corners:
        b = VMobject(color=color, stroke_width=3.0, stroke_opacity=0.90)
        b.set_points_as_corners([pt + hx * length, pt, pt + vy * length])
        brackets.add(b)
    return brackets


def make_code_graphic(center: np.ndarray, accent: str) -> VGroup:
    """Build a crisp miniature BST + code-tag icon for the Code & Tech pillar."""
    r_pos = center + np.array([-0.42, 0.20, 0.0])
    l_pos = center + np.array([-0.74, -0.18, 0.0])
    g_pos = center + np.array([-0.10, -0.18, 0.0])

    n_r = Circle(radius=0.11, color=accent, fill_color="#14294A", fill_opacity=0.95, stroke_width=2.2).move_to(r_pos)
    n_l = Circle(radius=0.10, color=accent, fill_color="#14294A", fill_opacity=0.95, stroke_width=2.0).move_to(l_pos)
    n_g = Circle(radius=0.10, color=accent, fill_color="#14294A", fill_opacity=0.95, stroke_width=2.0).move_to(g_pos)
    e1 = Line(r_pos, l_pos, color="#8DA2E8", stroke_width=2.0).set_z_index(-0.5)
    e2 = Line(r_pos, g_pos, color="#8DA2E8", stroke_width=2.0).set_z_index(-0.5)
    code_tag = Text("</>", font="Consolas", font_size=26, color=accent, weight=BOLD).move_to(
        center + np.array([0.48, 0.0, 0.0])
    )
    return VGroup(e1, e2, n_r, n_l, n_g, code_tag)


def make_finance_graphic(center: np.ndarray, accent: str) -> VGroup:
    """Build a crisp rising ledger/analytics bar chart icon for Accounts & Tax."""
    heights = [0.18, 0.28, 0.38, 0.50]
    colors = ["#4F6DB8", "#4ECDC4", "#6CE0B8", accent]
    bars = VGroup()
    tops: list[np.ndarray] = []
    base_y = center[1] - 0.24
    start_x = center[0] - 0.72
    for i, (h, col) in enumerate(zip(heights, colors)):
        x = start_x + i * 0.26
        bar = RoundedRectangle(
            width=0.16,
            height=h,
            corner_radius=0.04,
            fill_color=col,
            fill_opacity=0.88,
            stroke_width=0,
        ).move_to(np.array([x, base_y + h / 2.0, 0.0]))
        bars.add(bar)
        tops.append(np.array([x, base_y + h + 0.08, 0.0]))

    trend = VMobject(color=accent, stroke_width=2.4)
    trend.set_points_as_corners(tops)
    end_dot = Dot(tops[-1], radius=0.045, color=accent)
    currency = Text("₹ %", font="Nirmala UI", font_size=22, color=accent, weight=BOLD).move_to(
        center + np.array([0.55, 0.0, 0.0])
    )
    return VGroup(bars, trend, end_dot, currency)


def make_pillar_card(
    label: str,
    sublabel: str,
    bullets: list[str],
    center: np.ndarray,
    accent: str,
    graphic: VGroup,
) -> tuple[VGroup, VGroup]:
    """Build an evergreen 16:9 brand pillar card usable across any tutorial video."""
    frame = RoundedRectangle(
        width=CARD_W,
        height=CARD_H,
        corner_radius=0.14,
        fill_color="#0B0F1F",
        fill_opacity=0.88,
        stroke_color="#3E4C8A",
        stroke_width=2.0,
    ).move_to(center)
    bracket_guide = RoundedRectangle(width=CARD_W + 0.14, height=CARD_H + 0.14, corner_radius=0.0).move_to(center)
    brackets = make_corner_brackets(bracket_guide, color=accent)

    top_tag = Text(label, font_size=19, color=accent, weight=BOLD).next_to(bracket_guide, UP, buff=0.16)
    hint = Text(sublabel, font_size=15, color="#8D92B0").next_to(bracket_guide, DOWN, buff=0.14)

    graphic.move_to(center + UP * 0.56)
    sep = Line(LEFT * 1.60, RIGHT * 1.60, color="#263156", stroke_width=1.4).move_to(center + UP * 0.12)

    bullet_lines = VGroup(
        *[Text(line, font_size=16, color="#E2E5F4") for line in bullets]
    ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    bullet_lines.move_to(center + DOWN * 0.44)

    card = VGroup(frame, graphic, sep, bullet_lines, top_tag, hint)
    return card, brackets


def make_subscribe_cta(center: np.ndarray) -> tuple[VGroup, SurroundingRectangle]:
    """Create the animated crimson Subscribe pill and pulsing accent halo."""
    pill = RoundedRectangle(
        width=2.95,
        height=0.64,
        corner_radius=0.32,
        fill_color="#D62839",
        fill_opacity=0.96,
        stroke_color="#FF6B78",
        stroke_width=2.2,
    ).move_to(center)

    play_tri = (
        Triangle(color=WHITE, fill_color=WHITE, fill_opacity=1.0, stroke_width=0)
        .scale(0.11)
        .rotate(-90 * DEGREES)
    )
    txt = Text("SUBSCRIBE", font_size=21, color=WHITE, weight=BOLD)
    content = VGroup(play_tri, txt).arrange(RIGHT, buff=0.16).move_to(pill.get_center())

    pulse_ring = SurroundingRectangle(
        pill,
        color="#FF8A94",
        buff=0.08,
        corner_radius=0.36,
        stroke_width=2.0,
        stroke_opacity=0.75,
    )
    return VGroup(pill, content), pulse_ring


class YouTubeEnd(Scene):
    """20.0-second 4K YouTube end-screen outro for Coder & AccoTax."""

    def construct(self):
        root = ROOT_DIR

        # Generate and attach the 20.0s soothing felt-piano closing soundtrack.
        music_path = generate_outro_music(root / "media" / "audio" / "youtube_end.wav", duration=20.0)
        self.add_sound(str(music_path))

        # --- Top Header ("Thanks for Watching!") ---
        thanks = Text("Thanks for Watching!", font_size=36, color="#F2F2F8", weight=BOLD).to_edge(UP, buff=0.30)
        thanks_sub = Text(
            "Learn  ·  Practice  ·  Master",
            font_size=18,
            color="#96A2E8",
        ).next_to(thanks, DOWN, buff=0.10)

        # --- Center Fibonacci Logo (matching youtube_intro_full.py) ---
        logo_specs = compute_logo_circles()
        total = len(logo_specs)
        logo_scale = LOGO_RADIUS / 21.0
        halo = make_soft_halo(LOGO_RADIUS * 1.35).move_to(LOGO_CENTER)

        shaded_groups: list[VGroup] = []
        for idx, (radius, center) in enumerate(logo_specs):
            shaded = make_shaded_circle(
                radius=radius * logo_scale,
                center=center * logo_scale + LOGO_CENTER,
                z_index=total - 1 - idx,
                stroke_width=1.0,
                stroke_opacity=0.55,
            )
            shaded_groups.append(shaded)

        brand_title = Text("Coder & AccoTax", font_size=28, color="#F2F2F8", weight=BOLD).move_to(
            np.array([0.0, -0.25, 0.0])
        )
        brand_sub = Text(
            "Since 1998  ·  Code · Accounts · Tax",
            font_size=15,
            color="#B1AFCB",
        ).next_to(brand_title, DOWN, buff=0.10)

        website_txt = Text(
            "www.codernaccotax.co.in",
            font_size=17,
            color="#7CE0F7",
            weight=BOLD,
        )
        website_pill = RoundedRectangle(
            width=website_txt.width + 0.44,
            height=website_txt.height + 0.18,
            corner_radius=0.18,
            fill_color="#0E1C33",
            fill_opacity=0.88,
            stroke_color="#4692B8",
            stroke_width=1.4,
        )
        website_badge = VGroup(website_pill, website_txt.move_to(website_pill.get_center())).next_to(
            brand_sub, DOWN, buff=0.18
        )

        # --- Symmetric Evergreen Brand Pillar Cards (usable on any tutorial video) ---
        left_card, left_brackets = make_pillar_card(
            "CODE & TECH",
            "Hands-On Programming Tutorials",
            [
                "• Python · Manim · Web Dev",
                "• DSA · Algorithms · SQL",
                "• Logic Building & Projects",
            ],
            LEFT_CARD_CENTER,
            accent="#58C4DD",
            graphic=make_code_graphic(ORIGIN, accent="#58C4DD"),
        )
        right_card, right_brackets = make_pillar_card(
            "ACCOUNTS & TAX",
            "Practical Finance & Tax Guides",
            [
                "• Accounting & Tally Prime",
                "• GST, Income Tax & TDS",
                "• Excel & Business Finance",
            ],
            RIGHT_CARD_CENTER,
            accent="#FFD166",
            graphic=make_finance_graphic(ORIGIN, accent="#FFD166"),
        )

        # --- Center Subscribe CTA + Bottom Creator Bar ---
        sub_btn, sub_pulse = make_subscribe_cta(np.array([0.0, -1.88, 0.0]))
        footer_line = Line(LEFT * 5.8, RIGHT * 5.8, color="#2D3559", stroke_width=1.6).move_to(
            np.array([0.0, -2.62, 0.0])
        )

        portrait = make_normal_portrait_mobject(
            root / "assets" / "sukanta_hui.png",
            radius_units=0.34,
            center=ORIGIN,
        )
        portrait_rim = Circle(radius=0.34, color="#96A2E8", stroke_width=2.0).move_to(portrait.get_center())
        creator_badge = Group(portrait, portrait_rim)
        creator_text = Text(
            "Sukanta Hui  ·  Like  ·  Share  ·  Subscribe for New Tutorials",
            font_size=19,
            color="#D7D9EA",
        )
        creator_bar = Group(creator_badge, creator_text).arrange(RIGHT, buff=0.22).move_to(
            np.array([0.0, -3.22, 0.0])
        )

        # Act 1 (0.0 - 2.0s): Header & core halo bloom gently
        self.play(
            FadeIn(thanks, shift=DOWN * 0.14),
            FadeIn(thanks_sub, shift=DOWN * 0.10),
            FadeIn(halo),
            FadeIn(shaded_groups[0], scale=0.82),
            run_time=2.0,
            rate_func=smooth,
        )

        # Act 2 (2.0 - 5.2s): Remaining 7 Fibonacci circles expand outward
        self.play(
            LaggedStart(*[FadeIn(g, scale=0.88, rate_func=smooth) for g in shaded_groups[1:]], lag_ratio=0.22),
            run_time=3.2,
        )

        # Act 3 (5.2 - 7.8s): Brand typography, website URL & subtle footer divider
        self.play(
            LaggedStart(
                FadeIn(brand_title, shift=UP * 0.14),
                FadeIn(brand_sub, shift=UP * 0.10),
                FadeIn(website_badge, shift=UP * 0.10),
                GrowFromCenter(footer_line),
                lag_ratio=0.22,
            ),
            run_time=2.6,
            rate_func=smooth,
        )

        # Act 4 (7.8 - 10.8s): Left & Right 16:9 YouTube End Screen Cards draw symmetrically
        self.play(
            FadeIn(left_card, scale=0.95),
            FadeIn(right_card, scale=0.95),
            Create(left_brackets),
            Create(right_brackets),
            run_time=3.0,
            rate_func=smooth,
        )

        # Act 5 (10.8 - 13.6s): Subscribe CTA pill & Sukanta Hui creator bar enter + click accent
        self.play(
            FadeIn(sub_btn, scale=0.90),
            FadeIn(creator_bar, shift=UP * 0.12),
            run_time=1.8,
            rate_func=smooth,
        )
        self.play(
            sub_btn.animate.scale(1.06),
            ShowPassingFlash(sub_pulse, time_width=0.6),
            run_time=1.0,
            rate_func=there_and_back,
        )

        # Act 6 (13.6 - 18.2s): Calm End-Screen hold with gentle ambient breathing
        self.play(
            halo.animate.scale(1.08),
            left_brackets.animate.set_stroke(color="#8BE0F5", opacity=1.0),
            right_brackets.animate.set_stroke(color="#FFE399", opacity=1.0),
            run_time=2.3,
            rate_func=there_and_back,
        )
        self.play(
            ShowPassingFlash(sub_pulse, time_width=0.7),
            halo.animate.scale(1.05),
            run_time=2.3,
            rate_func=there_and_back,
        )

        # Act 7 (18.2 - 20.0s): Graceful fade-out synced with piano decay
        all_visible = Group(
            thanks,
            thanks_sub,
            halo,
            *shaded_groups,
            brand_title,
            brand_sub,
            website_badge,
            left_card,
            left_brackets,
            right_card,
            right_brackets,
            sub_btn,
            footer_line,
            creator_bar,
        )
        self.play(FadeOut(all_visible, rate_func=smooth), run_time=1.8)


if __name__ == "__main__":
    with tempconfig(
        {
            "quality": "fourk_quality",
            "disable_caching": True,
            "disable_caching_warning": True,
            "preview": True,
        }
    ):
        YouTubeEnd().render()
