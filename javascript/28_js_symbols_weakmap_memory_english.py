"""Full HD English JavaScript Tutorial (Segment 7 Ep 2, Ep 27): Symbols, WeakMap, WeakSet & Memory Safety.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/28_js_symbols_weakmap_memory_english/``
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
    "seg_01_intro_symbols",
    "seg_02_wellknown_symbols",
    "seg_03_weakmap_vs_map",
    "seg_04_weakset_memory",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_symbols": [
        ("Segment 7 Ep 2: Symbols, WeakMap, WeakSet & Memory Safety!", 0.00, 11.28),
        ("Symbol('id') !== Symbol('id') — zero naming collisions!", 11.28, 27.624),
    ],
    "seg_02_wellknown_symbols": [
        ("Symbols stay hidden from Object.keys() & for...in loops.", 0.00, 13.75),
        ("Well-known: Symbol.iterator, toStringTag & toPrimitive!", 13.75, 31.344),
    ],
    "seg_03_weakmap_vs_map": [
        ("Regular Map holds strong refs & blocks garbage collection.", 0.00, 16.53),
        ("WeakMap uses weak object keys — GC cleans automatically!", 16.53, 28.848),
    ],
    "seg_04_weakset_memory": [
        ("WeakSet tracks visited objects safely with zero leaks!", 0.00, 10.18),
        ("No .size or iteration | Always clear timers & listeners.", 10.18, 29.376),
    ],
    "seg_05_summary_qr": [
        ("Mastered: Symbols, WeakMap, WeakSet & GC safety!", 0.00, 13.35),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Errors!", 13.35, 27.456),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Unique Symbols (No Collisions)", "#82AAFF"),
    ("const a = Symbol('id'), b = Symbol('id');", "#FFD166"),
    ("a === b;  // false! Always unique", "#FF6B6B"),
    ("const obj = { [a]: 42, name: 'App' };", "#4ECDC4"),
    ("Object.keys(obj);  // ['name'] (hidden!)", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. WeakMap: Auto Garbage Collection", "#82AAFF"),
    ("const cache = new WeakMap();", "#4ECDC4"),
    ("let node = { tag: 'DIV' };", "#C3E88D"),
    ("cache.set(node, { clicks: 5 });", "#C3E88D"),
    ("node = null;  // GC frees BOTH!", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 3. WeakSet: Non-Leaking Object Flags", "#82AAFF"),
    ("const visited = new WeakSet();", "#4ECDC4"),
    ("visited.add(node);  // object keys ONLY", "#C3E88D"),
    ("// Note: no .size, no for..of iteration!", "#F78C6C"),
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


class JSSymbolsWeakMapMemoryEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "28_js_symbols_weakmap_memory_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Symbols, WeakMap & Memory",
            "Segment 7 Ep 2 • Unique Keys & Leak-Free Caching",
            "VS Code • symbols_weakmap.js",
            "Unique Symbols, Weak Collections & GC Safety",
            "Mode: Symbols & Weak Refs",
            "Symbol('id') !== Symbol('id')",
            "Prevent collisions & garbage-collection memory leaks!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.9,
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

        # ── SEG 1: String Keys vs Unique Symbols ──────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_symbols")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 11.2)

        str_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "String Keys",
            [
                "Same name collides",
                "Silent overwrites!",
                "",
                "Shows in Object.keys",
                "and for...in loops",
                "",
                "Risky in shared libs",
            ],
            "#F78C6C",
            title_size=10.2,
            body_size=8.1,
            line_buff=0.072,
        )
        sym_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Symbol('id') Keys",
            [
                "Guaranteed unique!",
                "a === b  ->  false",
                "",
                "Zero key collisions",
                "on shared objects",
                "",
                "Great for metadata",
            ],
            "#C3E88D",
            title_size=10.2,
            body_size=8.1,
            line_buff=0.072,
        )
        seg1_grp = VGroup(str_c, sym_c)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Hidden Metadata & Well-Known Symbols ───────────────────
        t0, end_t = ui["start_voice"]("seg_02_wellknown_symbols")
        ui["set_status"]("Hidden Keys & Well-Known Symbols", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(4, "#C3E88D")
        ui["wait_until"](t0 + 2.5)

        hid_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Hidden from Normal Enumeration",
            [
                "Object.keys(obj) & for...in SKIP Symbol keys!",
                "Inspect explicitly: Object.getOwnPropertySymbols(obj)",
            ],
            "#4ECDC4",
            title_size=10.4,
            body_size=8.0,
        )
        self.play(FadeIn(hid_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 13.7)

        wk_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Built-in Well-Known Symbols (Engine Hooks)",
            [
                "Symbol.iterator     -> custom for...of & spread",
                "Symbol.toStringTag  -> custom [object MyType] label",
                "Symbol.toPrimitive  -> custom numeric/string coercion",
            ],
            "#FFD166",
            title_size=10.2,
            body_size=7.9,
        )
        seg2_grp = VGroup(hid_c, wk_c)
        self.play(FadeIn(wk_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Well-Known Symbols", "#FFD166", "iterator | toStringTag | toPrimitive")
        ui["set_trace"]("Well-known Symbols hook directly into JS syntax!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Map vs WeakMap (Garbage Collection) ────────────────────
        t0, end_t = ui["start_voice"]("seg_03_weakmap_vs_map")
        ui["set_status"]("Preventing Memory Leaks: Map vs WeakMap", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(10, "#FFD166")
        ui["wait_until"](t0 + 3.4)

        map_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Map (Strong Ref)",
            [
                "Any key type",
                "Iterable + .size",
                "",
                "Holds deleted objs",
                "alive in memory!",
                "",
                "Risk: RAM leaks",
            ],
            "#FF6B6B",
            title_size=10.0,
            body_size=8.1,
            line_buff=0.072,
        )
        wmap_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "WeakMap (Weak Ref)",
            [
                "Object keys ONLY",
                "No .size / no loop",
                "",
                "Auto GC cleanup",
                "when unreachable!",
                "",
                "Zero cache leaks",
            ],
            "#C3E88D",
            title_size=10.0,
            body_size=8.1,
            line_buff=0.072,
        )
        seg3_grp = VGroup(map_c, wmap_c)
        self.play(FadeIn(seg3_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Map vs WeakMap", "#4ECDC4", "weak keys -> auto GC cleanup")
        ui["set_trace"]("node = null -> GC reclaims BOTH key & cache entry!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: WeakSet & Memory-Leak Checklist ────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_weakset_memory")
        ui["set_status"]("WeakSet & Production Leak Checklist", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(13, "#4ECDC4")
        ui["wait_until"](t0 + 4.3)

        ws_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "WeakSet — Safe Object Membership Flags",
            [
                "Track visited graph nodes or active sessions safely.",
                "Not iterable & no .size (GC runs non-deterministically!)",
            ],
            "#4ECDC4",
            title_size=10.2,
            body_size=7.9,
        )
        self.play(FadeIn(ws_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 17.8)

        move_hl(15, "#F78C6C")
        chk_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Complete Memory-Leak Prevention Checklist",
            [
                "1. clearTimeout() / clearInterval() on unmount",
                "2. removeEventListener() for long-lived targets",
                "3. Release detached DOM nodes & use WeakMap caches",
            ],
            "#C3E88D",
            title_size=10.1,
            body_size=8.0,
        )
        seg4_grp = VGroup(ws_c, chk_c)
        self.play(FadeIn(chk_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("WeakSet & Cleanup", "#C3E88D", "timers | listeners | DOM refs")
        ui["set_trace"]("Pair WeakMap/WeakSet with explicit listener cleanup!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: Error Handling & Debugging", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_symbols_weakmap_memory_notes.png"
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
            "1. Symbol('x') = unique key\n"
            "2. Well-known engine hooks\n"
            "3. WeakMap = leak-free cache\n"
            "4. WeakSet = no .size / loop",
            font="Consolas",
            font_size=7.8,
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

        ui["set_mode_vars"]("Segment 7 Ep 2 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Custom Errors & Production Debugging!", "#C3E88D")
        ui["wait_until"](t0 + 13.3)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "28_js_symbols_weakmap_memory_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSSymbolsWeakMapMemoryEnglish().render()
