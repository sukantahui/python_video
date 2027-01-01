"""Full HD English JavaScript Tutorial (Segment 5 Finale, Ep 21): ES Modules, Tree-Shaking & Dynamic import().

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/22_js_es_modules_treeshaking_english/``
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
    "seg_01_intro_esm",
    "seg_02_named_vs_default",
    "seg_03_live_bindings_treeshaking",
    "seg_04_dynamic_import",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_esm": [
        ("Segment 5 Finale! ES Modules, Tree-Shaking & import().", 0.00, 9.22),
        ("ESM import/export are STATIC before execution starts.", 9.22, 18.80),
        ("Enables faster tooling, clean graphs & smaller bundles!", 18.80, 26.400),
    ],
    "seg_02_named_vs_default": [
        ("Named exports: many per file, exact names, safe refactors.", 0.00, 12.43),
        ("Default export: 1 per file, callers can rename freely.", 12.43, 24.000),
    ],
    "seg_03_live_bindings_treeshaking": [
        ("ESM exports are READ-ONLY live bindings (not copies)!", 0.00, 15.40),
        ("Static imports let bundlers delete unused code (tree-shaking)!", 15.40, 23.760),
    ],
    "seg_04_dynamic_import": [
        ("Dynamic import('./chart') returns a Promise on demand!", 0.00, 13.03),
        ("Code splitting slashes initial load time for heavy features.", 13.03, 20.160),
    ],
    "seg_05_summary_qr": [
        ("Segment 5 Complete! Named exports, live bindings & import().", 0.00, 16.57),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Classes!", 16.57, 32.688),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Static Named Exports (math.js)", "#82AAFF"),
    ("export let count = 0;", "#C3E88D"),
    ("export function inc() { count++; }", "#C3E88D"),
    ("export function unused() { /* ... */ }", "#8892B0"),
    ("", "#EAEAF2"),
    ("// 2. Live Binding Import (app.js)", "#82AAFF"),
    ("import { count, inc } from './math.js';", "#4ECDC4"),
    ("inc();  // count is NOW 1 (live!)", "#4ECDC4"),
    ("// count = 5;  -> TypeError (read-only)", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 3. Default Export (1 per file)", "#82AAFF"),
    ("export default class App {}", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 4. Dynamic import() (Code Split)", "#82AAFF"),
    ("btn.onclick = async () => {", "#4ECDC4"),
    ("  const { draw } = await import('./chart');", "#C3E88D"),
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


class JSESModulesTreeShakingEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "22_js_es_modules_treeshaking_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: ES Modules & Tree-Shaking",
            "Segment 5 Finale • Live Bindings & Dynamic import()",
            "VS Code • es_modules.js",
            "Static Dependency Graphs & Code Splitting",
            "Mode: ESM vs CommonJS",
            "import/export = static analysis",
            "Static ES Modules unlock dead-code tree-shaking!",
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

        # ── SEG 1: ESM vs CommonJS ────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_esm")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 9.0)

        cjs_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "CommonJS (require)",
            [
                "Dynamic at runtime",
                "Can sit inside if()",
                "",
                "Copied values",
                "Harder to tree-shake",
                "",
                "Legacy Node format",
            ],
            "#F78C6C",
            title_size=10.4,
            body_size=8.4,
            line_buff=0.072,
        )
        esm_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "ES Modules (import)",
            [
                "Static parse-time!",
                "Analyzed before run",
                "",
                "Live read-only refs",
                "Full tree-shaking!",
                "",
                "Web + Node standard",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=8.4,
            line_buff=0.072,
        )
        seg1_grp = VGroup(cjs_c, esm_c)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Named vs Default Exports ───────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_named_vs_default")
        ui["set_status"]("Named Exports vs Default Export", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(2, "#C3E88D")
        ui["wait_until"](t0 + 3.4)

        named_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Named Exports — Preferred for Teams",
            [
                "Many per file:  export { count, inc };",
                "Exact names enforced -> safe refactors & grep!",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.5,
        )
        self.play(FadeIn(named_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 12.2)

        move_hl(11, "#FFD166")
        def_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Default Export — 1 Per File",
            [
                "export default class App {}",
                "Callers can rename freely:  import MyApp from ...",
                "Use sparingly for single-purpose module entrypoints.",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.4,
        )
        seg2_grp = VGroup(named_c, def_c)
        self.play(FadeIn(def_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Named vs Default", "#FFD166", "prefer named exports for teams")
        ui["set_trace"]("Named exports keep imports consistent & searchable", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Live Bindings & Tree-Shaking ───────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_live_bindings_treeshaking")
        ui["set_status"]("Live Read-Only Bindings & Tree-Shaking", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(7, "#4ECDC4")
        ui["wait_until"](t0 + 3.5)

        live_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Read-Only Live Bindings (NOT Copied Values!)",
            [
                "inc() updates count -> importer sees 1 instantly!",
                "Reassigning count = 5 in importer -> TypeError!",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.5,
        )
        self.play(FadeIn(live_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 15.2)

        move_hl(3, "#8892B0")
        shake_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Tree-Shaking — Automatic Dead-Code Removal",
            [
                "unused() is NEVER imported anywhere in the graph.",
                "Bundlers (Vite/Rollup/esbuild) drop it safely!",
                "Result: dramatically smaller production JS bundles!",
            ],
            "#C3E88D",
            title_size=10.5,
            body_size=8.4,
        )
        seg3_grp = VGroup(live_c, shake_c)
        self.play(FadeIn(shake_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Bindings & Shaking", "#4ECDC4", "live read-only | drop unused")
        ui["set_trace"]("Static ESM lets bundlers strip dead exports!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Dynamic import() Code Splitting ────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_dynamic_import")
        ui["set_status"]("Lazy Loading with Dynamic import()", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(15, "#C3E88D")
        ui["wait_until"](t0 + 6.0)

        dyn_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Load Heavy Features ONLY on Demand",
            [
                "btn.onclick = async () => {",
                "  const { draw } = await import('./chart.js');",
                "  draw(data);",
                "};",
                "",
                "Returns a Promise -> splits heavy chunks (charts, PDF)",
                "out of the initial bundle for faster page loads!",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.3,
            line_buff=0.072,
        )
        self.play(FadeIn(dyn_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Dynamic import()", "#C3E88D", "on-demand route code splitting")
        ui["set_trace"]("Dynamic import() slashes initial bundle size!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Segment 5 Complete + Roadmap QR Card ───────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Segment 5 Complete • Next: Prototypes & Classes", "#C3E88D")
        self.play(FadeOut(dyn_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_es_modules_treeshaking_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Segment 5 Complete!", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Named exports = tree-shake\n"
            "2. Exports are live bindings\n"
            "3. Lazy-load via import()\n"
            "4. DOM + Events + Storage done",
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

        ui["set_mode_vars"]("Segment 5 Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Segment 6 — Prototypes, Classes & OOP!", "#C3E88D")
        ui["wait_until"](t0 + 16.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "22_js_es_modules_treeshaking_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSESModulesTreeShakingEnglish().render()
