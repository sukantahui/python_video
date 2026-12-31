"""4K/HD English JavaScript Tutorial (Segment 1, Ep 3): Modern Operators (??, ?., ??=, ||=, &&=, Spread/Rest).

Synced with Coder & AccoTax roadmap: https://codernaccotax.co.in/javascript/roadmap
Audio directory: ``media/audio/04_js_operators_modern_english/``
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
    "seg_01_intro_nullish",
    "seg_02_optional_chaining",
    "seg_03_logical_assignment",
    "seg_04_spread_rest",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_nullish": [
        ("Welcome back! Today: Modern JavaScript Operators (??, ?., ...).", 0.00, 14.12),
        ("Logical || treats 0, \"\", false as missing -> 0 || 100 returns 100!", 14.12, 28.23),
        ("Nullish ?? only falls back on null / undefined -> 0 stays 0!", 28.23, 39.528),
    ],
    "seg_02_optional_chaining": [
        ("Optional Chaining (?.) safely reads nested properties (no crash!).", 0.00, 13.76),
        ("user?.address?.pin returns undefined instead of a TypeError.", 13.76, 23.84),
        ("Also works on calls: user.greet?.() & pairs cleanly with ?? 'N/A'.", 23.84, 34.704),
    ],
    "seg_03_logical_assignment": [
        ("ES2021 Logical Assignment combines logic + assignment concisely.", 0.00, 8.44),
        ("??= assigns only on null / undefined: null->10, 0 stays 0.", 8.44, 21.14),
        ("||= replaces any falsy (0->10); &&= updates only truthy ('hi'->'updated').", 21.14, 37.944),
    ],
    "seg_04_spread_rest": [
        ("Spread vs Rest — both use three dots (...), opposite directions!", 0.00, 6.75),
        ("Spread unpacks: [...[1, 2], ...[3, 4]] -> fresh [1, 2, 3, 4].", 6.75, 26.29),
        ("Rest collects params: total(10, 20, 30) -> returns 60!", 26.29, 38.952),
    ],
    "seg_05_summary_qr": [
        ("Golden Rule: ?? for 0/\"\", ?. for safe reads, ??=/||=/&&=, Spread vs Rest.", 0.00, 20.41),
        ("Scan QR or visit codernaccotax.co.in/javascript/roadmap! Next: Control Flow.", 20.41, 32.784),
    ],
}

JS_CODE_LINES: list[tuple[str, str]] = [
    ("// 1. Logical || vs Nullish Coalescing ??", "#82AAFF"),
    ("0 || 100;                   // 100 (BUG!)", "#FF6B6B"),
    ("0 ?? 100;                   // 0   (safe!)", "#C3E88D"),
    ('"" ?? "Guest";              // ""  (kept)', "#C3E88D"),
    ('null ?? "Guest";            // "Guest"', "#4ECDC4"),
    ("", "#EAEAF2"),
    ("// 2. Optional Chaining (?.)", "#82AAFF"),
    ("user?.profile?.city;        // 'Kolkata'", "#C3E88D"),
    ("user?.address?.pin;         // undefined", "#FFD166"),
    ('user?.address?.pin ?? "N/A";// "N/A"', "#4ECDC4"),
    ("user.greet?.();             // undefined", "#C792EA"),
    ("", "#EAEAF2"),
    ("// 3. ES2021 Logical Assignment", "#82AAFF"),
    ("let a = null; a ??= 10;     // 10", "#4ECDC4"),
    ("let b = 0;    b ??= 10;     // 0", "#C3E88D"),
    ("let c = 0;    c ||= 10;     // 10", "#F78C6C"),
    ('let d = "hi"; d &&= "updated"; // "updated"', "#C792EA"),
    ("", "#EAEAF2"),
    ("// 4. Spread vs Rest (...)", "#82AAFF"),
    ("[...[1, 2], ...[3, 4]];     // [1, 2, 3, 4]", "#4ECDC4"),
    ("const total = (...n) => n.reduce((x,y)=>x+y,0);", "#C3E88D"),
    ("total(10, 20, 30);          // 60", "#FFD166"),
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
    """Build a dark rounded card using Rectangle spacers so blank lines never collapse."""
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
    for ln in lines:
        if ln.strip() == "":
            line_mobs.append(Rectangle(width=0.1, height=0.12, fill_opacity=0.0, stroke_opacity=0.0))
        else:
            line_mobs.append(Text(ln, font="Consolas", font_size=body_size, color="#DCE6F7"))
    body = VGroup(*line_mobs).arrange(DOWN, buff=line_buff, aligned_edge=LEFT)
    body.move_to(np.array([center[0], bg.get_center()[1] - 0.14, 0.0]))
    return VGroup(bg, hdr, body)


class JSOperatorsModernEnglish(Scene):
    """HD/4K English JS Tutorial (Segment 1, Ep 3): Modern Operators."""

    def construct(self):
        root_dir = ROOT_DIR
        audio_dir = root_dir / "media" / "audio" / "04_js_operators_modern_english"
        clip_map = load_audio_clips(audio_dir, SEGMENT_IDS)

        ui = setup_scene_chrome(
            self,
            root_dir,
            "JavaScript: Modern Operators",
            "Segment 1 • Nullish ??, Optional ?., ??=/||=/&&= & Spread/Rest",
            "VS Code • modern_operators.js",
            "Operator Behavior & Results",
            "Mode: || vs ?? (Nullish Coalescing)",
            "Only null & undefined trigger ??",
            "Use ?? for 0/'' defaults -> ?. for nested reads",
            SEGMENT_CUES,
            clip_map,
        )

        code_grp, line_ys = make_aligned_code_block(
            JS_CODE_LINES,
            center_x=LEFT_X,
            top_y=1.96,
            row_step=0.194,
            font_size=8.2,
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

        # ── SEG 1: || vs ?? (Nullish Coalescing) ──────────────────────────
        t0, end_t = ui["start_voice"]("seg_01_intro_nullish")
        line_hl.move_to(np.array([LEFT_X, line_ys[1], 0.0]))
        ui["wait_until"](t0 + 13.8)

        or_card = make_info_card(
            np.array([RIGHT_X - 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Logical OR (||)",
            [
                "Skips ALL falsy values:",
                'false, 0, "", null, undef',
                "",
                "0 || 100     => 100!",
                '"" || "Guest"=> "Guest"',
                "Bug when 0 is valid!",
            ],
            "#FF6B6B",
            title_size=11.6,
            body_size=8.9,
            line_buff=0.075,
        )
        self.play(FadeIn(or_card, shift=UP * 0.12), FadeIn(line_hl), run_time=0.55)
        ui["set_trace"]("|| replaces 0 and '' with fallback value", "#FF6B6B")
        ui["wait_until"](t0 + 27.9)

        move_hl(2, "#C3E88D")
        nullish_card = make_info_card(
            np.array([RIGHT_X + 1.56, 0.72, 0.0]),
            2.96,
            2.38,
            "Nullish (??)",
            [
                "Skips ONLY nullish:",
                "null, undefined",
                "",
                "0 ?? 100      => 0",
                '"" ?? "Guest" => ""',
                "null ?? 'Guest'=>'Guest'",
            ],
            "#C3E88D",
            title_size=11.6,
            body_size=8.8,
            line_buff=0.075,
        )
        self.play(FadeIn(nullish_card, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Nullish Coalescing (??)", "#C3E88D", "0 and '' preserved cleanly")
        ui["set_trace"]("?? keeps 0, '', false; falls back on null/undef", "#C3E88D")
        seg1_grp = VGroup(or_card, nullish_card)
        ui["wait_until"](end_t)

        # ── SEG 2: Optional Chaining (?.) ─────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_02_optional_chaining")
        ui["set_status"]("Optional Chaining (?.) — Safe Deep Reads", "#7CE0F7")
        self.play(FadeOut(seg1_grp), run_time=0.4)
        move_hl(7, "#C3E88D")

        chain_top = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.14,
            "Without ?. vs With ?.",
            [
                "user.address.pin    ==>  TypeError: Cannot read 'pin'",
                "user?.address?.pin  ==>  undefined  (no crash!)",
            ],
            "#7CE0F7",
            title_size=11.8,
            body_size=9.1,
        )
        self.play(FadeIn(chain_top, shift=RIGHT * 0.12), run_time=0.5)
        ui["wait_until"](t0 + 13.5)
        move_hl(8, "#FFD166")
        ui["set_trace"]("Stops early and returns undefined if nullish", "#FFD166")
        ui["wait_until"](t0 + 23.6)

        move_hl(10, "#C792EA")
        chain_call = make_info_card(
            np.array([RIGHT_X - 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Optional Call ?.( )",
            [
                "user.greet?.()",
                "Calls only if function",
                "else => undefined",
            ],
            "#C792EA",
            title_size=11.2,
            body_size=9.0,
        )
        chain_pair = make_info_card(
            np.array([RIGHT_X + 1.56, -0.02, 0.0]),
            2.96,
            1.28,
            "Pair with ??",
            [
                'user?.address?.pin',
                '  ?? "N/A"',
                'Result => "N/A"',
            ],
            "#4ECDC4",
            title_size=11.2,
            body_size=9.0,
        )
        self.play(FadeIn(chain_call, shift=UP * 0.12), FadeIn(chain_pair, shift=UP * 0.12), run_time=0.55)
        ui["set_mode_vars"]("Safe Reads: ?. + ??", "#4ECDC4", "No crash + clean fallback")
        ui["set_trace"]("Pair ?. with ?? for safe default values", "#4ECDC4")
        seg2_grp = VGroup(chain_top, chain_call, chain_pair)
        ui["wait_until"](end_t)

        # ── SEG 3: ES2021 Logical Assignment ──────────────────────────────
        t0, end_t = ui["start_voice"]("seg_03_logical_assignment")
        ui["set_status"]("ES2021 Logical Assignment: ??=   ||=   &&=", "#F78C6C")
        self.play(FadeOut(seg2_grp), run_time=0.4)
        move_hl(13, "#4ECDC4")
        ui["wait_until"](t0 + 8.2)

        c_nullish = make_info_card(
            np.array([RIGHT_X - 2.12, 0.72, 0.0]),
            1.96,
            2.38,
            "??=",
            [
                "Assign if:",
                "null / undef",
                "",
                "null -> 10",
                "0    -> 0",
            ],
            "#4ECDC4",
            title_size=13.5,
            body_size=9.3,
            line_buff=0.085,
        )
        self.play(FadeIn(c_nullish, shift=UP * 0.12), run_time=0.5)
        ui["set_trace"]("??= keeps 0; sets only null or undefined", "#4ECDC4")
        ui["wait_until"](t0 + 20.9)

        move_hl(15, "#F78C6C")
        c_or = make_info_card(
            np.array([RIGHT_X, 0.72, 0.0]),
            1.96,
            2.38,
            "||=",
            [
                "Assign if:",
                "any falsy",
                "",
                "0    -> 10",
                '""   -> 10',
            ],
            "#F78C6C",
            title_size=13.5,
            body_size=9.3,
            line_buff=0.085,
        )
        move_hl(16, "#C792EA")
        c_and = make_info_card(
            np.array([RIGHT_X + 2.12, 0.72, 0.0]),
            1.96,
            2.38,
            "&&=",
            [
                "Assign if:",
                "truthy",
                "",
                '"hi"->"upd"',
                '""  -> ""',
            ],
            "#C792EA",
            title_size=13.5,
            body_size=9.3,
            line_buff=0.085,
        )
        self.play(FadeIn(c_or, shift=UP * 0.12), FadeIn(c_and, shift=UP * 0.12), run_time=0.6)
        ui["set_mode_vars"]("Logical Assignment (ES2021)", "#F78C6C", "a ??= b | a ||= b | a &&= b")
        ui["set_trace"]("||= replaces falsy; &&= updates truthy only", "#C792EA")
        seg3_grp = VGroup(c_nullish, c_or, c_and)
        ui["wait_until"](end_t)

        # ── SEG 4: Spread vs Rest (...) ───────────────────────────────────
        t0, end_t = ui["start_voice"]("seg_04_spread_rest")
        ui["set_status"]("Spread vs Rest (...) — Unpack vs Collect", "#C3E88D")
        self.play(FadeOut(seg3_grp), run_time=0.4)
        move_hl(19, "#4ECDC4")
        ui["wait_until"](t0 + 6.5)

        spread_card = make_info_card(
            np.array([RIGHT_X, 1.38, 0.0]),
            6.08,
            1.18,
            "Spread (...expr) — UNPACKS Elements",
            [
                "const merged = [...[1, 2], ...[3, 4]];",
                "==>  [1, 2, 3, 4]   (fresh copy, no mutation)",
            ],
            "#4ECDC4",
            title_size=11.8,
            body_size=9.6,
        )
        self.play(FadeIn(spread_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["set_trace"]("Spread unpacks arrays/objects cleanly", "#4ECDC4")
        ui["wait_until"](t0 + 26.0)

        move_hl(21, "#FFD166")
        rest_card = make_info_card(
            np.array([RIGHT_X, -0.02, 0.0]),
            6.08,
            1.18,
            "Rest (...params) — COLLECTS Arguments",
            [
                "const total = (...n) => n.reduce((x,y) => x+y, 0);",
                "total(10, 20, 30)  ==>  60   (n = [10, 20, 30])",
            ],
            "#C3E88D",
            title_size=11.8,
            body_size=9.3,
        )
        self.play(FadeIn(rest_card, shift=RIGHT * 0.12), run_time=0.5)
        ui["set_mode_vars"]("Three Dots (...): Context Rules", "#C3E88D", "Spread unpacks | Rest collects")
        ui["set_trace"]("total(10, 20, 30) collects args -> returns 60", "#FFD166")
        seg4_grp = VGroup(spread_card, rest_card)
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
        qr_path = root_dir / "assets" / "qr_js_operators_modern_notes.png"
        qr_mobs = VGroup()
        if qr_path.exists():
            qr_img = ImageMobject(str(qr_path)).set_z_index(12)
            qr_img.height = 1.68
            qr_img.move_to(qr_bg.get_center())
            qr_cap = Text("SCAN FOR JS ROADMAP", font="Consolas", font_size=7.0, color="#FFD166", weight=BOLD).move_to(
                np.array([RIGHT_X - 1.92, -0.22, 0.0])
            ).set_z_index(11)
            qr_mobs = VGroup(qr_bg, qr_cap)

        notes_hdr = Text("Golden Rule: Operators", font="Consolas", font_size=12.6, color="#C3E88D", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "1. Use ?? when 0 or '' is valid\n"
            "2. Guard nested reads with ?.\n"
            "3. Prefer ??= / ||= / &&= shortcuts\n"
            "4. Spread unpacks | Rest collects",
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

        ui["set_mode_vars"]("Modern JS Operators Mastery", "#C3E88D", "codernaccotax.co.in/javascript/roadmap")
        anims = [FadeIn(notes_card), FadeIn(notes_hdr), FadeIn(notes_pts), FadeIn(url_pill), FadeIn(url_lbl)]
        if qr_path.exists():
            anims.extend([FadeIn(qr_mobs), FadeIn(qr_img)])
        self.play(*anims, run_time=0.65)
        ui["set_trace"]("Next: Control Flow (if-else, switch, Ternary)", "#C3E88D")
        ui["wait_until"](t0 + 20.2)
        if qr_path.exists():
            self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.9)
        ui["wait_until"](end_t)
        self.wait(0.5)

        export_srt_copies(self, root_dir, "04_js_operators_modern_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        JSOperatorsModernEnglish().render()
