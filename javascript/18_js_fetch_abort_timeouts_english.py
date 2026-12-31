"""Full HD English JavaScript Tutorial (Segment 4 Finale, Ep 17): Fetch API, AbortController & Timeouts.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/18_js_fetch_abort_timeouts_english/``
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
    "seg_01_intro_404_trap",
    "seg_02_abort_controller",
    "seg_03_signal_timeout",
    "seg_04_safe_wrapper",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_404_trap": [
        ("Segment 4 Finale! Fetch API, AbortController & Timeouts.", 0.00, 7.50),
        ("TRAP: HTTP 404 & 500 responses do NOT reject fetch()!", 7.50, 16.10),
        ("Always check res.ok before calling res.json()!", 16.10, 24.960),
    ],
    "seg_02_abort_controller": [
        ("Cancel stale requests with AbortController + ctrl.signal!", 0.00, 12.70),
        ("ctrl.abort() cancels the request & throws AbortError.", 12.70, 24.480),
    ],
    "seg_03_signal_timeout": [
        ("Modern one-liner: AbortSignal.timeout(ms)!", 0.00, 13.38),
        ("Auto-cancels slow requests with TimeoutError (not AbortError).", 13.38, 25.920),
    ],
    "seg_04_safe_wrapper": [
        ("Production fetch helper: timeout, res.ok check & JSON parse.", 0.00, 10.05),
        ("Handle TimeoutError & AbortError explicitly in catch!", 10.05, 22.944),
    ],
    "seg_05_summary_qr": [
        ("Segment 4 Complete! res.ok, AbortController & Signal.timeout.", 0.00, 15.43),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: DOM APIs!", 15.43, 30.432),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Fetch 404 Trap (NO reject!)", "#82AAFF"),
    ("const res = await fetch(url);", "#EAEAF2"),
    ("if (!res.ok) throw Error(res.status);", "#FF6B6B"),
    ("const data = await res.json();", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Manual Cancel: AbortController", "#82AAFF"),
    ("const ctrl = new AbortController();", "#FFD166"),
    ("fetch(url, { signal: ctrl.signal });", "#FFD166"),
    ("ctrl.abort();  // throws AbortError", "#F78C6C"),
    ("", "#EAEAF2"),
    ("// 3. Auto Timeout (ES One-Liner!)", "#82AAFF"),
    ("await fetch(url, {", "#4ECDC4"),
    ("  signal: AbortSignal.timeout(3000)", "#4ECDC4"),
    ("});  // throws TimeoutError!", "#F78C6C"),
    ("", "#EAEAF2"),
    ("// Bounded latency + safe errors!", "#C3E88D"),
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


class JSFetchAbortTimeoutsEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "18_js_fetch_abort_timeouts_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Fetch, Abort & Timeouts",
            "Segment 4 Finale • res.ok, AbortController & Signal",
            "VS Code • fetch_timeouts.js",
            "Resilient HTTP Calls & Cancellation",
            "Mode: Fetch 404 Trap",
            "HTTP 404 -> res.ok === false (NO reject)",
            "Always check res.ok before calling res.json()",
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
            fill_color="#FF6B6B",
            fill_opacity=0.14,
            stroke_color="#FF6B6B",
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

        # ── SEG 1: Fetch 404 Trap ─────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_404_trap")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 7.3)

        bad_404 = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "HTTP 404 / 500",
            [
                "fetch() RESOLVES!",
                "Does NOT enter",
                "your catch block!",
                "",
                "status: 404",
                "ok:     false",
                "",
                "Check res.ok!",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.5,
            line_buff=0.068,
        )
        net_err = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "When fetch() Rejects",
            [
                "1. DNS / offline",
                "2. CORS blocked",
                "3. Manual abort",
                "   (AbortError)",
                "4. Timeout signal",
                "   (TimeoutError)",
                "",
                "Guard every call!",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=8.4,
            line_buff=0.068,
        )
        seg1_grp = VGroup(bad_404, net_err)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: AbortController ────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_abort_controller")
        ui["set_status"]("Manual Cancellation with AbortController", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(6, "#FFD166")
        ui["wait_until"](t0 + 6.6)

        abort_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Cancel Stale Requests Safely",
            [
                "const ctrl = new AbortController();",
                "fetch(url, { signal: ctrl.signal });",
                "",
                "// User navigates away or types a new query:",
                "ctrl.abort();   ==>  rejects with AbortError",
                "",
                "Stops wasted bandwidth & stale UI races!",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.5,
            line_buff=0.076,
        )
        self.play(FadeIn(abort_c, shift=UP * 0.12), run_time=0.55)
        move_hl(8, "#F78C6C")
        ui["set_mode_vars"]("AbortController", "#FFD166", "ctrl.abort() -> AbortError")
        ui["set_trace"]("Cancel previous searches to stop race conditions", "#FFD166")
        ui["wait_until"](end_t)

        # ── SEG 3: AbortSignal.timeout() ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_signal_timeout")
        ui["set_status"]("Automatic Deadlines: AbortSignal.timeout()", "#4ECDC4")
        self.play(FadeOut(abort_c), run_time=0.4)
        move_hl(12, "#4ECDC4")
        ui["wait_until"](t0 + 5.8)

        to_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Modern One-Liner: AbortSignal.timeout(ms)",
            [
                "await fetch(url, { signal: AbortSignal.timeout(3000) });",
                "Auto-cancels after 3s — no manual setTimeout needed!",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.4,
        )
        sep_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Clean Error Separation (Verified in Node v22)",
            [
                "Manual ctrl.abort()       ==>  e.name === 'AbortError'",
                "AbortSignal.timeout(ms)   ==>  e.name === 'TimeoutError'",
                "Retry timeouts; ignore user-triggered aborts!",
            ],
            "#F78C6C",
            title_size=10.5,
            body_size=8.4,
        )
        seg3_grp = VGroup(to_c, sep_c)
        self.play(FadeIn(seg3_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Signal Timeouts", "#4ECDC4", "AbortError vs TimeoutError")
        ui["set_trace"]("TimeoutError cleanly separates from AbortError", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 4: Safe Production Wrapper ────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_safe_wrapper")
        ui["set_status"]("Production Pattern: Safe Fetch Helper", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(15, "#C3E88D")
        ui["wait_until"](t0 + 3.6)

        wrap_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "4-Step Production Fetch Checklist",
            [
                "1. Pass signal: AbortSignal.timeout(ms)",
                "2. Check if (!res.ok) throw new Error(res.status)",
                "3. Parse body safely (await res.json())",
                "4. Branch on TimeoutError vs AbortError in catch",
                "",
                "Result: bounded latency & predictable recovery!",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.5,
            line_buff=0.078,
        )
        self.play(FadeIn(wrap_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Production Fetch", "#C3E88D", "bounded latency + safe catch")
        ui["set_trace"]("Every API call gets a deadline & clean error path", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Segment 4 Complete + Roadmap QR Card ───────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Segment 4 Complete • Next: DOM & Browser APIs", "#C3E88D")
        self.play(FadeOut(wrap_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_fetch_abort_timeouts_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Segment 4 Complete!", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Always check res.ok\n"
            "2. AbortController cancels\n"
            "3. Signal.timeout deadlines\n"
            "4. Handle Timeout vs Abort",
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

        ui["set_mode_vars"]("Segment 4 Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Segment 5 — DOM & Browser APIs!", "#C3E88D")
        ui["wait_until"](t0 + 15.2)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "18_js_fetch_abort_timeouts_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSFetchAbortTimeoutsEnglish().render()
