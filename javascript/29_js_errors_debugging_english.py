"""Full HD English JavaScript Tutorial (Segment 7 Ep 3, Ep 28): Error Handling, Custom Errors & Debugging.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/29_js_errors_debugging_english/``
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
    "seg_01_intro_errors",
    "seg_02_try_catch_finally",
    "seg_03_custom_errors_cause",
    "seg_04_debugging_tools",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_errors": [
        ("Segment 7 Ep 3: Error Handling & Production Debugging!", 0.00, 14.55),
        ("Fail loudly, preserve context & recover gracefully!", 14.55, 25.992),
    ],
    "seg_02_try_catch_finally": [
        ("finally ALWAYS executes — ideal for cleanup & spinners.", 0.00, 14.55),
        ("Never use empty catch {} — silent failures hide bugs!", 14.55, 24.384),
    ],
    "seg_03_custom_errors_cause": [
        ("Extend Error with name, statusCode & retryable flags.", 0.00, 12.15),
        ("ES2022 { cause: err } preserves the original error chain!", 12.15, 26.088),
    ],
    "seg_04_debugging_tools": [
        ("Level up: console.table(), console.trace() & source maps.", 0.00, 14.48),
        ("Hook global 'unhandledrejection' & 'error' listeners!", 14.48, 24.792),
    ],
    "seg_05_summary_qr": [
        ("Mastered: try/finally, custom Errors, cause & DevTools!", 0.00, 17.62),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Perf!", 17.62, 32.136),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Custom Error Subclass + ES2022 cause", "#82AAFF"),
    ("class ApiError extends Error {", "#4ECDC4"),
    ("  constructor(msg, status, opts) {", "#C3E88D"),
    ("    super(msg, opts);  // keeps cause!", "#FFD166"),
    ("    this.name = 'ApiError';", "#C3E88D"),
    ("    this.status = status;", "#C3E88D"),
    ("  }", "#C3E88D"),
    ("}", "#4ECDC4"),
    ("try {", "#82AAFF"),
    ("  const data = await fetchUser();", "#EAEAF2"),
    ("} catch (err) {", "#FF6B6B"),
    ("  throw new ApiError('Fail', 502, { cause: err });", "#FFD166"),
    ("} finally {", "#4ECDC4"),
    ("  stopSpinner();  // always runs!", "#C3E88D"),
    ("}", "#4ECDC4"),
    ("// Global: addEventListener('unhandledrejection')", "#F78C6C"),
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


class JSErrorsDebuggingEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "29_js_errors_debugging_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Error Handling & Debugging",
            "Segment 7 Ep 3 • Custom Errors, cause & DevTools",
            "VS Code • errors_debug.js",
            "Structured Errors, Chaining & DevTools Debugging",
            "Mode: Resilient Error Handling",
            "try / catch / finally + cause",
            "Fail loudly, preserve context & recover gracefully!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.6,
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

        # ── SEG 1: Production Error Philosophy ────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_errors")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 10.2)

        phil_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "3 Rules of Production Error Handling",
            [
                "1. Fail loudly        -> never hide real bugs",
                "2. Preserve context   -> stack + status + cause",
                "3. Recover gracefully -> fallback UI + cleanup",
                "",
                "Toolkit: try/catch/finally, Custom Error subclasses,",
                "ES2022 { cause } chaining, Source Maps & DevTools.",
            ],
            "#4ECDC4",
            title_size=10.4,
            body_size=8.0,
            line_buff=0.075,
        )
        self.play(FadeIn(phil_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: try / catch / finally & Empty Catch Trap ───────────────
        t0, end_t = ui["start_voice"]("seg_02_try_catch_finally")
        ui["set_status"]("try / catch / finally & Cleanup Safety", "#FFD166")
        self.play(FadeOut(phil_c), run_time=0.4)
        move_hl(13, "#C3E88D")
        ui["wait_until"](t0 + 2.6)

        tcf_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "try / catch / finally Execution Flow",
            [
                "try     -> wraps risky code  |  catch -> handles error",
                "finally -> ALWAYS runs (stop spinners, close DB/files)",
            ],
            "#C3E88D",
            title_size=10.3,
            body_size=7.9,
        )
        self.play(FadeIn(tcf_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 14.5)

        move_hl(10, "#FF6B6B")
        swallow_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "ANTI-PATTERN: Empty catch (e) {}",
            [
                "Never swallow exceptions silently!",
                "Hides root causes & breaks production monitoring.",
                "Always log with context, handle, or rethrow cleanly.",
            ],
            "#FF6B6B",
            title_size=10.3,
            body_size=8.1,
        )
        seg2_grp = VGroup(tcf_c, swallow_c)
        self.play(FadeIn(swallow_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("try / catch / finally", "#FFD166", "never swallow silently!")
        ui["set_trace"]("finally guarantees cleanup on success OR failure!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Custom Error Subclasses & ES2022 cause ─────────────────
        t0, end_t = ui["start_voice"]("seg_03_custom_errors_cause")
        ui["set_status"]("Custom Errors & ES2022 { cause } Chaining", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(3, "#FFD166")
        ui["wait_until"](t0 + 2.0)

        cust_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Extend Error (Never Throw Plain Strings!)",
            [
                "class ApiError extends Error -> keeps real stack trace",
                "Attach structured fields: name, statusCode, retryable",
            ],
            "#4ECDC4",
            title_size=10.1,
            body_size=7.9,
        )
        self.play(FadeIn(cust_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 12.1)

        move_hl(11, "#FFD166")
        cause_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "ES2022 Error Chaining: { cause: err }",
            [
                "throw new ApiError('Fail', 502, { cause: err });",
                "Preserves the original low-level network/DB error!",
                "Inspect full chain via err.cause for instant triage.",
            ],
            "#FFD166",
            title_size=10.2,
            body_size=8.0,
        )
        seg3_grp = VGroup(cust_c, cause_c)
        self.play(FadeIn(cause_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Error + { cause }", "#4ECDC4", "ApiError -> original err")
        ui["set_trace"]("{ cause: err } keeps the entire root-cause chain!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: DevTools, Source Maps & Global Listeners ───────────────
        t0, end_t = ui["start_voice"]("seg_04_debugging_tools")
        ui["set_status"]("DevTools, Source Maps & Global Crash Hooks", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(15, "#F78C6C")
        ui["wait_until"](t0 + 4.5)

        dbg_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Production Debugging Toolkit",
            [
                "console.table(rows)  -> clean tabular inspection",
                "console.trace()      -> live call stack snapshot",
                "Source Maps          -> minified -> original code!",
                "",
                "Global safety nets:",
                "  window.addEventListener('error', report);",
                "  window.addEventListener('unhandledrejection', report);",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=7.9,
            line_buff=0.072,
        )
        self.play(FadeIn(dbg_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("DevTools & Traps", "#C3E88D", "table | trace | source maps")
        ui["set_trace"]("Source maps turn minified prod crashes readable!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: Seg 7 Finale (Performance!)", "#C3E88D")
        self.play(FadeOut(dbg_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_errors_debugging_notes.png"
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
            "1. finally = always clean up\n"
            "2. Extend Error (+ metadata)\n"
            "3. Chain via { cause: err }\n"
            "4. table, trace & source maps",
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

        ui["set_mode_vars"]("Segment 7 Ep 3 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Big-O, Debounce, Throttle & Memoization!", "#C3E88D")
        ui["wait_until"](t0 + 17.5)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "29_js_errors_debugging_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSErrorsDebuggingEnglish().render()
