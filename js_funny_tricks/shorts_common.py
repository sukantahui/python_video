"""Shared 9:16 vertical UI, animated backdrop, SFX, and countdown helpers for `js_funny_tricks/`."""

import wave
from pathlib import Path

import numpy as np
from manim import *
from manim.utils.rate_functions import ease_out_back

# Palette (matches approved Short #01 visual style)
BG_DARK = "#050914"
CARD_BG = "#0D1528"
CARD_EDGE = "#1E2D52"
JS_YELLOW = "#F7DF1E"
CYAN = "#4ECDC4"
MINT = "#C3E88D"
CORAL = "#FF6B6B"
BLUE = "#82AAFF"
MUTED = "#94A3B8"
WHITE_SOFT = "#F1F5F9"


def configure_portrait() -> None:
    """Configure true 9:16 portrait logical coordinates (x in [-4.5, 4.5], y in [-8.0, 8.0])."""
    config.frame_width = 9.0
    config.frame_height = 16.0
    config.background_color = BG_DARK


def make_tick_sfx(path: Path, freq: float = 540.0, dur: float = 0.14, gain: float = 0.12) -> Path:
    """Create a subtle stereo marimba-style sine ping WAV."""
    sr = 44100
    t = np.linspace(0.0, dur, int(sr * dur), endpoint=False)
    env = np.exp(-t * 22.0) * (1.0 - np.exp(-t * 180.0))
    sig = gain * env * (0.8 * np.sin(2 * np.pi * freq * t) + 0.2 * np.sin(2 * np.pi * freq * 2.0 * t))
    pcm = (np.clip(sig, -1.0, 1.0) * 32767.0).astype(np.int16)
    stereo = np.column_stack([pcm, pcm]).reshape(-1)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())
    return path


def make_chime_sfx(path: Path, gain: float = 0.11) -> Path:
    """Create a soft upward two-note chime WAV for the reveal moment."""
    sr = 44100
    dur = 0.42
    t = np.linspace(0.0, dur, int(sr * dur), endpoint=False)
    sig = np.zeros_like(t)
    for start, freq in [(0.0, 523.25), (0.09, 783.99)]:
        mask = t >= start
        dt = t[mask] - start
        env = np.exp(-dt * 9.5) * (1.0 - np.exp(-dt * 160.0))
        sig[mask] += env * np.sin(2 * np.pi * freq * dt)
    sig *= gain
    pcm = (np.clip(sig, -1.0, 1.0) * 32767.0).astype(np.int16)
    stereo = np.column_stack([pcm, pcm]).reshape(-1)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())
    return path


def make_sparkle_burst(center: np.ndarray, color: str = MINT, count: int = 16, seed: int = 42) -> VGroup:
    """Create radial sparkle dots for celebratory pop animations."""
    dots = VGroup()
    rng = np.random.default_rng(seed)
    palette = [color, JS_YELLOW, CYAN, WHITE_SOFT]
    for i in range(count):
        ang = (2.0 * np.pi * i / count) + float(rng.uniform(-0.12, 0.12))
        rad = float(rng.uniform(0.045, 0.085))
        c = palette[i % len(palette)]
        d = Dot(point=center, radius=rad, color=c, fill_opacity=0.95).set_z_index(28)
        d._burst_vec = np.array([np.cos(ang), np.sin(ang), 0.0]) * float(rng.uniform(1.35, 2.55))
        dots.add(d)
    return dots


def make_pill(
    text: str,
    accent: str,
    width: float = 3.2,
    height: float = 0.78,
    font_size: float = 22,
    fill_color: str = CARD_BG,
    text_color: str | None = None,
    font: str = "Consolas",
    stroke_width: float = 2.6,
    fill_opacity: float = 0.96,
) -> VGroup:
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=height * 0.34,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=accent,
        stroke_width=stroke_width,
    )
    txt = Text(text, font=font, font_size=font_size, color=text_color or accent, weight=BOLD)
    if txt.width > width - 0.38:
        txt.scale_to_fit_width(width - 0.38)
    txt.move_to(bg.get_center())
    return VGroup(bg, txt)


def make_step_card(
    step_num: str,
    rule_title: str,
    expr_parts: list[tuple[str, str]],
    note_text: str,
    accent: str,
    width: float = 7.6,
    height: float = 1.38,
    expr_font_size: float = 26,
) -> VGroup:
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.20,
        fill_color=CARD_BG,
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=2.4,
    )
    badge_bg = RoundedRectangle(
        width=0.62,
        height=0.62,
        corner_radius=0.16,
        fill_color=accent,
        fill_opacity=0.18,
        stroke_color=accent,
        stroke_width=2.0,
    ).move_to(bg.get_left() + RIGHT * 0.54)
    badge_txt = Text(step_num, font="Consolas", font_size=22, color=accent, weight=BOLD).move_to(badge_bg.get_center())

    rule_lbl = Text(rule_title, font="Consolas", font_size=15, color=MUTED, weight=BOLD)
    rule_lbl.next_to(badge_bg, RIGHT, buff=0.28).align_to(bg.get_top() + DOWN * 0.24, UP)

    expr_group = VGroup(*[
        Text(txt, font="Consolas", font_size=expr_font_size, color=col, weight=BOLD)
        for txt, col in expr_parts
    ]).arrange(RIGHT, buff=0.14)
    if expr_group.width > width - 1.50:
        expr_group.scale_to_fit_width(width - 1.50)
    expr_group.next_to(badge_bg, RIGHT, buff=0.28).set_y(bg.get_y() - 0.02)

    note_lbl = Text(note_text, font="Consolas", font_size=14, color=CYAN)
    if note_lbl.width > width - 1.50:
        note_lbl.scale_to_fit_width(width - 1.50)
    note_lbl.next_to(badge_bg, RIGHT, buff=0.28).align_to(bg.get_bottom() + UP * 0.20, DOWN)

    return VGroup(bg, badge_bg, badge_txt, rule_lbl, expr_group, note_lbl).set_z_index(12)


def make_code_hero_card(
    filename: str,
    expr_parts: list[tuple[str, str]],
    sub_code_text: str,
    center_y: float = 2.05,
    accent: str = JS_YELLOW,
    expr_font_size: float = 52,
) -> tuple[VGroup, VGroup, VGroup]:
    """Build a glowing Mac-style code card. Returns (full_group, big_expr, hero_glow)."""
    hero_glow = RoundedRectangle(
        width=7.78, height=3.18, corner_radius=0.34,
        fill_color=accent, fill_opacity=0.08, stroke_color=accent, stroke_width=5.0, stroke_opacity=0.22,
    ).move_to([0.0, center_y, 0]).set_z_index(9)
    hero_card = RoundedRectangle(
        width=7.60, height=3.00, corner_radius=0.30,
        fill_color="#0A1226", fill_opacity=0.98, stroke_color=accent, stroke_width=3.0,
    ).move_to([0.0, center_y, 0]).set_z_index(10)

    dots = VGroup(
        Dot(radius=0.10, color="#FF5F56"),
        Dot(radius=0.10, color="#FFBD2E"),
        Dot(radius=0.10, color="#27C93F"),
    ).arrange(RIGHT, buff=0.18).move_to([-2.95, center_y + 1.07, 0]).set_z_index(11)
    tab_lbl = Text(filename, font="Consolas", font_size=16, color=MUTED).move_to([0.0, center_y + 1.07, 0]).set_z_index(11)
    sep_line = Line([-3.50, center_y + 0.73, 0], [3.50, center_y + 0.73, 0], color="#1F3057", stroke_width=1.6).set_z_index(11)

    big_expr = VGroup(*[
        Text(txt, font="Consolas", font_size=expr_font_size, color=col, weight=BOLD)
        for txt, col in expr_parts
    ]).arrange(RIGHT, buff=0.14)
    if big_expr.width > 6.85:
        big_expr.scale_to_fit_width(6.85)
    big_expr.move_to([0.0, center_y - 0.30, 0]).set_z_index(12)

    sub_code = Text(sub_code_text, font="Consolas", font_size=20, color=MINT)
    if sub_code.width > 6.85:
        sub_code.scale_to_fit_width(6.85)
    sub_code.move_to([0.0, center_y - 1.12, 0]).set_z_index(12)

    full_group = VGroup(hero_glow, hero_card, dots, tab_lbl, sep_line, big_expr, sub_code)
    return full_group, big_expr, hero_glow


def setup_short_chrome(
    scene: Scene,
    root_dir: Path,
    badge_label: str,
    total_dur: float,
    initial_sub: str,
):
    """Add drifting glow-orb background, Coder & AccoTax header, progress bar, and bulletproof subtitle pill."""
    grid_lines = VGroup()
    for gx in np.linspace(-4.2, 4.2, 13):
        grid_lines.add(Line([gx, -8.0, 0], [gx, 8.0, 0], color="#132242", stroke_width=0.9, stroke_opacity=0.28))
    for gy in np.linspace(-7.6, 7.6, 21):
        grid_lines.add(Line([-4.5, gy, 0], [4.5, gy, 0], color="#132242", stroke_width=0.9, stroke_opacity=0.28))
    grid_lines.set_z_index(-5)

    orb1 = Circle(radius=2.9, fill_color=JS_YELLOW, fill_opacity=0.055, stroke_opacity=0.0).move_to([-2.4, 4.8, 0]).set_z_index(-4)
    orb2 = Circle(radius=3.2, fill_color=CYAN, fill_opacity=0.055, stroke_opacity=0.0).move_to([2.8, 0.2, 0]).set_z_index(-4)
    orb3 = Circle(radius=2.7, fill_color=CORAL, fill_opacity=0.048, stroke_opacity=0.0).move_to([-2.0, -4.5, 0]).set_z_index(-4)
    scene.add(grid_lines, orb1, orb2, orb3)

    orb_t = [0.0]

    def drift_orbs(mob, dt):
        orb_t[0] += dt
        s = orb_t[0]
        orb1.move_to([-2.2 + 0.75 * np.sin(s * 0.42), 4.6 + 0.55 * np.cos(s * 0.35), 0])
        orb2.move_to([2.4 + 0.65 * np.cos(s * 0.38), 0.3 + 0.70 * np.sin(s * 0.30), 0])
        orb3.move_to([-1.8 + 0.65 * np.sin(s * 0.31 + 1.4), -4.2 + 0.55 * np.cos(s * 0.40), 0])

    orb1.add_updater(drift_orbs)

    top_pill = RoundedRectangle(
        width=7.75, height=0.86, corner_radius=0.43,
        fill_color="#0A1224", fill_opacity=0.92,
        stroke_color="#233763", stroke_width=2.0,
    ).move_to([0.0, 6.72, 0]).set_z_index(20)

    logo_path = root_dir / "assets" / "coder_accotax_logo.png"
    if logo_path.exists():
        logo = ImageMobject(str(logo_path))
        logo.height = 0.58
        logo.move_to([-3.32, 6.72, 0]).set_z_index(21)
        scene.add(logo)

    brand_name = Text("Coder & AccoTax", font="Consolas", font_size=19, color=WHITE_SOFT, weight=BOLD)
    brand_name.move_to([-1.32, 6.72, 0]).set_z_index(21)

    ep_badge = make_pill(
        badge_label, JS_YELLOW, width=2.35, height=0.52,
        font_size=16, fill_color="#262004", text_color=JS_YELLOW, stroke_width=2.0,
    ).move_to([2.46, 6.72, 0]).set_z_index(21)

    prog_bg = RoundedRectangle(
        width=7.6, height=0.11, corner_radius=0.055,
        fill_color="#13203A", fill_opacity=0.95, stroke_opacity=0.0,
    ).move_to([0.0, -6.58, 0]).set_z_index(22)
    prog_fill = Rectangle(
        width=0.03, height=0.11,
        fill_color=JS_YELLOW, fill_opacity=0.95, stroke_opacity=0.0,
    ).align_to(prog_bg, LEFT).set_y(-6.58).set_z_index(23)

    def update_prog(mob, dt):
        frac = float(np.clip(scene.renderer.time / total_dur, 0.004, 1.0))
        new_w = max(0.03, 7.6 * frac)
        mob.stretch_to_fit_width(new_w).align_to(prog_bg, LEFT).set_y(-6.58)

    prog_fill.add_updater(update_prog)

    watermark = Text(
        "www.codernaccotax.co.in", font="Consolas", font_size=15, color=MUTED, weight=MEDIUM
    ).move_to([0.0, -7.02, 0]).set_z_index(22)

    sub_box = RoundedRectangle(
        width=7.75, height=0.84, corner_radius=0.22,
        fill_color="#0A1328", fill_opacity=0.97,
        stroke_color=JS_YELLOW, stroke_width=2.5,
    ).move_to([0.0, -5.72, 0]).set_z_index(30)

    def make_sub_mob(text: str) -> Text:
        t = Text(text, font="Consolas", font_size=21, color="#FFFFFF", weight=BOLD)
        if t.width > 7.20:
            t.scale_to_fit_width(7.20)
        t.move_to(sub_box.get_center()).set_z_index(40)
        return t

    sub_txt = make_sub_mob(initial_sub)

    def set_subtitle(text: str, accent: str = "#293E6E"):
        sub_txt.become(make_sub_mob(text))
        return sub_box.animate.set_stroke(accent, width=2.5)

    scene.add(top_pill, brand_name, ep_badge, prog_bg, prog_fill, watermark, sub_box, sub_txt)
    return set_subtitle


def play_countdown(scene: Scene, sfx_dir: Path, center_y: float = -3.45, fade_extra=None, step_dur: float = 0.94) -> None:
    """Play an animated 3-2-1 circular arc countdown with subtle audio ticks."""
    sfx_3 = make_tick_sfx(sfx_dir / "tick_3.wav", freq=440.0)
    sfx_2 = make_tick_sfx(sfx_dir / "tick_2.wav", freq=523.25)
    sfx_1 = make_tick_sfx(sfx_dir / "tick_1.wav", freq=659.25)

    cd_center = np.array([0.0, center_y, 0.0])
    cd_track = Circle(radius=0.86, stroke_color="#1E2D52", stroke_width=10.0, fill_color="#0A1224", fill_opacity=0.95).move_to(cd_center).set_z_index(13)
    cd_ring = Arc(radius=0.86, start_angle=PI / 2, angle=TAU, stroke_color=JS_YELLOW, stroke_width=10.0).move_to(cd_center).set_z_index(14)
    cd_num = Text("3", font="Consolas", font_size=52, color=JS_YELLOW, weight=BOLD).move_to(cd_center).set_z_index(15)

    scene.play(FadeIn(cd_track, scale=0.8), FadeIn(cd_ring), FadeIn(cd_num, scale=1.25), run_time=0.16)
    for label, sfx, col, ang_frac in [
        ("3", sfx_3, JS_YELLOW, 2.0 / 3.0),
        ("2", sfx_2, CYAN, 1.0 / 3.0),
        ("1", sfx_1, CORAL, 0.01),
    ]:
        scene.add_sound(str(sfx))
        new_num = Text(label, font="Consolas", font_size=52, color=col, weight=BOLD).move_to(cd_center).set_z_index(15)
        cd_num.become(new_num)
        new_arc = Arc(radius=0.86, start_angle=PI / 2, angle=TAU * ang_frac, stroke_color=col, stroke_width=10.0).move_to(cd_center).set_z_index(14)
        scene.play(Transform(cd_ring, new_arc), cd_num.animate.scale(1.18), run_time=step_dur, rate_func=linear)

    fades = [FadeOut(VGroup(cd_track, cd_ring, cd_num), scale=0.7)]
    if fade_extra is not None:
        fades.append(FadeOut(fade_extra))
    scene.play(*fades, run_time=0.18)


def make_teacher_outro_card(
    root_dir: Path,
    center_y: float = -4.22,
    width: float = 7.60,
    height: float = 1.44,
    teacher_name: str = "Sukanta Hui",
    role_line: str = "Founder & Mentor  •  Coder & AccoTax",
    cta_line: str = "Follow for Daily JS Tricks!",
) -> tuple[VGroup, ImageMobject | None]:
    """Create a compact promotional teacher card with circular avatar badge for Short outros."""
    glow = RoundedRectangle(
        width=width + 0.14,
        height=height + 0.14,
        corner_radius=0.30,
        fill_color=JS_YELLOW,
        fill_opacity=0.07,
        stroke_color=JS_YELLOW,
        stroke_width=4.0,
        stroke_opacity=0.28,
    ).move_to([0.0, center_y, 0]).set_z_index(11)

    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.26,
        fill_color="#0A1429",
        fill_opacity=0.97,
        stroke_color=JS_YELLOW,
        stroke_width=2.6,
    ).move_to([0.0, center_y, 0]).set_z_index(12)

    badge_path = root_dir / "assets" / "sukanta_hui_badge.png"
    avatar = None
    text_left_x = -2.20
    if badge_path.exists():
        avatar = ImageMobject(str(badge_path))
        avatar.height = 1.18
        avatar.move_to([-2.96, center_y, 0]).set_z_index(14)

    name_lbl = Text(teacher_name, font="Consolas", font_size=23, color="#FFFFFF", weight=BOLD)
    name_lbl.move_to([0.55, center_y + 0.34, 0]).align_to([text_left_x, 0, 0], LEFT).set_z_index(13)

    role_lbl = Text(role_line, font="Consolas", font_size=14, color=CYAN, weight=BOLD)
    if role_lbl.width > 5.35:
        role_lbl.scale_to_fit_width(5.35)
    role_lbl.move_to([0.55, center_y - 0.02, 0]).align_to([text_left_x, 0, 0], LEFT).set_z_index(13)

    cta_lbl = Text(cta_line, font="Consolas", font_size=15, color=JS_YELLOW, weight=BOLD)
    if cta_lbl.width > 5.35:
        cta_lbl.scale_to_fit_width(5.35)
    cta_lbl.move_to([0.55, center_y - 0.37, 0]).align_to([text_left_x, 0, 0], LEFT).set_z_index(13)

    return VGroup(glow, bg, name_lbl, role_lbl, cta_lbl), avatar

