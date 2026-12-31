"""Full HD English JavaScript Tutorial (Segment 5, Ep 19): Event Bubbling, Capturing & Delegation.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/20_js_events_delegation_english/``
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
    "seg_01_intro_phases",
    "seg_02_target_vs_current",
    "seg_03_delegation",
    "seg_04_stop_vs_prevent",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_phases": [
        ("DOM Event Flow: Capturing, Target, and Bubbling!", 0.00, 7.85),
        ("1. Capturing flows down from window -> target.", 7.85, 14.40),
        ("2. Target fires on clicked node. 3. Bubbling climbs up!", 14.40, 23.928),
    ],
    "seg_02_target_vs_current": [
        ("Interview classic: e.target vs e.currentTarget!", 0.00, 6.68),
        ("e.target = exact inner element the user clicked.", 6.68, 12.15),
        ("e.currentTarget = element owning the listener.", 12.15, 21.984),
    ],
    "seg_03_delegation": [
        ("Don't add 100 listeners to 100 list items!", 0.00, 6.90),
        ("Attach 1 listener on parent + e.target.closest('button').", 6.90, 15.05),
        ("Delegation saves memory & handles future dynamic items!", 15.05, 23.952),
    ],
    "seg_04_stop_vs_prevent": [
        ("preventDefault() cancels built-in browser action (reload/jump).", 0.00, 11.90),
        ("stopPropagation() halts bubbling — use carefully!", 11.90, 22.320),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: capture/bubble, target vs current, delegate!", 0.00, 15.65),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Storage!", 15.65, 30.936),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Capture -> Target -> Bubble", "#82AAFF"),
    ("list.addEventListener('click', (e) => {", "#C3E88D"),
    ("  // e.target = clicked inner node", "#FFD166"),
    ("  // e.currentTarget = list (listener)", "#4ECDC4"),
    ("  const btn = e.target.closest('button');", "#4ECDC4"),
    ("  if (!btn) return;", "#EAEAF2"),
    ("  handle(btn.dataset.id);", "#C3E88D"),
    ("});  // 1 listener handles ALL items!", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Capture phase opt-in", "#82AAFF"),
    ("el.addEventListener('click', fn, true);", "#8892B0"),
    ("", "#EAEAF2"),
    ("// 3. preventDefault vs stopPropagation", "#82AAFF"),
    ("form.onsubmit = e => e.preventDefault();", "#FFD166"),
    ("// cancels browser reload/navigation", "#8892B0"),
    ("// e.stopPropagation() halts bubbling!", "#FF6B6B"),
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


def make_phase_pill(num: str, label: str, sub: str, accent: str) -> VGroup:
    bg = RoundedRectangle(
        width=1.90,
        height=1.22,
        corner_radius=0.10,
        fill_color="#0D1528",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.8,
    ).set_z_index(10)
    n = Text(num, font="Consolas", font_size=11.0, color=accent, weight=BOLD).move_to(
        bg.get_center() + UP * 0.30
    ).set_z_index(11)
    t = Text(label, font="Consolas", font_size=9.2, color="#EAEAF2", weight=BOLD).move_to(
        bg.get_center() - UP * 0.02
    ).set_z_index(11)
    s = Text(sub, font="Consolas", font_size=7.2, color="#9EB2D6").move_to(
        bg.get_center() + DOWN * 0.34
    ).set_z_index(11)
    return VGroup(bg, n, t, s)


class JSEventsDelegationEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "20_js_events_delegation_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Events & Delegation",
            "Segment 5 • Capture, Target, Bubble & Delegation",
            "VS Code • event_delegation.js",
            "Browser Event Flow & Propagation Control",
            "Mode: 3-Phase Event Flow",
            "capture -> target -> bubble",
            "Every DOM event travels down, fires, and bubbles up!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=7.4,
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

        # ── SEG 1: 3-Phase Event Flow ─────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_phases")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 7.6)

        p1 = make_phase_pill("1. DOWN", "CAPTURING", "window -> target", "#4ECDC4")
        p2 = make_phase_pill("2. HIT", "TARGET", "clicked element", "#FFD166")
        p3 = make_phase_pill("3. UP", "BUBBLING", "target -> window", "#C3E88D")
        phases_row = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.18).move_to(
            np.array([RIGHT_X, 1.18, 0.0])
        )
        note_c = make_info_card(
            np.array([RIGHT_X, -0.06, 0.0]),
            6.08,
            0.96,
            "Default Listener Phase",
            [
                "addEventListener('click', fn) listens during BUBBLING!",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.4,
        )
        seg1_grp = VGroup(phases_row, note_c)
        self.play(FadeIn(phases_row, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 14.0)
        self.play(FadeIn(note_c, shift=UP * 0.10), run_time=0.45)
        ui["wait_until"](end_t)

        # ── SEG 2: e.target vs e.currentTarget ────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_target_vs_current")
        ui["set_status"]("Interview Classic: e.target vs e.currentTarget", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(2, "#FFD166")
        ui["wait_until"](t0 + 6.5)

        t_card = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "e.target — The Clicked Element",
            [
                "The exact deepest element the user clicked!",
                "Example: an <svg> icon inside a <button>!",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.6,
        )
        c_card = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "e.currentTarget — The Listener Owner",
            [
                "The element where addEventListener() was attached.",
                "In delegation on <ul>:  currentTarget === <ul>",
                "while e.target is the clicked inner <button>!",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.4,
        )
        seg2_grp = VGroup(t_card, c_card)
        self.play(FadeIn(t_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 12.0)
        move_hl(3, "#4ECDC4")
        self.play(FadeIn(c_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("target vs currentTarget", "#FFD166", "clicked node vs listener owner")
        ui["set_trace"]("Use e.target.closest() to handle nested icons", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 3: Event Delegation ───────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_delegation")
        ui["set_status"]("Event Delegation — 1 Listener for All Items", "#C3E88D")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(4, "#4ECDC4")
        ui["wait_until"](t0 + 6.8)

        del_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "1 Parent Listener Replaces 100 Listeners!",
            [
                "list.addEventListener('click', (e) => {",
                "  const btn = e.target.closest('button');",
                "  if (!btn) return;",
                "  handle(btn.dataset.id);",
                "});",
                "",
                "Lower memory + works for FUTURE items too!",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.4,
            line_buff=0.072,
        )
        self.play(FadeIn(del_c, shift=UP * 0.12), run_time=0.55)
        move_hl(7, "#C3E88D")
        ui["set_mode_vars"]("Event Delegation", "#C3E88D", "100 listeners -> 1 parent")
        ui["set_trace"]("Delegation automatically handles new DOM items!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: preventDefault() vs stopPropagation() ──────────────────
        t0, end_t = ui["start_voice"]("seg_04_stop_vs_prevent")
        ui["set_status"]("preventDefault() vs stopPropagation()", "#FF6B6B")
        self.play(FadeOut(del_c), run_time=0.4)
        move_hl(13, "#FFD166")
        ui["wait_until"](t0 + 4.7)

        pd_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "e.preventDefault() — Cancel Browser Action",
            [
                "Stops built-in default (form reload, link jump).",
                "Does NOT stop the event from bubbling upward!",
            ],
            "#FFD166",
            title_size=10.6,
            body_size=8.5,
        )
        self.play(FadeIn(pd_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 11.8)

        move_hl(15, "#FF6B6B")
        sp_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "e.stopPropagation() — Halt Bubbling!",
            [
                "Stops the event climbing higher up the DOM tree.",
                "Use sparingly — can silently break analytics,",
                "dropdown close handlers & global delegation!",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.5,
        )
        self.play(FadeIn(sp_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Propagation Control", "#FF6B6B", "prevent != stopPropagation")
        ui["set_trace"]("stopPropagation() can break global listeners!", "#FF6B6B")
        seg4_grp = VGroup(pd_c, sp_c)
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
        qr_path = root_dir / "assets" / "qr_js_events_delegation_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Events", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Capture -> Target -> Bubble\n"
            "2. target vs currentTarget\n"
            "3. Delegate via .closest()\n"
            "4. prevent != stopPropagation",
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

        ui["set_mode_vars"]("DOM Events Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: localStorage, sessionStorage & Cookies!", "#C3E88D")
        ui["wait_until"](t0 + 15.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "20_js_events_delegation_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSEventsDelegationEnglish().render()
