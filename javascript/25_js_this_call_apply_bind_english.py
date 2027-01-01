"""Full HD English JavaScript Tutorial (Segment 6 Ep 3, Ep 24): this, call(), apply() & bind().

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/25_js_this_call_apply_bind_english/``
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
from common.digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)

SEGMENT_IDS = [
    "seg_01_intro_this",
    "seg_02_four_rules",
    "seg_03_call_apply_bind",
    "seg_04_arrow_lexical",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_this": [
        ("Segment 6 Ep 3: 'this', call(), apply() & bind()!", 0.00, 10.43),
        ("Golden rule: look at the CALL SITE, not the definition!", 10.43, 21.384),
    ],
    "seg_02_four_rules": [
        ("Priority: 1. Default  <  2. Implicit (obj.fn())", 0.00, 16.12),
        ("3. Explicit (call/apply/bind)  <  4. new (strongest!)", 16.12, 29.088),
    ],
    "seg_03_call_apply_bind": [
        ("call(ctx, a, b) vs apply(ctx, [a, b]) — both run NOW!", 0.00, 15.83),
        ("bind(ctx) returns a bound function to invoke LATER.", 15.83, 27.288),
    ],
    "seg_04_arrow_lexical": [
        ("Arrows have NO own 'this' — they capture outer scope!", 0.00, 11.38),
        ("Great for setTimeout callbacks; never as object methods.", 11.38, 22.128),
    ],
    "seg_05_summary_qr": [
        ("Mastered: 4 binding rules, call/apply/bind & arrows!", 0.00, 16.82),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Proxy!", 16.82, 28.848),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("function greet(city, role) {", "#82AAFF"),
    ("  return this.name + ' (' + role + ') @ ' + city;", "#C3E88D"),
    ("}", "#82AAFF"),
    ("const user = { name: 'Sukanta' };", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 1. Explicit Binding: call / apply / bind", "#82AAFF"),
    ("greet.call(user, 'Kolkata', 'Dev');    // now!", "#FFD166"),
    ("greet.apply(user, ['Kolkata', 'Dev']); // array", "#4ECDC4"),
    ("const fn = greet.bind(user, 'Kolkata');", "#C3E88D"),
    ("fn('Architect');  // returns bound function", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Arrow: Lexical 'this' (outer scope)", "#82AAFF"),
    ("const timer = {", "#4ECDC4"),
    ("  id: 42,", "#C3E88D"),
    ("  start() { setTimeout(() => this.id, 100); }", "#FFD166"),
    ("};", "#4ECDC4"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.0,
    body_size: float = 8.8,
    line_buff: float = 0.085,
) -> VGroup:
    """Create a crisp bordered card with indent preservation and safe blank-line spacers."""
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.10,
        fill_color="#0D1528",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.6,
    ).move_to(center).set_z_index(10)

    hdr = Text(
        title, font="Consolas", font_size=title_size, color=accent, weight=BOLD
    ).move_to(np.array([center[0], center[1] + height / 2.0 - 0.28, 0.0])).set_z_index(11)

    rows = []
    for ln in lines:
        if ln == "":
            rows.append(Rectangle(width=0.1, height=0.11, fill_opacity=0.0, stroke_opacity=0.0))
        else:
            stripped = ln.lstrip(" ")
            sp = len(ln) - len(stripped)
            mob = Text(stripped, font="Consolas", font_size=body_size, color="#EAEAF2")
            rows.append((mob, sp))

    body_grp = VGroup(*[r[0] if isinstance(r, tuple) else r for r in rows]).arrange(
        DOWN, aligned_edge=LEFT, buff=line_buff
    )
    for r in rows:
        if isinstance(r, tuple):
            mob, sp = r
            if sp > 0:
                mob.shift(RIGHT * (sp * body_size * 0.0085))
    body_grp.move_to(np.array([center[0], center[1] - 0.14, 0.0])).set_z_index(11)
    if body_grp.width > width - 0.34:
        body_grp.scale_to_fit_width(width - 0.34)
    return VGroup(bg, hdr, body_grp)


class JSThisCallApplyBindEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "25_js_this_call_apply_bind_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: this, call, apply & bind",
            "Segment 6 Ep 3 • Call-Site Rules & Lexical Arrows",
            "VS Code • this_binding.js",
            "Call-Site Rules & Explicit Binding APIs",
            "Mode: Dynamic 'this' Binding",
            "Look at call site, NOT definition!",
            "4 binding rules govern every regular function call.",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.8,
            left_pad=2.92,
            show_line_numbers=True,
        )

        line_hl = RoundedRectangle(
            width=5.94,
            height=0.23,
            corner_radius=0.04,
            fill_color="#4ECDC4",
            fill_opacity=0.14,
            stroke_color="#4ECDC4",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#4ECDC4", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.23,
                corner_radius=0.04,
                fill_color=color,
                fill_opacity=0.16,
                stroke_color=color,
                stroke_width=1.4,
            ).move_to(np.array([LEFT_X, line_ys[idx], 0.0]))
            self.play(Transform(line_hl, target), run_time=run_time)

        # Chrome reveal
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.15),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            run_time=0.55,
        )
        self.play(
            FadeIn(ui["left_card"]),
            FadeIn(ui["left_hdr"]),
            FadeIn(ui["left_hdr_lbl"]),
            FadeIn(ui["right_card"]),
            FadeIn(ui["right_hdr"]),
            FadeIn(ui["right_hdr_lbl"]),
            FadeIn(ui["mode_pill"]),
            FadeIn(ui["mode_txt"]),
            FadeIn(ui["vars_pill"]),
            FadeIn(ui["vars_txt"]),
            FadeIn(ui["trace_box"]),
            FadeIn(ui["trace_text"]),
            run_time=0.6,
        )
        self.play(FadeIn(code_grp), run_time=0.5)

        # ── SEG 1: Golden Rule of 'this' ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_this")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 6.0)

        golden_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "The Golden Rule of 'this'",
            [
                "Regular fn : 'this' depends on HOW it is CALLED!",
                "             (Look at the call site, NOT where written)",
                "",
                "Arrow fn   : NO own 'this' binding at all!",
                "             (Captures outer lexical scope)",
                "",
                "4 binding rules decide regular function calls.",
            ],
            "#FFD166",
            title_size=11.0,
            body_size=8.2,
            line_buff=0.072,
        )
        self.play(FadeIn(golden_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Four Binding Rules Ranked Weakest -> Strongest ─────────
        t0, end_t = ui["start_voice"]("seg_02_four_rules")
        ui["set_status"]("4 Binding Rules (Weakest -> Strongest)", "#FFD166")
        self.play(FadeOut(golden_c), run_time=0.4)
        move_hl(3, "#4ECDC4")

        r_card = RoundedRectangle(
            width=6.08,
            height=2.48,
            corner_radius=0.10,
            fill_color="#0D1528",
            fill_opacity=0.96,
            stroke_color="#4ECDC4",
            stroke_width=1.6,
        ).move_to(np.array([RIGHT_X, 0.70, 0.0])).set_z_index(10)

        r_hdr = Text(
            "Priority Order (Weakest -> Strongest)",
            font="Consolas", font_size=10.2, color="#4ECDC4", weight=BOLD
        ).move_to(np.array([RIGHT_X, 1.66, 0.0])).set_z_index(11)

        rules = [
            ("1. Default",  "fn()             => undefined (strict)", "#8892B0", 1.24),
            ("2. Implicit", "user.greet()     => user",               "#82AAFF", 0.76),
            ("3. Explicit", "call/apply/bind  => chosen obj",         "#FFD166", 0.28),
            ("4. new",      "new User()       => fresh instance!",    "#C3E88D", -0.20),
        ]
        rule_mobs = []
        for tag, desc, col, y in rules:
            row_bg = RoundedRectangle(
                width=5.56, height=0.38, corner_radius=0.06,
                fill_color="#111C35", fill_opacity=0.96, stroke_color=col, stroke_width=1.3
            ).move_to(np.array([RIGHT_X, y, 0.0])).set_z_index(11)
            t_tag = Text(tag, font="Consolas", font_size=8.6, color=col, weight=BOLD).set_z_index(12)
            t_tag.move_to(np.array([RIGHT_X - 1.98, y, 0.0])).align_to(row_bg.get_left() + RIGHT * 0.18, LEFT)
            t_desc = Text(desc, font="Consolas", font_size=8.0, color="#DCE6F7").set_z_index(12)
            t_desc.move_to(np.array([RIGHT_X + 0.65, y, 0.0])).align_to(row_bg.get_right() + LEFT * 0.18, RIGHT)
            rule_mobs.append(VGroup(row_bg, t_tag, t_desc))

        self.play(FadeIn(r_card), FadeIn(r_hdr), run_time=0.4)
        self.play(FadeIn(rule_mobs[0], shift=RIGHT * 0.08), run_time=0.35)
        ui["wait_until"](t0 + 11.7)
        self.play(FadeIn(rule_mobs[1], shift=RIGHT * 0.08), run_time=0.35)
        ui["wait_until"](t0 + 17.9)
        self.play(FadeIn(rule_mobs[2], shift=RIGHT * 0.08), run_time=0.35)
        ui["wait_until"](t0 + 22.7)
        self.play(FadeIn(rule_mobs[3], shift=RIGHT * 0.08), run_time=0.35)
        seg2_grp = VGroup(r_card, r_hdr, *rule_mobs)
        ui["set_mode_vars"]("4 Binding Rules", "#FFD166", "default < implicit < explicit < new")
        ui["set_trace"]("'new' is the strongest binding rule in JS!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: call() vs apply() vs bind() ────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_call_apply_bind")
        ui["set_status"]("Explicit Binding: call() vs apply() vs bind()", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(6, "#FFD166")

        c_call = make_info_card(
            np.array([RIGHT_X - 2.08, 0.72, 0.0]),
            1.94,
            2.38,
            "call()",
            [
                "Runs NOW",
                "",
                "Comma args:",
                "(ctx, a, b)",
                "",
                "Great for",
                "single calls",
            ],
            "#FFD166",
            title_size=10.6,
            body_size=8.0,
            line_buff=0.072,
        )
        c_apply = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            1.94,
            2.38,
            "apply()",
            [
                "Runs NOW",
                "",
                "Array args:",
                "(ctx, [a,b])",
                "",
                "Good with",
                "arg arrays",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.0,
            line_buff=0.072,
        )
        c_bind = make_info_card(
            np.array([RIGHT_X + 2.08, 0.72, 0.0]),
            1.94,
            2.38,
            "bind()",
            [
                "Runs LATER",
                "",
                "Returns new",
                "bound fn!",
                "",
                "Perfect for",
                "callbacks",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.0,
            line_buff=0.072,
        )
        self.play(FadeIn(c_call, shift=UP * 0.10), run_time=0.45)
        ui["wait_until"](t0 + 10.1)
        move_hl(7, "#4ECDC4")
        self.play(FadeIn(c_apply, shift=UP * 0.10), run_time=0.45)
        ui["wait_until"](t0 + 15.8)
        move_hl(8, "#C3E88D")
        self.play(FadeIn(c_bind, shift=UP * 0.10), run_time=0.45)
        seg3_grp = VGroup(c_call, c_apply, c_bind)
        ui["set_mode_vars"]("call / apply / bind", "#4ECDC4", "NOW (call/apply) vs LATER (bind)")
        ui["set_trace"]("bind() locks 'this' permanently for callbacks!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Arrow Functions Lexical 'this' ─────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_arrow_lexical")
        ui["set_status"]("Arrow Functions: Lexical 'this'", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(14, "#FFD166")
        ui["wait_until"](t0 + 3.0)

        arr_ok = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "GOOD: Arrow Inside Method Callback",
            [
                "start() { setTimeout(() => this.id, 100); }",
                "Captures 'timer' from enclosing start() scope!",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=8.3,
        )
        self.play(FadeIn(arr_ok, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 15.1)

        arr_bad = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "BAD: Arrow as Object Method or Constructor",
            [
                "const u = { greet: () => this.name };  // undefined!",
                "new (() => {})()  -> TypeError (not a constructor)",
                "call/apply/bind CANNOT override arrow 'this'!",
            ],
            "#FF6B6B",
            title_size=10.1,
            body_size=8.1,
        )
        seg4_grp = VGroup(arr_ok, arr_bad)
        self.play(FadeIn(arr_bad, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Lexical Arrow 'this'", "#C3E88D", "no own 'this' | outer scope")
        ui["set_trace"]("Use arrows in callbacks, regular fns for methods!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: Seg 6 Finale (Proxy & Reflect)", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_this_call_apply_bind_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Key Takeaways", font="Consolas", font_size=12.4, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. 'this' = call-site rule\n"
            "2. new > explicit > implicit\n"
            "3. call/apply NOW; bind LATER\n"
            "4. Arrows = lexical 'this'",
            font="Consolas",
            font_size=7.9,
            color="#DCE6F7",
            line_spacing=1.32,
        ).move_to(np.array([RIGHT_X + 1.05, 0.72, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.45, 0.0])).set_z_index(11)
        url_lbl = Text(
            "codernaccotax.co.in/javascript/roadmap",
            font="Consolas",
            font_size=10.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        ui["set_mode_vars"]("Segment 6 Ep 3 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Descriptors, Getters, Proxy & Reflect!", "#C3E88D")
        ui["wait_until"](t0 + 16.7)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "25_js_this_call_apply_bind_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSThisCallApplyBindEnglish().render()
