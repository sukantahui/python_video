"""Vertical 9:16 JS Weird Tricks Short #15 (Series C Finale): Hoisting vs TDZ!

Includes the glowing Sukanta Hui teacher promo outro card.
Supports both 1080x1920 @ 60fps (social HD) and 2160x3840 @ 60fps (true 4K vertical).

Audio directory: ``media/audio/js_short_15_hoisting_tdz/``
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
        ("Series C Finale: call f() before declaring!", 0.00, 6.95),
        ("const arrow: works or crashes? 3s to guess!", 6.95, 11.832),
    ],
    "seg_02_reveal": [
        ("Arrow function crashes with ReferenceError!", 0.00, 3.25),
        ("function f(){} hoists with its full body!", 3.25, 11.20),
        ("const f sits in TDZ — uninitialized!", 11.20, 20.376),
    ],
    "seg_03_tip_cta": [
        ("Declare const functions before calling!", 0.00, 4.35),
        ("Follow Sukanta Hui • #16: typeof null!", 4.35, 11.952),
    ],
}


class JSShort15HoistingVsTDZ(Scene):
    def construct(self) -> None:
        audio_dir = ROOT_DIR / "media" / "audio" / "js_short_15_hoisting_tdz"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)
        sfx_dir = audio_dir / "sfx"
        sfx_chime = make_chime_sfx(sfx_dir / "chime_reveal.wav")

        d_hook = clip_map["seg_01_hook"][1]
        d_countdown = 3.00
        d_reveal = clip_map["seg_02_reveal"][1]
        d_tip = clip_map["seg_03_tip_cta"][1]
        total_dur = d_hook + d_countdown + d_reveal + d_tip + 0.60

        set_subtitle = setup_short_chrome(
            self, ROOT_DIR, "JS TRICK #15", total_dur, "Series C Finale: call f() before declaring!"
        )
        voice_spans: list[tuple[str, float, float]] = []

        # ==================================================================
        # ACT 1 — HOOK (seg_01_hook)
        # ==================================================================
        t_s1 = self.renderer.time
        voice_spans.append(("seg_01_hook", t_s1, d_hook))
        self.add_sound(str(clip_map["seg_01_hook"][0]))

        headline = Text("SERIES C FINALE • HOISTING vs TDZ", font="Consolas", font_size=22, color=CYAN, weight=BOLD).move_to([0.0, 5.42, 0]).set_z_index(12)
        headline2 = Text("CALL f() BEFORE const f = () => {}", font="Consolas", font_size=23, color=JS_YELLOW, weight=BOLD).move_to([0.0, 4.72, 0]).set_z_index(12)

        hero_group, big_expr, hero_glow = make_code_hero_card(
            "hoisting_tdz.js",
            [
                ("f()", CYAN),
                (" // before ", MUTED),
                ("const f=()=>{}" , JS_YELLOW),
            ],
            "f();  const f = () => 'Hi';  // vs function f(){}",
            center_y=2.05,
            accent=JS_YELLOW,
            expr_font_size=26,
        )

        opt_left = make_pill("Works fine", CORAL, width=3.40, height=1.08, font_size=26, fill_color="#261016", stroke_width=3.2).move_to([-1.92, -0.95, 0]).set_z_index(12)
        opt_right = make_pill("RefError!", MINT, width=3.40, height=1.08, font_size=27, fill_color="#0D2218", stroke_width=3.2).move_to([1.92, -0.95, 0]).set_z_index(12)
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
        if elapsed < 6.90:
            self.wait(6.90 - elapsed)

        self.play(
            set_subtitle("const arrow: works or crashes? 3s to guess!", JS_YELLOW),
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
        # ACT 2 — REVEAL & HOISTING BREAKDOWN (seg_02_reveal)
        # ==================================================================
        t_s2 = self.renderer.time
        voice_spans.append(("seg_02_reveal", t_s2, d_reveal))
        self.add_sound(str(clip_map["seg_02_reveal"][0]))
        self.add_sound(str(sfx_chime))

        shock = Circle(radius=0.55, stroke_color=CORAL, stroke_width=5.0, stroke_opacity=0.9).move_to([0.0, -0.95, 0]).set_z_index(11)
        sparkles = make_sparkle_burst(np.array([0.0, -0.95, 0.0]), color=JS_YELLOW, count=18, seed=251)
        self.add(shock, sparkles)

        self.play(
            set_subtitle("Arrow function crashes with ReferenceError!", CORAL),
            FadeOut(opt_left, shift=LEFT * 1.4, scale=0.72),
            opt_right.animate.scale(1.22).move_to([0.0, -0.95, 0]),
            shock.animate.scale(4.2).set_stroke(opacity=0.0),
            *[d.animate.shift(d._burst_vec).set_opacity(0.0) for d in sparkles],
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(shock, sparkles)

        ans_banner = Text("// ReferenceError: before initialization!", font="Consolas", font_size=19, color=CORAL, weight=BOLD).move_to([0.0, -2.05, 0]).set_z_index(12)
        self.play(FadeIn(ans_banner, scale=1.2), run_time=0.45, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 3.20:
            self.wait(3.20 - elapsed)

        hero_others = VGroup(*[m for m in hero_group if m is not big_expr])
        self.play(
            set_subtitle("function f(){} hoists with its full body!", CYAN),
            FadeOut(VGroup(headline, headline2, opt_right, ans_banner, hero_others)),
            big_expr.animate.scale(0.84).move_to([0.0, 5.42, 0]),
            run_time=0.65,
        )

        why_hdr = make_pill(
            "HOISTING vs TEMPORAL DEAD ZONE", CYAN, width=6.90, height=0.64,
            font_size=19, fill_color="#0A1A2E", stroke_width=2.2,
        ).move_to([0.0, 4.46, 0]).set_z_index(12)

        step1 = make_step_card(
            "01", "Creation Phase (Memory Setup)",
            [("JS scans scope", CYAN), ("→", MUTED), ("hoists names", JS_YELLOW)],
            "Runs before line 1 actually executes!",
            CYAN, expr_font_size=21,
        ).move_to([0.0, 3.05, 0])
        arr1 = Arrow([0.0, 2.34, 0], [0.0, 1.88, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        self.play(FadeIn(why_hdr, shift=DOWN * 0.2), FadeIn(step1, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 6.95:
            self.wait(6.95 - elapsed)

        step2 = make_step_card(
            "02", "function f() {} (Full Hoist)",
            [("f", MINT), ("→", MUTED), ("full body hoisted!", MINT)],
            "Calling f() above its line works fine!",
            MINT, expr_font_size=22,
        ).move_to([0.0, 1.18, 0])
        arr2 = Arrow([0.0, 0.47, 0], [0.0, 0.01, 0], color=CORAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)
        self.play(GrowArrow(arr1), FadeIn(step2, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)

        elapsed = self.renderer.time - t_s2
        if elapsed < 11.15:
            self.wait(11.15 - elapsed)

        step3 = make_step_card(
            "03", "const f = () => {} (TDZ!)",
            [("f", CORAL), ("→", MUTED), ("UNINITIALIZED (TDZ)", CORAL)],
            "Hoisted into scope, locked in Dead Zone!",
            CORAL, expr_font_size=20,
        ).move_to([0.0, -0.69, 0])
        arr3 = Arrow([0.0, -1.40, 0], [0.0, -1.86, 0], color=JS_YELLOW, stroke_width=4.0, max_tip_length_to_length_ratio=0.35).set_z_index(11)

        step4 = make_step_card(
            "04", "Touching It Before Declaration",
            [("f()", JS_YELLOW), ("→", MUTED), ("ReferenceError!", CORAL)],
            "TDZ ends only when const line executes!",
            JS_YELLOW, height=1.48, expr_font_size=22,
        ).move_to([0.0, -2.62, 0])
        verdict_glow = RoundedRectangle(
            width=7.76, height=1.64, corner_radius=0.24,
            stroke_color=JS_YELLOW, stroke_width=6.0, stroke_opacity=0.35, fill_opacity=0.0,
        ).move_to(step4.get_center()).set_z_index(11)

        self.play(set_subtitle("const f sits in TDZ — uninitialized!", CORAL), GrowArrow(arr2), FadeIn(step3, shift=UP * 0.30), run_time=0.60, rate_func=ease_out_back)
        self.wait(1.60)

        sparkles2 = make_sparkle_burst(step4.get_center(), color=JS_YELLOW, count=14, seed=269)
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
        # ACT 3 — PRO TIP + TRICK #16 TEASER + TEACHER PROMO CARD (seg_03_tip_cta)
        # ==================================================================
        t_s3 = self.renderer.time
        voice_spans.append(("seg_03_tip_cta", t_s3, d_tip))
        self.add_sound(str(clip_map["seg_03_tip_cta"][0]))

        pipeline_all = VGroup(big_expr, why_hdr, step1, arr1, step2, arr2, step3, arr3, step4, verdict_glow)
        tip_title = Text("STUDENT PRO-TIP", font="Consolas", font_size=32, color=JS_YELLOW, weight=BOLD).move_to([0.0, 5.18, 0]).set_z_index(12)

        bad_card = make_step_card(
            "X", "Call const Arrow Early (CRASH!)",
            [("f(); const f = () => {};", CORAL)],
            "Hits Temporal Dead Zone → ReferenceError!",
            CORAL, height=1.42, expr_font_size=21,
        ).move_to([0.0, 3.45, 0])

        good_card = make_step_card(
            "OK", "Declare Before Calling (SAFE!)",
            [("const f = () => {}; f();", MINT)],
            "Clear order, zero hoisting surprises!",
            MINT, height=1.42, expr_font_size=21,
        ).move_to([0.0, 1.72, 0])

        rule_ribbon = make_pill(
            "DECLARE const FUNCTIONS ABOVE CALLS", MINT, width=7.20, height=0.76,
            font_size=19, fill_color="#0A2117", stroke_width=2.8,
        ).move_to([0.0, 0.25, 0]).set_z_index(12)

        self.play(
            set_subtitle("Declare const functions before calling!", MINT),
            FadeOut(pipeline_all, shift=UP * 0.4),
            FadeIn(tip_title, shift=DOWN * 0.25),
            FadeIn(bad_card, shift=RIGHT * 0.35),
            FadeIn(good_card, shift=LEFT * 0.35),
            FadeIn(rule_ribbon, scale=0.88),
            run_time=0.80,
            rate_func=ease_out_back,
        )

        elapsed = self.renderer.time - t_s3
        if elapsed < 4.30:
            self.wait(4.30 - elapsed)

        next_bg = RoundedRectangle(
            width=7.60, height=1.92, corner_radius=0.26,
            fill_color="#1B1606", fill_opacity=0.96,
            stroke_color=JS_YELLOW, stroke_width=2.8,
        ).move_to([0.0, -1.62, 0]).set_z_index(12)
        next_tag = Text("NEXT: SERIES D • TRICK #16", font="Consolas", font_size=17, color=JS_YELLOW, weight=BOLD).move_to([0.0, -1.00, 0]).set_z_index(13)
        next_code = Text('typeof null === "object"', font="Consolas", font_size=23, color=CYAN, weight=BOLD).move_to([0.0, -1.60, 0]).set_z_index(13)
        next_ans = Text("→  true  (1995 JS BUG!)", font="Consolas", font_size=20, color=CORAL, weight=BOLD).move_to([0.0, -2.18, 0]).set_z_index(13)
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
            set_subtitle("Follow Sukanta Hui • #16: typeof null!", JS_YELLOW),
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
        export_srt_copies(self, ROOT_DIR, "15_hoisting_vs_tdz", voice_spans, SEGMENT_CUES)
