"""English Complexity Series Part 5 (4K): All Growth Classes & Constraint-to-Complexity TLE Cheat Sheet (10^8 Ops Rule)."""

from pathlib import Path
import sys
import numpy as np
from manim import *

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from common.digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)
from common.excel_common import (
    make_excel_formula_bar,
    make_excel_sheet,
    make_range_box,
    make_syntax_bar,
)

SEGMENT_IDS = [
    "seg_01_hierarchy",
    "seg_02_10e8_rule",
    "seg_03_constraints_n",
    "seg_04_large_n",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_hierarchy": [
        ("Welcome to Coder & AccoTax! Complexity Part 5: Growth Classes & Constraints.", 0.000, 14.000),
        ("Order: O(1) < loglogN < logN < √N < N < N log N < N^2 < 2^N < O(N!)!", 14.000, 32.784),
    ],
    "seg_02_10e8_rule": [
        ("1 Second CPU Limit ≈ 10^8 (100 Million) Simple Operations!", 0.000, 13.500),
        ("Total Ops <= 10^8 => Accepted (AC) | Over 10^8 => Time Limit Exceeded (TLE)!", 13.500, 27.048),
    ],
    "seg_03_constraints_n": [
        ("N <= 10 -> O(N!) (3.6M) | N <= 20 -> O(2^N) (1M Bitmask / Backtrack)!", 0.000, 15.000),
        ("N <= 500 -> O(N^3) (1.25x10^8) | N <= 5,000 -> O(N^2) (2.5x10^7 Safe)!", 15.000, 28.608),
    ],
    "seg_04_large_n": [
        ("N = 10^5: O(N^2) = 10^10 (~100s TLE!) -> MUST use O(N) or O(N log N)!", 0.000, 15.000),
        ("N = 10^9: Even O(N) TLEs -> Only O(√N) (~31,622), O(log N), or O(1)!", 15.000, 29.568),
    ],
    "seg_05_summary_qr": [
        ("N=1000 Scale: O(1)=1, log=10, √N=32, N=1k, NlogN=10k, N^2=1M!", 0.000, 14.500),
        ("Scan QR or visit codernaccotax.co.in for our Growth Atlas & Constraint Solver!", 14.500, 26.616),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. CPU Speed Rule (1-Second Time Limit):", "#82AAFF"),
    ("// 1 Second ≈ 10^8 (100,000,000) simple ops!", "#C3E88D"),
    ("// Ops <= 10^8 -> AC | Ops > 10^8 -> TLE!", "#FF6B6B"),
    ("// 2. Reverse-Engineer Algo from Input N:", "#FFD166"),
    ("N <= 10       => O(N!)      [10! = 3.6M -> OK]", "#C792EA"),
    ("N <= 20       => O(2^N)     [2^20 = 1.0M -> OK]", "#C792EA"),
    ("N <= 500      => O(N^3)     [500^3 = 1.25e8]", "#FFD166"),
    ("N <= 5,000    => O(N^2)     [5k^2 = 2.5e7 -> OK]", "#4ECDC4"),
    ("N <= 100,000  => O(N log N) [10^5*17 = 1.7M OK]", "#C3E88D"),
    ("N <= 10^9     => O(sqrt N)  [sqrt(1e9) = 31,622]", "#7CE0F7"),
    ("N <= 10^18    => O(log N) or O(1) Formula!", "#C3E88D"),
    ("// 3. Trap: Using O(N^2) at N = 10^5:", "#FF6B6B"),
    ("// (10^5)^2 = 10^10 ops => ~100 Seconds = TLE!", "#FF6B6B"),
    ("// Check Constraints BEFORE coding your solution!", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Max N", "Target Big-O", "Max Ops", "Est Time", "Verdict"],
    ["N <= 10", "O(N!)", "3.6 x 10^6", "~0.04s", "PASS (AC)"],
    ["N <= 20", "O(2^N)", "1.0 x 10^6", "~0.01s", "PASS (AC)"],
    ["N <= 500", "O(N^3)", "1.25 x 10^8", "~1.0s", "Borderln"],
    ["N <= 5,000", "O(N^2)", "2.5 x 10^7", "~0.25s", "PASS (AC)"],
    ["N = 10^5", "O(N^2) BAD!", "1.0 x 10^10", "~100s!", "TLE!!"],
    ["N = 10^5", "O(N log N)", "1.7 x 10^6", "~0.02s", "PASS (AC)"],
    ["N = 10^9", "O(sqrt N)", "31,622", "<0.001s", "PASS (AC)"],
    ["N = 10^18", "O(log N)/O(1)", "60 / 1 ops", "<0.001s", "Instant!"],
]


class TC05GrowthTLEScaleEnglish(Scene):
    """4K English Complexity Part 5: Growth Hierarchy & 10^8 TLE Constraint Cheat Sheet."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_05_growth_tle_scale_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 5: Growth & TLE",
            "Complete Growth Hierarchy, 10^8 Ops/Sec Rule & Constraint Cheat Sheet",
            "10^8 Rule & Constraint Guide",
            "Input Constraint -> Target Big-O",
            "1. Growth Hierarchy: O(1) up to O(N!)",
            "O(1) < loglogN < logN < sqrtN < N < NlogN < N^2 < 2^N < N!",
            "Judge constraints immediately reveal the required Big-O!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="1-Sec", formula="1 Second CPU Limit ≈ 10^8 Simple Ops!"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="N<=20->2^N | N<=5k->N^2 | N=10^5->NlogN | N=10^9->log/sqrt", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Scale @ N=1000: O(1)=1 | logN=10 | sqrtN=32 | N=1k | NlogN=10k | N^2=1M\nAlways plug Max N into your Big-O formula -> keep under 10^8 ops!",
            font="Consolas",
            font_size=6.7,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def sync_step(line_idx: int, col: str, cell_ref: str, formula: str, syntax: str, mode_txt: str, vars_txt: str, trace_txt: str, cells_specs=None, extra_anims=None, run_time: float = 0.45):
            nt = Text(trace_txt, font_size=15.0, color=col).move_to(ui["trace_text"].get_center())
            nb = SurroundingRectangle(nt, color=col, buff=0.13, corner_radius=0.08)
            anims = [
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                Transform(fbar["name_lbl"], Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(fbar["name_box"].get_center())),
                Transform(fbar["formula_lbl"], Text(formula, font="Consolas", font_size=10.0, color=col, weight=BOLD).move_to(fbar["f_anchor"], aligned_edge=LEFT)),
                fbar["outer"].animate.set_stroke(col),
                Transform(sbar["syn_lbl"], Text(syntax, font="Consolas", font_size=6.7, color=col, weight=BOLD).move_to(sbar["s_anchor"], aligned_edge=LEFT)),
                sbar["outer"].animate.set_stroke(col),
                sbar["tag_box"].animate.set_stroke(col),
                Transform(ui["mode_txt"], Text(mode_txt, font_size=13.5, color=col, weight=BOLD).move_to(ui["mode_pill"].get_center())),
                Transform(ui["vars_txt"], Text(vars_txt, font="Consolas", font_size=12.6, color="#EAEAF2").move_to(ui["vars_pill"].get_center())),
                Transform(ui["trace_text"], nt),
                Transform(ui["trace_box"], nb),
            ]
            if cells_specs:
                for addr, val, tc, fc, sc, fsz in cells_specs:
                    rect, txt, pos = cells[addr]
                    nc = Text(val, font="Consolas", font_size=fsz, color=tc, weight=BOLD).move_to(pos).set_z_index(7)
                    anims.append(rect.animate.set_fill(fc, opacity=0.95).set_stroke(sc, width=2.0))
                    anims.append(Transform(txt, nc))
            if extra_anims:
                anims.extend(extra_anims)
            self.play(*anims, run_time=run_time)

        sheet_grp, cells = make_excel_sheet(
            col_labels=["A", "B", "C", "D", "E"],
            col_widths=[1.02, 1.24, 1.16, 0.98, 1.02],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Hierarchy ===
        t0, t_end = ui["start_voice"]("seg_01_hierarchy")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.5)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#C792EA")
        sync_step(
            1, "#C792EA", "Order", "O(1) < loglogN < logN < sqrtN < N < NlogN < N^2 < N!",
            "Each class jumps dramatically as N scales up!",
            "1. Complete Algorithmic Complexity Spectrum",
            "Constant & Log scale gracefully; 2^N & N! explode!",
            "O(1) and O(log N) scale to billions; 2^N explodes!",
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: 10^8 Ops/Sec Rule ===
        t0, t_end = ui["start_voice"]("seg_02_10e8_rule")
        ui["set_status"]("The 1-Second 10^8 Ops Rule (AC vs TLE)", "#FFD166")

        sync_step(
            2, "#FFD166", "10^8", "Ops <= 10^8 -> PASS (AC) | Ops > 10^8 -> TLE!",
            "Modern CPUs execute ~10^8 simple ops per 1 second!",
            "2. 1-Second Judge Limit = 10^8 (100M) Simple Ops",
            "Keep worst-case operations safely below 100,000,000!",
            "Keep worst-case operations under 10^8 to avoid TLE!",
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Small Constraints N<=10..5000 ===
        t0, t_end = ui["start_voice"]("seg_03_constraints_n")
        ui["set_status"]("Small N Constraints: N<=10, N<=20, N<=500, N<=5000", "#4ECDC4")

        b2 = make_range_box(cells, ("A", 2), ("E", 5), color="#4ECDC4")
        sync_step(
            7, "#4ECDC4", "SmallN", "N<=10: N! | N<=20: 2^N | N<=500: N^3 | N<=5k: N^2",
            "Small constraints signal Backtracking, Bitmask or DP!",
            "3. Small N (10..5000) Allowed Complexities",
            "5000^2 = 2.5*10^7 (< 10^8 -> O(N^2) passes easily!)",
            "N <= 20 allows O(2^N); N <= 5000 safely allows O(N^2)!",
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Large N=10^5 & 10^9 ===
        t0, t_end = ui["start_voice"]("seg_04_large_n")
        ui["set_status"]("Large N=10^5 (No N^2!) & Huge N=10^9 (sqrt / log N)", "#FF6B6B")

        b3 = make_range_box(cells, ("A", 6), ("E", 9), color="#FF6B6B")
        sync_step(
            12, "#FF6B6B", "TLE!", "N=10^5: O(N^2) = 10^10 (~100s TLE!) -> Need N log N!",
            "At N=10^9, even O(N) TLEs -> Need O(sqrt N), O(log N)!",
            "4. N=10^5 Needs O(N log N) | N=10^9 Needs O(log/sqrt)",
            "10^5*17 = 1.7M (PASS) | sqrt(10^9) = 31,622 (PASS)",
            "N=10^5 forbids O(N^2); N=10^9 forbids O(N) -> use O(log N)!",
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("N=1000 Scale Recap & Study QR Code", "#C3E88D")

        sync_step(
            0, "#C3E88D", "N=1000", "O(1)=1 | log=10 | sqrt=32 | N=1k | NlogN=10k | N^2=1M",
            "Read problem constraints first to pick the winning Big-O!",
            "5. Constraint Cheat Sheet Mastered!",
            "Next Part 6: Top 6 Common Time Complexity Mistakes!",
            "Always match your Big-O against max input N before coding!",
        )

        ui["wait_until"](t0 + 13.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_05_growth_tle_scale.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR GROWTH ATLAS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 5: Growth & 10^8", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 1-Sec CPU Limit ≈ 10^8 Ops\n"
            "• N <= 20 => O(2^N) | 5k => O(N^2)\n"
            "• N = 10^5 => Need O(N) / O(NlogN)\n"
            "• N = 10^9 => Need O(√N) / O(logN)",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/000_002_all-time-complexity-growth-classes/0",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Growth Atlas Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
            FadeIn(notes_card),
            FadeIn(qr_bg),
            FadeIn(qr_img),
            FadeIn(qr_cap),
            FadeIn(notes_hdr),
            FadeIn(notes_pts),
            FadeIn(url_pill),
            FadeIn(url_txt),
            run_time=0.80,
        )
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Growth Calculator!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_05_growth_tle_scale_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC05GrowthTLEScaleEnglish().render()
