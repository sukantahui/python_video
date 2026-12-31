"""HD/4K English JavaScript Tutorial (Segment 3, Ep 10): Arrays, Dense vs Sparse & V8 Packed/Holey Elements.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/11_js_arrays_v8_elements_english/``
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
    "seg_01_intro_creation",
    "seg_02_dense_vs_sparse",
    "seg_03_v8_elements",
    "seg_04_holey_penalty",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_creation": [
        ("Welcome to Segment 3! Arrays, Iterables & V8 Performance.", 0.00, 9.91),
        ("Array.of(5) -> [5]  |  new Array(5) -> 5 empty slots!", 9.91, 22.98),
        ("Use Array.from({length}, fn) or .fill() for dense arrays!", 22.98, 31.776),
    ],
    "seg_02_dense_vs_sparse": [
        ("Dense arrays hold a real value at every index 0..length-1.", 0.00, 7.29),
        ("Sparse [1, , 3] has length 3, yet (1 in sparse) === false!", 7.29, 23.15),
        ("HOFs like .map() skip holes completely — empty stays empty.", 23.15, 30.024),
    ],
    "seg_03_v8_elements": [
        ("Inside V8: arrays use Element Kinds for fast access!", 0.00, 7.70),
        ("PACKED_SMI -> PACKED_DOUBLE -> PACKED_ELEMENTS (mixed).", 7.70, 24.33),
        ("Transitions are strictly ONE-WAY — V8 never moves back!", 24.33, 31.848),
    ],
    "seg_04_holey_penalty": [
        ("One hole downgrades PACKED -> HOLEY permanently!", 0.00, 6.52),
        ("Missing slots trigger expensive Array.prototype lookups.", 6.52, 19.09),
        ("Keep arrays dense — avoid delete arr[i] & past-end writes!", 19.09, 25.656),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: dense init, no holes/delete, consistent types.", 0.00, 17.69),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Mutating Methods", 17.69, 31.320),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Safe Dense Array Creation", "#82AAFF"),
    ("Array.of(5);                  // [5]", "#C3E88D"),
    ("new Array(5);                 // <5 empty items>!", "#FF6B6B"),
    ("new Array(3).fill(0);         // [0, 0, 0]", "#4ECDC4"),
    ("Array.from({length:4}, (_,i)=>i+1); // [1,2,3,4]", "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 2. Dense vs Sparse Holes", "#82AAFF"),
    ("const sparse = [1, , 3];      // length === 3", "#FFD166"),
    ("1 in sparse;                  // false (hole!)", "#FF6B6B"),
    ("sparse.map(x => x * 10);      // [10, <empty>, 30]", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 3. V8 Element Kinds (1-Way Downgrade)", "#82AAFF"),
    ("const a = [1, 2, 3];          // PACKED_SMI", "#C3E88D"),
    ("a.push(4.5);                  // PACKED_DOUBLE", "#FFD166"),
    ("a.push('hi');                 // PACKED_ELEMENTS", "#F78C6C"),
    ("// delete a[1];               // HOLEY_ELEMENTS!", "#FF6B6B"),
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


class JSArraysV8ElementsEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 3, Ep 10): Arrays, Sparse & V8 Elements."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "11_js_arrays_v8_elements_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Arrays & V8 Elements",
            "Segment 3 • Dense vs Sparse & V8 Packed/Holey Kinds",
            "VS Code • arrays_v8_elements.js",
            "Memory Density & V8 Optimization Tiers",
            "Mode: Safe Array Creation",
            "Array.of(5)=[5] | new Array(5)=5 holes",
            "Prefer Array.from() or .fill() for dense arrays",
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
            fill_color="#FFD166",
            fill_opacity=0.14,
            stroke_color="#FFD166",
            stroke_width=1.4,
        ).set_z_index(1)

        def move_hl(idx: int, color: str = "#FFD166", run_time: float = 0.28) -> None:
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

        # ── SEG 1: Array Creation Traps ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_creation")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 9.6)

        bad_arr = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Trap: new Array(5)",
            [
                "Creates 5 EMPTY",
                "slots (NOT [5]!)",
                "",
                "length === 5",
                "0 in arr === false",
                "",
                "Starts HOLEY!",
            ],
            "#FF6B6B",
            title_size=10.8,
            body_size=8.7,
            line_buff=0.074,
        )
        self.play(FadeIn(bad_arr, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 22.7)

        move_hl(4, "#4ECDC4")
        good_arr = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Clean Dense Init",
            [
                "Array.of(5)",
                "  ==> [5]",
                "",
                "new Array(3).fill(0)",
                "  ==> [0, 0, 0]",
                "",
                "Array.from(...)",
                "  ==> dense",
            ],
            "#C3E88D",
            title_size=10.8,
            body_size=8.4,
            line_buff=0.072,
        )
        self.play(FadeIn(good_arr, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("Array.from() & .fill() produce dense arrays", "#C3E88D")
        seg1_grp = VGroup(bad_arr, good_arr)
        ui["wait_until"](end_t)

        # ── SEG 2: Dense vs Sparse ────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_dense_vs_sparse")
        ui["set_status"]("Dense Arrays vs Sparse Holes", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(7, "#FFD166")
        ui["wait_until"](t0 + 7.0)

        dense_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Dense Array: Every Index Occupied",
            [
                "[ 10,  20,  30 ]   -->   0:10, 1:20, 2:30",
                "length === 3   |   no missing slots!",
            ],
            "#C3E88D",
            title_size=11.4,
            body_size=9.2,
        )
        self.play(FadeIn(dense_c, shift=RIGHT * 0.12), run_time=0.5)
        move_hl(9, "#FF6B6B")
        ui["wait_until"](t0 + 22.8)

        sparse_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Sparse Array: [1, , 3]  (Index 1 Missing!)",
            [
                "length === 3   |   (1 in sparse)  ==>  false",
                "sparse.map(x => x * 10)",
                "==>  [ 10,  <1 empty item>,  30 ]  (skipped!)",
            ],
            "#FFD166",
            title_size=11.2,
            body_size=8.9,
        )
        self.play(FadeIn(sparse_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Sparse Array Hole Trap", "#FFD166", "map() skips empty holes!")
        ui["set_trace"]("sparse[1] is undefined, and index 1 is absent", "#FFD166")
        seg2_grp = VGroup(dense_c, sparse_c)
        ui["wait_until"](end_t)

        # ── SEG 3: V8 Element Kinds (1-Way Transitions) ──────────────────
        t0, end_t = ui["start_voice"]("seg_03_v8_elements")
        ui["set_status"]("V8 Element Kinds — Strictly One-Way Lattice", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(12, "#C3E88D")
        ui["wait_until"](t0 + 7.4)

        v8_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "V8 Packed Element Kinds (Fastest -> Generic)",
            [
                "Tier 1: PACKED_SMI_ELEMENTS     [1, 2, 3]       (fastest!)",
                "                 |  push(4.5)",
                "Tier 2: PACKED_DOUBLE_ELEMENTS  [1, 2, 3, 4.5]",
                "                 |  push('hi')",
                "Tier 3: PACKED_ELEMENTS         [1, 2, 3, 4.5, 'hi']",
                "",
                "STRICTLY ONE-WAY: V8 never upgrades back to Tier 1!",
            ],
            "#4ECDC4",
            title_size=11.0,
            body_size=8.5,
            line_buff=0.072,
        )
        self.play(FadeIn(v8_card, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 24.0)
        move_hl(14, "#F78C6C")
        ui["set_mode_vars"]("V8 Element Lattice (1-Way)", "#4ECDC4", "SMI -> DOUBLE -> ELEMENTS")
        ui["set_trace"]("Keep uniform types in performance-critical loops", "#4ECDC4")
        ui["wait_until"](end_t)

        # ── SEG 4: Holey Array Penalty ────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_holey_penalty")
        ui["set_status"]("Holey Array Penalty — Prototype Chain Lookups", "#FF6B6B")
        self.play(FadeOut(v8_card), run_time=0.4)
        move_hl(15, "#FF6B6B")
        ui["wait_until"](t0 + 6.2)

        hole_card = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Why HOLEY Arrays Are Slower in V8",
            [
                "1. Reading a hole cannot stop at the array buffer.",
                "2. V8 checks Array.prototype for that missing index!",
                "3. Then checks Object.prototype before returning undef.",
                "",
                "AVOID:  delete arr[1]   and   arr[100] = x",
                "PREFER: arr.splice(1, 1)  to remove items densely!",
            ],
            "#FF6B6B",
            title_size=11.2,
            body_size=8.7,
            line_buff=0.078,
        )
        self.play(FadeIn(hole_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Avoid HOLEY Downgrades", "#FF6B6B", "Never use delete arr[i]!")
        ui["set_trace"]("Holes force extra prototype-chain lookups in V8", "#FF6B6B")
        ui["wait_until"](end_t)

        # ── SEG 5: Golden Rule Summary + Roadmap QR Card ──────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Golden Rule & Next Steps on Roadmap", "#C3E88D")
        self.play(FadeOut(hole_card), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_arrays_v8_elements_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: V8 Arrays", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Init densely (from / fill)\n"
            "2. Avoid sparse holes & delete\n"
            "3. Keep types uniform in loops\n"
            "4. Transitions are 1-way in V8",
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

        ui["set_mode_vars"]("Arrays & V8 Elements Done", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Mutating vs Non-Mutating Array Methods!", "#C3E88D")
        ui["wait_until"](t0 + 17.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "11_js_arrays_v8_elements_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSArraysV8ElementsEnglish().render()
