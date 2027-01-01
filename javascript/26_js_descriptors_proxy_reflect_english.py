"""Full HD English JavaScript Tutorial (Segment 6 Finale, Ep 25): Descriptors, Getters/Setters, Proxy & Reflect.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/26_js_descriptors_proxy_reflect_english/``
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
    "seg_01_intro_descriptors",
    "seg_02_freeze_seal",
    "seg_03_getters_setters",
    "seg_04_proxy_reflect",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_descriptors": [
        ("Segment 6 Finale! Descriptors, Getters, Proxy & Reflect.", 0.00, 11.62),
        ("3 secret flags: writable, enumerable & configurable!", 11.62, 19.45),
        ("Inspect & lock flags via Object.defineProperty().", 19.45, 27.792),
    ],
    "seg_02_freeze_seal": [
        ("writable:false, enumerable:false, configurable:false.", 0.00, 14.80),
        ("Object.seal() locks shape; Object.freeze() is read-only!", 14.80, 26.952),
    ],
    "seg_03_getters_setters": [
        ("Getters compute live values as clean property reads.", 0.00, 12.45),
        ("Setters validate or reject assignments automatically!", 12.45, 26.400),
    ],
    "seg_04_proxy_reflect": [
        ("Proxy intercepts get/set traps (powers Vue 3 reactivity!).", 0.00, 15.10),
        ("Always pair traps with Reflect.get / Reflect.set!", 15.10, 27.024),
    ],
    "seg_05_summary_qr": [
        ("Segment 6 Complete! Prototypes, Classes, this & Proxy!", 0.00, 12.62),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Seg 7!", 12.62, 28.056),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Property Descriptors & Freeze", "#82AAFF"),
    ("Object.defineProperty(cfg, 'id', {", "#4ECDC4"),
    ("  value: 1, writable: false, enumerable: false", "#FFD166"),
    ("});", "#4ECDC4"),
    ("Object.freeze(cfg);  // shallow read-only!", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Getter / Setter Validation", "#82AAFF"),
    ("const user = { first: 'Asha', last: 'Roy',", "#C3E88D"),
    ("  get fullName() { return this.first+' '+this.last; }", "#FFD166"),
    ("};", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 3. Proxy + Reflect Reactive Trap", "#82AAFF"),
    ("const safe = new Proxy(user, {", "#4ECDC4"),
    ("  get(t, k, r) { return Reflect.get(t, k, r); },", "#C3E88D"),
    ("  set(t, k, v, r) { return Reflect.set(t, k, v, r); }", "#C3E88D"),
    ("});", "#4ECDC4"),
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


class JSDescriptorsProxyReflectEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "26_js_descriptors_proxy_reflect_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Descriptors, Proxy & Reflect",
            "Segment 6 Finale • Metaprogramming & Reactivity",
            "VS Code • proxy_reflect.js",
            "Descriptors, Getters/Setters & Metaprogramming",
            "Mode: Property Descriptors",
            "writable | enumerable | configurable",
            "Every JS property carries 3 hidden descriptor flags!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.6,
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

        # ── SEG 1: 3 Secret Property Descriptor Flags ─────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_descriptors")
        line_hl.move_to(np.array([LEFT_X, line_ys[2], 0.0]))
        ui["wait_until"](t0 + 11.4)

        desc_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "3 Hidden Property Descriptor Flags",
            [
                "writable      -> can value be reassigned?",
                "enumerable    -> shows in Object.keys() / loops?",
                "configurable  -> can key be deleted / redefined?",
                "",
                "Inspect: Object.getOwnPropertyDescriptor(obj, key)",
                "Lock   : Object.defineProperty(obj, key, flags)",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.1,
            line_buff=0.075,
        )
        self.play(FadeIn(desc_c, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Object.seal() vs Object.freeze() ───────────────────────
        t0, end_t = ui["start_voice"]("seg_02_freeze_seal")
        ui["set_status"]("Locking Objects: seal() vs freeze()", "#FFD166")
        self.play(FadeOut(desc_c), run_time=0.4)
        move_hl(4, "#C3E88D")
        ui["wait_until"](t0 + 13.0)

        seal_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Object.seal(obj)",
            [
                "No adding new keys",
                "No deleting keys",
                "",
                "Existing values",
                "CAN still change!",
                "",
                "Locks object shape",
            ],
            "#FFD166",
            title_size=10.4,
            body_size=8.2,
            line_buff=0.072,
        )
        freeze_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Object.freeze(obj)",
            [
                "No adding/deleting",
                "No value edits!",
                "",
                "Shallow read-only",
                "(nested objs mutable)",
                "",
                "Strict mode -> TypeError",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=8.1,
            line_buff=0.072,
        )
        seg2_grp = VGroup(seal_c, freeze_c)
        self.play(FadeIn(seg2_grp, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("seal() vs freeze()", "#FFD166", "shallow lock vs read-only")
        ui["set_trace"]("Object.freeze() is shallow — nested objects mutate!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: Getters & Setters ──────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_getters_setters")
        ui["set_status"]("Computed Getters & Validating Setters", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(8, "#FFD166")
        ui["wait_until"](t0 + 4.0)

        get_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Getter: get fullName()",
            [
                "Reads like plain data:  user.fullName",
                "Computes live value on every access (zero stale cache)!",
            ],
            "#4ECDC4",
            title_size=10.6,
            body_size=8.2,
        )
        self.play(FadeIn(get_c, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 12.4)

        set_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Setter: set age(value)",
            [
                "Intercepts assignments:  user.age = -5",
                "Validate, normalize, or throw RangeError immediately!",
                "Encapsulation without changing caller property syntax.",
            ],
            "#C3E88D",
            title_size=10.6,
            body_size=8.2,
        )
        seg3_grp = VGroup(get_c, set_c)
        self.play(FadeIn(set_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Getters & Setters", "#4ECDC4", "live compute + validation")
        ui["set_trace"]("Clean property syntax with guarded internal logic!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Proxy & Reflect ────────────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_proxy_reflect")
        ui["set_status"]("Proxy Traps & Reflect (Vue 3 Engine!)", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(13, "#C3E88D")
        ui["wait_until"](t0 + 4.7)

        proxy_c = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            6.08,
            2.38,
            "new Proxy(target, handler) + Reflect",
            [
                "Intercept reads/writes via get() & set() traps!",
                "Powers Vue 3 reactivity, validation & logging.",
                "",
                "  get(t, k, r)    { return Reflect.get(t, k, r); }",
                "  set(t, k, v, r) { return Reflect.set(t, k, v, r); }",
                "",
                "Always pair with Reflect to keep 'receiver' intact!",
            ],
            "#4ECDC4",
            title_size=10.4,
            body_size=8.0,
            line_buff=0.072,
        )
        self.play(FadeIn(proxy_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Proxy + Reflect", "#C3E88D", "reactive traps + default ops")
        ui["set_trace"]("Reflect preserves default semantics & receivers!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Segment 6 Complete + Roadmap QR Card ───────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Segment 6 Complete • Next: Segment 7!", "#C3E88D")
        self.play(FadeOut(proxy_c), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_descriptors_proxy_reflect_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.56
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.10, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Segment 6 Complete!", font="Consolas", font_size=12.2, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.50, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Prototypes & chain lookup\n"
            "2. Classes, #fields & super()\n"
            "3. 'this', call/apply/bind\n"
            "4. Descriptors, Proxy/Reflect",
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

        ui["set_mode_vars"]("Segment 6 Complete!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: Seg 7 — Iterators, Generators & Symbols!", "#C3E88D")
        ui["wait_until"](t0 + 16.7)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "26_js_descriptors_proxy_reflect_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSDescriptorsProxyReflectEnglish().render()
