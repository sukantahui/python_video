"""Full HD English JavaScript Tutorial (Segment 8 Ep 2, Ep 31): Web Workers, Worker Threads & Offloading CPU.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/32_js_workers_multithreading_english/``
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
    "seg_01_intro_workers",
    "seg_02_web_workers",
    "seg_03_transferables",
    "seg_04_node_worker_threads",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_workers": [
        ("Segment 8 Ep 2: Web Workers & Node.js Worker Threads!", 0.00, 13.50),
        ("Offload heavy CPU loops so UI & APIs never freeze!", 13.50, 27.744),
    ],
    "seg_02_web_workers": [
        ("Web Workers have NO DOM access — zero race conditions.", 0.00, 11.65),
        ("Communicate purely via postMessage() & onmessage!", 11.65, 21.696),
    ],
    "seg_03_transferables": [
        ("Default postMessage clones bytes (slow on huge buffers).", 0.00, 11.95),
        ("Transfer [buf] = zero-copy! Shared = SAB + Atomics.", 11.95, 26.760),
    ],
    "seg_04_node_worker_threads": [
        ("node:worker_threads for PDF, crypto & ML inference!", 0.00, 12.00),
        ("Keep async I/O on event loop; pool CPU workers.", 12.00, 26.304),
    ],
    "seg_05_summary_qr": [
        ("Mastered: Web Workers, Transferables & SharedArrayBuffer!", 0.00, 17.12),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Wasm!", 17.12, 32.280),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Browser Web Worker (zero DOM access)", "#82AAFF"),
    ("const w = new Worker('heavy.js');", "#4ECDC4"),
    ("w.onmessage = (e) => console.log(e.data);", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Zero-Copy Transferable ArrayBuffer", "#82AAFF"),
    ("const buf = new ArrayBuffer(10_000_000);", "#FFD166"),
    ("w.postMessage(buf, [buf]);  // moves owner!", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 3. Node.js Worker Thread (CPU-bound)", "#82AAFF"),
    ("import { Worker as NodeWorker } from", "#4ECDC4"),
    ("  'node:worker_threads';", "#4ECDC4"),
    ("new NodeWorker('./hash.mjs', { workerData });", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 4. Shared RAM + Atomics (thread-safe!)", "#82AAFF"),
    ("const sab = new SharedArrayBuffer(4);", "#F78C6C"),
    ("Atomics.add(new Int32Array(sab), 0, 1);", "#C3E88D"),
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


class JSWorkersMultithreadingEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "32_js_workers_multithreading_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Workers & Multithreading",
            "Segment 8 Ep 2 • Web Workers & Worker Threads",
            "VS Code • workers.js",
            "Parallel CPU Threads & Zero-Copy Transfers",
            "Mode: True Parallelism",
            "Async I/O vs Dedicated CPU Thread",
            "Offload heavy math to keep UI & APIs responsive!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.7,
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

        # ── SEG 1: Async I/O vs Parallel CPU Workers ──────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_workers")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 10.2)

        io_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Async Promises (I/O)",
            [
                "HTTP, DB & file reads",
                "Non-blocking waits",
                "",
                "Still 1 JS thread!",
                "CPU loops FREEZE",
                "the whole event loop",
                "",
            ],
            "#F78C6C",
            title_size=9.7,
            body_size=8.1,
            line_buff=0.072,
        )
        cpu_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Workers (CPU Cores)",
            [
                "Image compression",
                "Huge JSON & crypto",
                "",
                "Dedicated OS thread!",
                "True multi-core",
                "parallel execution",
                "",
            ],
            "#C3E88D",
            title_size=9.7,
            body_size=8.1,
            line_buff=0.072,
        )
        seg1_grp = VGroup(io_c, cpu_c)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Browser Web Worker Message Passing ─────────────────────
        t0, end_t = ui["start_voice"]("seg_02_web_workers")
        ui["set_status"]("Browser Web Workers: Isolated Scope", "#4ECDC4")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(2, "#C3E88D")
        ui["wait_until"](t0 + 4.3)

        ww_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Isolated Web Worker Architecture",
            [
                "Main Thread   : DOM, UI rendering & click events",
                "Worker Thread : NO DOM, NO window object!",
                "                (Eliminates race conditions by design)",
                "",
                "Communication : postMessage(data) <-> onmessage(e)",
                "                Pure message passing keeps UI 60 FPS!",
            ],
            "#4ECDC4",
            title_size=10.3,
            body_size=7.9,
            line_buff=0.078,
        )
        self.play(FadeIn(ww_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Web Worker Scope", "#4ECDC4", "postMessage <-> onmessage")
        ui["set_trace"]("Zero DOM access = zero UI race conditions!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Structured Clone vs Transferable Zero-Copy ─────────────
        t0, end_t = ui["start_voice"]("seg_03_transferables")
        ui["set_status"]("Zero-Copy Transferables & SharedArrayBuffer", "#FFD166")
        self.play(FadeOut(ww_c), run_time=0.4)
        move_hl(6, "#FFD166")
        ui["wait_until"](t0 + 2.7)

        clone_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Structured Clone",
            [
                "Default postMessage",
                "Deep-copies payload",
                "",
                "Slow for 10+ MB",
                "ArrayBuffers &",
                "doubles RAM usage",
                "",
            ],
            "#F78C6C",
            title_size=9.9,
            body_size=8.1,
            line_buff=0.072,
        )
        xfer_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Transfer List [buf]",
            [
                "Moves ownership!",
                "Zero bytes copied",
                "",
                "Instant O(1) handoff",
                "Shared RAM? Use:",
                "SAB + Atomics ops!",
                "",
            ],
            "#C3E88D",
            title_size=9.9,
            body_size=8.1,
            line_buff=0.072,
        )
        seg3_grp = VGroup(clone_c, xfer_c)
        self.play(FadeIn(seg3_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Zero-Copy Move", "#FFD166", "postMessage(buf, [buf])")
        ui["set_trace"]("Use SharedArrayBuffer + Atomics for shared memory!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Node.js Worker Threads Guidelines ──────────────────────
        t0, end_t = ui["start_voice"]("seg_04_node_worker_threads")
        ui["set_status"]("Node.js node:worker_threads Best Practices", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(11, "#C3E88D")
        ui["wait_until"](t0 + 5.1)

        node_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "When to Use node:worker_threads",
            [
                "USE FOR    : PDF generation, image/video encoding,",
                "             heavy crypto & ML inference (CPU-bound)",
                "",
                "SKIP FOR   : HTTP requests, DB queries, file I/O",
                "             (async Promises & Streams are lighter!)",
                "",
                "PRO TIP    : Reuse threads via a pool (Piscina, etc.)",
            ],
            "#C3E88D",
            title_size=10.3,
            body_size=7.9,
            line_buff=0.072,
        )
        self.play(FadeIn(node_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Node Worker Threads", "#C3E88D", "CPU-bound only + worker pool")
        ui["set_trace"]("Reserve workers for CPU work; pool & reuse them!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: Wasm, WebGPU & Client-Side AI", "#C3E88D")
        self.play(FadeOut(node_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_workers_multithreading_notes.png"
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
            "1. Async != parallel CPU\n"
            "2. Workers = isolated scope\n"
            "3. [buf] = zero-copy transfer\n"
            "4. SAB + Atomics = shared RAM",
            font="Consolas",
            font_size=7.6,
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

        ui["set_mode_vars"]("Segment 8 Ep 2 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: WebAssembly, WebGPU & Client-Side AI!", "#C3E88D")
        ui["wait_until"](t0 + 17.0)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "32_js_workers_multithreading_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSWorkersMultithreadingEnglish().render()
