"""Full HD English JavaScript Tutorial (Segment 4, Ep 14): Event Loop, Microtasks & Macrotasks.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/15_js_event_loop_microtasks_english/``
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
    "seg_01_intro_single_thread",
    "seg_02_sync_then_queues",
    "seg_03_microtask_priority",
    "seg_04_macrotask_starvation",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_single_thread": [
        ("Segment 4: Async JavaScript — Event Loop & Queues!", 0.00, 8.68),
        ("Single-threaded Call Stack; timers/fetch run in Host APIs.", 8.68, 16.82),
        ("Callbacks wait in Microtask Queue vs Macrotask Queue.", 16.82, 25.584),
    ],
    "seg_02_sync_then_queues": [
        ("Sync start runs immediately; setTimeout(0) waits in macrotask.", 0.00, 14.38),
        ("Promise.then(p1) & queueMicrotask enter Microtask Queue.", 14.38, 23.40),
        ("Sync end runs 2nd — no callback runs until stack is empty!", 23.40, 31.368),
    ],
    "seg_03_microtask_priority": [
        ("Microtasks ALWAYS drain before the next macrotask!", 0.00, 7.00),
        ("p1 queues chained p2 behind queueMicrotask (FIFO order)!", 7.00, 16.23),
        ("Order: 1 -> 2 -> 3a (p1) -> 3c (qMicro) -> 3b (p2).", 16.23, 24.696),
    ],
    "seg_04_macrotask_starvation": [
        ("Only when microtasks hit 0 does setTimeout ('4') run.", 0.00, 7.60),
        ("Warning: recursive microtasks starve timers, clicks & UI!", 7.60, 18.98),
        ("Use macrotasks when you need to yield to the browser.", 18.98, 23.088),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: Sync -> ALL Microtasks -> Next Macrotask.", 0.00, 11.33),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Promises", 11.33, 27.888),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("console.log('1: sync start');", "#C3E88D"),
    ("", "#EAEAF2"),
    ("setTimeout(() => {", "#F78C6C"),
    ("  console.log('4: macrotask');", "#F78C6C"),
    ("}, 0);", "#F78C6C"),
    ("", "#EAEAF2"),
    ("Promise.resolve()", "#4ECDC4"),
    ("  .then(() => console.log('3a: p1'))", "#4ECDC4"),
    ("  .then(() => console.log('3b: p2'));", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("queueMicrotask(() => {", "#FFD166"),
    ("  console.log('3c: qMicro');", "#FFD166"),
    ("});", "#FFD166"),
    ("", "#EAEAF2"),
    ("console.log('2: sync end');", "#C3E88D"),
    ("// Out: 1, 2, 3a, 3c, 3b, 4!", "#82AAFF"),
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


def make_queue_box(center: np.ndarray, title: str, items: list[str], accent: str) -> VGroup:
    bg = RoundedRectangle(
        width=1.92,
        height=2.32,
        corner_radius=0.09,
        fill_color="#0D1528",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.6,
    ).move_to(center).set_z_index(10)
    hdr = Text(title, font="Consolas", font_size=8.6, color=accent, weight=BOLD).move_to(
        np.array([center[0], center[1] + 0.86, 0.0])
    ).set_z_index(11)
    pills = VGroup()
    for txt in items:
        p = RoundedRectangle(
            width=1.68,
            height=0.38,
            corner_radius=0.06,
            fill_color="#16223D",
            fill_opacity=0.98,
            stroke_color=accent,
            stroke_width=1.1,
        ).set_z_index(11)
        t = Text(txt, font="Consolas", font_size=7.6, color="#EAEAF2", weight=BOLD).move_to(p.get_center()).set_z_index(12)
        pills.add(VGroup(p, t))
    if pills:
        pills.arrange(DOWN, buff=0.12).move_to(np.array([center[0], center[1] - 0.14, 0.0]))
    return VGroup(bg, hdr, pills)


class JSEventLoopMicrotasksEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "15_js_event_loop_microtasks_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Event Loop & Queues",
            "Segment 4 • Call Stack, Microtasks & Macrotasks",
            "VS Code • event_loop.js",
            "Single-Threaded Runtime & Queue Priority",
            "Mode: Event Loop Overview",
            "Sync -> Microtasks -> Macrotask",
            "Microtasks always drain before setTimeout(0)",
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
            fill_color="#C3E88D",
            fill_opacity=0.14,
            stroke_color="#C3E88D",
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

        # ── SEG 1: Architecture Diagram (Stack | Micro | Macro) ───────────
        t0, end_t = ui["start_voice"]("seg_01_intro_single_thread")
        line_hl.move_to(np.array([LEFT_X, line_ys[0], 0.0]))
        ui["wait_until"](t0 + 6.8)

        stack_b = make_queue_box(
            np.array([RIGHT_X - 2.08, 0.72, 0.0]),
            "1. Call Stack",
            ["1: sync start", "2: sync end"],
            "#C3E88D",
        )
        micro_b = make_queue_box(
            np.array([RIGHT_X, 0.72, 0.0]),
            "2. Microtasks",
            ["3a: p1 (.then)", "3c: qMicro", "3b: p2 (chain)"],
            "#4ECDC4",
        )
        macro_b = make_queue_box(
            np.array([RIGHT_X + 2.08, 0.72, 0.0]),
            "3. Macrotasks",
            ["4: setTimeout"],
            "#F78C6C",
        )
        arch_grp = VGroup(stack_b, micro_b, macro_b)
        self.play(FadeIn(arch_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.6)
        ui["wait_until"](t0 + 16.5)
        ui["set_trace"]("Event Loop moves queued work onto an empty Stack", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 2: Sync Pass & Enqueuing ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_sync_then_queues")
        ui["set_status"]("Phase 1: Synchronous Pass & Queue Scheduling", "#C3E88D")
        move_hl(0, "#C3E88D")
        ui["wait_until"](t0 + 12.6)
        move_hl(2, "#F78C6C")
        self.play(Circumscribe(macro_b, color="#F78C6C"), run_time=0.65)
        ui["wait_until"](t0 + 19.7)
        move_hl(6, "#4ECDC4")
        self.play(Circumscribe(micro_b, color="#4ECDC4"), run_time=0.65)
        ui["wait_until"](t0 + 26.3)
        move_hl(14, "#C3E88D")
        ui["set_mode_vars"]("Sync Pass Done", "#C3E88D", "Output so far: 1, 2")
        ui["set_trace"]("Call Stack is now EMPTY — queues can drain!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Microtask FIFO Drain ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_microtask_priority")
        ui["set_status"]("Phase 2: Microtask Queue Drains (FIFO Order)", "#4ECDC4")
        self.play(FadeOut(arch_grp), run_time=0.4)
        move_hl(7, "#4ECDC4")
        ui["wait_until"](t0 + 6.8)

        fifo_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Exact Execution Order (Verified in Node v22!)",
            [
                "1.  '1: sync start'     (Call Stack)",
                "2.  '2: sync end'       (Call Stack)",
                "3a. '3a: p1'            (queued during sync)",
                "3c. '3c: qMicro'        (queued during sync)",
                "3b. '3b: p2'            (queued BY p1! FIFO!)",
                "4.  '4: macrotask'      (setTimeout LAST!)",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.4,
            line_buff=0.076,
        )
        self.play(FadeIn(fifo_c, shift=UP * 0.12), run_time=0.55)
        move_hl(11, "#FFD166")
        ui["set_mode_vars"]("Microtasks Beat Timers", "#4ECDC4", "3a -> 3c -> 3b (FIFO)")
        ui["set_trace"]("Chained .then(p2) waits behind queueMicrotask!", "#FFD166")
        ui["wait_until"](end_t)

        # ── SEG 4: Macrotask & Microtask Starvation ───────────────────────
        t0, end_t = ui["start_voice"]("seg_04_macrotask_starvation")
        ui["set_status"]("Phase 3: Macrotask & Starvation Danger", "#F78C6C")
        self.play(FadeOut(fifo_c), run_time=0.4)
        move_hl(3, "#F78C6C")
        ui["wait_until"](t0 + 5.6)

        starve_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Starvation Trap: Infinite Microtasks",
            [
                "function loop() {",
                "  queueMicrotask(loop);   // NEVER yields!",
                "}",
                "",
                "RESULT: Timers, clicks & repaints FREEZE!",
                "FIX:    Use setTimeout(fn, 0) to yield to UI.",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.6,
            line_buff=0.076,
        )
        self.play(FadeIn(starve_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Avoid Starvation", "#FF6B6B", "Recursive microtasks freeze UI!")
        ui["set_trace"]("Yield to browser rendering with macrotasks", "#F78C6C")
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(starve_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_event_loop_microtasks_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Event Loop", font="Consolas", font_size=12.0, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Sync code empties Stack\n"
            "2. ALL microtasks drain (FIFO)\n"
            "3. Next macrotask runs last\n"
            "4. Never recurse microtasks",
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

        ui["set_mode_vars"]("Event Loop Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Promises, Chaining & Error Handling!", "#C3E88D")
        ui["wait_until"](t0 + 15.0)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "15_js_event_loop_microtasks_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSEventLoopMicrotasksEnglish().render()
