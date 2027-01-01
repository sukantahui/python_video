"""Full HD English JavaScript Tutorial (Segment 6 Ep 1, Ep 22): Prototypes & Prototypal Inheritance.

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/23_js_prototypes_inheritance_english/``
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
    "seg_01_intro_prototypes",
    "seg_02_prototype_chain",
    "seg_03_proto_vs_prototype",
    "seg_04_method_sharing_perf",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_prototypes": [
        ("Segment 6 Ep 1: Prototypes, Classes & Object-Oriented Design!", 0.00, 10.23),
        ("JS objects link directly to other objects via prototypes.", 10.23, 23.83),
        ("Modern class syntax is clean sugar over this exact chain!", 23.83, 32.184),
    ],
    "seg_02_prototype_chain": [
        ("dog.speak() checks dog first, then climbs [[Prototype]].", 0.00, 12.90),
        ("Animal.prototype -> Object.prototype -> null (undefined).", 12.90, 27.192),
    ],
    "seg_03_proto_vs_prototype": [
        ("fn.prototype = shared blueprint | __proto__ = instance link.", 0.00, 17.75),
        ("Never mutate __proto__! Use Object.create & getPrototypeOf.", 17.75, 30.456),
    ],
    "seg_04_method_sharing_perf": [
        ("10,000 instances share ONE prototype method in memory!", 0.00, 18.30),
        ("Use Object.hasOwn(obj, key) to check own vs inherited.", 18.30, 27.840),
    ],
    "seg_05_summary_qr": [
        ("Mastered: prototype chain, [[Prototype]], shared methods!", 0.00, 15.33),
        ("Scan QR: codernaccotax.co.in/javascript/roadmap | Next: Classes!", 15.33, 29.664),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Constructor & Shared Prototype", "#82AAFF"),
    ("function Animal(name) { this.name = name; }", "#C3E88D"),
    ("Animal.prototype.speak = function() {", "#C3E88D"),
    ("  return this.name + ' makes a sound';", "#C3E88D"),
    ("};", "#C3E88D"),
    ("", "#EAEAF2"),
    ("// 2. Clean Inheritance (Object.create)", "#82AAFF"),
    ("const dog = Object.create(Animal.prototype);", "#4ECDC4"),
    ("dog.name = 'Rex';", "#4ECDC4"),
    ("dog.speak();  // walked up chain!", "#FFD166"),
    ("", "#EAEAF2"),
    ("// 3. Inspect Link & Own Properties", "#82AAFF"),
    ("Object.getPrototypeOf(dog) === Animal.prototype;", "#4ECDC4"),
    ("Object.hasOwn(dog, 'name');   // true", "#C3E88D"),
    ("Object.hasOwn(dog, 'speak');  // false", "#F78C6C"),
    ("// Never mutate dog.__proto__ in prod!", "#FF6B6B"),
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


def make_chain_node(center: np.ndarray, width: float, height: float, label: str, sub: str, accent: str) -> VGroup:
    """Create a sleek prototype-chain node box."""
    box = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.08,
        fill_color="#111C35",
        fill_opacity=0.98,
        stroke_color=accent,
        stroke_width=1.5,
    ).move_to(center).set_z_index(11)
    lbl = Text(label, font="Consolas", font_size=8.6, color=accent, weight=BOLD).move_to(
        np.array([center[0] - 1.05, center[1], 0.0])
    ).set_z_index(12)
    sub_txt = Text(sub, font="Consolas", font_size=7.6, color="#DCE6F7").move_to(
        np.array([center[0] + 1.15, center[1], 0.0])
    ).set_z_index(12)
    # Center single-line nicely if label is wide
    lbl.align_to(box.get_left() + RIGHT * 0.22, LEFT)
    sub_txt.align_to(box.get_right() + LEFT * 0.22, RIGHT)
    return VGroup(box, lbl, sub_txt)


class JSPrototypesInheritanceEnglish(Scene):
    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "23_js_prototypes_inheritance_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Prototypes & Inheritance",
            "Segment 6 Ep 1 • [[Prototype]] Chain & Shared Methods",
            "VS Code • prototypes.js",
            "Prototype Chain & Memory Layout",
            "Mode: Prototypal Delegation",
            "Objects link directly to objects",
            "class syntax is clean sugar over prototypes!",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.90,
            row_step=0.228,
            font_size=6.8,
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

        # ── SEG 1: Classical OOP vs Prototypal Inheritance ───────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_prototypes")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 10.2)

        cls_c = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Classical (Java / C++)",
            [
                "Classes = blueprints",
                "Copied to instances",
                "",
                "Fixed hierarchy",
                "Defined at compile time",
                "",
                "Rigid inheritance tree",
            ],
            "#F78C6C",
            title_size=9.8,
            body_size=8.2,
            line_buff=0.072,
        )
        proto_c = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "JavaScript (Prototypes)",
            [
                "Objects -> objects!",
                "Delegated lookup chain",
                "",
                "Dynamic & flexible",
                "Shared live methods",
                "",
                "class = syntax sugar",
            ],
            "#C3E88D",
            title_size=9.6,
            body_size=8.2,
            line_buff=0.072,
        )
        seg1_grp = VGroup(cls_c, proto_c)
        self.play(FadeIn(seg1_grp, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["wait_until"](end_t)

        # ── SEG 2: Prototype Chain Lookup Diagram ─────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_prototype_chain")
        ui["set_status"]("Walking the Prototype Chain", "#FFD166")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(9, "#FFD166")

        chain_bg = RoundedRectangle(
            width=6.08,
            height=2.50,
            corner_radius=0.10,
            fill_color="#0D1528",
            fill_opacity=0.96,
            stroke_color="#4ECDC4",
            stroke_width=1.6,
        ).move_to(np.array([RIGHT_X, 0.68, 0.0])).set_z_index(10)

        n1 = make_chain_node(np.array([RIGHT_X, 1.58, 0.0]), 5.44, 0.38, "dog", "{ name: 'Rex' }  (no speak)", "#FFD166")
        a1 = Arrow(
            np.array([RIGHT_X, 1.38, 0.0]),
            np.array([RIGHT_X, 1.13, 0.0]),
            buff=0.02, stroke_width=2.0, max_tip_length_to_length_ratio=0.35, color="#4ECDC4",
        ).set_z_index(12)
        l1 = Text("[[Prototype]]", font="Consolas", font_size=6.8, color="#7CE0F7").move_to(
            np.array([RIGHT_X + 0.88, 1.255, 0.0])
        ).set_z_index(12)

        n2 = make_chain_node(np.array([RIGHT_X, 0.94, 0.0]), 5.44, 0.38, "Animal.prototype", "{ speak() }  <- MATCH!", "#C3E88D")
        a2 = Arrow(
            np.array([RIGHT_X, 0.74, 0.0]),
            np.array([RIGHT_X, 0.49, 0.0]),
            buff=0.02, stroke_width=2.0, max_tip_length_to_length_ratio=0.35, color="#8892B0",
        ).set_z_index(12)
        l2 = Text("[[Prototype]]", font="Consolas", font_size=6.8, color="#8892B0").move_to(
            np.array([RIGHT_X + 0.88, 0.615, 0.0])
        ).set_z_index(12)

        n3 = make_chain_node(np.array([RIGHT_X, 0.30, 0.0]), 5.44, 0.38, "Object.prototype", "{ toString(), hasOwn() }", "#82AAFF")
        a3 = Arrow(
            np.array([RIGHT_X, 0.10, 0.0]),
            np.array([RIGHT_X, -0.14, 0.0]),
            buff=0.02, stroke_width=2.0, max_tip_length_to_length_ratio=0.35, color="#FF6B6B",
        ).set_z_index(12)

        n4 = make_chain_node(np.array([RIGHT_X, -0.31, 0.0]), 5.44, 0.34, "null", "end of chain -> undefined", "#FF6B6B")

        self.play(FadeIn(chain_bg), FadeIn(n1, shift=DOWN * 0.08), run_time=0.45)
        ui["wait_until"](t0 + 6.0)
        self.play(GrowArrow(a1), FadeIn(l1), FadeIn(n2, shift=DOWN * 0.08), run_time=0.5)
        ui["wait_until"](t0 + 12.9)
        self.play(GrowArrow(a2), FadeIn(l2), FadeIn(n3, shift=DOWN * 0.08), run_time=0.5)
        ui["wait_until"](t0 + 17.1)
        self.play(GrowArrow(a3), FadeIn(n4, shift=DOWN * 0.08), run_time=0.45)
        seg2_grp = VGroup(chain_bg, n1, a1, l1, n2, a2, l2, n3, a3, n4)
        ui["set_mode_vars"]("Lookup Trail", "#FFD166", "dog -> Animal -> Object -> null")
        ui["set_trace"]("Stops at first match or returns undefined at null", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 3: fn.prototype vs __proto__ ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_proto_vs_prototype")
        ui["set_status"]("prototype vs __proto__ (Interview Trap)", "#4ECDC4")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(7, "#4ECDC4")
        ui["wait_until"](t0 + 4.4)

        p_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "fn.prototype  (On Constructor Functions)",
            [
                "Holds shared methods for newly created instances.",
                "e.g. Animal.prototype.speak = function() { ... };",
            ],
            "#C3E88D",
            title_size=10.4,
            body_size=8.4,
        )
        self.play(FadeIn(p_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 15.0)

        move_hl(15, "#FF6B6B")
        p_bot = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "obj.__proto__  (Internal [[Prototype]] Link)",
            [
                "Legacy accessor pointing up to the parent object.",
                "Mutating __proto__ breaks V8 inline caches (SLOW)!",
                "Use: Object.create(proto) & Object.getPrototypeOf()",
            ],
            "#FF6B6B",
            title_size=10.2,
            body_size=8.2,
        )
        seg3_grp = VGroup(p_top, p_bot)
        self.play(FadeIn(p_bot, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("prototype vs Link", "#4ECDC4", "avoid mutating __proto__")
        ui["set_trace"]("Use Object.create() & Object.getPrototypeOf()!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 4: Memory Sharing & Object.hasOwn ─────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_method_sharing_perf")
        ui["set_status"]("Shared Methods & Object.hasOwn()", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(2, "#C3E88D")
        ui["wait_until"](t0 + 3.0)

        mem_c = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "10,000 User Instances — Memory Comparison",
            [
                "Per-instance fn : 10,000 duplicate copies (bloat!)",
                "Shared prototype: 1 single function in RAM (fast!)",
            ],
            "#FFD166",
            title_size=10.3,
            body_size=8.4,
        )
        self.play(FadeIn(mem_c, shift=UP * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 18.2)

        move_hl(13, "#C3E88D")
        own_c = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.28,
            "Object.hasOwn(obj, key) — Safe Own Check",
            [
                "Object.hasOwn(dog, 'name')   -> true  (own key)",
                "Object.hasOwn(dog, 'speak')  -> false (inherited)",
                "Safer than obj.hasOwnProperty() on null prototypes!",
            ],
            "#4ECDC4",
            title_size=10.2,
            body_size=8.2,
        )
        seg4_grp = VGroup(mem_c, own_c)
        self.play(FadeIn(own_c, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Shared Memory", "#C3E88D", "1 method | 10,000 objects")
        ui["set_trace"]("Object.hasOwn() separates own vs inherited keys!", "#C3E88D")
        ui["wait_until"](end_t)

        # ── SEG 5: Summary + Roadmap QR Card ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Summary • Next: ES6 Classes & #private", "#C3E88D")
        self.play(FadeOut(seg4_grp), FadeOut(line_hl), run_time=0.4)

        notes_card = RoundedRectangle(
            width=6.28, height=2.66, corner_radius=0.12, fill_color="#0F182D", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.74, height=1.74, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.92, 0.0])).set_z_index(11)
        qr_path = root_dir / "assets" / "qr_js_prototypes_inheritance_notes.png"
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
            "1. Chain ends at null\n"
            "2. prototype != __proto__\n"
            "3. Share methods = less RAM\n"
            "4. Check via Object.hasOwn()",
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

        ui["set_mode_vars"]("Segment 6 Ep 1 Done!", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Up Next: ES6 Classes, #private Fields & extends!", "#C3E88D")
        ui["wait_until"](t0 + 15.2)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "23_js_prototypes_inheritance_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSPrototypesInheritanceEnglish().render()
