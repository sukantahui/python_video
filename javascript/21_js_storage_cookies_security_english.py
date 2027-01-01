"""Full HD English JavaScript Tutorial (Segment 5, Ep 20): Storage APIs, Cookies & Security.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/21_js_storage_cookies_security_english/``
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
    "seg_01_intro_storage",
    "seg_02_strings_json",
    "seg_03_cookies_attributes",
    "seg_04_security_tokens",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_storage": [
        ("Compare localStorage, sessionStorage & HTTP Cookies!", 0.00, 8.95),
        ("Web Storage: ~5 MB strings per origin.", 8.95, 15.55),
        ("localStorage persists; sessionStorage clears on tab close!", 15.55, 25.320),
    ],
    "seg_02_strings_json": [
        ("Gotcha: Web Storage saves strings only ('[object Object]')!", 0.00, 11.15),
        ("Use JSON.stringify() to write & JSON.parse() inside try/catch!", 11.15, 22.704),
    ],
    "seg_03_cookies_attributes": [
        ("Cookies (~4 KB) travel automatically with HTTP requests.", 0.00, 11.68),
        ("Lock them down: HttpOnly, Secure & SameSite flags!", 11.68, 25.656),
    ],
    "seg_04_security_tokens": [
        ("Security: NEVER store auth tokens in localStorage (XSS risk)!", 0.00, 13.60),
        ("Use HttpOnly Secure cookies; keep localStorage for UI prefs.", 13.60, 23.976),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: JSON serialize, UI prefs local, tokens in cookies.", 0.00, 14.95),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: ES Modules", 14.95, 31.056),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. localStorage (string-only!)", "#82AAFF"),
    ("const u = { theme: 'dark' };", "#EAEAF2"),
    ("localStorage.setItem('u', u); // bad!", "#FF6B6B"),
    ("// Saved as '[object Object]'!", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 2. Proper JSON Serialization", "#82AAFF"),
    ("localStorage.setItem('u',", "#C3E88D"),
    ("  JSON.stringify(u));", "#C3E88D"),
    ("const saved = JSON.parse(", "#4ECDC4"),
    ("  localStorage.getItem('u') || '{}');", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 3. sessionStorage (tab-scoped)", "#82AAFF"),
    ("sessionStorage.setItem('draft', 'hi');", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 4. Secure Auth Cookie Flags", "#82AAFF"),
    ("// Set-Cookie: sid=x; HttpOnly; Secure", "#C3E88D"),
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


def make_storage_col(title: str, lines: list[str], accent: str) -> VGroup:
    bg = RoundedRectangle(
        width=1.92,
        height=2.34,
        corner_radius=0.09,
        fill_color="#0D1528",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.6,
    ).set_z_index(10)
    hdr = Text(title, font="Consolas", font_size=8.6, color=accent, weight=BOLD).move_to(
        bg.get_center() + UP * 0.86
    ).set_z_index(11)
    body = Text(
        "\n".join(lines),
        font="Consolas",
        font_size=7.6,
        color="#EAEAF2",
        line_spacing=1.55,
    ).move_to(bg.get_center() - UP * 0.14).set_z_index(11)
    return VGroup(bg, hdr, body)


class JSStorageCookiesSecurityEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "21_js_storage_cookies_security_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Storage & Cookies",
            "Segment 5 • localStorage, sessionStorage & Security",
            "VS Code • storage_security.js",
            "Capacity, Lifetime & Auth Token Safety",
            "Mode: Storage Comparison",
            "localStorage | sessionStorage | Cookie",
            "Choose the right storage for lifetime & security!",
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

        # ── SEG 1: 3-Column Storage Matrix ────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_storage")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 4.4)

        c1 = make_storage_col("localStorage", ["Size: ~5 MB", "Persists forever", "Scope: origin", "Sent w/ HTTP: No", "Best: UI prefs"], "#4ECDC4")
        c2 = make_storage_col("sessionStorage", ["Size: ~5 MB", "Until tab closes", "Scope: 1 tab", "Sent w/ HTTP: No", "Best: tab drafts"], "#FFD166")
        c3 = make_storage_col("HTTP Cookies", ["Size: ~4 KB", "Expires/Max-Age", "Scope: domain", "Sent w/ HTTP: Yes", "Best: Auth sid"], "#C3E88D")
        matrix = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.16).move_to(np.array([RIGHT_X, 0.72, 0.0]))
        self.play(FadeIn(matrix, shift=UP * 0.12), FadeIn(line_hl), run_time=0.6)
        ui["wait_until"](end_t)

        # ── SEG 2: Strings Only & JSON Serialization ──────────────────────
        t0, end_t = ui["start_voice"]("seg_02_strings_json")
        ui["set_status"]("Gotcha: Web Storage Stores Strings ONLY", "#FFD166")
        self.play(FadeOut(matrix), run_time=0.4)
        move_hl(2, "#FF6B6B")
        ui["wait_until"](t0 + 6.1)

        bad_js = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Bug: Storing an Object Directly",
            [
                "localStorage.setItem('u', { theme: 'dark' });",
                "Saved value  ==>  '[object Object]'  (data lost!)",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(bad_js, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 12.6)

        move_hl(7, "#C3E88D")
        good_js = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Fix: JSON.stringify() + try/catch JSON.parse()",
            [
                "Write:  localStorage.setItem('u', JSON.stringify(u));",
                "Read:   try { JSON.parse(raw); } catch { /* safe */ }",
                "Protects against corrupted/missing JSON strings!",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=8.4,
        )
        self.play(FadeIn(good_js, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("JSON Serialization", "#C3E88D", "stringify on write | parse on read")
        ui["set_trace"]("Always wrap JSON.parse() in try/catch!", "#C3E88D")
        seg2_grp = VGroup(bad_js, good_js)
        ui["wait_until"](end_t)

        # ── SEG 3: Cookie Security Flags ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_cookies_attributes")
        ui["set_status"]("HTTP Cookie Security Flags (Session Defense)", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(15, "#C3E88D")
        ui["wait_until"](t0 + 8.3)

        cook_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "3 Essential Cookie Security Flags",
            [
                "1. HttpOnly  -->  blocks JavaScript document.cookie",
                "                  (stops XSS from stealing sessions!)",
                "2. Secure    -->  sent over HTTPS connections ONLY",
                "3. SameSite  -->  Lax/Strict blocks CSRF attacks",
                "",
                "Set-Cookie: sid=xyz; HttpOnly; Secure; SameSite=Lax",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.2,
            line_buff=0.072,
        )
        self.play(FadeIn(cook_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Cookie Security", "#4ECDC4", "HttpOnly | Secure | SameSite")
        ui["set_trace"]("Combine all 3 flags for auth session cookies!", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 4: Auth Token XSS Rule ────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_security_tokens")
        ui["set_status"]("Security Rule: NEVER Tokens in localStorage", "#FF6B6B")
        self.play(FadeOut(cook_c), run_time=0.4)
        move_hl(2, "#FF6B6B")
        ui["wait_until"](t0 + 6.4)

        sec_bad = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Risk: Auth JWT / Token in localStorage",
            [
                "Any XSS bug can execute localStorage.getItem('token')",
                "and silently exfiltrate user session credentials!",
            ],
            "#FF6B6B",
            title_size=10.6,
            body_size=8.4,
        )
        sec_good = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Best Practice: Separation of Concerns",
            [
                "Secrets / Sessions  ==>  HttpOnly + Secure Cookie",
                "Theme / Lang Prefs  ==>  localStorage (harmless!)",
                "Unsaved Form Draft  ==>  sessionStorage (1 tab!)",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.5,
        )
        seg4_grp = VGroup(sec_bad, sec_good)
        self.play(FadeIn(seg4_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Token Safety", "#FF6B6B", "Secrets in HttpOnly cookies!")
        ui["set_trace"]("Never store sensitive auth tokens in localStorage", "#FF6B6B")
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
        qr_path = root_dir / "assets" / "qr_js_storage_cookies_security_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Storage", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. JSON serialize objects\n"
            "2. localStorage = UI prefs\n"
            "3. sessionStorage = 1 tab\n"
            "4. HttpOnly cookies = auth",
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

        ui["set_mode_vars"]("Storage APIs Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: ES Modules, Tree-Shaking & Dynamic Import!", "#C3E88D")
        ui["wait_until"](t0 + 14.8)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "21_js_storage_cookies_security_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSStorageCookiesSecurityEnglish().render()
