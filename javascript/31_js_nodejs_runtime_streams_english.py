"""Full HD English JavaScript Tutorial (Segment 8 Ep 1, Ep 30): Node.js Runtime, libuv, Buffers & Streams.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/31_js_nodejs_runtime_streams_english/``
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
    "seg_01_intro_nodejs",
    "seg_02_libuv_threadpool",
    "seg_03_buffers",
    "seg_04_streams_backpressure",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_nodejs": [
        ("Segment 8 Ep 1: Node.js Runtime, libuv, Buffers & Streams!", 0.00, 12.20),
        ("V8 + libuv power non-blocking file, TCP & DNS APIs!", 12.20, 26.472),
    ],
    "seg_02_libuv_threadpool": [
        ("1 JS Event Loop thread + OS async network sockets.", 0.00, 14.20),
        ("libuv pool (4 threads): FS, zlib, crypto & DNS lookups!", 14.20, 26.568),
    ],
    "seg_03_buffers": [
        ("Buffer (on Uint8Array) handles raw binary bytes directly.", 0.00, 11.30),
        ("Slice, encode & stream binary without heavy UTF-16 strings!", 11.30, 26.616),
    ],
    "seg_04_streams_backpressure": [
        ("readFile() on 5 GB crashes RAM — Streams use 64 KB chunks!", 0.00, 14.12),
        ("pipeline() handles backpressure & cleanup automatically!", 14.12, 30.144),
    ],
    "seg_05_summary_qr": [
        ("Mastered: V8 + libuv, Buffers, Streams & pipeline()!", 0.00, 14.23),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Workers!", 14.23, 29.424),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("import { createReadStream, createWriteStream } from 'node:fs';", "#4ECDC4"),
    ("import { createGzip } from 'node:zlib';", "#4ECDC4"),
    ("import { pipeline } from 'node:stream/promises';", "#FFD166"),
    ("// 1. Buffer: raw binary bytes (Uint8Array)", "#82AAFF"),
    ("const buf = Buffer.from('Hello Node!');", "#C3E88D"),
    ("buf.subarray(0, 5);  // zero-copy slice", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. BAD: loads 5 GB into RAM -> OOM crash!", "#FF6B6B"),
    ("// const all = await readFile('huge.log');", "#FF6B6B"),
    ("", "#EAEAF2"),
    ("// 3. GOOD: 64 KB chunks + backpressure!", "#82AAFF"),
    ("await pipeline(", "#FFD166"),
    ("  createReadStream('huge.log'),", "#C3E88D"),
    ("  createGzip(),", "#C3E88D"),
    ("  createWriteStream('huge.log.gz')", "#C3E88D"),
    (");", "#FFD166"),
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


class JSNodeJSRuntimeStreamsEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "31_js_nodejs_runtime_streams_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Node.js, Buffers & Streams",
            "Segment 8 Ep 1 • V8 + libuv & pipeline()",
            "VS Code • node_streams.mjs",
            "V8 + libuv, Buffers & Backpressure Streams",
            "Mode: Node.js Architecture",
            "V8 Engine + libuv Thread Pool",
            "Non-blocking I/O & constant-RAM streaming!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=5.8,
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

        # ── SEG 1: Node.js Runtime Stack ──────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_nodejs")
        line_hl.move_to(np.array([LEFT_X, line_ys[0], 0.0]))
        ui["wait_until"](t0 + 11.8)

        stack_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Inside the Node.js Runtime Stack",
            [
                "1. Your JS / ESM Code  (servers, APIs, CLIs)",
                "2. V8 Engine           (compiles JS -> machine code)",
                "3. Node C++ Bindings   (fs, net, http, crypto)",
                "4. libuv (C library)   (event loop + thread pool)",
                "5. OS Kernel           (epoll / kqueue / IOCP)",
            ],
            "#4ECDC4",
            title_size=10.5,
            body_size=7.9,
            line_buff=0.095,
        )
        self.play(FadeIn(stack_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Event Loop Thread vs libuv Worker Pool ─────────────────
        t0, end_t = ui["start_voice"]("seg_02_libuv_threadpool")
        ui["set_status"]("1 Event Loop Thread + libuv Pool (4)", "#FFD166")
        self.play(FadeOut(stack_c), run_time=0.4)
        move_hl(1, "#4ECDC4")
        ui["wait_until"](t0 + 4.4)

        ev_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Main Thread (1)",
            [
                "Runs JS callbacks",
                "Microtasks & timers",
                "",
                "TCP / HTTP sockets",
                "handled by OS kernel",
                "",
                "NEVER block it!",
            ],
            "#FFD166",
            title_size=10.2,
            body_size=8.1,
            line_buff=0.072,
        )
        pool_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "libuv Pool (4)",
            [
                "File system (fs.*)",
                "zlib compression",
                "",
                "crypto hashing",
                "DNS lookup tasks",
                "",
                "Auto-offloaded!",
            ],
            "#C3E88D",
            title_size=10.2,
            body_size=8.1,
            line_buff=0.072,
        )
        seg2_grp = VGroup(ev_c, pool_c)
        self.play(FadeIn(seg2_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("V8 + libuv Pool", "#FFD166", "1 JS loop + 4 worker threads")
        ui["set_trace"]("libuv offloads blocking fs/zlib/crypto off main thread!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Buffers (Raw Binary Data) ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_buffers")
        ui["set_status"]("Buffers: Raw Binary Bytes on Uint8Array", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(4, "#C3E88D")
        ui["wait_until"](t0 + 5.4)

        buf_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Node.js Buffer vs JS Strings (UTF-16)",
            [
                "JS Strings : UTF-16 text (heavy for raw bytes)",
                "Buffer     : Uint8Array view of raw binary bytes!",
                "",
                "  const buf = Buffer.from('Hello Node!');",
                "  buf.subarray(0, 5);  // zero-copy binary slice!",
                "",
                "Ideal for files, images, audio & TCP packets.",
            ],
            "#C3E88D",
            title_size=10.3,
            body_size=7.9,
            line_buff=0.072,
        )
        self.play(FadeIn(buf_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Binary Buffers", "#4ECDC4", "Buffer extends Uint8Array")
        ui["set_trace"]("subarray() slices binary memory with zero copying!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Streams & Backpressure with pipeline() ─────────────────
        t0, end_t = ui["start_voice"]("seg_04_streams_backpressure")
        ui["set_status"]("Streams & Backpressure: pipeline()", "#C3E88D")
        self.play(FadeOut(buf_c), run_time=0.4)
        move_hl(8, "#FF6B6B")
        ui["wait_until"](t0 + 3.1)

        bad_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "BAD: fs.readFile('huge.log') on 5 GB File",
            [
                "Loads ALL 5 GB into RAM at once -> OOM server crash!",
                "Zero incremental processing while bytes arrive.",
            ],
            "#FF6B6B",
            title_size=10.1,
            body_size=7.9,
        )
        self.play(FadeIn(bad_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 14.0)

        move_hl(11, "#FFD166")
        good_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "GOOD: pipeline(Read -> Transform -> Write)",
            [
                "Streams tiny 64 KB chunks sequentially (constant RAM!)",
                "pipeline() from 'node:stream/promises' handles",
                "backpressure & error cleanup automatically!",
            ],
            "#C3E88D",
            title_size=10.1,
            body_size=7.9,
        )
        seg4_grp = VGroup(bad_c, good_c)
        self.play(FadeIn(good_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("64 KB Streams", "#C3E88D", "pipeline() + auto backpressure")
        ui["set_trace"]("Process 5 GB files smoothly in kilobytes of RAM!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: Web Workers & Worker Threads", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_nodejs_runtime_streams_notes.png"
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
            "1. V8 + libuv (4 pool threads)\n"
            "2. Buffer = raw binary bytes\n"
            "3. Streams = 64 KB chunks\n"
            "4. pipeline() = backpressure",
            font="Consolas",
            font_size=7.7,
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

        ui["set_mode_vars"]("Segment 8 Ep 1 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Web Workers & Node Worker Threads!", "#C3E88D")
        ui["wait_until"](t0 + 14.2)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "31_js_nodejs_runtime_streams_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSNodeJSRuntimeStreamsEnglish().render()
