"""HD/4K English JavaScript Tutorial (Segment 2, Ep 7): Execution Context, Lexical Scope & Closures.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/08_js_scope_closures_english/``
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
    "seg_01_intro_exec_ctx",
    "seg_02_scope_chain",
    "seg_03_closure_counter",
    "seg_04_factory_pattern",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_exec_ctx": [
        ("Welcome back! Today: Execution Context, Lexical Scope & Closures.", 0.00, 13.49),
        ("Every call creates an Execution Context with locals & outer link.", 13.49, 25.25),
        ("Lexical = determined by WHERE code is written, not where called!", 25.25, 31.392),
    ],
    "seg_02_scope_chain": [
        ("Variable lookup walks OUTWARD along the Scope Chain.", 0.00, 6.28),
        ("Current block -> enclosing function -> Global environment.", 6.28, 17.52),
        ("demoScope(): inner = 'Local', outer = 'Global' (1 level up!).", 17.52, 27.096),
    ],
    "seg_03_closure_counter": [
        ("Closure: inner fn remembers outer vars AFTER outer returns!", 0.00, 10.51),
        ("c1() returns 1, 2, 3 — count stays privately alive inside c1!", 10.51, 27.12),
        ("c2() gets its own separate closure -> starts fresh at 1.", 27.12, 33.456),
    ],
    "seg_04_factory_pattern": [
        ("Closures power function factories & private encapsulated state.", 0.00, 6.41),
        ("makeMultiplier(3) -> triple(7)=21 | makeMultiplier(5) -> quint(4)=20.", 6.41, 24.38),
        ("Nobody outside can tamper with count or factor directly!", 24.38, 29.256),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: lexical scope, outward chain, private closure state.", 0.00, 16.64),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: HOFs.", 16.64, 29.952),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Lexical Scope & Scope Chain", "#82AAFF"),
    ("const outer = 'Global';", "#C3E88D"),
    ("function demoScope() {", "#C792EA"),
    ("  const inner = 'Local';", "#EAEAF2"),
    ("  return `${outer} + ${inner}`;", "#4ECDC4"),
    ("} // 'Global + Local'", "#82AAFF"),
    ("", "#EAEAF2"),
    ("// 2. Closure Counter (Private State)", "#82AAFF"),
    ("function makeCounter() {", "#C792EA"),
    ("  let count = 0;            // enclosed!", "#FFD166"),
    ("  return () => ++count;", "#C3E88D"),
    ("}", "#C792EA"),
    ("const c1 = makeCounter();   // 1, 2, 3", "#4ECDC4"),
    ("const c2 = makeCounter();   // 1 (separate!)", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 3. Closure Function Factory", "#82AAFF"),
    ("function makeMultiplier(factor) {", "#C792EA"),
    ("  return num => num * factor;", "#F78C6C"),
    ("}", "#C792EA"),
    ("const triple = makeMultiplier(3); // 7 -> 21", "#C3E88D"),
    ("const quint  = makeMultiplier(5); // 4 -> 20", "#C3E88D"),
]


def make_info_card(
    center: np.ndarray,
    width: float,
    height: float,
    title: str,
    lines: list[str],
    accent: str,
    title_size: float = 12.6,
    body_size: float = 9.8,
    line_buff: float = 0.082,
) -> VGroup:
    """Build a dark rounded card preserving blank-line spacing and leading indentation."""
    bg = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.1,
        fill_color="#0F182D",
        fill_opacity=0.96,
        stroke_color=accent,
        stroke_width=1.8,
    ).move_to(center)
    hdr = Text(title, font="Consolas", font_size=title_size, color=accent, weight=BOLD)
    hdr.move_to(np.array([center[0], bg.get_top()[1] - 0.24, 0.0]))
    line_mobs = []
    indent_unit = body_size * 0.0085
    indents = []
    for ln in lines:
        if ln.strip() == "":
            line_mobs.append(Rectangle(width=0.1, height=0.12, fill_opacity=0.0, stroke_opacity=0.0))
            indents.append(0)
        else:
            spaces = len(ln) - len(ln.lstrip(" "))
            line_mobs.append(Text(ln.lstrip(" "), font="Consolas", font_size=body_size, color="#DCE6F7"))
            indents.append(spaces)
    body = VGroup(*line_mobs).arrange(DOWN, buff=line_buff, aligned_edge=LEFT)
    for mob, sp in zip(line_mobs, indents):
        if sp > 0:
            mob.shift(RIGHT * (sp * indent_unit))
    body.move_to(np.array([center[0], bg.get_center()[1] - 0.14, 0.0]))
    return VGroup(bg, hdr, body)


class JSScopeClosuresEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 2, Ep 7): Scope & Closures."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "08_js_scope_closures_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Scope & Closures",
            "Segment 2 • Execution Context, Lexical Scope & Closures",
            "VS Code • scope_closures_demo.js",
            "Lexical Environments & Private State",
            "Mode: Execution Context",
            "Locals + params + outer link",
            "Lexical scope follows where code is written",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.94,
            row_step=0.198,
            font_size=8.0,
            left_pad=2.92,
            show_line_numbers=True,
        )
        line_hl = RoundedRectangle(
            width=5.94,
            height=0.20,
            corner_radius=0.04,
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
            target = RoundedRectangle(
                width=5.94,
                height=0.20,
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

        # ── SEG 1: Execution Context & Lexical Environment ────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_exec_ctx")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 13.2)

        ec_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "What Lives Inside an Execution Context",
            [
                "1. Local Environment Record  (let, const, var, fn)",
                "2. Function Arguments        (parameters)",
                "3. Outer Lexical Reference   (enclosing scope link)",
                "",
                "LEXICAL  =  decided where code is WRITTEN",
                "            (NOT where the function is called!)",
            ],
            "#7CE0F7",
            title_size=11.6,
            body_size=9.1,
            line_buff=0.080,
        )
        self.play(FadeIn(ec_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_trace"]("Each call builds a fresh Execution Context", "#7CE0F7")
        ui["wait_until"](end_t)

        # ── SEG 2: Scope Chain Lookup ─────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_scope_chain")
        ui["set_status"]("Scope Chain — Outward Variable Lookup", "#4ECDC4")
        self.play(FadeOut(ec_card), run_time=0.4)
        move_hl(4, "#4ECDC4")
        ui["wait_until"](t0 + 6.0)

        chain_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Lookup Path: Inner -> Outer -> Global",
            [
                "Step 1: Block Scope     (if / for / { })",
                "          |",
                "Step 2: Function Scope  (inner = 'Local')",
                "          |",
                "Step 3: Global Scope    (outer = 'Global')",
                "",
                "demoScope()  ==>  'Global + Local'",
            ],
            "#4ECDC4",
            title_size=11.6,
            body_size=9.2,
            line_buff=0.072,
        )
        self.play(FadeIn(chain_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Scope Chain Lookup Order", "#4ECDC4", "inner -> outer -> Global")
        ui["set_trace"]("Lookup walks outward until found or Error", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 3: Closure Counter (Private State) ────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_closure_counter")
        ui["set_status"]("Closures — Independent Private State per Call", "#FFD166")
        self.play(FadeOut(chain_card), run_time=0.4)
        move_hl(9, "#FFD166")
        ui["wait_until"](t0 + 10.3)

        c1_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Closure c1",
            [
                "Private [count]:",
                "",
                "c1()  ==>  1",
                "c1()  ==>  2",
                "c1()  ==>  3",
                "",
                "count stays alive!",
            ],
            "#FFD166",
            title_size=11.4,
            body_size=9.0,
            line_buff=0.074,
        )
        self.play(FadeIn(c1_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("c1 keeps its own count alive: 1 -> 2 -> 3", "#FFD166")
        ui["wait_until"](t0 + 26.8)

        move_hl(13, "#4ECDC4")
        c2_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Closure c2 (Separate!)",
            [
                "Own fresh [count]:",
                "",
                "c2()  ==>  1",
                "",
                "Does NOT share",
                "state with c1!",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=9.0,
            line_buff=0.074,
        )
        self.play(FadeIn(c2_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Independent Closure Boxes", "#FFD166", "c1=[3]  |  c2=[1] (isolated)")
        ui["set_trace"]("Each makeCounter() call creates a new closure", "#4ECDC4")
        seg3_grp = VGroup(c1_card, c2_card)
        ui["wait_until"](end_t)

        # ── SEG 4: Closure Function Factory ───────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_factory_pattern")
        ui["set_status"]("Real-World Pattern: Closure Function Factories", "#F78C6C")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(17, "#F78C6C")
        ui["wait_until"](t0 + 6.2)

        fac_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "const makeMultiplier = factor => num => num * factor",
            [
                "const triple = makeMultiplier(3);   // factor = 3",
                "const quint  = makeMultiplier(5);   // factor = 5",
            ],
            "#F78C6C",
            title_size=10.6,
            body_size=9.1,
        )
        self.play(FadeIn(fac_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 18.8)

        move_hl(19, "#C3E88D")
        fac_res = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Specialized Closures in Action",
            [
                "triple(7)  ==>  21   (7 * 3, locked factor)",
                "quint(4)   ==>  20   (4 * 5, locked factor)",
                "Outside code CANNOT mutate count or factor!",
            ],
            "#C3E88D",
            title_size=11.4,
            body_size=9.0,
        )
        self.play(FadeIn(fac_res, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Encapsulated Factory State", "#C3E88D", "triple(7)=21 | quint(4)=20")
        ui["set_trace"]("Closures protect private state cleanly", "#C3E88D")
        seg4_grp = VGroup(fac_top, fac_res)
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.86, height=1.86, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.86, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_scope_closures_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Closures", font="Consolas", font_size=12.4, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Lexical = where written\n"
            "2. Chain walks inner -> Global\n"
            "3. Closures keep vars alive\n"
            "4. Separate call = fresh state",
            font="Consolas",
            font_size=8.1,
            color="#DCE6F7",
            line_spacing=1.32,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=5.96, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.55, 0.0])).set_z_index(11)
        url_lbl = Text(
            "codernaccotax.co.in/javascript/roadmap",
            font="Consolas",
            font_size=10.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        ui["set_mode_vars"]("Scope & Closures Mastery", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Higher-Order Functions & Callbacks!", "#C3E88D")
        ui["wait_until"](t0 + 16.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "08_js_scope_closures_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSScopeClosuresEnglish().render()
