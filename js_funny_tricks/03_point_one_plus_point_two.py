"""Vertical 9:16 JS Weird Tricks Short #03: Why `0.1 + 0.2 === 0.3` is `FALSE`!

Designed for Instagram Reels, YouTube Shorts, TikTok, LinkedIn & WhatsApp Status.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_03_floating_point/``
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
        ("Quick JS math quiz!", 0.00, 2.20),
        ("What does 0.1 + 0.2 === 0.3 return?", 2.20, 8.20),
        ("True or false? 3 seconds to guess!", 8.20, 11.784),
    ],
    "seg_02_reveal": [
        ("Shocking answer: it is FALSE!", 0.00, 2.80),
        ("JS prints 0.30000000000000004!", 2.80, 7.60),
        ("Computers store decimals in binary (Base 2)", 7.60, 12.10),
        ("1/3 repeats in Base 10; 0.1 repeats in Base 2", 12.10, 18.60),
        ("Tiny rounding gives that extra 4!", 18.60, 23.856),
    ],
    "seg_03_tip_cta": [
        ("Money apps: use integer paise/cents!", 0.00, 5.20),
        ("Or compare with Number.EPSILON!", 5.20, 7.80),
        ('Follow for Trick #04: typeof NaN = "number"!', 7.80, 14.688),
    ],
}


class JSShort03FloatingPoint(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_03_floating_point"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_chime = make_chime_sfx(sfx_dir / "chime_reveal.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.60

        set_subtitle = setup_short_chrome(
            self, ROOT_DIR, "JS TRICK #03", total_dur, "Quick JS math quiz!"
        )
        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))

        headline = Text("EASY SCHOOL MATH... RIGHT?", font="Consolas", font_size=24, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("TRUE  or  FALSE ?", font="Consolas", font_size=34, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        hero_group, big_expr, hero_glow = make_code_hero_card(
            "floating_math.js",
            [
                ("0.1", CYAN),
                ("+", MUTED),
                ("0.2", CYAN),
                ("===", JS_YELLOW),
                ("0.3", MINT),
            ],
            "console.log( 0.1 + 0.2 === 0.3 );",
            center_y=2.05,
            accent=JS_YELLOW,
            expr_font_size=46,
        )

        opt_true = make_pill("TRUE", MINT, width=3.20, height=1.08, font_size=34, fill_color="#0D2218", stroke_width=3.2).move_to([-1.88, -0.95, 0]).set_z_index(12)
        opt_false = make_pill("FALSE", CORAL, width=3.20, height=1.08, font_size=34, fill_color="#261016", stroke_width=3.2).move_to([1.88, -0.95, 0]).set_z_index(12)
        question_badge = Text("?  COMMENT YOUR GUESS  ?", font="Consolas", font_size=19, color=JS_YELLOW, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(12)

        self.play(
            FadeIn(headline, shift=DOWN * 0.25),
            FadeIn(headline2, shift=DOWN * 0.25),
            FadeIn(hero_group, scale=0.82),
            run_time=0.85,
            rate_func=ease_out_back,
        )
        self.play(
            big_expr.animate.scale(1.06),
            hero_glow.animate.set_stroke(opacity=0.45),
            run_time=0.55,
            rate_func=there_and_back,
        )
        elapsed = self.renderer.time - t_s1
        if elapsed < 2.20:
            self.wait(2.20 - elapsed)

        self.play(set_subtitle("What does 0.1 + 0.2 === 0.3 return?", CYAN), run_time=0.25)
        self.play(
            FadeIn(opt_true, shift=RIGHT * 0.4),
            FadeIn(opt_false, shift=LEFT * 0.4),
            run_time=0.65,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s1
        if elapsed < 8.15:
            self.wait(8.15 - elapsed)

        self.play(set_subtitle("True or false? 3 seconds to guess!", JS_YELLOW), FadeIn(question_badge, shift=UP * 0.2), run_time=0.28)
        self.play(opt_true.animate.scale(1.09), run_time=0.35, rate_func=there_and_back)
        self.play(opt_false.animate.scale(1.09), run_time=0.35, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s1
        if d_hook > elapsed:
            self.wait(d_hook - elapsed)

        # ==================================================================
        # ACT 1B — 3-2-1 COUNTDOWN RING
        # ==================================================================
        play_countdown(self, sfx_dir, center_y=-3.55, fade_extra=question_badge)

        # ==================================================================
        # ACT 2 — REVEAL & IEEE 754 BINARY PIPELINE (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        shock = Circle(radius=0.55, stroke_color=CORAL, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=CORAL, count=18, seed=11)
        self.add(shock, sparkles)

        self.play(
            set_subtitle("Shocking answer: it is FALSE!", CORAL),
            FadeOut(opt_true, shift=LEFT * 1.4, scale=0.72),
            opt_false.animate.scale(1.22).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.2).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        # Show actual floating-point output with coral '4'!
        num_grp = VGroup(
            Text("0.3000000000000000", font="Consolas", font_size=22, color=JS_YELLOW, weight=BOLD),
            Text("4", font="Consolas", font_size=26, color=CORAL, weight=BOLD),
        ).arrange(RIGHT, buff=0.02)
        ans_banner = VGroup(
            Text("0.1 + 0.2 =", font="Consolas", font_size=22, color=MUTED, weight=BOLD),
            num_grp,
        ).arrange(RIGHT, buff=0.18)
        if ans_banner.width > 7.45:
            ans_banner.scale_to_fit_width(7.45)
        ans_banner.move_to([0.0, -2.05, 0]).set_z_index(12)

        elapsed = self.renderer.time - t_s2
        if elapsed < 2.75:
            self.wait(2.75 - elapsed)

        self.play(
            set_subtitle("JS prints 0.30000000000000004!", JS_YELLOW),
            FadeIn(ans_banner, scale=1.18),
            run_time=0.55,
            rate_func=ease_out_back,
        )
        self.play(num_grp[1].animate.scale(1.35), run_time=0.45, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 7.50:
            self.wait(7.50 - elapsed)

        # Transition to 4-step IEEE 754 binary explanation
        hero_others = VGroup(*[m for m in hero_group if m is not big_expr])
        self.play(
            set_subtitle("Computers store decimals in binary (Base 2)", CYAN),
            FadeOut(VGroup(headline, headline2, opt_false, ans_banner, hero_others)),
            big_expr.animate.scale(0.64).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "IEEE 754 BINARY FLOAT — STEP BY STEP", CYAN, width=7.00, height=0.64,
            font_size=18, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)

        step1 = make_step_card(
            "01", "Actual Result in JavaScript",
            [("0.3", JS_YELLOW), ("000000000000000", MUTED), ("4", CORAL)],
            "15 zeros, then a sneaky 4 at the end!",
            CORAL, expr_font_size=21,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        step2 = make_step_card(
            "02", "Stored in Binary (Base 2)",
            [("64-bit", CYAN), ("IEEE 754", JS_YELLOW), ("Float", CYAN)],
            "Powers of 2: 1/2, 1/4, 1/8 ... no exact 1/10!",
            JS_YELLOW, expr_font_size=22,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CYAN, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)
        self.play(GrowArrow(arr1), FadeIn(step2, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 12.05:
            self.wait(12.05 - elapsed)

        step3 = make_step_card(
            "03", "Endless Repeating Fraction!",
            [("0.1", CYAN), ("→", MUTED), ("0.00011001100...", JS_YELLOW)],
            "Just like 1/3 = 0.3333... never ends in Base 10!",
            CYAN, expr_font_size=20,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=MINT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(
            set_subtitle("1/3 repeats in Base 10; 0.1 repeats in Base 2", CYAN),
            GrowArrow(arr2),
            FadeIn(step3, shift=UP * 0.30),
            run_time=0.65,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s2
        if elapsed < 18.55:
            self.wait(18.55 - elapsed)

        step4 = make_step_card(
            "04", "Tiny Rounding Error Exposed!",
            [("0.1 + 0.2", CYAN), ("≠", CORAL), ("0.3", MINT), ("→", MUTED), ("FALSE!", CORAL)],
            "Leftover binary bits round up to +4e-17!",
            MINT, height=1.48, expr_font_size=22,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=MINT, stroke_width=6.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=14, seed=29)
        self.add(sparkles2)
        self.play(
            set_subtitle("Tiny rounding gives that extra 4!", MINT),
            GrowArrow(arr3),
            FadeIn(step4, scale=0.88),
            FadeIn(verdict_glow),
            *[d.animate.shift(d._burst_vec * 0.9).set_opacity(0.0) for d in sparkles2],
            run_time=0.75,
            rate_func=ease_out_back,
        )
        self.remove(sparkles2)
        self.play(verdict_glow.animate.scale(1.04).set_stroke(opacity=0.12), run_time=0.60, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s2
        if d_reveal > elapsed:
            self.wait(d_reveal - elapsed)

        # ==================================================================
        # ACT 3 — PRO TIP & TRICK #04 TEASER (seg_03_tip_cta)
        # ==================================================================
        t_s3 = self.renderer.time
        voice_spans.append(("seg_03_tip_cta", t_s3, d_tip))
        self.add_sound(str(clip_map["seg_03_tip_cta"][0]))

        pipeline_all = VGroup(big_expr, why_hdr, step1, arr1, step2, arr2, step3, arr3, step4, verdict_glow)
        tip_title = Text("STUDENT PRO-TIP", font="Consolas", font_size=32, color=JS_YELLOW, weight=BOLD).move_to([0.0, 5.18, 0]).set_z_index(12)

        bad_card = make_step_card(
            "X", "Raw Floats for Money (RISKY)",
            [("0.1 + 0.2 === 0.3", CORAL), ("→", MUTED), ("false", CORAL)],
            "Checkout totals & invoices fail silently!",
            CORAL, height=1.42, expr_font_size=21,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Integer Paise / Cents (EXACT!)",
            [("10 + 20 === 30", MINT), ("→", MUTED), ("true", JS_YELLOW)],
            "Or: Math.abs(a - b) < Number.EPSILON",
            MINT, height=1.42, expr_font_size=22,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "USE INTEGERS OR Number.EPSILON", MINT, width=7.20, height=0.76,
            font_size=20, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Money apps: use integer paise/cents!", MINT),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.80,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 5.15:
            self.wait(5.15 - elapsed)

        self.play(set_subtitle("Or compare with Number.EPSILON!", CYAN), rule_ribbon.animate.scale(1.04), run_time=0.40, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s3
        if elapsed < 7.75:
            self.wait(7.75 - elapsed)

        next_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=2.8,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        next_tag = Text("NEXT SHORT • TRICK #04", font="Consolas", font_size=17, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        next_code = Text("typeof NaN", font="Consolas", font_size=30, color=CYAN, weight=BOLD).move_to([0.0, -1.60, 0]).set_z_index(13)
        next_ans = Text('→  "number"  (REALLY?!)', font="Consolas", font_size=22, color=MINT, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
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
            set_subtitle('Follow for Trick #04: typeof NaN = "number"!', JS_YELLOW),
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
        export_srt_copies(self, ROOT_DIR, "03_point_one_plus_point_two", voice_spans, SEGMENT_CUES)
