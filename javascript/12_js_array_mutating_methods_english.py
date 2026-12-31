"""Full HD English JavaScript Tutorial (Segment 3, Ep 11): Mutating vs Non-Mutating Array Methods.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/12_js_array_mutating_methods_english/``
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
    "seg_01_intro_ends",
    "seg_02_slice_vs_splice",
    "seg_03_es2023_immutable",
    "seg_04_react_state_trap",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_ends": [
        ("Mutating vs non-mutating array methods — starting at the ends!", 0.00, 9.73),
        ("push() & pop() run in O(1) at tail; push() returns new length.", 9.73, 18.20),
        ("shift() & unshift() modify index 0 and re-index all items — O(n).", 18.20, 28.584),
    ],
    "seg_02_slice_vs_splice": [
        ("Classic interview trap: slice() vs splice()!", 0.00, 5.12),
        ("slice(1, 3) returns copy ['b','c']; original array is untouched.", 5.12, 19.00),
        ("splice(1, 2, 'X') mutates in place & returns removed ['b','c']!", 19.00, 32.328),
    ],
    "seg_03_es2023_immutable": [
        ("ES2023 adds copying twins for classic mutating array methods!", 0.00, 8.05),
        ("Use toSorted(), toReversed(), toSpliced(), and .with(i, val).", 8.05, 17.32),
        ("Every single one returns a new array — source stays untouched!", 17.32, 27.648),
    ],
    "seg_04_react_state_trap": [
        ("Mutating shared arrays breaks prev === next checks in UI state!", 0.00, 14.33),
        ("Frameworks like React can skip re-rendering the updated list.", 14.33, 18.07),
        ("Use slice(), spread [...arr], or toSpliced() for new references.", 18.07, 27.480),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: prefer O(1) tail ops, separate slice/splice, copy!", 0.00, 17.70),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Pipelines", 17.70, 30.264),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. End Ops: O(1) vs O(n)", "#82AAFF"),
    ("const n = [10, 20, 30, 40];", "#EAEAF2"),
    ("n.push(50);   // returns 5 (O(1))", "#C3E88D"),
    ("n.pop();      // returns 50 (O(1))", "#C3E88D"),
    ("// shift/unshift -> O(n) re-index!", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 2. slice (copy) vs splice (mutate)", "#82AAFF"),
    ("const base = ['a','b','c','d'];", "#EAEAF2"),
    ("base.slice(1,3);  // ['b','c'] copy", "#4ECDC4"),
    ("const m = ['a','b','c','d'];", "#EAEAF2"),
    ("m.splice(1,2,'X'); // ['b','c'] gone!", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 3. ES2023 Copy-by-Change (Safe!)", "#82AAFF"),
    ("const orig = [30, 10, 40, 20];", "#EAEAF2"),
    ("orig.toSorted((a,b)=>a-b); // copy", "#C3E88D"),
    ("orig.toSpliced(1,1,99); orig.with(0,5);", "#4ECDC4"),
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


class JSArrayMutatingMethodsEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "12_js_array_mutating_methods_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Mutating vs Non-Mutating",
            "Segment 3 • push, pop, slice, splice & ES2023 Copy",
            "VS Code • arrays_mutating.js",
            "In-Place Mutation vs Safe Copies",
            "Mode: Array End Operations",
            "push/pop = O(1) | shift/unshift = O(n)",
            "push() returns the new length, NOT the array!",
            SEGMENT_CUES,
            clip_map,
        )

        # Left code panel (16 lines)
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

        # ── SEG 1: End Operations O(1) vs O(n) ────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_ends")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 9.4)

        tail_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Tail Ops: O(1) Fast",
            [
                "n.push(50)",
                "  ==> returns 5",
                "",
                "n.pop()",
                "  ==> returns 50",
                "",
                "No re-indexing!",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.6,
            line_buff=0.072,
        )
        self.play(FadeIn(tail_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 18.0)

        move_hl(4, "#FF6B6B")
        head_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Head Ops: O(n) Cost",
            [
                "n.shift() / unshift()",
                "  ==> edits index 0",
                "",
                "Shifts EVERY other",
                "element in memory!",
                "",
                "Slow on big arrays",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.5,
            line_buff=0.072,
        )
        self.play(FadeIn(head_card, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("Prefer push/pop at the tail over shift/unshift", "#C3E88D")
        seg1_grp = VGroup(tail_card, head_card)
        ui["wait_until"](end_t)

        # ── SEG 2: slice() vs splice() ────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_slice_vs_splice")
        ui["set_status"]("Interview Classic: slice() vs splice()", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(8, "#4ECDC4")
        ui["wait_until"](t0 + 5.0)

        slice_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "slice(1, 3) — NON-MUTATING (Safe Copy)",
            [
                "base.slice(1, 3)  ==>  ['b', 'c']   (end exclusive)",
                "base stays        ==>  ['a', 'b', 'c', 'd']",
            ],
            "#4ECDC4",
            title_size=11.0,
            body_size=8.9,
        )
        self.play(FadeIn(slice_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 18.8)

        move_hl(10, "#FF6B6B")
        splice_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "splice(1, 2, 'X') — MUTATES IN PLACE!",
            [
                "returns removed   ==>  ['b', 'c']",
                "m is CHANGED to   ==>  ['a', 'X', 'd']",
                "Classic trap: returns deleted items, NOT m!",
            ],
            "#FF6B6B",
            title_size=11.0,
            body_size=8.8,
        )
        self.play(FadeIn(splice_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("slice vs splice Trap", "#FFD166", "slice = copy  |  splice = mutate")
        ui["set_trace"]("slice() copies safely; splice() mutates in place", "#FFD166")
        seg2_grp = VGroup(slice_c, splice_c)
        ui["wait_until"](end_t)

        # ── SEG 3: ES2023 Copy-by-Change Methods ──────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_es2023_immutable")
        ui["set_status"]("ES2023 Copying Twins — Non-Mutating Power", "#C3E88D")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(14, "#C3E88D")
        ui["wait_until"](t0 + 7.8)

        es_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "ES2023 Mutator  -->  Safe Copying Twin",
            [
                "sort()       -->  toSorted((a,b) => a-b)   [10,20,30,40]",
                "reverse()    -->  toReversed()             [20,40,10,30]",
                "splice()     -->  toSpliced(1, 1, 99)      [30,99,40,20]",
                "arr[0] = 5   -->  orig.with(0, 5)          [5,10,40,20]",
                "",
                "orig stays UNTOUCHED:  [30, 10, 40, 20]",
            ],
            "#4ECDC4",
            title_size=11.0,
            body_size=8.4,
            line_buff=0.076,
        )
        self.play(FadeIn(es_card, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 17.1)
        move_hl(15, "#4ECDC4")
        ui["set_mode_vars"]("ES2023 Copy Methods", "#4ECDC4", "toSorted | toReversed | toSpliced | with")
        ui["set_trace"]("Every ES2023 twin returns a brand-new array!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Shared Reference & React State Trap ────────────────────
        t0, end_t = ui["start_voice"]("seg_04_react_state_trap")
        ui["set_status"]("Why Mutation Breaks State & UI Updates", "#FF6B6B")
        self.play(FadeOut(es_card), run_time=0.4)
        move_hl(10, "#FF6B6B")

        bad_ref = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Bug: In-Place Mutation Keeps Same Reference",
            [
                "const next = prev;  next.push(5);   // same box!",
                "prev === next  ==>  true   (React skips re-render!)",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.8,
        )
        self.play(FadeIn(bad_ref, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 17.8)

        move_hl(15, "#C3E88D")
        good_ref = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Fix: Return a New Array Reference",
            [
                "const next = [...prev, 5];         // or slice()",
                "const safe = prev.toSpliced(1, 1); // ES2023 copy",
                "prev === next  ==>  false  (clean UI update!)",
            ],
            "#C3E88D",
            title_size=11.0,
            body_size=8.8,
        )
        self.play(FadeIn(good_ref, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Immutable State Updates", "#C3E88D", "prev !== next -> UI updates")
        ui["set_trace"]("New references keep state updates predictable", "#C3E88D")
        seg4_grp = VGroup(bad_ref, good_ref)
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
        qr_path = root_dir / "assets" / "qr_js_array_mutating_methods_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Array Ops", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. push/pop O(1) vs shift O(n)\n"
            "2. slice copies; splice mutates\n"
            "3. Prefer ES2023 copy twins\n"
            "4. Return new refs for UI state",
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

        ui["set_mode_vars"]("Mutating vs Copy Done", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Transformation Pipelines (map, filter, reduce)", "#C3E88D")
        ui["wait_until"](t0 + 17.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "12_js_array_mutating_methods_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSArrayMutatingMethodsEnglish().render()
