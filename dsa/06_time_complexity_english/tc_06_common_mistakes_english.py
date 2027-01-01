"""English Complexity Series Part 6 (4K): Top 6 Common Time Complexity Mistakes & Traps."""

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
    "seg_01_hidden_library",
    "seg_02_merge_mn",
    "seg_03_while_two_ptr",
    "seg_04_early_break_string",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_hidden_library": [
        ("Welcome to Coder & AccoTax! Complexity Part 6: Top 6 Common Mistakes & Traps!", 0.000, 12.000),
        ("Trap #1: for(i < strlen(s)) rescans string -> O(N^2)! Cache len & pass &ref!", 12.000, 32.736),
    ],
    "seg_02_merge_mn": [
        ("Trap #2: Distinct inputs A[M] & B[N] sequentially => O(M + N) (NOT O(N)!).", 0.000, 14.500),
        ("Matrix with R rows x C cols => O(R * C) — keep distinct dimension variables!", 14.500, 28.416),
    ],
    "seg_03_while_two_ptr": [
        ("Trap #3: Two-Pointer / Sliding Window while inside for -> NOT O(N^2)!", 0.000, 14.000),
        ("Left pointer never resets -> total moves N + N = 2N => Linear O(N)!", 14.000, 25.488),
    ],
    "seg_04_early_break_string": [
        ("Traps #4-5: Immutable s += ch (Py/Java) copies O(N^2) -> use StringBuilder/join!", 0.000, 19.000),
        ("Trap #6: Early break gives Best Case Ω(1), yet Worst Case remains O(N)!", 19.000, 33.936),
    ],
    "seg_05_summary_qr": [
        ("6 Traps: strlen/copy | M+N & R*C | Monotone While | s += ch | Early Break!", 0.000, 14.000),
        ("Scan QR or visit codernaccotax.co.in for interactive Mistake Drills!", 14.000, 25.320),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// Mistake #1: Hidden O(N) Calls & Value Copy:", "#FF6B6B"),
    ("for (i=0; i < strlen(s); i++)   // TRAP: O(N^2)!", "#FF6B6B"),
    ("int n = strlen(s); for(i<n)    // FIX:  O(N)!", "#C3E88D"),
    ("// Mistake #2: Merging Distinct Inputs M & N:", "#FFD166"),
    ("Loop(M) + Loop(N) => O(M+N) | R x C => O(R * C)", "#7CE0F7"),
    ("// Mistake #3: Non-Resetting While Trap:", "#4ECDC4"),
    ("for (r=0; r<N; r++) while(bad) l++; // NOT N^2!", "#C3E88D"),
    ("// l never resets -> total N + N => O(N)!", "#4ECDC4"),
    ("// Mistake #4 & #5: Pass-by-Value & s += ch:", "#C792EA"),
    ("s += ch in loop -> copies 1+2+..+N => O(N^2)!", "#FF6B6B"),
    ("Use list.append + join / StringBuilder => O(N)!", "#C3E88D"),
    ("// Mistake #6: Early break vs Worst Case:", "#FFD166"),
    ("if (a[i] == key) break; // Best=Ω(1), Worst=O(N)", "#82AAFF"),
    ("// Always check hidden costs inside loop headers!", "#7CE0F7"),
]

SHEET_ROWS: list[list[str]] = [
    ["Mistake", "Trap Code", "Student Guess", "True Big-O", "Clean Fix"],
    ["#1 strlen", "i < strlen(s)", "O(N)", "O(N^2)!!", "Cache len=N"],
    ["#2 PassVal", "fn(vector v)", "O(1) call", "O(N) copy!", "Pass &v Ref"],
    ["#3 Seq M,N", "LoopM + LoopN", "O(N)", "O(M + N)", "Keep Vars"],
    ["#4 Matrix", "for(R) for(C)", "O(N^2)", "O(R * C)", "Keep R & C"],
    ["#5 TwoPtr", "for(r) while(l++)", "O(N^2)", "O(N)!", "l No Reset"],
    ["#6 Str += ", "s += ch (Py/Java)", "O(N)", "O(N^2)!", "Join/Buildr"],
    ["#7 Break", "early return", "O(1) always", "Worst O(N)", "Best Ω(1)"],
    ["Summary", "Inspect Headers", "6 Traps!", "100% Clear", "Verified"],
]


class TC06CommonMistakesEnglish(Scene):
    """4K English Complexity Part 6: Top 6 Common Mistakes & Traps."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_06_common_mistakes_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 6: Common Traps",
            "Hidden strlen, Value Copy, M+N vs N, Monotone While & String Concat",
            "Buggy Trap vs Fixed Code",
            "Student Guess vs True Big-O",
            "Mistake #1: Hidden O(N) Inside Loop Headers!",
            "strlen(s) in loop runs O(N) every check => O(N^2)!",
            "Caching n = strlen(s) & passing by ref avoids hidden O(N^2)!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Trap1", formula="for(i < strlen(s)) ==> O(N^2) Trap!"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Check: Hidden Lib | Pass-by-Val | M+N | No-Reset | s+=ch", color="#FF6B6B"
        )
        code_mobs, code_ys = make_aligned_code_block(
            CODE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.5, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#FF6B6B", fill_opacity=0.18, stroke_color="#FF6B6B", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Hidden O(N^2): strlen in loop, vector copy by value, s += ch in Py/Java!\nHidden O(N): Two-Pointers for+while where left NEVER resets to 0!",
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
            col_widths=[0.96, 1.30, 1.08, 1.04, 1.04],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.5,
        )

        # === SEGMENT 1: Hidden strlen & Pass-by-Value ===
        t0, t_end = ui["start_voice"]("seg_01_hidden_library")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 12.0)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#FF6B6B")
        sync_step(
            2, "#C3E88D", "Fix1", "Cache strlen(s) -> O(N) | Pass &vec by Ref!",
            "Avoid calling O(N) helpers or copying vectors inside loops!",
            "1. Hidden O(N^2): strlen in Loop & Copy by Value",
            "for(i<strlen(s)) = O(N^2) | Pass &v for O(1) call!",
            "Store len = strlen(s) outside loop & pass containers by ref!",
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Merging M & N / R x C ===
        t0, t_end = ui["start_voice"]("seg_02_merge_mn")
        ui["set_status"]("Mistake #2: Merging Distinct Variables (O(M + N), O(R * C))", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 4), ("E", 5), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "M+N", "Seq M & N => O(M + N) | Matrix R x C => O(R * C)",
            "Never collapse distinct independent inputs into one N!",
            "2. Separate Inputs: O(M + N) and O(R * C)",
            "Array A[M], B[N] -> O(M+N) | Grid R x C -> O(R*C)",
            "Always preserve separate dimension names M, N, R, C!",
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Non-Resetting While Trap ===
        t0, t_end = ui["start_voice"]("seg_03_while_two_ptr")
        ui["set_status"]("Mistake #3: Two-Pointer While Inside For is O(N)!", "#4ECDC4")

        b3 = make_range_box(cells, ("A", 6), ("E", 6), color="#4ECDC4")
        sync_step(
            6, "#4ECDC4", "TwoPtr", "for(r=0..N) while(bad) l++; => True Big-O = O(N)!",
            "l never decreases or resets -> 2N total pointer moves!",
            "3. Sliding Window / Two Pointers = Linear O(N)",
            "r moves N steps + l moves <= N steps => 2N = O(N)!",
            "Count total pointer advances across the whole run -> O(N)!",
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: String s += ch & Early Break ===
        t0, t_end = ui["start_voice"]("seg_04_early_break_string")
        ui["set_status"]("Mistake #4-6: s += ch Copy O(N^2) & Early Break Trap", "#C792EA")

        b4 = make_range_box(cells, ("A", 7), ("E", 8), color="#C792EA")
        sync_step(
            10, "#C792EA", "Str+=", "s += ch (Py/Java) = O(N^2)! Use StringBuilder/join!",
            "Early break gives Best Ω(1), Worst remains O(N)!",
            "4. Immutable s += ch O(N^2) & Early Break Myth",
            "Use StringBuilder/list.join O(N) | Break != Worst O(1)",
            "Immutable string += copies 1+2+..+N => O(N^2) trap!",
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Part 6 Common Mistakes Summary & Study QR", "#FFD166")

        sync_step(
            13, "#FFD166", "6Traps", "strlen | &ref | M+N | MonotoneWhile | s+=ch | Break",
            "Inspect hidden library costs & variable resets every time!",
            "5. Avoided All 6 Common Complexity Mistakes!",
            "Next Part 7: Recursion Trees & Master Theorem!",
            "Check library costs, input vars, and resets before Big-O!",
        )

        ui["wait_until"](t0 + 13.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_06_common_mistakes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR TRAP LABS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 6: Common Traps", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Hidden strlen/copy => O(N^2)\n"
            "• Distinct M & N => O(M+N), O(R*C)\n"
            "• Non-Resetting While => O(N)\n"
            "• s += ch O(N^2) | Break != Worst",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/000_001_complexity-foundations-cases-and-notations/0",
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
            Transform(ui["right_hdr_lbl"], Text("Study Complexity Traps Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Mistake Drills!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_06_common_mistakes_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC06CommonMistakesEnglish().render()
