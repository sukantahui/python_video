"""Full HD English JavaScript Tutorial (Segment 8 Ep 3, Ep 32): WebAssembly, WebGPU & Client-Side AI.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/33_js_wasm_webgpu_ai_english/``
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
    "seg_01_intro_wasm",
    "seg_02_webassembly",
    "seg_03_webgpu",
    "seg_04_clientside_ai",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_wasm": [
        ("Segment 8 Ep 3: WebAssembly, WebGPU & Client-Side AI!", 0.00, 10.08),
        ("JS orchestrates near-native CPU (Wasm) & parallel GPU!", 10.08, 23.664),
    ],
    "seg_02_webassembly": [
        ("Rust / C++ / Go -> .wasm binary via instantiateStreaming().", 0.00, 15.93),
        ("Shared ArrayBuffer memory: video codecs, CAD, PDF & DSP!", 15.93, 28.056),
    ],
    "seg_03_webgpu": [
        ("WebGPU unlocks Vulkan/Metal-class WGSL compute shaders!", 0.00, 16.65),
        ("Massive matrix math, physics & parallel GPU transforms.", 16.65, 28.488),
    ],
    "seg_04_clientside_ai": [
        ("ONNX Web & Transformers.js run AI models in the browser!", 0.00, 13.95),
        ("Offline inference, total privacy & $0 cloud GPU bills!", 13.95, 24.024),
    ],
    "seg_05_summary_qr": [
        ("Mastered: WebAssembly, WebGPU shaders & local browser AI!", 0.00, 16.73),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Grand Finale!", 16.73, 30.744),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Stream & Compile WebAssembly Module", "#82AAFF"),
    ("const { instance } = await", "#4ECDC4"),
    ("  WebAssembly.instantiateStreaming(", "#FFD166"),
    ("    fetch('/dsp.wasm'), imports);", "#FFD166"),
    ("instance.exports.compute(1024);", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. WebGPU Compute Adapter Request", "#82AAFF"),
    ("const adapter = await navigator.gpu.requestAdapter();", "#4ECDC4"),
    ("const device = await adapter.requestDevice();", "#C3E88D"),
    ("// Run WGSL compute shaders on GPU cores!", "#8892B0"),
    ("", "#EAEAF2"),
    ("// 3. Zero-Server Client-Side AI (WebGPU/Wasm)", "#82AAFF"),
    ("import { pipeline } from '@huggingface/transformers';", "#4ECDC4"),
    ("const cls = await pipeline(", "#C3E88D"),
    ("  'sentiment-analysis', 'Xenova/distilbert');", "#C3E88D"),
    ("await cls('Local AI runs offline & private!');", "#FFD166"),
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


class JSWasmWebGPUAIEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "33_js_wasm_webgpu_ai_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Wasm, WebGPU & Local AI",
            "Segment 8 Ep 3 • Near-Native Speed & Browser ML",
            "VS Code • wasm_webgpu_ai.js",
            "Near-Native Wasm, WebGPU & Local Browser AI",
            "Mode: Hybrid Compute Stack",
            "JS + WebAssembly + WebGPU",
            "JS orchestrates CPU binaries & GPU shaders!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.2,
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

        # ── SEG 1: Hybrid JS + Wasm + WebGPU Stack ────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_wasm")
        line_hl.move_to(np.array([LEFT_X, line_ys[0], 0.0]))
        ui["wait_until"](t0 + 9.8)

        stack_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "The Modern Hybrid Compute Stack",
            [
                "Layer 1 : JavaScript    -> UI, async APIs & glue",
                "Layer 2 : WebAssembly   -> near-native CPU speed",
                "Layer 3 : WebGPU        -> 1,000s of parallel GPU cores",
                "",
                "Runs seamlessly in modern browsers & Node.js!",
            ],
            "#4ECDC4",
            title_size=10.5,
            body_size=8.0,
            line_buff=0.095,
        )
        self.play(FadeIn(stack_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: WebAssembly (Wasm) ─────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_webassembly")
        ui["set_status"]("WebAssembly: Rust / C++ / Go in Browser", "#FFD166")
        self.play(FadeOut(stack_c), run_time=0.4)
        move_hl(2, "#FFD166")
        ui["wait_until"](t0 + 4.7)

        wasm_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "WebAssembly (.wasm) — Near-Native CPU",
            [
                "Source Languages : Rust, C++, Go -> compact binary",
                "Streaming Load   : instantiateStreaming(fetch(...))",
                "Memory Model     : shared linear ArrayBuffer with JS",
                "",
                "Powerhouse Apps  : video codecs, CAD engines,",
                "                   PDF renderers & audio DSP!",
            ],
            "#FFD166",
            title_size=10.3,
            body_size=7.9,
            line_buff=0.082,
        )
        self.play(FadeIn(wasm_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("WebAssembly (.wasm)", "#FFD166", "shared linear ArrayBuffer")
        ui["set_trace"]("Compiles streaming bytes while downloading!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Legacy WebGL vs Modern WebGPU ──────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_webgpu")
        ui["set_status"]("WebGPU: Modern Compute Shaders (WGSL)", "#4ECDC4")
        self.play(FadeOut(wasm_c), run_time=0.4)
        move_hl(7, "#4ECDC4")
        ui["wait_until"](t0 + 3.5)

        webgl_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Legacy WebGL",
            [
                "Graphics only",
                "Old OpenGL ES base",
                "",
                "No native compute",
                "Requires texture",
                "hacks for math",
                "",
            ],
            "#F78C6C",
            title_size=10.0,
            body_size=8.1,
            line_buff=0.072,
        )
        wgpu_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Modern WebGPU",
            [
                "Vulkan / Metal class",
                "WGSL compute shaders",
                "",
                "Matrix math, physics",
                "& parallel data ops",
                "on GPU hardware!",
                "",
            ],
            "#C3E88D",
            title_size=10.0,
            body_size=8.1,
            line_buff=0.072,
        )
        seg3_grp = VGroup(webgl_c, wgpu_c)
        self.play(FadeIn(seg3_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("WebGPU Compute", "#4ECDC4", "WGSL shaders on GPU cores")
        ui["set_trace"]("Run parallel matrix math straight on graphics card!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Zero-Server Client-Side AI ─────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_clientside_ai")
        ui["set_status"]("Client-Side AI: ONNX Web & Transformers.js", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(12, "#C3E88D")
        ui["wait_until"](t0 + 4.2)

        ai_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "Zero-Server Client-Side AI in Browser",
            [
                "Stack   : Workers + WebAssembly + WebGPU",
                "Libs    : ONNX Runtime Web & Transformers.js",
                "Models  : quantized LLM, vision & speech locally!",
                "",
                "Wins    : 1. Instant offline inference",
                "          2. Complete user data privacy",
                "          3. $0 cloud GPU server billing!",
            ],
            "#C3E88D",
            title_size=10.3,
            body_size=7.9,
            line_buff=0.072,
        )
        self.play(FadeIn(ai_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Client-Side AI", "#C3E88D", "offline | private | $0 GPU bill")
        ui["set_trace"]("Quantized ML models run privately in-browser!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: GRAND SERIES FINALE!", "#C3E88D")
        self.play(FadeOut(ai_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_wasm_webgpu_ai_notes.png"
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
            "1. Wasm = near-native CPU\n"
            "2. WebGPU = WGSL GPU math\n"
            "3. ONNX / Transformers.js\n"
            "4. Offline, private local AI",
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

        ui["set_mode_vars"]("Segment 8 Ep 3 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: GRAND FINALE — Architecture & Security!", "#C3E88D")
        ui["wait_until"](t0 + 16.6)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "33_js_wasm_webgpu_ai_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSWasmWebGPUAIEnglish().render()
