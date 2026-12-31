"""Full HD English JavaScript Tutorial (Segment 3 Finale, Ep 13): Sorting, Searching & Typed Arrays.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/14_js_sorting_searching_typed_arrays_english/``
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
    "seg_01_intro_sort_trap",
    "seg_02_searching_nan",
    "seg_03_arraybuffer_views",
    "seg_04_shared_memory_views",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_sort_trap": [
        ("Segment 3 Finale! Sorting, Searching & Typed Arrays.", 0.00, 9.47),
        ("TRAP: default .sort() compares strings: [1, 10, 2, 30]!", 9.47, 20.95),
        ("Always pass (a, b) => a - b — and prefer .toSorted()!", 20.95, 29.904),
    ],
    "seg_02_searching_nan": [
        (".find() returns the object; .findIndex() returns index or -1.", 0.00, 12.08),
        (".includes(NaN) returns true (SameValueZero equality)!", 12.08, 18.35),
        (".indexOf(NaN) uses ===, so it returns -1!", 18.35, 26.280),
    ],
    "seg_03_arraybuffer_views": [
        ("new ArrayBuffer(8) allocates 8 raw bytes (not directly indexable).", 0.00, 17.28),
        ("Attach Uint8Array(buf) to read/write bytes 0..255.", 17.28, 25.08),
        ("Overflow wraps modulo 256: setting 256 stores 0!", 25.08, 32.736),
    ],
    "seg_04_shared_memory_views": [
        ("Multiple typed views can share the EXACT same ArrayBuffer!", 0.00, 9.05),
        ("Uint16Array[1] = 513 writes [1, 2] to bytes 2..3 (little-endian).", 9.05, 22.18),
        ("Zero-copy buffers power WebGL, audio, networking & binary files!", 22.18, 29.904),
    ],
    "seg_05_summary_qr": [
        ("Segment 3 Complete! Sort comparator, includes(NaN), Typed Arrays.", 0.00, 17.57),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Async JS!", 17.57, 31.632),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Numeric Sort Trap!", "#82AAFF"),
    ("const n = [10, 2, 30, 1];", "#EAEAF2"),
    ("[...n].sort();           // [1,10,2,30]", "#FF6B6B"),
    ("n.toSorted((a,b)=>a-b);  // [1,2,10,30]", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Searching & NaN Equality", "#82AAFF"),
    ("users.find(u => u.id === 2);", "#4ECDC4"),
    ("users.findIndex(u => u.role==='qa'); //1", "#4ECDC4"),
    ("[1, NaN, 3].includes(NaN);  // true", "#C3E88D"),
    ("[1, NaN, 3].indexOf(NaN);   // -1", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 3. ArrayBuffer & Typed Views", "#82AAFF"),
    ("const buf = new ArrayBuffer(8);", "#EAEAF2"),
    ("const u8  = new Uint8Array(buf);", "#FFD166"),
    ("u8[0] = 255; u8[1] = 256; // 255, 0", "#FFD166"),
    ("new Uint16Array(buf)[1]=513; // [1,2]", "#4ECDC4"),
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


class JSSortingSearchingTypedArraysEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "14_js_sorting_searching_typed_arrays_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Sort, Search & Typed Arrays",
            "Segment 3 Finale • Comparators, NaN & ArrayBuffer",
            "VS Code • sort_search_typed.js",
            "Equality Traps & Binary Memory Views",
            "Mode: Numeric Sort Trap",
            "default sort() = string order!",
            "Always pass (a, b) => a - b for numeric sorting",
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

        # ── SEG 1: Lexicographic Sort Trap ────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_sort_trap")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 9.2)

        bad_sort = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Default .sort() Trap",
            [
                "Converts items to",
                "strings first!",
                "",
                "[10, 2, 30, 1].sort()",
                "  ==> [1, 10, 2, 30]",
                "",
                "'10' < '2' !",
            ],
            "#FF6B6B",
            title_size=10.5,
            body_size=8.4,
            line_buff=0.072,
        )
        self.play(FadeIn(bad_sort, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](t0 + 20.8)

        move_hl(3, "#C3E88D")
        good_sort = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Safe Numeric Sort",
            [
                "Pass comparator:",
                "  (a, b) => a - b",
                "",
                "n.toSorted(cmp)",
                "  ==> [1, 2, 10, 30]",
                "",
                "Non-mutating copy!",
            ],
            "#C3E88D",
            title_size=10.5,
            body_size=8.4,
            line_buff=0.072,
        )
        self.play(FadeIn(good_sort, shift=UP * 0.12), run_time=0.55)
        ui["set_trace"]("Use toSorted((a,b) => a-b) for numeric order", "#C3E88D")
        seg1_grp = VGroup(bad_sort, good_sort)
        ui["wait_until"](end_t)

        # ── SEG 2: Searching & NaN Trap ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_searching_nan")
        ui["set_status"]("Searching Helpers & NaN Equality", "#4ECDC4")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(6, "#4ECDC4")
        ui["wait_until"](t0 + 2.6)

        find_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Object Search: .find() vs .findIndex()",
            [
                "users.find(u => u.id === 2)      ==>  {id:2, role:'qa'}",
                "users.findIndex(u => u.role==='qa')  ==>  1  (or -1)",
            ],
            "#4ECDC4",
            title_size=10.8,
            body_size=8.4,
        )
        self.play(FadeIn(find_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 12.0)

        move_hl(8, "#C3E88D")
        nan_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "NaN Trap: .includes() vs .indexOf()",
            [
                "[1, NaN, 3].includes(NaN)  ==>  true   (SameValueZero)",
                "[1, NaN, 3].indexOf(NaN)   ==>  -1     (strict ===!)",
                "Use .includes() when checking primitive membership!",
            ],
            "#FFD166",
            title_size=10.8,
            body_size=8.6,
        )
        self.play(FadeIn(nan_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("NaN Search Trap", "#FFD166", "includes(NaN)=true | indexOf=-1")
        ui["set_trace"](".includes() finds NaN; .indexOf() returns -1", "#FFD166")
        seg2_grp = VGroup(find_c, nan_c)
        ui["wait_until"](end_t)

        # ── SEG 3: ArrayBuffer & Uint8Array ───────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_arraybuffer_views")
        ui["set_status"]("Typed Arrays: ArrayBuffer & Uint8Array", "#FFD166")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(12, "#FFD166")
        ui["wait_until"](t0 + 6.5)

        buf_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "new ArrayBuffer(8) — Raw Fixed Binary Memory",
            [
                "Allocates exactly 8 contiguous bytes (byteLength === 8).",
                "Cannot index directly — attach a Typed Array view!",
            ],
            "#FFD166",
            title_size=10.6,
            body_size=8.5,
        )
        self.play(FadeIn(buf_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 17.0)

        move_hl(14, "#F78C6C")
        u8_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Uint8Array(buf) — Unsigned 8-Bit Bytes (0..255)",
            [
                "u8[0] = 255   ==>  255   (max byte value)",
                "u8[1] = 256   ==>  0     (wraps modulo 256!)",
                "Fixed size, compact layout, zero boxing overhead.",
            ],
            "#F78C6C",
            title_size=10.6,
            body_size=8.6,
        )
        self.play(FadeIn(u8_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Raw Binary Views", "#FFD166", "Uint8Array: 0..255 (mod 256)")
        ui["set_trace"]("Storing 256 in Uint8Array wraps around to 0!", "#F78C6C")
        seg3_grp = VGroup(buf_c, u8_c)
        ui["wait_until"](end_t)

        # ── SEG 4: Shared Buffer & Little-Endian Multi-View ───────────────
        t0, end_t = ui["start_voice"]("seg_04_shared_memory_views")
        ui["set_status"]("Shared Buffer — Zero-Copy Multi-View Memory", "#4ECDC4")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(15, "#4ECDC4")
        ui["wait_until"](t0 + 4.5)

        mem_bg = RoundedRectangle(
            width=6.08, height=1.52, corner_radius=0.10, fill_color="#0D1528", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.6
        ).move_to(np.array([RIGHT_X, 1.24, 0.0])).set_z_index(10)
        mem_hdr = Text(
            "Shared 8-Byte Buffer (u16[1] = 513 -> bytes 2..3)",
            font="Consolas", font_size=10.2, color="#4ECDC4", weight=BOLD
        ).move_to(np.array([RIGHT_X, 1.72, 0.0])).set_z_index(11)

        vals = ["255", "0", "1", "2", "0", "0", "0", "0"]
        cells = VGroup()
        for idx, v in enumerate(vals):
            hi = idx in (2, 3)
            box = RoundedRectangle(
                width=0.62,
                height=0.56,
                corner_radius=0.06,
                fill_color="#1A3A4A" if hi else "#141E36",
                fill_opacity=0.98,
                stroke_color="#4ECDC4" if hi else "#52658A",
                stroke_width=1.6 if hi else 1.1,
            ).set_z_index(11)
            val_t = Text(v, font="Consolas", font_size=10.0, color="#C3E88D" if hi else "#EAEAF2", weight=BOLD).move_to(box.get_center()).set_z_index(12)
            idx_t = Text(f"b{idx}", font="Consolas", font_size=7.0, color="#8FA4CC").next_to(box, DOWN, buff=0.06).set_z_index(12)
            cells.add(VGroup(box, val_t, idx_t))
        cells.arrange(RIGHT, buff=0.10).move_to(np.array([RIGHT_X, 1.08, 0.0]))
        mem_grp = VGroup(mem_bg, mem_hdr, cells)
        self.play(FadeIn(mem_grp, shift=UP * 0.12), run_time=0.55)
        ui["wait_until"](t0 + 22.0)

        use_c = make_info_card(
            np.array([RIGHT_X, -0.22, 0.0]),
            6.08,
            1.02,
            "Where Zero-Copy Typed Arrays Shine",
            [
                "513 = 1 + (2 * 256)  ==>  little-endian [1, 2]",
                "Powers: WebGL, audio synthesis, sockets, binary files!",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.4,
        )
        self.play(FadeIn(use_c, shift=UP * 0.12), run_time=0.5)
        ui["set_mode_vars"]("Shared Binary Views", "#4ECDC4", "u16[1]=513 -> bytes [1, 2]")
        ui["set_trace"]("Zero-copy views share one underlying ArrayBuffer", "#C3E88D")
        seg4_grp = VGroup(mem_grp, use_c)
        ui["wait_until"](end_t)

        # ── SEG 5: Segment 3 Finale Summary + Roadmap QR Card ─────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Segment 3 Complete • Next: Async JS & Event Loop", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_sorting_searching_typed_arrays_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Segment 3 Complete!", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Pass (a,b)=>a-b to sort\n"
            "2. Use .includes() for NaN\n"
            "3. Typed views share buffer\n"
            "4. Dense + pure pipelines",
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

        ui["set_mode_vars"]("Segment 3 Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Segment 4 — Async JS & Event Loop!", "#C3E88D")
        ui["wait_until"](t0 + 17.4)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "14_js_sorting_searching_typed_arrays_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSSortingSearchingTypedArraysEnglish().render()
