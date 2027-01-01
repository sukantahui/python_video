"""Full HD English JavaScript Tutorial (Segment 7 Ep 1, Ep 26): Iterators, Generators & Symbol.iterator.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/27_js_iterators_generators_english/``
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
    "seg_01_intro_iterators",
    "seg_02_iterator_protocol",
    "seg_03_generators_yield",
    "seg_04_lazy_infinite",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_iterators": [
        ("Segment 7 Ep 1: Iterators, Generators & Symbol.iterator!", 0.00, 10.83),
        ("for...of & spread call [Symbol.iterator]() behind the scenes.", 10.83, 25.440),
    ],
    "seg_02_iterator_protocol": [
        ("Iterable = [Symbol.iterator]() returning an object with next().", 0.00, 12.33),
        ("next() yields { value, done }; stops when done is true!", 12.33, 22.296),
    ],
    "seg_03_generators_yield": [
        ("function* creates a generator that pauses on yield!", 0.00, 10.33),
        ("Local state stays frozen until the next .next() call.", 10.33, 23.424),
    ],
    "seg_04_lazy_infinite": [
        ("Lazy generators compute infinite sequences in O(1) RAM!", 0.00, 13.78),
        ("Delegate via yield*; stream async via for await...of.", 13.78, 24.480),
    ],
    "seg_05_summary_qr": [
        ("Mastered: Symbol.iterator, {value,done}, function* & yield!", 0.00, 16.95),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: WeakMap!", 16.95, 31.704),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Custom Iterable Protocol", "#82AAFF"),
    ("const range = { from: 1, to: 3,", "#4ECDC4"),
    ("  [Symbol.iterator]() {", "#FFD166"),
    ("    let cur = this.from, end = this.to;", "#C3E88D"),
    ("    return { next: () => cur <= end", "#C3E88D"),
    ("      ? { value: cur++, done: false }", "#C3E88D"),
    ("      : { value: undefined, done: true } };", "#F78C6C"),
    ("  }", "#FFD166"),
    ("};", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 2. Infinite Lazy Generator (O(1) RAM)", "#82AAFF"),
    ("function* idGen(id = 1) {", "#4ECDC4"),
    ("  while (true) yield id++;  // pauses!", "#FFD166"),
    ("}", "#4ECDC4"),
    ("const ids = idGen();", "#C3E88D"),
    ("ids.next();  // { value: 1, done: false }", "#C3E88D"),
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


class JSIteratorsGeneratorsEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "27_js_iterators_generators_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Iterators & Generators",
            "Segment 7 Ep 1 • function*, yield & Symbol.iterator",
            "VS Code • generators.js",
            "Lazy Protocols, yield State & Infinite Streams",
            "Mode: Iterator Protocol",
            "[Symbol.iterator]() -> next()",
            "Pull values lazily one step at a time!",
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

        # ── SEG 1: Consumers of [Symbol.iterator]() ───────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_iterators")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 10.8)

        iter_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "What Calls [Symbol.iterator]() Behind the Scenes?",
            [
                "for (const x of range) { ... }   // loops",
                "const arr = [...range];          // spread",
                "const [a, b] = range;            // destructuring",
                "Array.from(range);               // conversion",
                "",
                "Works for Arrays, Strings, Maps, Sets & custom objs!",
            ],
            "#FFD166",
            title_size=10.0,
            body_size=8.1,
            line_buff=0.078,
        )
        self.play(FadeIn(iter_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Iterator Protocol { value, done } ──────────────────────
        t0, end_t = ui["start_voice"]("seg_02_iterator_protocol")
        ui["set_status"]("Iterator Protocol: next() -> { value, done }", "#4ECDC4")
        self.play(FadeOut(iter_c), run_time=0.4)
        move_hl(5, "#C3E88D")

        proto_card = RoundedRectangle(
            width=6.08,
            height=2.48,
            corner_radius=0.10,
            fill_color="#0D1528",
            fill_opacity=0.96,
            stroke_color="#4ECDC4",
            stroke_width=1.6,
        ).move_to(np.array([RIGHT_X, 0.70, 0.0])).set_z_index(10)
        p_hdr = Text(
            "Step-by-Step next() Output",
            font="Consolas", font_size=10.4, color="#4ECDC4", weight=BOLD
        ).move_to(np.array([RIGHT_X, 1.66, 0.0])).set_z_index(11)

        steps = [
            ("Call #1", "{ value: 1, done: false }", "#C3E88D", 1.24),
            ("Call #2", "{ value: 2, done: false }", "#C3E88D", 0.76),
            ("Call #3", "{ value: 3, done: false }", "#C3E88D", 0.28),
            ("Call #4", "{ value: undefined, done: true }  STOP", "#FF6B6B", -0.20),
        ]
        step_mobs = []
        for tag, res, col, y in steps:
            row_bg = RoundedRectangle(
                width=5.56, height=0.38, corner_radius=0.06,
                fill_color="#111C35", fill_opacity=0.96, stroke_color=col, stroke_width=1.3
            ).move_to(np.array([RIGHT_X, y, 0.0])).set_z_index(11)
            t_tag = Text(tag, font="Consolas", font_size=8.4, color=col, weight=BOLD).set_z_index(12)
            t_tag.move_to(np.array([RIGHT_X - 2.1, y, 0.0])).align_to(row_bg.get_left() + RIGHT * 0.18, LEFT)
            t_res = Text(res, font="Consolas", font_size=7.9, color="#DCE6F7").set_z_index(12)
            t_res.move_to(np.array([RIGHT_X + 0.5, y, 0.0])).align_to(row_bg.get_right() + LEFT * 0.18, RIGHT)
            step_mobs.append(VGroup(row_bg, t_tag, t_res))

        self.play(FadeIn(proto_card), FadeIn(p_hdr), run_time=0.4)
        self.play(FadeIn(step_mobs[0], shift=RIGHT * 0.08), run_time=0.35)
        ui["wait_until"](t0 + 8.4)
        self.play(FadeIn(step_mobs[1], shift=RIGHT * 0.08), run_time=0.35)
        ui["wait_until"](t0 + 12.3)
        self.play(FadeIn(step_mobs[2], shift=RIGHT * 0.08), run_time=0.35)
        ui["wait_until"](t0 + 18.2)
        self.play(FadeIn(step_mobs[3], shift=RIGHT * 0.08), run_time=0.35)
        seg2_grp = VGroup(proto_card, p_hdr, *step_mobs)
        ui["set_mode_vars"]("{ value, done }", "#4ECDC4", "done:true halts loops cleanly")
        ui["set_trace"]("Each next() step returns { value, done }!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Manual Iterator vs function* + yield ───────────────────
        t0, end_t = ui["start_voice"]("seg_03_generators_yield")
        ui["set_status"]("Generators: function* & yield Pause/Resume", "#FFD166")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(11, "#FFD166")
        ui["wait_until"](t0 + 4.0)

        man_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Manual Iterator",
            [
                "Verbose boilerplate",
                "Hand-coded cur/end",
                "",
                "Easy to lose track",
                "of state transitions",
                "",
                "Hard to compose",
            ],
            "#F78C6C",
            title_size=10.2,
            body_size=8.1,
            line_buff=0.072,
        )
        gen_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "function* + yield",
            [
                "Clean & declarative!",
                "Saves stack frame",
                "",
                "yield pauses live;",
                "next() resumes right",
                "after previous yield",
                "",
            ],
            "#C3E88D",
            title_size=10.2,
            body_size=8.1,
            line_buff=0.072,
        )
        seg3_grp = VGroup(man_c, gen_c)
        self.play(FadeIn(seg3_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("function* / yield", "#FFD166", "pause & resume execution")
        ui["set_trace"]("yield freezes local variables until next()!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Lazy Infinite Streams & yield* / Async ─────────────────
        t0, end_t = ui["start_voice"]("seg_04_lazy_infinite")
        ui["set_status"]("Lazy Infinite Sequences & Async Streams", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(12, "#C3E88D")
        ui["wait_until"](t0 + 3.2)

        inf_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Lazy Evaluation — Infinite Streams in O(1) RAM",
            [
                "while (true) yield id++;  // computes on demand!",
                "Zero memory spike (no 1,000,000-item array allocated)",
            ],
            "#C3E88D",
            title_size=10.1,
            body_size=8.0,
        )
        self.play(FadeIn(inf_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 13.7)

        del_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Delegation (yield*) & Async Generators",
            [
                "yield* otherIterable   -> delegates cleanly",
                "async function* stream -> emits Promises lazily",
                "Consume via: for await (const chunk of stream) {}",
            ],
            "#4ECDC4",
            title_size=10.3,
            body_size=8.1,
        )
        seg4_grp = VGroup(inf_c, del_c)
        self.play(FadeIn(del_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Lazy O(1) Streams", "#C3E88D", "yield* | async function*")
        ui["set_trace"]("for await...of consumes async generators cleanly!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: Symbols, WeakMap & Memory", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_iterators_generators_notes.png"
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
            "1. [Symbol.iterator]() = for..of\n"
            "2. next() -> { value, done }\n"
            "3. function* / yield pauses\n"
            "4. Infinite streams = O(1) RAM",
            font="Consolas",
            font_size=7.7,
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

        ui["set_mode_vars"]("Segment 7 Ep 1 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Symbols, WeakMap, WeakSet & Memory!", "#C3E88D")
        ui["wait_until"](t0 + 16.9)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "27_js_iterators_generators_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSIteratorsGeneratorsEnglish().render()
