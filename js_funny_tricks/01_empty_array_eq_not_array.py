"""Vertical 9:16 JS Weird Tricks Short #01: Why is `[] == ![]` TRUE?!

Designed for Instagram Reels, YouTube Shorts, TikTok, LinkedIn & WhatsApp Status.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_01_empty_array/``
"""

import sys
import wave
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import numpy as np
from manim import *
from manim.utils.rate_functions import ease_out_back
from common.digital_logic_common import export_srt_copies, load_audio_clips
from js_funny_tricks.shorts_common import make_teacher_outro_card

# True 9:16 portrait logical frame coordinates (x in [-4.5, 4.5], y in [-8.0, 8.0])
config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#050914"

# Palette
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

SEGMENT_IDS = [
    "seg_01_hook",
    "seg_02_reveal",
    "seg_03_tip_cta",
]

SEGMENT_CUES = {
    "seg_01_hook": [
        ("Quick JS brain teaser!", 0.00, 2.20),
        ("What does [] == ![] return?", 2.20, 5.70),
        ("True or false? 3 seconds to guess!", 5.70, 9.936),
    ],
    "seg_02_reveal": [
        ("Plot twist: it returns TRUE!", 0.00, 3.00),
        ("How can a value equal its opposite?", 3.00, 6.20),
        ("Arrays are truthy, so ![] is false.", 6.20, 10.60),
        ("== converts both sides to numbers:", 10.60, 14.30),
        ("false -> 0, and [] -> \"\" -> 0!", 14.30, 19.60),
        ("JS literally compares 0 == 0!", 19.60, 23.496),
    ],
    "seg_03_tip_cta": [
        ("Never trust loose equality (==)!", 0.00, 3.60),
        ("Use === so [] === ![] is false!", 3.60, 8.60),
        ("Follow for Trick #02: \"baNaNa\"!", 8.60, 14.712),
    ],
}


def make_tick_sfx(path: Path, freq: float = 540.0, dur: float = 0.14, gain: float = 0.12) -> Path:
    """Create a subtle, clean stereo marimba-style sine ping WAV."""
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
    """Create a soft upward two-note chime WAV for the TRUE reveal."""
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


def make_sparkle_burst(center: np.ndarray, color: str = MINT, count: int = 16) -> VGroup:
    """Create radial sparkle dots for celebratory pop animations."""
    dots = VGroup()
    rng = np.random.default_rng(42)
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
        width=0.62, height=0.62, corner_radius=0.16,
        fill_color=accent, fill_opacity=0.18,
        stroke_color=accent, stroke_width=2.0,
    ).move_to(bg.get_left() + RIGHT * 0.54)
    badge_txt = Text(step_num, font="Consolas", font_size=22, color=accent, weight=BOLD).move_to(badge_bg.get_center())

    rule_lbl = Text(rule_title, font="Consolas", font_size=15, color=MUTED, weight=BOLD)
    rule_lbl.next_to(badge_bg, RIGHT, buff=0.28).align_to(bg.get_top() + DOWN * 0.24, UP)

    expr_group = VGroup(*[
        Text(txt, font="Consolas", font_size=26, color=col, weight=BOLD)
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


class JSShort01EmptyArray(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_01_empty_array"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_tick_3 = make_tick_sfx(sfx_dir / "tick_3.wav", freq=440.0)
        sfx_tick_2 = make_tick_sfx(sfx_dir / "tick_2.wav", freq=523.25)
        sfx_tick_1 = make_tick_sfx(sfx_dir / "tick_1.wav", freq=659.25)
        sfx_chime = make_chime_sfx(sfx_dir / "chime_true.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.65

        # ------------------------------------------------------------------
        # 1. Cinematic Animated Background (Grid + Drifting Ambient Orbs)
        # ------------------------------------------------------------------
        grid_lines = VGroup()
        for gx in np.linspace(-4.2, 4.2, 13):
            grid_lines.add(Line([gx, -8.0, 0], [gx, 8.0, 0], color="#132242", stroke_width=0.9, stroke_opacity=0.28))
        for gy in np.linspace(-7.6, 7.6, 21):
            grid_lines.add(Line([-4.5, gy, 0], [4.5, gy, 0], color="#132242", stroke_width=0.9, stroke_opacity=0.28))
        grid_lines.set_z_index(-5)

        orb1 = Circle(radius=2.9, fill_color=JS_YELLOW, fill_opacity=0.055, stroke_opacity=0.0).move_to([-2.4, 4.8, 0]).set_z_index(-4)
        orb2 = Circle(radius=3.2, fill_color=CYAN, fill_opacity=0.055, stroke_opacity=0.0).move_to([2.8, 0.2, 0]).set_z_index(-4)
        orb3 = Circle(radius=2.7, fill_color=CORAL, fill_opacity=0.048, stroke_opacity=0.0).move_to([-2.0, -4.5, 0]).set_z_index(-4)
        self.add(grid_lines, orb1, orb2, orb3)

        t_tracker = ValueTracker(0.0)
        orb_t = [0.0]

        def drift_orbs(mob, dt):
            orb_t[0] += dt
            s = orb_t[0]
            orb1.move_to([-2.2 + 0.75 * np.sin(s * 0.42), 4.6 + 0.55 * np.cos(s * 0.35), 0])
            orb2.move_to([2.4 + 0.65 * np.cos(s * 0.38), 0.3 + 0.70 * np.sin(s * 0.30), 0])
            orb3.move_to([-1.8 + 0.65 * np.sin(s * 0.31 + 1.4), -4.2 + 0.55 * np.cos(s * 0.40), 0])

        orb1.add_updater(drift_orbs)

        # ------------------------------------------------------------------
        # 2. Persistent Top Brand Chrome + Bottom Safe-Zone Subtitle & Progress Bar
        # ------------------------------------------------------------------
        logo_path = ROOT_DIR / "assets" / "coder_accotax_logo.png"
        brand_grp = VGroup()
        top_pill = RoundedRectangle(
            width=7.75, height=0.86, corner_radius=0.43,
            fill_color="#0A1224", fill_opacity=0.92,
            stroke_color="#233763", stroke_width=2.0,
        ).move_to([0.0, 6.72, 0]).set_z_index(20)
        brand_grp.add(top_pill)

        if logo_path.exists():
            logo = ImageMobject(str(logo_path))
            logo.height = 0.58
            logo.move_to([-3.32, 6.72, 0]).set_z_index(21)
            self.add(logo)

        brand_name = Text("Coder & AccoTax", font="Consolas", font_size=19, color=WHITE_SOFT, weight=BOLD)
        brand_name.move_to([-1.32, 6.72, 0]).set_z_index(21)

        ep_badge = make_pill(
            "JS TRICK #01", JS_YELLOW, width=2.35, height=0.52,
            font_size=16, fill_color="#262004", text_color=JS_YELLOW, stroke_width=2.0,
        ).move_to([2.46, 6.72, 0]).set_z_index(21)

        # Footer progress bar & URL
        prog_bg = RoundedRectangle(
            width=7.6, height=0.11, corner_radius=0.055,
            fill_color="#13203A", fill_opacity=0.95, stroke_opacity=0.0,
        ).move_to([0.0, -6.58, 0]).set_z_index(22)
        prog_fill = Rectangle(
            width=0.01, height=0.11,
            fill_color=JS_YELLOW, fill_opacity=0.95, stroke_opacity=0.0,
        ).align_to(prog_bg, LEFT).set_y(-6.58).set_z_index(23)

        def update_prog(mob, dt):
            frac = float(np.clip(self.renderer.time / total_dur, 0.004, 1.0))
            new_w = max(0.03, 7.6 * frac)
            mob.stretch_to_fit_width(new_w).align_to(prog_bg, LEFT).set_y(-6.58)

        prog_fill.add_updater(update_prog)

        watermark = Text(
            "www.codernaccotax.co.in", font="Consolas", font_size=15, color=MUTED, weight=MEDIUM
        ).move_to([0.0, -7.02, 0]).set_z_index(22)

        # Subtitle Pill (high z_index text guaranteed ABOVE box)
        sub_box = RoundedRectangle(
            width=7.75, height=0.84, corner_radius=0.22,
            fill_color="#0A1328", fill_opacity=0.97,
            stroke_color="#293E6E", stroke_width=2.4,
        ).move_to([0.0, -5.72, 0]).set_z_index(30)
        sub_txt = Text("Quick JS brain teaser!", font="Consolas", font_size=21, color="#FFFFFF", weight=BOLD).move_to(sub_box.get_center()).set_z_index(40)

        def make_sub_mob(text: str) -> Text:
            t = Text(text, font="Consolas", font_size=21, color="#FFFFFF", weight=BOLD)
            if t.width > 7.20:
                t.scale_to_fit_width(7.20)
            t.move_to(sub_box.get_center()).set_z_index(40)
            return t

        def set_subtitle(text: str, accent: str = "#293E6E"):
            new_t = make_sub_mob(text)
            sub_txt.become(new_t)
            return sub_box.animate.set_stroke(accent, width=2.5)

        def swap_sub_instant(text: str, accent: str = "#293E6E"):
            sub_txt.become(make_sub_mob(text))
            sub_box.set_stroke(accent, width=2.5)

        self.add(brand_grp, brand_name, ep_badge, prog_bg, prog_fill, watermark, sub_box, sub_txt)

        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))
        swap_sub_instant("Quick JS brain teaser!", JS_YELLOW)

        headline = Text("WILL THIS BE", font="Consolas", font_size=28, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("TRUE  or  FALSE ?", font="Consolas", font_size=34, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        # Hero Code Challenge Card
        hero_glow = RoundedRectangle(
            width=7.78, height=3.18, corner_radius=0.34,
            fill_color=JS_YELLOW, fill_opacity=0.08, stroke_color=JS_YELLOW, stroke_width=5.0, stroke_opacity=0.22,
        ).move_to([0.0, 2.05, 0]).set_z_index(9)
        hero_card = RoundedRectangle(
            width=7.60, height=3.00, corner_radius=0.30,
            fill_color="#0A1226", fill_opacity=0.98, stroke_color=JS_YELLOW, stroke_width=3.0,
        ).move_to([0.0, 2.05, 0]).set_z_index(10)

        # Mac-style terminal dots
        dots = VGroup(
            Dot(radius=0.10, color="#FF5F56"),
            Dot(radius=0.10, color="#FFBD2E"),
            Dot(radius=0.10, color="#27C93F"),
        ).arrange(RIGHT, buff=0.18).move_to([-2.95, 3.12, 0]).set_z_index(11)
        tab_lbl = Text("weird_js.js", font="Consolas", font_size=16, color=MUTED).move_to([0.0, 3.12, 0]).set_z_index(11)
        sep_line = Line([-3.50, 2.78, 0], [3.50, 2.78, 0], color="#1F3057", stroke_width=1.6).set_z_index(11)

        big_expr = VGroup(
            Text("[]", font="Consolas", font_size=62, color=CYAN, weight=BOLD),
            Text("==", font="Consolas", font_size=62, color=JS_YELLOW, weight=BOLD),
            Text("!", font="Consolas", font_size=62, color=CORAL, weight=BOLD),
            Text("[]", font="Consolas", font_size=62, color=CYAN, weight=BOLD),
        ).arrange(RIGHT, buff=0.28).move_to([0.0, 1.72, 0]).set_z_index(12)

        sub_code = Text("console.log( [] == ![] );", font="Consolas", font_size=21, color=MINT).move_to([0.0, 0.90, 0]).set_z_index(12)
        hero_group = VGroup(hero_glow, hero_card, dots, tab_lbl, sep_line, big_expr, sub_code)

        # Two choice pills
        true_pill = make_pill("TRUE", MINT, width=3.20, height=1.08, font_size=34, fill_color="#0D2218", stroke_width=3.2).move_to([-1.88, -0.95, 0]).set_z_index(12)
        false_pill = make_pill("FALSE", CORAL, width=3.20, height=1.08, font_size=34, fill_color="#261016", stroke_width=3.2).move_to([1.88, -0.95, 0]).set_z_index(12)

        question_badge = Text("?  COMMENT YOUR GUESS  ?", font="Consolas", font_size=19, color=JS_YELLOW, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(12)

        self.play(
            FadeIn(headline, shift=DOWN * 0.25),
            FadeIn(headline2, shift=DOWN * 0.25),
            FadeIn(hero_group, scale=0.82),
            run_time=0.85,
            rate_func=ease_out_back,
        )
        self.play(
            big_expr.animate.scale(1.08),
            hero_glow.animate.set_stroke(opacity=0.45),
            run_time=0.55,
            rate_func=there_and_back,
        )
        self.wait(0.80)

        # Cue 2: 2.20s
        self.play(set_subtitle("What does [] == ![] return?", CYAN), run_time=0.25)
        self.play(
            FadeIn(true_pill, shift=RIGHT * 0.4),
            FadeIn(false_pill, shift=LEFT * 0.4),
            run_time=0.65,
            rate_func=ease_out_back,
        )
        self.wait(2.60)

        # Cue 3: 5.70s — Pulse TRUE and FALSE alternately
        self.play(set_subtitle("True or false? 3 seconds to guess!", JS_YELLOW), FadeIn(question_badge, shift=UP * 0.2), run_time=0.30)
        self.play(true_pill.animate.scale(1.10), run_time=0.35, rate_func=there_and_back)
        self.play(false_pill.animate.scale(1.10), run_time=0.35, rate_func=there_and_back)

        # Pad cleanly to end of seg_01_hook
        elapsed = self.renderer.time - t_s1
        if d_hook > elapsed:
            self.wait(d_hook - elapsed)

        # ==================================================================
        # ACT 1B — 3-2-1 ANIMATED COUNTDOWN RING (3.00s)
        # ==================================================================
        cd_center = np.array([0.0, -3.55, 0.0])
        cd_track = Circle(radius=0.86, stroke_color="#1E2D52", stroke_width=10.0, fill_color="#0A1224", fill_opacity=0.95).move_to(cd_center).set_z_index(13)
        cd_ring = Arc(radius=0.86, start_angle=PI / 2, angle=TAU, stroke_color=JS_YELLOW, stroke_width=10.0).move_to(cd_center).set_z_index(14)
        cd_num = Text("3", font="Consolas", font_size=52, color=JS_YELLOW, weight=BOLD).move_to(cd_center).set_z_index(15)

        self.play(FadeIn(cd_track, scale=0.8), FadeIn(cd_ring), FadeIn(cd_num, scale=1.25), run_time=0.18)
        for label, sfx, col, ang_frac in [
            ("3", sfx_tick_3, JS_YELLOW, 2.0 / 3.0),
            ("2", sfx_tick_2, CYAN, 1.0 / 3.0),
            ("1", sfx_tick_1, CORAL, 0.01),
        ]:
            self.add_sound(str(sfx))
            new_num = Text(label, font="Consolas", font_size=52, color=col, weight=BOLD).move_to(cd_center).set_z_index(15)
            cd_num.become(new_num)
            new_arc = Arc(radius=0.86, start_angle=PI / 2, angle=TAU * ang_frac, stroke_color=col, stroke_width=10.0).move_to(cd_center).set_z_index(14)
            self.play(
                Transform(cd_ring, new_arc),
                cd_num.animate.scale(1.18),
                run_time=0.94,
                rate_func=linear,
            )
        self.play(FadeOut(VGroup(cd_track, cd_ring, cd_num), scale=0.7), FadeOut(question_badge), run_time=0.20)

        # ==================================================================
        # ACT 2 — REVEAL & STEP-BY-STEP COERCION PIPELINE (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        # Beat 2A: TRUE explodes with sparkles! (FALSE fades out cleanly to the right — zero overlap!)
        shock = Circle(radius=0.55, stroke_color=MINT, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=MINT, count=18)
        self.add(shock, sparkles)

        self.play(
            set_subtitle("Plot twist: it returns TRUE!", MINT),
            FadeOut(false_pill, shift=RIGHT * 1.4, scale=0.72),
            true_pill.animate.scale(1.24).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.2).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        ans_banner = Text("// => true  (WAIT... WHAT?!)", font="Consolas", font_size=24, color=MINT, weight=BOLD).move_to([0.0, -2.05, 0]).set_z_index(12)
        self.play(FadeIn(ans_banner, scale=1.2), run_time=0.45, rate_func=ease_out_back)
        self.wait(1.65)

        # Beat 2B: Transition into vertical Coercion Pipeline (3.00s)
        self.play(
            set_subtitle("How can a value equal its opposite?", CYAN),
            FadeOut(VGroup(headline, headline2, true_pill, ans_banner, hero_glow, dots, tab_lbl, sep_line, sub_code)),
            FadeOut(hero_card),
            big_expr.animate.scale(0.56).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "STEP-BY-STEP IN JAVASCRIPT", CYAN, width=6.60, height=0.64,
            font_size=20, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)
        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), run_time=0.45)

        elapsed = self.renderer.time - t_s2
        if elapsed < 6.10:
            self.wait(6.10 - elapsed)

        # Step 1 (6.20s): ![] -> false
        step1 = make_step_card(
            "01", "ToBoolean — Negate Empty Array",
            [("!", CORAL), ("[]", CYAN), ("→", MUTED), ("false", CORAL)],
            "Every object & array is TRUTHY!",
            CORAL,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(set_subtitle("Arrays are truthy, so ![] is false.", CORAL), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 10.50:
            self.wait(10.50 - elapsed)

        # Step 2 (10.60s): false -> 0
        step2 = make_step_card(
            "02", "ToNumber — Right-Hand Side",
            [("[]", CYAN), ("==", JS_YELLOW), ("false", CORAL), ("→", MUTED), ("0", JS_YELLOW)],
            "Loose == converts both sides to numbers",
            JS_YELLOW,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CYAN, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(
            set_subtitle("== converts both sides to numbers:", JS_YELLOW),
            GrowArrow(arr1),
            FadeIn(step2, shift=UP * 0.30),
            run_time=0.60,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s2
        if elapsed < 14.30:
            self.wait(14.30 - elapsed)

        # Step 3 (14.30s): [] -> "" -> 0
        step3 = make_step_card(
            "03", "ToPrimitive — Left-Hand Side",
            [("[]", CYAN), ("→", MUTED), ('""', MINT), ("→", MUTED), ("0", JS_YELLOW)],
            "Empty array joins to empty string, then 0!",
            CYAN,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=MINT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(
            set_subtitle('false -> 0, and [] -> "" -> 0!', CYAN),
            GrowArrow(arr2),
            FadeIn(step3, shift=UP * 0.30),
            run_time=0.65,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s2
        if elapsed < 19.55:
            self.wait(19.55 - elapsed)

        # Step 4 (19.60s): 0 == 0 => TRUE!
        step4 = make_step_card(
            "04", "Final Comparison — MIND BLOWN!",
            [("0", JS_YELLOW), ("==", JS_YELLOW), ("0", JS_YELLOW), ("→", MUTED), ("TRUE!", MINT)],
            "Both sides became 0 — so JS says true!",
            MINT,
            height=1.48,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=MINT, stroke_width=6.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=14)
        self.add(sparkles2)
        self.play(
            set_subtitle("JS literally compares 0 == 0!", MINT),
            GrowArrow(arr3),
            FadeIn(step4, scale=0.88),
            FadeIn(verdict_glow),
            *[d.animate.shift(d._burst_vec * 0.9).set_opacity(0.0) for d in sparkles2],
            run_time=0.75,
            rate_func=ease_out_back,
        )
        self.remove(sparkles2)
        self.play(verdict_glow.animate.scale(1.04).set_stroke(opacity=0.12), run_time=0.65, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s2
        if d_reveal > elapsed:
            self.wait(d_reveal - elapsed)

        # ==================================================================
        # ACT 3 — PRO TIP & NEXT SHORT TEASER (seg_03_tip_cta)
        # ==================================================================
        t_s3 = self.renderer.time
        voice_spans.append(("seg_03_tip_cta", t_s3, d_tip))
        self.add_sound(str(clip_map["seg_03_tip_cta"][0]))

        pipeline_all = VGroup(big_expr, why_hdr, step1, arr1, step2, arr2, step3, arr3, step4, verdict_glow)
        tip_title = Text("STUDENT PRO-TIP", font="Consolas", font_size=32, color=JS_YELLOW, weight=BOLD).move_to([0.0, 5.18, 0]).set_z_index(12)

        bad_card = make_step_card(
            "X", "Loose Equality (AVOID)",
            [("[]", CYAN), ("==", CORAL), ("![]", CORAL), ("→", MUTED), ("true", CORAL)],
            "Hidden coercion bugs happen silently",
            CORAL, height=1.42,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Strict Equality (USE THIS!)",
            [("[]", CYAN), ("===", MINT), ("![]", CYAN), ("→", MUTED), ("false", MINT)],
            "Checks value AND type — zero surprises!",
            MINT, height=1.42,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "ALWAYS USE  ===  (STRICT)", MINT, width=7.20, height=0.76,
            font_size=22, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Never trust loose equality (==)!", CORAL),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            run_time=0.70,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 3.55:
            self.wait(3.55 - elapsed)

        self.play(
            set_subtitle("Use === so [] === ![] is false!", MINT),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.70,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 8.55:
            self.wait(8.55 - elapsed)

        # Next Short Teaser Card
        next_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=2.8,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        next_tag = Text("NEXT SHORT • TRICK #02", font="Consolas", font_size=17, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        next_code = Text('"b" + "a" + +"a" + "a"', font="Consolas", font_size=26, color=CYAN, weight=BOLD).move_to([0.0, -1.60, 0]).set_z_index(13)
        next_ans = Text('→  "baNaNa"  (CLASSIC!)', font="Consolas", font_size=23, color=MINT, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
        next_card = VGroup(next_bg, next_tag, next_code, next_ans)

        teacher_card, teacher_avatar = make_teacher_outro_card(
            ROOT_DIR,
            center_y=-3.98,
            width=7.60,
            height=1.48,
            teacher_name="Sukanta Hui",
            role_line="Founder & Mentor  •  Coder & AccoTax",
            cta_line="Follow for Daily JS Tricks!",
        )

        anims = [
            set_subtitle('Follow for Trick #02: "baNaNa"!', JS_YELLOW),
            FadeIn(next_card, scale=0.86),
            FadeIn(teacher_card, shift=UP * 0.30),
        ]
        if teacher_avatar is not None:
            anims.append(FadeIn(teacher_avatar, scale=0.82))

        self.play(*anims, run_time=0.80, rate_func=ease_out_back)
        self.play(teacher_card[0].animate.set_stroke(opacity=0.58), run_time=0.60, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s3
        if d_tip > elapsed:
            self.wait(d_tip - elapsed)

        self.wait(0.60)
        export_srt_copies(self, ROOT_DIR, "01_empty_array_eq_not_array", voice_spans, SEGMENT_CUES)
