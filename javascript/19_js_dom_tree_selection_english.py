"""Full HD English JavaScript Tutorial (Segment 5, Ep 18): DOM Tree, Selection & DocumentFragment.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/19_js_dom_tree_selection_english/``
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
    "seg_01_intro_dom_tree",
    "seg_02_static_vs_live",
    "seg_03_textcontent_xss",
    "seg_04_document_fragment",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_dom_tree": [
        ("Segment 5: DOM Manipulation & Browser APIs!", 0.00, 4.85),
        ("HTML parses into a live tree of JS objects called the DOM.", 4.85, 12.83),
        ("Tags become Element nodes; text becomes Text nodes.", 12.83, 23.352),
    ],
    "seg_02_static_vs_live": [
        ("querySelectorAll() returns a STATIC NodeList snapshot.", 0.00, 13.78),
        ("getElementsByClassName() returns a LIVE HTMLCollection!", 13.78, 22.33),
        ("Live collections mutate mid-loop (infinite loop hazard).", 22.33, 26.136),
    ],
    "seg_03_textcontent_xss": [
        ("Security rule: NEVER pass user input to innerHTML!", 0.00, 7.03),
        ("innerHTML parses tags & scripts -> XSS attack vector!", 7.03, 14.48),
        ("Use textContent — safe pure text & faster (no HTML parser).", 14.48, 23.496),
    ],
    "seg_04_document_fragment": [
        ("Appending 100 nodes inside a loop causes repeated layout work.", 0.00, 9.98),
        ("Build off-screen in DocumentFragment, then append ONCE!", 9.98, 19.392),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: querySelectorAll, textContent, DocumentFragment.", 0.00, 13.83),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Events!", 13.83, 28.920),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Static vs Live Collections", "#82AAFF"),
    ("const s = document.querySelectorAll('li');", "#C3E88D"),
    ("// NodeList (STATIC snapshot!)", "#C3E88D"),
    ("const l = document.getElementsByClassName('x');", "#FF6B6B"),
    ("// HTMLCollection (LIVE — auto mutates!)", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 2. XSS Trap: innerHTML vs textContent", "#82AAFF"),
    ("el.innerHTML = userInput;    // XSS!", "#FF6B6B"),
    ("el.textContent = userInput;  // SAFE!", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 3. Batch with DocumentFragment", "#82AAFF"),
    ("const frag = document.createDocumentFragment();", "#4ECDC4"),
    ("for (let i = 0; i < 100; i++) {", "#EAEAF2"),
    ("  const li = document.createElement('li');", "#EAEAF2"),
    ("  li.textContent = i; frag.append(li);", "#4ECDC4"),
    ("} list.append(frag);  // 1 DOM insert!", "#C3E88D"),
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


def make_dom_node(label: str, pos: np.ndarray, accent: str, w: float = 1.32) -> VGroup:
    bg = RoundedRectangle(
        width=w, height=0.33, corner_radius=0.07, fill_color="#14223E", fill_opacity=0.98, stroke_color=accent, stroke_width=1.5
    ).move_to(pos).set_z_index(11)
    t = Text(label, font="Consolas", font_size=8.0, color=accent, weight=BOLD).move_to(pos).set_z_index(12)
    return VGroup(bg, t)


class JSDOMTreeSelectionEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "19_js_dom_tree_selection_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: DOM Tree & Batch Updates",
            "Segment 5 • Static vs Live, XSS & DocumentFragment",
            "VS Code • dom_selection.js",
            "Live DOM Tree, Security & Performance",
            "Mode: DOM Tree Structure",
            "document -> html -> body -> nodes",
            "JS updates the page through the live DOM object tree",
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

        # ── SEG 1: Visual DOM Tree ────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_dom_tree")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 4.7)

        tree_bg = RoundedRectangle(
            width=6.08, height=2.42, corner_radius=0.10, fill_color="#0D1528", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.6
        ).move_to(np.array([RIGHT_X, 0.72, 0.0])).set_z_index(10)
        tree_hdr = Text("Document Object Model (DOM Tree)", font="Consolas", font_size=10.6, color="#4ECDC4", weight=BOLD).move_to(
            np.array([RIGHT_X, 1.67, 0.0])
        ).set_z_index(11)

        n_doc = make_dom_node("document", np.array([RIGHT_X, 1.24, 0.0]), "#FFD166", 1.48)
        n_html = make_dom_node("<html>", np.array([RIGHT_X, 0.74, 0.0]), "#4ECDC4", 1.32)
        n_ul = make_dom_node("<ul>", np.array([RIGHT_X - 1.25, 0.24, 0.0]), "#C3E88D", 1.22)
        n_p = make_dom_node("<p>", np.array([RIGHT_X + 1.25, 0.24, 0.0]), "#C3E88D", 1.22)
        n_li1 = make_dom_node("<li> item", np.array([RIGHT_X - 1.25, -0.24, 0.0]), "#F78C6C", 1.22)
        n_txt = make_dom_node("#text", np.array([RIGHT_X + 1.25, -0.24, 0.0]), "#82AAFF", 1.22)

        edges = VGroup(
            Line(n_doc.get_bottom(), n_html.get_top(), stroke_color="#5B7399", stroke_width=1.5),
            Line(n_html.get_bottom(), n_ul.get_top(), stroke_color="#5B7399", stroke_width=1.5),
            Line(n_html.get_bottom(), n_p.get_top(), stroke_color="#5B7399", stroke_width=1.5),
            Line(n_ul.get_bottom(), n_li1.get_top(), stroke_color="#5B7399", stroke_width=1.5),
            Line(n_p.get_bottom(), n_txt.get_top(), stroke_color="#5B7399", stroke_width=1.5),
        ).set_z_index(10)

        seg1_grp = VGroup(tree_bg, tree_hdr, edges, n_doc, n_html, n_ul, n_p, n_li1, n_txt)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.6)
        ui["wait_until"](end_t)

        # ── SEG 2: Static NodeList vs Live HTMLCollection ─────────────────
        t0, end_t = ui["start_voice"]("seg_02_static_vs_live")
        ui["set_status"]("Trap #1: Static NodeList vs Live HTMLCollection", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(1, "#C3E88D")
        ui["wait_until"](t0 + 6.5)

        stat_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "querySelectorAll('li') — STATIC NodeList",
            [
                "Snapshot taken at query time (supports .forEach()).",
                "Adding new <li> elements does NOT change its length!",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.5,
        )
        self.play(FadeIn(stat_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 13.6)

        move_hl(3, "#FF6B6B")
        live_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "getElementsByClassName('x') — LIVE HTMLCollection!",
            [
                "Auto-updates every time the DOM changes!",
                "Appending matching nodes inside a for-loop can",
                "cause an INFINITE loop & freeze the tab!",
            ],
            "#FF6B6B",
            title_size=10.3,
            body_size=8.5,
        )
        self.play(FadeIn(live_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Static vs Live", "#FFD166", "querySelectorAll = static snapshot")
        ui["set_trace"]("Prefer querySelectorAll() for predictable loops", "#C3E88D")
        seg2_grp = VGroup(stat_c, live_c)
        ui["wait_until"](end_t)

        # ── SEG 3: innerHTML XSS Trap vs textContent ──────────────────────
        t0, end_t = ui["start_voice"]("seg_03_textcontent_xss")
        ui["set_status"]("Security Rule: innerHTML XSS vs textContent", "#FF6B6B")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(7, "#FF6B6B")
        ui["wait_until"](t0 + 2.6)

        xss_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Danger: el.innerHTML = userInput",
            [
                "Parses untrusted HTML tags & inline script vectors!",
                "Opens Cross-Site Scripting (XSS) security holes!",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(xss_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 14.3)

        move_hl(8, "#C3E88D")
        safe_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Safe & Fast: el.textContent = userInput",
            [
                "Inserts pure plain text — NEVER executes scripts!",
                "Skips the HTML parser, so updates run faster too.",
                "Rule: default to textContent for all user data!",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(safe_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("XSS Protection", "#C3E88D", "Always prefer textContent!")
        ui["set_trace"]("Never pass untrusted input into innerHTML!", "#FF6B6B")
        seg3_grp = VGroup(xss_c, safe_c)
        ui["wait_until"](end_t)

        # ── SEG 4: DocumentFragment Batch Updates ─────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_document_fragment")
        ui["set_status"]("Performance: Batch Updates with DocumentFragment", "#4ECDC4")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(11, "#4ECDC4")
        ui["wait_until"](t0 + 4.0)

        frag_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Off-Screen Batching: DocumentFragment",
            [
                "BAD:   list.append(li) inside a 100-item loop",
                "       ==> 100 live DOM insertions & layout checks!",
                "",
                "GOOD:  const frag = document.createDocumentFragment();",
                "       frag.append(li) x 100  (off-screen, cheap!)",
                "       list.append(frag);     (1 SINGLE DOM insert!)",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.2,
            line_buff=0.076,
        )
        self.play(FadeIn(frag_c, shift=UP * 0.12), run_time=0.55)
        move_hl(15, "#C3E88D")
        ui["set_mode_vars"]("Batch DOM Updates", "#4ECDC4", "100 inserts -> 1 fragment append")
        ui["set_trace"]("DocumentFragment triggers just 1 DOM insertion!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(frag_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_dom_tree_selection_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: DOM APIs", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. querySelectorAll = static\n"
            "2. textContent stops XSS\n"
            "3. Batch w/ DocumentFragment\n"
            "4. Minimize live DOM writes",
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

        ui["set_mode_vars"]("DOM Tree Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Event Bubbling, Capturing & Delegation!", "#C3E88D")
        ui["wait_until"](t0 + 13.6)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "19_js_dom_tree_selection_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSDOMTreeSelectionEnglish().render()
