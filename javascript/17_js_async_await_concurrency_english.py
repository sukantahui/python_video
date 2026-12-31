"""Full HD English JavaScript Tutorial (Segment 4, Ep 16): async/await & Parallel Concurrency.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/17_js_async_await_concurrency_english/``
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
    "seg_01_intro_syntax",
    "seg_02_waterfall_vs_parallel",
    "seg_03_return_await_trap",
    "seg_04_foreach_trap",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_syntax": [
        ("async/await & Parallel Concurrency Patterns!", 0.00, 7.05),
        ("async always wraps its return value inside a Promise.", 7.05, 11.80),
        ("await pauses ONLY that function — never the main thread!", 11.80, 22.584),
    ],
    "seg_02_waterfall_vs_parallel": [
        ("Trap #1: accidental sequential waterfalls (255ms total)!", 0.00, 12.45),
        ("Fire independent tasks together with Promise.all()!", 12.45, 17.80),
        ("Both run concurrently — 122ms total (2x faster!)", 17.80, 24.576),
    ],
    "seg_03_return_await_trap": [
        ("Trap #2: plain return inside try/catch bypasses catch!", 0.00, 11.45),
        ("Use return await so the rejection is caught locally.", 11.45, 22.536),
    ],
    "seg_04_foreach_trap": [
        ("Trap #3: NEVER pass an async callback to .forEach()!", 0.00, 11.75),
        ("Use for...of for sequential, or Promise.all(map) for parallel.", 11.75, 21.408),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: Promise.all, return await in try, no async forEach.", 0.00, 11.80),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Fetch API", 11.80, 26.448),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Sequential Waterfall (255ms)", "#82AAFF"),
    ("const a = await delay(120, 'A');", "#FF6B6B"),
    ("const b = await delay(120, 'B');", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 2. Parallel Promise.all (122ms!)", "#82AAFF"),
    ("const [x, y] = await Promise.all([", "#C3E88D"),
    ("  delay(120, 'A'), delay(120, 'B')", "#C3E88D"),
    ("]);", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 3. return await in try/catch", "#82AAFF"),
    ("try { return Promise.reject('e'); }", "#FF6B6B"),
    ("try { return await bad(); } catch {}", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 4. Never await inside forEach!", "#82AAFF"),
    ("for (const u of urls) await get(u);", "#FFD166"),
    ("await Promise.all(urls.map(get));", "#4ECDC4"),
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


class JSAsyncAwaitConcurrencyEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "17_js_async_await_concurrency_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: async/await & Concurrency",
            "Segment 4 • Waterfalls, return await & forEach Trap",
            "VS Code • async_concurrency.js",
            "Non-Blocking Timing & Real-World Traps",
            "Mode: async/await Basics",
            "async fn() -> Promise<T>",
            "await pauses ONLY the async function, not the UI",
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

        # ── SEG 1: async/await Mechanics ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_syntax")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 6.9)

        intro_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "How async / await Really Works",
            [
                "1. async functions ALWAYS return a Promise.",
                "2. await suspends ONLY that function frame.",
                "3. Rest of the function resumes as a microtask.",
                "",
                "Syntax sugar over Promises — NOT multi-threading!",
            ],
            "#4ECDC4",
            title_size=11.0,
            body_size=8.6,
            line_buff=0.088,
        )
        self.play(FadeIn(intro_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Waterfall vs Parallel Timing Bars ──────────────────────
        t0, end_t = ui["start_voice"]("seg_02_waterfall_vs_parallel")
        ui["set_status"]("Trap #1: Sequential Waterfall vs Promise.all()", "#FFD166")
        self.play(FadeOut(intro_c), run_time=0.4)
        move_hl(1, "#FF6B6B")
        ui["wait_until"](t0 + 4.9)

        # Waterfall box
        wf_bg = RoundedRectangle(
            width=6.08, height=1.16, corner_radius=0.10, fill_color="#0D1528", fill_opacity=0.96, stroke_color="#FF6B6B", stroke_width=1.6
        ).move_to(np.array([RIGHT_X, 1.38, 0.0])).set_z_index(10)
        wf_hdr = Text("Sequential Waterfall  —  255 ms (Node v22)", font="Consolas", font_size=10.6, color="#FF6B6B", weight=BOLD).move_to(
            np.array([RIGHT_X, 1.72, 0.0])
        ).set_z_index(11)
        bar_a1 = RoundedRectangle(width=2.35, height=0.38, corner_radius=0.05, fill_color="#5A2230", fill_opacity=0.95, stroke_color="#FF6B6B", stroke_width=1.3).move_to(
            np.array([RIGHT_X - 1.38, 1.18, 0.0])
        ).set_z_index(11)
        lbl_a1 = Text("Task A (120ms)", font="Consolas", font_size=7.8, color="#EAEAF2", weight=BOLD).move_to(bar_a1.get_center()).set_z_index(12)
        bar_b1 = RoundedRectangle(width=2.35, height=0.38, corner_radius=0.05, fill_color="#5A2230", fill_opacity=0.95, stroke_color="#FF6B6B", stroke_width=1.3).move_to(
            np.array([RIGHT_X + 1.07, 1.18, 0.0])
        ).set_z_index(11)
        lbl_b1 = Text("Task B (120ms)", font="Consolas", font_size=7.8, color="#EAEAF2", weight=BOLD).move_to(bar_b1.get_center()).set_z_index(12)
        wf_grp = VGroup(wf_bg, wf_hdr, bar_a1, lbl_a1, bar_b1, lbl_b1)
        self.play(FadeIn(wf_grp, shift=RIGHT * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 12.3)

        # Parallel box
        move_hl(5, "#C3E88D")
        par_bg = RoundedRectangle(
            width=6.08, height=1.26, corner_radius=0.10, fill_color="#0D1528", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.6
        ).move_to(np.array([RIGHT_X, -0.02, 0.0])).set_z_index(10)
        par_hdr = Text("Parallel Promise.all()  —  122 ms (2x Faster!)", font="Consolas", font_size=10.6, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X, 0.36, 0.0])
        ).set_z_index(11)
        bar_a2 = RoundedRectangle(width=2.35, height=0.34, corner_radius=0.05, fill_color="#1B3D32", fill_opacity=0.95, stroke_color="#C3E88D", stroke_width=1.3).move_to(
            np.array([RIGHT_X - 1.38, -0.02, 0.0])
        ).set_z_index(11)
        lbl_a2 = Text("Task A (120ms)", font="Consolas", font_size=7.6, color="#EAEAF2", weight=BOLD).move_to(bar_a2.get_center()).set_z_index(12)
        bar_b2 = RoundedRectangle(width=2.35, height=0.34, corner_radius=0.05, fill_color="#1B3D32", fill_opacity=0.95, stroke_color="#C3E88D", stroke_width=1.3).move_to(
            np.array([RIGHT_X - 1.38, -0.40, 0.0])
        ).set_z_index(11)
        lbl_b2 = Text("Task B (120ms)", font="Consolas", font_size=7.6, color="#EAEAF2", weight=BOLD).move_to(bar_b2.get_center()).set_z_index(12)
        note_2x = Text("2x faster!", font="Consolas", font_size=10.5, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.35, -0.21, 0.0])
        ).set_z_index(12)
        par_grp = VGroup(par_bg, par_hdr, bar_a2, lbl_a2, bar_b2, lbl_b2, note_2x)
        self.play(FadeIn(par_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Waterfall vs Parallel", "#C3E88D", "255ms -> 122ms with Promise.all")
        ui["set_trace"]("Batch independent awaits with Promise.all()!", "#C3E88D")
        seg2_grp = VGroup(wf_grp, par_grp)
        ui["wait_until"](end_t)

        # ── SEG 3: return await Inside try/catch ──────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_return_await_trap")
        ui["set_status"]("Trap #2: return vs return await in try/catch", "#FF6B6B")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(10, "#FF6B6B")
        ui["wait_until"](t0 + 3.6)

        bad_ret = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Bug: plain return escapes catch!",
            [
                "try { return Promise.reject('boom'); }",
                "catch (e) { /* NEVER runs! Error escapes! */ }",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.6,
        )
        self.play(FadeIn(bad_ret, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 11.3)

        move_hl(11, "#C3E88D")
        good_ret = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Fix: return await inside try/catch",
            [
                "try { return await Promise.reject('boom'); }",
                "catch (e) { return 'caught'; }",
                "Result:  'caught'  (error handled cleanly!)",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.6,
        )
        self.play(FadeIn(good_ret, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("return await Rule", "#C3E88D", "Required inside try/catch blocks")
        ui["set_trace"]("return await catches rejections inside try!", "#C3E88D")
        seg3_grp = VGroup(bad_ret, good_ret)
        ui["wait_until"](end_t)

        # ── SEG 4: forEach(async) Trap ────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_foreach_trap")
        ui["set_status"]("Trap #3: Never Use async Inside .forEach()", "#FFD166")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(14, "#FFD166")
        ui["wait_until"](t0 + 5.5)

        fe_bad = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Bug: urls.forEach(async u => await get(u))",
            [
                "forEach() fires Promises and IGNORES them!",
                "Next line runs BEFORE any request finishes!",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.6,
        )
        self.play(FadeIn(fe_bad, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 11.6)

        move_hl(15, "#4ECDC4")
        fe_good = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Two Right Patterns for Async Loops",
            [
                "Sequential:  for (const u of urls) await get(u);",
                "Parallel:    await Promise.all(urls.map(get));",
                "Pick order OR speed intentionally!",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(fe_good, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Async Loop Patterns", "#4ECDC4", "for...of (seq) | Promise.all (par)")
        ui["set_trace"]("Never pass async callbacks to .forEach()!", "#FFD166")
        seg4_grp = VGroup(fe_bad, fe_good)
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
        qr_path = root_dir / "assets" / "qr_js_async_await_concurrency_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: async/await", font="Consolas", font_size=12.0, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Batch with Promise.all()\n"
            "2. return await in try/catch\n"
            "3. Never await inside forEach\n"
            "4. for...of when order matters",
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

        ui["set_mode_vars"]("async/await Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Fetch API, AbortController & Timeouts!", "#C3E88D")
        ui["wait_until"](t0 + 11.6)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "17_js_async_await_concurrency_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSAsyncAwaitConcurrencyEnglish().render()
