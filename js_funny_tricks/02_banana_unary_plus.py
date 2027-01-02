"""Vertical 9:16 JS Weird Tricks Short #02: Why `"b" + "a" + +"a" + "a"` Prints `"baNaNa"`!

Designed for Instagram Reels, YouTube Shorts, TikTok, LinkedIn & WhatsApp Status.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_02_banana/``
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
        ("JS comedy time!", 0.00, 2.00),
        ('What does "b"+"a"+ +"a"+"a" print?', 2.00, 7.60),
        ("3 seconds to guess!", 7.60, 10.800),
    ],
    "seg_02_reveal": [
        ('It literally prints "baNaNa"!', 0.00, 2.90),
        ("How did capital N sneak in?", 2.90, 5.80),
        ('Middle trap: +  +"a" (unary plus!)', 5.80, 10.40),
        ("Second + tries to convert 'a' to number", 10.40, 16.20),
        ("'a' is not a number → produces NaN!", 16.20, 22.80),
        ('Glue together: "b"+"a"+"NaN"+"a" = baNaNa!', 22.80, 28.440),
    ],
    "seg_03_tip_cta": [
        ("Always guard math with Number.isNaN()!", 0.00, 6.20),
        ("Follow for Trick #03: 0.1 + 0.2 != 0.3!", 6.20, 15.192),
    ],
}


class JSShort02BaNaNa(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_02_banana"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_chime = make_chime_sfx(sfx_dir / "chime_reveal.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.60

        set_subtitle = setup_short_chrome(
            self, ROOT_DIR, "JS TRICK #02", total_dur, "JS comedy time!"
        )
        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))

        headline = Text("WHAT DOES THIS PRINT?", font="Consolas", font_size=26, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("SPOT THE EXTRA + SIGN!", font="Consolas", font_size=27, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        hero_group, big_expr, hero_glow = make_code_hero_card(
            "banana.js",
            [
                ('"b"', CYAN),
                ("+", MUTED),
                ('"a"', CYAN),
                ("+", JS_YELLOW),
                ('+"a"', CORAL),
                ("+", MUTED),
                ('"a"', CYAN),
            ],
            'console.log( ("b"+"a"+ +"a"+"a").toLowerCase() );',
            center_y=2.05,
            accent=JS_YELLOW,
            expr_font_size=40,
        )

        opt_left = make_pill('"baaa"', CORAL, width=3.20, height=1.08, font_size=30, fill_color="#261016", stroke_width=3.2).move_to([-1.88, -0.95, 0]).set_z_index(12)
        opt_right = make_pill('"baNaNa"', MINT, width=3.20, height=1.08, font_size=30, fill_color="#0D2218", stroke_width=3.2).move_to([1.88, -0.95, 0]).set_z_index(12)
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
        if elapsed < 2.00:
            self.wait(2.00 - elapsed)

        self.play(set_subtitle('What does "b"+"a"+ +"a"+"a" print?', CYAN), run_time=0.25)
        self.play(
            FadeIn(opt_left, shift=RIGHT * 0.4),
            FadeIn(opt_right, shift=LEFT * 0.4),
            run_time=0.65,
            rate_func=ease_out_back,
        )

        # Highlight the sneaky unary +"a" right as it's spoken
        self.wait(1.60)
        unary_hi = big_expr[4]
        self.play(unary_hi.animate.scale(1.24), run_time=0.45, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s1
        if elapsed < 7.55:
            self.wait(7.55 - elapsed)

        self.play(set_subtitle("3 seconds to guess!", JS_YELLOW), FadeIn(question_badge, shift=UP * 0.2), run_time=0.28)
        self.play(opt_left.animate.scale(1.08), run_time=0.35, rate_func=there_and_back)
        self.play(opt_right.animate.scale(1.08), run_time=0.35, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s1
        if d_hook > elapsed:
            self.wait(d_hook - elapsed)

        # ==================================================================
        # ACT 1B — 3-2-1 COUNTDOWN RING
        # ==================================================================
        play_countdown(self, sfx_dir, center_y=-3.55, fade_extra=question_badge)

        # ==================================================================
        # ACT 2 — REVEAL & STEP-BY-STEP BREAKDOWN (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        shock = Circle(radius=0.55, stroke_color=MINT, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=JS_YELLOW, count=18, seed=7)
        self.add(shock, sparkles)

        self.play(
            set_subtitle('It literally prints "baNaNa"!', MINT),
            FadeOut(opt_left, shift=LEFT * 1.4, scale=0.72),
            opt_right.animate.scale(1.22).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.2).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        ans_banner = Text('// => "baNaNa"  (WAIT... HOW?!)', font="Consolas", font_size=24, color=MINT, weight=BOLD).move_to([0.0, -2.05, 0]).set_z_index(12)
        self.play(FadeIn(ans_banner, scale=1.2), run_time=0.45, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 2.90:
            self.wait(2.90 - elapsed)

        # Transition into vertical 4-step pipeline
        hero_others = VGroup(*[m for m in hero_group if m is not big_expr])
        self.play(
            set_subtitle("How did capital N sneak in?", CYAN),
            FadeOut(VGroup(headline, headline2, opt_right, ans_banner, hero_others)),
            big_expr.animate.scale(0.68).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "UNARY PLUS TRICK — STEP BY STEP", CYAN, width=6.80, height=0.64,
            font_size=19, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)
        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), run_time=0.45)

        elapsed = self.renderer.time - t_s2
        if elapsed < 5.75:
            self.wait(5.75 - elapsed)

        # Step 1: Spot + +"a"
        step1 = make_step_card(
            "01", "Spot the Sneaky Space!",
            [('+"a"', CORAL), ("=", MUTED), ("Unary", JS_YELLOW), ("Plus", JS_YELLOW)],
            "1st + joins strings  |  2nd + converts to Number!",
            CORAL, expr_font_size=24,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(set_subtitle('Middle trap: +  +"a" (unary plus!)', CORAL), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 10.35:
            self.wait(10.35 - elapsed)

        # Step 2: +"a" tries Number("a")
        step2 = make_step_card(
            "02", "Unary Plus Calls ToNumber",
            [('+"a"', CORAL), ("→", MUTED), ('Number("a")', JS_YELLOW)],
            'Is letter "a" a valid number? Nope!',
            JS_YELLOW, expr_font_size=24,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CYAN, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(set_subtitle("Second + tries to convert 'a' to number", JS_YELLOW), GrowArrow(arr1), FadeIn(step2, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 16.15:
            self.wait(16.15 - elapsed)

        # Step 3: Returns NaN
        step3 = make_step_card(
            "03", "Produces Special Value NaN",
            [('+"a"', CORAL), ("→", MUTED), ("NaN", CORAL), ("(Not-a-Number)", MUTED)],
            'Capital N - lowercase a - capital N!',
            CYAN, expr_font_size=22,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=MINT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(set_subtitle("'a' is not a number → produces NaN!", CYAN), GrowArrow(arr2), FadeIn(step3, shift=UP * 0.30), run_time=0.65, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 22.75:
            self.wait(22.75 - elapsed)

        # Step 4: "b" + "a" + "NaN" + "a" = "baNaNa"!
        step4 = make_step_card(
            "04", "String Concatenation Finale!",
            [('"ba"', CYAN), ("+", MUTED), ("NaN", JS_YELLOW), ("+", MUTED), ('"a"', CYAN), ("→", MUTED), ('"baNaNa"', MINT)],
            'Call .toLowerCase() → "banana"!',
            MINT, height=1.48, expr_font_size=22,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=MINT, stroke_width=6.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=16, seed=19)
        self.add(sparkles2)
        self.play(
            set_subtitle('Glue together: "b"+"a"+"NaN"+"a" = baNaNa!', MINT),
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
            "X", "Blind Unary Plus (RISKY)",
            [('+"price"', CORAL), ("→", MUTED), ("NaN", CORAL)],
            "Bad input silently poisons your math!",
            CORAL, height=1.42,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Validate First (USE THIS!)",
            [("Number.isNaN(", MINT), ('+"a"', CYAN), (") →", MINT), ("true", JS_YELLOW)],
            "Catch invalid strings before calculating!",
            MINT, height=1.42, expr_font_size=21,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "GUARD MATH WITH Number.isNaN()", MINT, width=7.20, height=0.76,
            font_size=20, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Always guard math with Number.isNaN()!", MINT),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.80,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 6.15:
            self.wait(6.15 - elapsed)

        next_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=2.8,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        next_tag = Text("NEXT SHORT • TRICK #03", font="Consolas", font_size=17, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        next_code = Text("0.1 + 0.2 === 0.3", font="Consolas", font_size=27, color=CYAN, weight=BOLD).move_to([0.0, -1.60, 0]).set_z_index(13)
        next_ans = Text("→  false  (0.30000000000000004!)", font="Consolas", font_size=19, color=CORAL, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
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
            set_subtitle("Follow for Trick #03: 0.1 + 0.2 != 0.3!", JS_YELLOW),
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
        export_srt_copies(self, ROOT_DIR, "02_banana_unary_plus", voice_spans, SEGMENT_CUES)
