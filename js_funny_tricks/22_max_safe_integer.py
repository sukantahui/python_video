"""Vertical 9:16 JS Weird Tricks Short #22 (Season 2 • Series E #2):
`9999999999999999 === 10000000000000000` -> `true`!

Includes the glowing Sukanta Hui teacher promo outro card.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_22_max_safe_int/``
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
        ("16 nines === 1 followed by 16 zeros?", 0.00, 7.20),
        ("false or true? 3 seconds to guess!", 7.20, 11.160),
    ],
    "seg_02_reveal": [
        ("It returns true — exact same float!", 0.00, 4.75),
        ("64-bit floats have 53 int bits!", 4.75, 11.45),
        ("Above ~9 quadrillion, nines round up!", 11.45, 21.312),
    ],
    "seg_03_tip_cta": [
        ("Use BigInt (123n) or IDs as strings!", 0.00, 8.55),
        ("Follow Sukanta Hui • #23: typeof typeof!", 8.55, 13.152),
    ],
}


class JSShort22MaxSafeInt(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_22_max_safe_int"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_chime = make_chime_sfx(sfx_dir / "chime_reveal.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.60

        set_subtitle = setup_short_chrome(
            self, ROOT_DIR, "JS TRICK #22", total_dur, "16 nines === 1 followed by 16 zeros?"
        )
        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))

        headline = Text("PRECISION WALL IN JAVASCRIPT", font="Consolas", font_size=24, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("ARE THESE TWO STRICTLY EQUAL?", font="Consolas", font_size=24, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        hero_group, big_expr, hero_glow = make_code_hero_card(
            "safe_int.js",
            [
                ("9999999999999999", CYAN),
                ("===", JS_YELLOW),
                ("10000000000000000", MINT),
            ],
            "16 nines  ===  1 with 16 zeros  // false or true?",
            center_y=2.05,
            accent=JS_YELLOW,
            expr_font_size=18,
        )

        opt_left = make_pill("false", CORAL, width=3.40, height=1.08, font_size=30, fill_color="#261016", stroke_width=3.2).move_to([-1.92, -0.95, 0]).set_z_index(12)
        opt_right = make_pill("true", MINT, width=3.40, height=1.08, font_size=30, fill_color="#0D2218", stroke_width=3.2).move_to([1.92, -0.95, 0]).set_z_index(12)
        question_badge = Text("?  COMMENT YOUR GUESS  ?", font="Consolas", font_size=19, color=JS_YELLOW, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(12)

        self.play(
            FadeIn(headline, shift=DOWN * 0.25),
            FadeIn(headline2, shift=DOWN * 0.25),
            FadeIn(hero_group, scale=0.82),
            run_time=0.85,
            rate_func=ease_out_back,
        )
        self.play(
            big_expr.animate.scale(1.05),
            hero_glow.animate.set_stroke(opacity=0.45),
            run_time=0.55,
            rate_func=there_and_back,
        )

        elapsed = self.renderer.time - t_s1
        if elapsed < 7.15:
            self.wait(7.15 - elapsed)

        self.play(
            set_subtitle("false or true? 3 seconds to guess!", JS_YELLOW),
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
        # ACT 2 — REVEAL & MAX_SAFE_INTEGER BREAKDOWN (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        shock = Circle(radius=0.55, stroke_color=MINT, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=JS_YELLOW, count=18, seed=457)
        self.add(shock, sparkles)

        self.play(
            set_subtitle("It returns true — exact same float!", MINT),
            FadeOut(opt_left, shift=LEFT * 1.4, scale=0.72),
            opt_right.animate.scale(1.22).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.2).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        ans_banner = Text("// => true  (SILENTLY ROUNDED!)", font="Consolas", font_size=21, color=JS_YELLOW, weight=BOLD).move_to([0.0, -2.05, 0]).set_z_index(12)
        self.play(FadeIn(ans_banner, scale=1.2), run_time=0.45, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 4.70:
            self.wait(4.70 - elapsed)

        hero_others = VGroup(*[m for m in hero_group if m is not big_expr])
        self.play(
            set_subtitle("64-bit floats have 53 int bits!", CYAN),
            FadeOut(VGroup(headline, headline2, opt_right, ans_banner, hero_others)),
            big_expr.animate.scale(0.95).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "THE MAX_SAFE_INTEGER WALL", CYAN, width=6.60, height=0.64,
            font_size=19, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)

        step1 = make_step_card(
            "01", "64-Bit IEEE 754 Float",
            [("Number", CYAN), ("→", MUTED), ("53 bits", JS_YELLOW), ("precision", MUTED)],
            "Only 53 bits hold exact whole integers!",
            CYAN, expr_font_size=21,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 8.60:
            self.wait(8.60 - elapsed)

        step2 = make_step_card(
            "02", "Number.MAX_SAFE_INTEGER",
            [("2^53 - 1 =", MUTED), ("9007199254740991", JS_YELLOW)],
            "About 9 quadrillion — safe integer limit!",
            JS_YELLOW, expr_font_size=19,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CORAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(set_subtitle("Above ~9 quadrillion, nines round up!", CORAL), GrowArrow(arr1), FadeIn(step2, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 12.10:
            self.wait(12.10 - elapsed)

        step3 = make_step_card(
            "03", "Beyond Limit: Spacing Doubles!",
            [("gap", CYAN), ("→", MUTED), ("2, 4, 8, ...", CORAL), ("(skips odds!)", MUTED)],
            "Odd integers vanish between float slots!",
            CORAL, expr_font_size=21,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=MINT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        step4 = make_step_card(
            "04", "16 Nines Round Up Silently!",
            [("9999999999999999", CORAL), ("→", MUTED), ("1e16", MINT)],
            "Both sides hold the exact same float value!",
            MINT, height=1.48, expr_font_size=21,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=MINT, stroke_width=6.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        self.play(GrowArrow(arr2), FadeIn(step3, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)
        self.wait(1.80)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=14, seed=461)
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
        # ACT 3 — PRO TIP + TRICK #23 TEASER + TEACHER PROMO CARD (seg_03_tip_cta)
        # ==================================================================
        t_s3 = self.renderer.time
        voice_spans.append(("seg_03_tip_cta", t_s3, d_tip))
        self.add_sound(str(clip_map["seg_03_tip_cta"][0]))

        pipeline_all = VGroup(big_expr, why_hdr, step1, arr1, step2, arr2, step3, arr3, step4, verdict_glow)
        tip_title = Text("STUDENT PRO-TIP", font="Consolas", font_size=32, color=JS_YELLOW, weight=BOLD).move_to([0.0, 5.18, 0]).set_z_index(12)

        bad_card = make_step_card(
            "X", "Regular Number for Huge IDs",
            [("9999999999999999 === 10000000000000000", CORAL)],
            "Silent rounding breaks DB & payment IDs!",
            CORAL, height=1.42, expr_font_size=14,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Use BigInt (trailing 'n')!",
            [("9999999999999999n === 10000000000000000n", MINT)],
            "Returns false — exact arbitrary precision!",
            MINT, height=1.42, expr_font_size=13,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "USE  BigInt (123n)  OR STRINGS", MINT, width=7.20, height=0.76,
            font_size=20, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Use BigInt (123n) or IDs as strings!", MINT),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.80,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 8.50:
            self.wait(8.50 - elapsed)

        next_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=2.8,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        next_tag = Text("NEXT SHORT • TRICK #23", font="Consolas", font_size=17, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        next_code = Text("typeof (typeof 1)", font="Consolas", font_size=26, color=CYAN, weight=BOLD).move_to([0.0, -1.60, 0]).set_z_index(13)
        next_ans = Text('→  "string"  (ALWAYS!)', font="Consolas", font_size=22, color=MINT, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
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
            set_subtitle("Follow Sukanta Hui • #23: typeof typeof!", JS_YELLOW),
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
        export_srt_copies(self, ROOT_DIR, "22_max_safe_integer", voice_spans, SEGMENT_CUES)
