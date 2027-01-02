"""Vertical 9:16 JS Weird Tricks Short #20 (GRAND FINALE • Series D #5):
`a == 1 && a == 2 && a == 3` is `true`!

Includes celebratory 20/20 series-complete card and the glowing Sukanta Hui
teacher promo outro card.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_20_grand_finale/``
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
        ("Finale #20: a==1 && a==2 && a==3?", 0.00, 6.40),
        ("Impossible or true? 3s to guess!", 6.40, 11.640),
    ],
    "seg_02_reveal": [
        ("It can actually be true!", 0.00, 3.25),
        ("Object a with n=1 & custom valueOf()!", 3.25, 10.50),
        ("Loose == calls a.valueOf() every time!", 10.50, 17.85),
        ("Checks get 1, 2, then 3 → all true!", 17.85, 24.912),
    ],
    "seg_03_tip_cta": [
        ("Strict === skips valueOf() — stay safe!", 0.00, 5.90),
        ("20/20 Complete! Follow Sukanta Hui!", 5.90, 12.192),
    ],
}


class JSShort20GrandFinale(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_20_grand_finale"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_chime = make_chime_sfx(sfx_dir / "chime_reveal.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.60

        set_subtitle = setup_short_chrome(
            self, ROOT_DIR, "FINALE #20", total_dur, "Finale #20: a==1 && a==2 && a==3?"
        )
        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))

        headline = Text("GRAND FINALE • TRICK #20", font="Consolas", font_size=26, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("CAN THIS EVER BE TRUE?!", font="Consolas", font_size=27, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        hero_group, big_expr, hero_glow = make_code_hero_card(
            "grand_finale.js",
            [
                ("a==1", CYAN),
                ("&&", MUTED),
                ("a==2", JS_YELLOW),
                ("&&", MUTED),
                ("a==3", MINT),
            ],
            "if (a == 1 && a == 2 && a == 3) // true?!",
            center_y=2.05,
            accent=JS_YELLOW,
            expr_font_size=34,
        )

        opt_left = make_pill("Impossible", CORAL, width=3.40, height=1.08, font_size=25, fill_color="#261016", stroke_width=3.2).move_to([-1.92, -0.95, 0]).set_z_index(12)
        opt_right = make_pill("true!", MINT, width=3.40, height=1.08, font_size=31, fill_color="#0D2218", stroke_width=3.2).move_to([1.92, -0.95, 0]).set_z_index(12)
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
        if elapsed < 6.35:
            self.wait(6.35 - elapsed)

        self.play(
            set_subtitle("Impossible or true? 3s to guess!", JS_YELLOW),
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
        # ACT 2 — REVEAL & CUSTOM valueOf() BREAKDOWN (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        shock = Circle(radius=0.55, stroke_color=MINT, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=JS_YELLOW, count=22, seed=401)
        self.add(shock, sparkles)

        self.play(
            set_subtitle("It can actually be true!", MINT),
            FadeOut(opt_left, shift=LEFT * 1.4, scale=0.72),
            opt_right.animate.scale(1.22).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.4).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        ans_banner = Text("// => true  (CUSTOM valueOf()!)", font="Consolas", font_size=21, color=JS_YELLOW, weight=BOLD).move_to([0.0, -2.05, 0]).set_z_index(12)
        self.play(FadeIn(ans_banner, scale=1.2), run_time=0.45, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 3.20:
            self.wait(3.20 - elapsed)

        hero_others = VGroup(*[m for m in hero_group if m is not big_expr])
        self.play(
            set_subtitle("Object a with n=1 & custom valueOf()!", CYAN),
            FadeOut(VGroup(headline, headline2, opt_right, ans_banner, hero_others)),
            big_expr.animate.scale(0.76).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "THE SECRET: CUSTOM valueOf()", CYAN, width=6.70, height=0.64,
            font_size=19, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)

        step1 = make_step_card(
            "01", "Create Object With Counter",
            [("const a = {", MUTED), ("n: 1", JS_YELLOW), ("};", MUTED)],
            "Starts internal counter n at 1!",
            CYAN, expr_font_size=22,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 6.70:
            self.wait(6.70 - elapsed)

        step2 = make_step_card(
            "02", "Add Custom valueOf() Method",
            [("valueOf(){", CYAN), ("return this.n++", MINT), ("}", CYAN)],
            "Returns n, then increments n by 1!",
            MINT, expr_font_size=20,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CORAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(GrowArrow(arr1), FadeIn(step2, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 10.45:
            self.wait(10.45 - elapsed)

        step3 = make_step_card(
            "03", "Loose == Calls valueOf()",
            [("a == num", JS_YELLOW), ("→", MUTED), ("a.valueOf()", CYAN)],
            "Coerces object a into a primitive number!",
            JS_YELLOW, expr_font_size=22,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=MINT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        step4 = make_step_card(
            "04", "Checks Get 1, 2, Then 3!",
            [("1==1 && 2==2 && 3==3", MINT), ("→", MUTED), ("true", JS_YELLOW)],
            "Every single comparison passes!",
            MINT, height=1.48, expr_font_size=20,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=MINT, stroke_width=6.0, stroke_opacity=0.38, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        self.play(set_subtitle("Loose == calls a.valueOf() every time!", JS_YELLOW), GrowArrow(arr2), FadeIn(step3, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 17.80:
            self.wait(17.80 - elapsed)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=18, seed=409)
        self.add(sparkles2)
        self.play(
            set_subtitle("Checks get 1, 2, then 3 → all true!", MINT),
            GrowArrow(arr3),
            FadeIn(step4, scale=0.88),
            FadeIn(verdict_glow),
            *[d.animate.shift(d._burst_vec * 0.95).set_opacity(0.0) for d in sparkles2],
            run_time=0.75,
            rate_func=ease_out_back,
        )
        self.remove(sparkles2)
        self.play(verdict_glow.animate.scale(1.04).set_stroke(opacity=0.14), run_time=0.55, rate_func=there_and_back)

        elapsed = self.renderer.time - t_s2
        if d_reveal > elapsed:
            self.wait(d_reveal - elapsed)

        # ==================================================================
        # ACT 3 — PRO TIP + 20/20 COMPLETE CARD + TEACHER PROMO (seg_03_tip_cta)
        # ==================================================================
        t_s3 = self.renderer.time
        voice_spans.append(("seg_03_tip_cta", t_s3, d_tip))
        self.add_sound(str(clip_map["seg_03_tip_cta"][0]))

        pipeline_all = VGroup(big_expr, why_hdr, step1, arr1, step2, arr2, step3, arr3, step4, verdict_glow)
        tip_title = Text("STUDENT PRO-TIP", font="Consolas", font_size=32, color=JS_YELLOW, weight=BOLD).move_to([0.0, 5.18, 0]).set_z_index(12)

        bad_card = make_step_card(
            "X", "Loose Equality (==) Magic",
            [("a == 1 && a == 2 && a == 3", CORAL)],
            "Triggers valueOf() — fun puzzle, risky!",
            CORAL, height=1.42, expr_font_size=20,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Strict Equality (===) Always!",
            [("a === 1 && a === 2 && a === 3", MINT)],
            "Skips valueOf() → predictable & safe!",
            MINT, height=1.42, expr_font_size=19,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "PREFER  ===  IN REAL-WORLD CODE", MINT, width=7.20, height=0.76,
            font_size=20, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Strict === skips valueOf() — stay safe!", MINT),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.80,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 5.85:
            self.wait(5.85 - elapsed)

        finale_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=3.2,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        finale_glow = RoundedRectangle(
            width=7.84, height=2.14, corner_radius=0.30,
            stroke_color=MINT, stroke_width=5.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to([0.0, -1.62, 0]).set_z_index(11)
        finale_tag = Text("SERIES COMPLETE • 20 / 20", font="Consolas", font_size=18, color=MINT, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        finale_main = Text("All 20 JS Funny Tricks Done!", font="Consolas", font_size=22, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.58, 0]).set_z_index(13)
        finale_sub = Text("Series A • B • C • D  —  Share & Revise!", font="Consolas", font_size=17, color=CYAN, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
        finale_card = VGroup(finale_glow, finale_bg, finale_tag, finale_main, finale_sub)

        teacher_card, teacher_avatar = make_teacher_outro_card(
            ROOT_DIR,
            center_y=-3.98,
            width=7.60,
            height=1.48,
            teacher_name="Sukanta Hui",
            role_line="Founder & Mentor  •  Coder & AccoTax",
            cta_line="Follow for Daily JS Tricks!",
        )

        sparkles3 = make_sparkle_burst(np.array([0.0, -1.62, 0.0]), color=JS_YELLOW, count=22, seed=421)
        self.add(sparkles3)
        anims = [
            set_subtitle("20/20 Complete! Follow Sukanta Hui!", JS_YELLOW),
            FadeIn(finale_card, scale=0.86),
            FadeIn(teacher_card, shift=UP * 0.30),
            *[d.animate.shift(d._burst_vec * 1.15).set_opacity(0.0) for d in sparkles3],
        ]
        if teacher_avatar is not None:
            anims.append(FadeIn(teacher_avatar, scale=0.82))

        self.play(*anims, run_time=0.85, rate_func=ease_out_back)
        self.remove(sparkles3)
        self.play(
            teacher_card[0].animate.set_stroke(opacity=0.60),
            finale_glow.animate.set_stroke(opacity=0.65),
            run_time=0.60,
            rate_func=there_and_back,
        )

        elapsed = self.renderer.time - t_s3
        if d_tip > elapsed:
            self.wait(d_tip - elapsed)

        self.wait(0.55)
        export_srt_copies(self, ROOT_DIR, "20_grand_finale_a_eq_1_2_3", voice_spans, SEGMENT_CUES)
