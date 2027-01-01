"""Full HD English JavaScript Tutorial (Segment 6 Ep 2, Ep 23): ES6 Classes, Private #fields, static & extends.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/24_js_classes_private_extends_english/``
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
    "seg_01_intro_classes",
    "seg_02_private_fields",
    "seg_03_static_methods",
    "seg_04_extends_super",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_classes": [
        ("ES6 Classes: private #fields, static helpers & extends!", 0.00, 10.85),
        ("Underneath, JS classes still run directly on prototypes.", 10.85, 17.78),
        ("Methods land on .prototype & class bodies are strict mode!", 17.78, 26.448),
    ],
    "seg_02_private_fields": [
        ("_balance was only a convention — anyone could mutate it.", 0.00, 13.55),
        ("#balance is engine-private: outside access = SyntaxError!", 13.55, 30.096),
    ],
    "seg_03_static_methods": [
        ("static methods & fields belong to the class itself!", 0.00, 11.12),
        ("Call Account.fromJSON(), never on an object instance.", 11.12, 24.576),
    ],
    "seg_04_extends_super": [
        ("extends wires the subclass prototype chain automatically.", 0.00, 10.03),
        ("Always call super() before 'this' (else ReferenceError!).", 10.03, 25.056),
    ],
    "seg_05_summary_qr": [
        ("Mastered: ES6 classes, #fields, static & super()!", 0.00, 16.62),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: this!", 16.62, 28.440),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("class Account {", "#82AAFF"),
    ("  #balance = 0;  // truly private field!", "#FFD166"),
    ("  static bank = 'CNAT';", "#4ECDC4"),
    ("  constructor(amt) { this.#balance = amt; }", "#C3E88D"),
    ("  get balance() { return this.#balance; }", "#C3E88D"),
    ("  deposit(n) { this.#balance += n; }", "#C3E88D"),
    ("  static fromJSON(s) { return new this(s.amt); }", "#4ECDC4"),
    ("}", "#82AAFF"),
    ("", "#EAEAF2"),
    ("class SavingsAccount extends Account {", "#82AAFF"),
    ("  constructor(amt, rate) {", "#C3E88D"),
    ("    super(amt);  // MUST precede 'this'!", "#FFD166"),
    ("    this.rate = rate;", "#C3E88D"),
    ("  }", "#C3E88D"),
    ("}", "#82AAFF"),
    ("// acc.#balance -> SyntaxError outside!", "#FF6B6B"),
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


class JSClassesPrivateExtendsEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "24_js_classes_private_extends_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: ES6 Classes & #private",
            "Segment 6 Ep 2 • Private Fields, static & extends",
            "VS Code • classes.js",
            "Encapsulation, Static Helpers & Inheritance",
            "Mode: ES6+ Class Syntax",
            "class wraps prototypes cleanly",
            "Class methods live on .prototype in strict mode!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=7.0,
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

        # ── SEG 1: ES6 Class Syntax vs Prototypes Under the Hood ─────────
        t0, end_t = ui["start_voice"]("seg_01_intro_classes")
        line_hl.move_to(np.array([LEFT_X, line_ys[0], 0.0]))
        ui["wait_until"](t0 + 9.2)

        syn_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "ES6+ class Syntax",
            [
                "Clean OOP structure",
                "Always strict mode!",
                "",
                "Enforces 'new' call",
                "Built-in #private",
                "",
                "Readable inheritance",
            ],
            "#82AAFF",
            title_size=10.2,
            body_size=8.2,
            line_buff=0.072,
        )
        hood_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Under the Hood",
            [
                "Still prototypes!",
                "typeof Account == fn",
                "",
                "Methods on .prototype",
                "1 shared fn per class",
                "",
                "No duplicate copies",
            ],
            "#C3E88D",
            title_size=10.2,
            body_size=8.2,
            line_buff=0.072,
        )
        seg1_grp = VGroup(syn_c, hood_c)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: _balance Convention vs #balance True Private ───────────
        t0, end_t = ui["start_voice"]("seg_02_private_fields")
        ui["set_status"]("True Private #fields (ES2022)", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(1, "#FFD166")
        ui["wait_until"](t0 + 2.5)

        old_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Old Convention: this._balance",
            [
                "Just a polite underscore naming hint for humans.",
                "Outside code can still read or corrupt it freely!",
            ],
            "#F78C6C",
            title_size=10.6,
            body_size=8.4,
        )
        self.play(FadeIn(old_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 13.5)

        move_hl(15, "#FF6B6B")
        priv_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "ES2022 True Private: #balance",
            [
                "Enforced directly by the JavaScript engine!",
                "acc.#balance outside class -> SyntaxError!",
                "Use get balance() for safe read-only access.",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.3,
        )
        seg2_grp = VGroup(old_c, priv_c)
        self.play(FadeIn(priv_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("#private Fields", "#FFD166", "acc.#balance -> SyntaxError!")
        ui["set_trace"]("Use #fields + getters for true encapsulation!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: static Methods & Fields ────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_static_methods")
        ui["set_status"]("static Methods & Factory Helpers", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(6, "#4ECDC4")
        ui["wait_until"](t0 + 5.6)

        stat_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Class-Level Behavior: static",
            [
                "static bank = 'CNAT';",
                "static fromJSON(s) { return new this(s.amt); }",
                "",
                "OK : Account.bank  |  Account.fromJSON(data)",
                "BAD: acc.fromJSON(data)  -> TypeError!",
                "",
                "Ideal for factories, validators & shared config.",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.2,
            line_buff=0.072,
        )
        self.play(FadeIn(stat_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("static Helpers", "#4ECDC4", "Account.fromJSON() only")
        ui["set_trace"]("Call static helpers on the class, never instances!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: extends & super() Rule ─────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_extends_super")
        ui["set_status"]("Inheritance with extends & super()", "#C3E88D")
        self.play(FadeOut(stat_c), run_time=0.4)
        move_hl(9, "#82AAFF")
        ui["wait_until"](t0 + 2.5)

        ext_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "class SavingsAccount extends Account",
            [
                "Automatically wires the [[Prototype]] chain:",
                "savings -> SavingsAccount -> Account -> Object -> null",
            ],
            "#82AAFF",
            title_size=10.4,
            body_size=8.1,
        )
        self.play(FadeIn(ext_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 10.0)

        move_hl(11, "#FFD166")
        sup_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "CRITICAL RULE: Call super() Before 'this'",
            [
                "super(amt) initializes the parent 'this' object.",
                "Touching 'this' before super() -> ReferenceError!",
                "Override methods & reuse via super.method().",
            ],
            "#FFD166",
            title_size=10.3,
            body_size=8.2,
        )
        seg4_grp = VGroup(ext_c, sup_c)
        self.play(FadeIn(sup_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("extends & super()", "#C3E88D", "super() before 'this'")
        ui["set_trace"]("super() creates 'this' inside subclass constructors!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: this, call, apply & bind", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_classes_private_extends_notes.png"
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
            "1. class = prototype sugar\n"
            "2. #fields = real privacy\n"
            "3. static = class-level API\n"
            "4. super() before 'this'",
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

        ui["set_mode_vars"]("Segment 6 Ep 2 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: 'this', call(), apply() & bind()!", "#C3E88D")
        ui["wait_until"](t0 + 16.5)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "24_js_classes_private_extends_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSClassesPrivateExtendsEnglish().render()
