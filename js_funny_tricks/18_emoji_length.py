"""Vertical 9:16 JS Weird Tricks Short #18 (Series D #3): `"\\u{1F680}".length === 2`!

Draws a custom vector rocket icon (no raw emoji glyphs in Consolas Text!) to
guarantee crisp rendering on Windows with zero tofu boxes.
Includes the glowing Sukanta Hui teacher promo outro card.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_18_emoji_length/``
"""

import sys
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
from js_funny_tricks.shorts_common import (
    CORAL,
    CYAN,
    JS_YELLOW,
    MINT,
    MUTED,
    configure_portrait,
    make_chime_sfx,
    make_code_hero_card,
    make_pill,
    make_sparkle_burst,
    make_step_card,
    make_teacher_outro_card,
    play_countdown,
    setup_short_chrome,
)

configure_portrait()

SEGMENT_IDS = [
    "seg_01_hook",
    "seg_02_reveal",
    "seg_03_tip_cta",
]

SEGMENT_CUES = {
    "seg_01_hook": [
        ('One rocket emoji: "\\u{1F680}".length?', 0.00, 6.50),
        ("1 or 2? Breaks forms! 3s to guess!", 6.50, 13.920),
    ],
    "seg_02_reveal": [
        ("It returns 2 — not 1!", 0.00, 3.25),
        ("JS strings count UTF-16 code units!", 3.25, 9.00),
        ("Letters=1 unit, emojis exceed 16 bits!", 9.00, 12.00),
        ("1 rocket splits into 2 surrogate halves!", 12.00, 21.768),
    ],
    "seg_03_tip_cta": [
        ("Use [...str].length for real code points!", 0.00, 7.70),
        ("Follow Sukanta Hui • #19: {} === {}!", 7.70, 15.072),
    ],
}


def make_rocket_icon(scale: float = 0.62) -> VGroup:
    """Crisp vector rocket icon (zero font/emoji dependency)."""
    body = RoundedRectangle(
        width=0.46, height=0.88, corner_radius=0.22,
        fill_color="#EEF2FF", fill_opacity=1.0,
        stroke_color=CYAN, stroke_width=2.0,
    )
    nose = Polygon(
        [-0.20, 0.30, 0], [0.0, 0.72, 0], [0.20, 0.30, 0],
        fill_color=CORAL, fill_opacity=1.0,
        stroke_color=CORAL, stroke_width=1.0,
    )
    win_outer = Circle(radius=0.13, fill_color=CYAN, fill_opacity=1.0, stroke_color="#0A1A2E", stroke_width=2.0).move_to([0.0, 0.12, 0])
    win_glint = Circle(radius=0.045, fill_color="#FFFFFF", fill_opacity=0.9, stroke_width=0).move_to([-0.04, 0.16, 0])
    fin_l = Polygon(
        [-0.23, -0.14, 0], [-0.46, -0.44, 0], [-0.21, -0.42, 0],
        fill_color=CORAL, fill_opacity=1.0, stroke_width=0,
    )
    fin_r = Polygon(
        [0.23, -0.14, 0], [0.46, -0.44, 0], [0.21, -0.42, 0],
        fill_color=CORAL, fill_opacity=1.0, stroke_width=0,
    )
    flame_o = Polygon(
        [-0.14, -0.44, 0], [0.0, -0.82, 0], [0.14, -0.44, 0],
        fill_color=JS_YELLOW, fill_opacity=0.95, stroke_width=0,
    )
    flame_i = Polygon(
        [-0.07, -0.44, 0], [0.0, -0.66, 0], [0.07, -0.44, 0],
        fill_color=CORAL, fill_opacity=0.95, stroke_width=0,
    )
    rocket = VGroup(flame_o, flame_i, fin_l, fin_r, body, nose, win_outer, win_glint)
    rocket.scale(scale).rotate(-PI / 6)
    return rocket


class JSShort18EmojiLength(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_18_emoji_length"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_chime = make_chime_sfx(sfx_dir / "chime_reveal.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.60

        set_subtitle = setup_short_chrome(
            self, ROOT_DIR, "JS TRICK #18", total_dur, 'One rocket emoji: "\\u{1F680}".length?'
        )
        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))

        headline = Text("EMOJI LENGTH TRAP IN JS", font="Consolas", font_size=26, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("ONE ROCKET • ZERO SPACES", font="Consolas", font_size=25, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        hero_group, big_expr, hero_glow = make_code_hero_card(
            "emoji_length.js",
            [
                ('"\\u{1F680}"', CYAN),
                (".length", JS_YELLOW),
            ],
            "U+1F680 (rocket emoji)  //  1 or 2 ?",
            center_y=2.05,
            accent=JS_YELLOW,
            expr_font_size=33,
        )
        rocket_badge = make_rocket_icon(scale=0.66).move_to([2.95, 2.98, 0]).set_z_index(16)

        opt_left = make_pill("1", CORAL, width=3.40, height=1.08, font_size=36, fill_color="#261016", stroke_width=3.2).move_to([-1.92, -0.95, 0]).set_z_index(12)
        opt_right = make_pill("2", MINT, width=3.40, height=1.08, font_size=36, fill_color="#0D2218", stroke_width=3.2).move_to([1.92, -0.95, 0]).set_z_index(12)
        question_badge = Text("?  COMMENT YOUR GUESS  ?", font="Consolas", font_size=19, color=JS_YELLOW, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(12)

        self.play(
            FadeIn(headline, shift=DOWN * 0.25),
            FadeIn(headline2, shift=DOWN * 0.25),
            FadeIn(hero_group, scale=0.82),
            FadeIn(rocket_badge, shift=UP * 0.35 + RIGHT * 0.2, scale=0.7),
            run_time=0.85,
            rate_func=ease_out_back,
        )
        self.play(
            big_expr.animate.scale(1.06),
            rocket_badge.animate.shift(UP * 0.12 + RIGHT * 0.08),
            hero_glow.animate.set_stroke(opacity=0.45),
            run_time=0.55,
            rate_func=there_and_back,
        )

        elapsed = self.renderer.time - t_s1
        if elapsed < 6.45:
            self.wait(6.45 - elapsed)

        self.play(
            set_subtitle("1 or 2? Breaks forms! 3s to guess!", JS_YELLOW),
            FadeIn(opt_left, shift=RIGHT * 0.4),
            FadeIn(opt_right, shift=LEFT * 0.4),
            FadeIn(question_badge, shift=UP * 0.2),
            run_time=0.65,
            rate_func=ease_out_back,
        )
        self.play(opt_left.animate.scale(1.08), run_time=0.35, rate_func=there_and_back)
        self.play(opt_right.animate.scale(1.08), run_time=0.35, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s1
        if d_hook > elapsed:
            self.wait(d_hook - elapsed)

        # ==================================================================
        # ACT 1B — 3-2-1 COUNTDOWN (3.00s)
        # ==================================================================
        play_countdown(self, sfx_dir, center_y=-3.55, fade_extra=question_badge)

        # ==================================================================
        # ACT 2 — REVEAL & UTF-16 SURROGATE PAIR BREAKDOWN (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        shock = Circle(radius=0.55, stroke_color=CORAL, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=JS_YELLOW, count=18, seed=331)
        self.add(shock, sparkles)

        self.play(
            set_subtitle("It returns 2 — not 1!", CORAL),
            FadeOut(opt_left, shift=LEFT * 1.4, scale=0.72),
            opt_right.animate.scale(1.22).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.2).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        ans_banner = Text("// => 2  (UTF-16 SURROGATE PAIR!)", font="Consolas", font_size=21, color=CORAL, weight=BOLD).move_to([0.0, -2.05, 0]).set_z_index(12)
        self.play(FadeIn(ans_banner, scale=1.2), run_time=0.45, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 3.20:
            self.wait(3.20 - elapsed)

        hero_others = VGroup(*[m for m in hero_group if m is not big_expr])
        self.play(
            set_subtitle("JS strings count UTF-16 code units!", CYAN),
            FadeOut(VGroup(headline, headline2, opt_right, ans_banner, hero_others, rocket_badge)),
            big_expr.animate.scale(0.76).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "WHY ONE ROCKET HAS .length === 2", CYAN, width=7.00, height=0.64,
            font_size=19, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)

        step1 = make_step_card(
            "01", ".length Counts UTF-16 Units",
            [("1 unit", CYAN), ("=", MUTED), ("16 bits", JS_YELLOW), ("(2 bytes)", MUTED)],
            "Counts code units, NOT visual characters!",
            CYAN, expr_font_size=22,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 8.95:
            self.wait(8.95 - elapsed)

        step2 = make_step_card(
            "02", "Standard Letters Fit in 1 Unit",
            [("'A'.length", MINT), ("→", MUTED), ("1", MINT), ("  (<= U+FFFF)", MUTED)],
            "ASCII & basic scripts need just 16 bits!",
            MINT, expr_font_size=21,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CORAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(set_subtitle("Letters=1 unit, emojis exceed 16 bits!", JS_YELLOW), GrowArrow(arr1), FadeIn(step2, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 12.00:
            self.wait(12.00 - elapsed)

        step3 = make_step_card(
            "03", "Rocket Splits Into 2 Halves!",
            [("U+1F680", JS_YELLOW), ("→", MUTED), ("\\uD83D + \\uDE80", CORAL)],
            "High + low surrogate pair (2 code units)!",
            CORAL, expr_font_size=21,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        step4 = make_step_card(
            "04", "So .length Reports 2!",
            [('"\\u{1F680}".length', CYAN), ("→", MUTED), ("2", MINT)],
            ".slice(0, 1) even breaks the emoji in half!",
            JS_YELLOW, height=1.48, expr_font_size=22,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=JS_YELLOW, stroke_width=6.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        self.play(set_subtitle("1 rocket splits into 2 surrogate halves!", CORAL), GrowArrow(arr2), FadeIn(step3, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)
        self.wait(1.60)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=14, seed=347)
        self.add(sparkles2)
        self.play(
            GrowArrow(arr3),
            FadeIn(step4, scale=0.88),
            FadeIn(verdict_glow),
            *[d.animate.shift(d._burst_vec * 0.9).set_opacity(0.0) for d in sparkles2],
            run_time=0.75,
            rate_func=ease_out_back,
        )
        self.remove(sparkles2)
        self.play(verdict_glow.animate.scale(1.04).set_stroke(opacity=0.12), run_time=0.55, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s2
        if d_reveal > elapsed:
            self.wait(d_reveal - elapsed)

        # ==================================================================
        # ACT 3 — PRO TIP + TRICK #19 TEASER + TEACHER PROMO CARD (seg_03_tip_cta)
        # ==================================================================
        t_s3 = self.renderer.time
        voice_spans.append(("seg_03_tip_cta", t_s3, d_tip))
        self.add_sound(str(clip_map["seg_03_tip_cta"][0]))

        pipeline_all = VGroup(big_expr, why_hdr, step1, arr1, step2, arr2, step3, arr3, step4, verdict_glow)
        tip_title = Text("STUDENT PRO-TIP", font="Consolas", font_size=32, color=JS_YELLOW, weight=BOLD).move_to([0.0, 5.18, 0]).set_z_index(12)

        bad_card = make_step_card(
            "X", "Count Emojis With .length (BUG!)",
            [("str.length  // => 2 for 1 rocket", CORAL)],
            "Breaks max-length checks & slicing!",
            CORAL, height=1.42, expr_font_size=20,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Spread Into Code Points (SAFE!)",
            [("[...str].length  // => 1", MINT)],
            "Or use Intl.Segmenter for family emojis!",
            MINT, height=1.42, expr_font_size=22,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "USE  [...str].length  FOR EMOJIS", MINT, width=7.20, height=0.76,
            font_size=20, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Use [...str].length for real code points!", MINT),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.80,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 7.65:
            self.wait(7.65 - elapsed)

        next_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=2.8,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        next_tag = Text("NEXT SHORT • TRICK #19", font="Consolas", font_size=17, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        next_code = Text("{ a: 1 } === { a: 1 }", font="Consolas", font_size=23, color=CYAN, weight=BOLD).move_to([0.0, -1.60, 0]).set_z_index(13)
        next_ans = Text("→  false  (REFERENCE CHECK!)", font="Consolas", font_size=20, color=CORAL, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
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
            set_subtitle("Follow Sukanta Hui • #19: {} === {}!", JS_YELLOW),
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

        self.wait(0.55)
        export_srt_copies(self, ROOT_DIR, "18_emoji_length", voice_spans, SEGMENT_CUES)
