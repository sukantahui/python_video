"""Full HD English JavaScript Tutorial (Segment 4, Ep 15): Promises, Chaining & Error Handling.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/16_js_promises_chaining_errors_english/``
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
    "seg_01_intro_states",
    "seg_02_chaining_errors",
    "seg_03_all_vs_allsettled",
    "seg_04_any_vs_race",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_states": [
        ("Promises: chaining, combinators & robust error handling!", 0.00, 7.45),
        ("3 states: pending, fulfilled, or rejected.", 7.45, 13.45),
        ("Once settled, a Promise outcome is permanently locked!", 13.45, 20.736),
    ],
    "seg_02_chaining_errors": [
        ("Each .then() returns a new Promise — no nested callbacks.", 0.00, 7.53),
        ("Errors skip later .then() handlers straight to .catch()!", 7.53, 17.70),
        (".finally() always runs afterwards for cleanup.", 17.70, 24.240),
    ],
    "seg_03_all_vs_allsettled": [
        ("Promise.all() fails fast on the very first rejection!", 0.00, 11.35),
        ("Promise.allSettled() waits for all promises to finish.", 11.35, 19.35),
        ("Returns status objects: fulfilled or rejected.", 19.35, 25.776),
    ],
    "seg_04_any_vs_race": [
        ("Promise.race() settles with the first outcome (ok OR fail)!", 0.00, 8.15),
        ("Promise.any() ignores rejections & takes first fulfilled!", 8.15, 17.664),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: always .catch(), allSettled for partial results.", 0.00, 13.80),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: async/await", 13.80, 27.840),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Chaining & Error Skip", "#82AAFF"),
    ("Promise.resolve(5)", "#C3E88D"),
    ("  .then(x => x * 2)           // 10", "#4ECDC4"),
    ("  .then(() => { throw 'boom'; })", "#FF6B6B"),
    ("  .then(x => x + 100)         // skip!", "#8892B0"),
    ("  .catch(err => err)          // 'boom'", "#FFD166"),
    ("  .finally(() => cleanup());", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 2. Parallel Combinators", "#82AAFF"),
    ("const p1 = Promise.resolve('ok');", "#C3E88D"),
    ("const p2 = Promise.reject('fail');", "#FF6B6B"),
    ("await Promise.all([p1, p2]);  // throw", "#FF6B6B"),
    ("await Promise.allSettled([p1, p2]);", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("await Promise.race([p2, p1]); // throw", "#F78C6C"),
    ("await Promise.any([p2, p1]);  // 'ok'", "#C3E88D"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.6,
    body_size: float = 9.0,
    line_buff: float = 0.088,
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
    ).move_to(np.array([center[0], center[1] + height / 2.0 - 0.30, 0.0])).set_z_index(11)

    rows = []
    for ln in lines:
        if ln == "":
            rows.append(Rectangle(width=0.1, height=0.12, fill_opacity=0.0, stroke_opacity=0.0))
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


def make_state_pill(label: str, sub: str, accent: str) -> VGroup:
    bg = RoundedRectangle(
        width=1.90,
        height=1.18,
        corner_radius=0.10,
        fill_color="#0D1528",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.8,
    ).set_z_index(10)
    t = Text(label, font="Consolas", font_size=11.0, color=accent, weight=BOLD).move_to(
        bg.get_center() + UP * 0.18
    ).set_z_index(11)
    s = Text(sub, font="Consolas", font_size=7.6, color="#DCE6F7").move_to(
        bg.get_center() + DOWN * 0.22
    ).set_z_index(11)
    return VGroup(bg, t, s)


class JSPromisesChainingErrorsEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "16_js_promises_chaining_errors_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Promises & Combinators",
            "Segment 4 • States, Chaining, Errors & Parallel Ops",
            "VS Code • promises_combinators.js",
            "Promise Lifecycle & Concurrency Helpers",
            "Mode: Promise Lifecycle",
            "pending -> fulfilled | rejected",
            "Once settled, a Promise outcome never changes!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=7.6,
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

        # ── SEG 1: 3-State Lifecycle ──────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_states")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 7.2)

        p_pend = make_state_pill("PENDING", "in progress...", "#FFD166")
        p_full = make_state_pill("FULFILLED", "resolved value", "#C3E88D")
        p_reje = make_state_pill("REJECTED", "error reason", "#FF6B6B")
        states_row = VGroup(p_pend, p_full, p_reje).arrange(RIGHT, buff=0.18).move_to(
            np.array([RIGHT_X, 1.18, 0.0])
        )
        lock_c = make_info_card(
            np.array([RIGHT_X, -0.06, 0.0]),
            6.08,
            0.96,
            "Immutable Settlement Rule",
            [
                "pending  -->  fulfilled  OR  rejected  (ONCE ONLY!)",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.8,
        )
        seg1_grp = VGroup(states_row, lock_c)
        self.play(FadeIn(states_row, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 13.3)
        self.play(FadeIn(lock_c, shift=UP * 0.10), run_time=0.45)
        ui["wait_until"](end_t)

        # ── SEG 2: Chaining & Error Skip ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_chaining_errors")
        ui["set_status"]("Chaining, Error Skip & .finally()", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(3, "#FF6B6B")
        ui["wait_until"](t0 + 7.3)

        chain_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Error Propagation in Promise Chains",
            [
                ".then(x => x * 2)            ==>  10",
                ".then(() => { throw 'boom'; })  ==>  REJECTED!",
                ".then(x => x + 100)          ==>  SKIPPED!",
                ".catch(err => err)           ==>  'boom' caught!",
                ".finally(() => cleanup())    ==>  ALWAYS runs!",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.5,
            line_buff=0.095,
        )
        self.play(FadeIn(chain_c, shift=UP * 0.12), run_time=0.55)
        move_hl(5, "#FFD166")
        ui["set_mode_vars"]("Chain Error Flow", "#FFD166", "throw skips .then() -> .catch()")
        ui["set_trace"](".finally() always runs afterwards for cleanup", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 3: Promise.all vs Promise.allSettled ──────────────────────
        t0, end_t = ui["start_voice"]("seg_03_all_vs_allsettled")
        ui["set_status"]("Parallel Batching: .all() vs .allSettled()", "#4ECDC4")
        self.play(FadeOut(chain_c), run_time=0.4)
        move_hl(11, "#FF6B6B")
        ui["wait_until"](t0 + 6.9)

        all_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Promise.all([p1, p2]) — Fail-Fast!",
            [
                "One rejection aborts the whole batch immediately.",
                "Result:  throws 'fail'  (loses p1's 'ok'!)",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.6,
        )
        self.play(FadeIn(all_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 14.7)

        move_hl(12, "#4ECDC4")
        set_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Promise.allSettled([p1, p2]) — Waits for ALL",
            [
                "[ { status: 'fulfilled', value: 'ok' },",
                "  { status: 'rejected',  reason: 'fail' } ]",
                "Never rejects — ideal for partial results!",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.5,
        )
        self.play(FadeIn(set_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("all vs allSettled", "#4ECDC4", "all = fail-fast | allSettled = report")
        ui["set_trace"]("Use allSettled() when partial success matters", "#C3E88D")
        seg3_grp = VGroup(all_c, set_c)
        ui["wait_until"](end_t)

        # ── SEG 4: Promise.race vs Promise.any ────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_any_vs_race")
        ui["set_status"]("Racing: .race() vs .any()", "#F78C6C")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(14, "#F78C6C")
        ui["wait_until"](t0 + 2.0)

        race_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Promise.race([p2, p1]) — First Settled Wins",
            [
                "Settles with FIRST promise (fulfilled OR rejected).",
                "Since p2 rejects first  ==>  throws 'fail'!",
            ],
            "#F78C6C",
            title_size=10.8,
            body_size=8.6,
        )
        self.play(FadeIn(race_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 8.0)

        move_hl(15, "#C3E88D")
        any_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Promise.any([p2, p1]) — First Fulfilled Wins",
            [
                "Ignores rejections and returns FIRST success:",
                "Result:  'ok'   (p2 failure ignored!)",
                "Throws AggregateError ONLY if ALL reject.",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(any_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("race vs any", "#C3E88D", "race = 1st settled | any = 1st ok")
        ui["set_trace"]("Promise.any() ignores rejects until 1 succeeds", "#C3E88D")
        seg4_grp = VGroup(race_c, any_c)
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_promises_chaining_errors_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Promises", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Always handle rejections\n"
            "2. .catch() ends every chain\n"
            "3. allSettled for partial data\n"
            "4. Settled state is immutable",
            font="Consolas",
            font_size=8.0,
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

        ui["set_mode_vars"]("Promises Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: async/await & Parallel Concurrency!", "#C3E88D")
        ui["wait_until"](t0 + 13.6)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "16_js_promises_chaining_errors_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSPromisesChainingErrorsEnglish().render()
