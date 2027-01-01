"""English Complexity Series Part 10 (4K): Amortized Analysis (Dynamic Array 2x, Multi-Pop Stack, Monotonic Deque)."""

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
    "seg_01_amortized_intro",
    "seg_02_dynamic_array",
    "seg_03_multipop_stack",
    "seg_04_two_pointers_deque",
    "seg_05_amortized_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_amortized_intro": [
        ("Welcome to Coder & AccoTax! Complexity Part 10: Amortized Analysis!", 0.000, 13.500),
        ("Even with rare O(N) vector resizes, average cost per push stays O(1)!", 13.500, 25.992),
    ],
    "seg_02_dynamic_array": [
        ("Dynamic Array 2x Growth: N cheap inserts + (1+2+4+..+N/2) < N copy cost!", 0.000, 19.500),
        ("Total Work < 2N for N pushes => Amortized Cost = 2N / N = O(1)!", 19.500, 36.600),
    ],
    "seg_03_multipop_stack": [
        ("Multi-Pop Stack: Each item is pushed once and popped at most once!", 0.000, 16.000),
        ("Over N ops, total work <= 2N => Amortized O(1) per operation!", 16.000, 30.360),
    ],
    "seg_04_two_pointers_deque": [
        ("Monotonic Deque: inner while-loop pushes & pops each item at most once!", 0.000, 17.500),
        ("Though nested, total pops <= N across entire array => Strict O(N)!", 17.500, 29.952),
    ],
    "seg_05_amortized_summary_qr": [
        ("3 Methods: Aggregate (Total/N) | Accounting (Credits) | Potential (Phi)!", 0.000, 16.500),
        ("Scan QR or visit codernaccotax.co.in for Amortized Visuals & Drills!", 16.500, 25.440),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Dynamic Array 2x Doubling -> O(1) Amortized:", "#C3E88D"),
    ("void push_back(x) { if(sz==cap) resize(2*cap); }", "#C3E88D"),
    ("// Copy sum: 1+2+4+...+N/2 < N => Total < 2N!", "#7CE0F7"),
    ("// 2. Multi-Pop Stack -> O(1) Amortized per Op:", "#82AAFF"),
    ("void multiPop(k) { while(!st.empty() && k--) pop(); }", "#82AAFF"),
    ("// Each item pushed once & popped <= once => 2N!", "#4ECDC4"),
    ("// 3. Two Pointers & Monotonic Deque -> O(N) Total:", "#FFD166"),
    ("for (int r = 0; r < n; r++) {", "#FFD166"),
    ("    while (!dq.empty() && dq.back() < a[r])", "#C792EA"),
    ("        dq.pop_back(); // Runs <= N times TOTAL!", "#FF6B6B"),
    ("    dq.push_back(a[r]); // Pushed once!", "#C3E88D"),
    ("} // Total work <= 2N across entire loop!", "#7CE0F7"),
    ("// 3 Proofs: Aggregate, Accounting, Potential", "#C792EA"),
    ("// Occasional O(N) spike averages to O(1)!", "#4ECDC4"),
]

SHEET_ROWS: list[list[str]] = [
    ["Structure / Op", "Worst Single", "N-Op Total", "Amortized", "Why Not N^2?"],
    ["vector::push", "O(N) resize", "N + <N = <2N", "O(1)", "2x Capacity"],
    ["Resize Sum", "Cap: 1,2,4,8..", "Geometric 2^k", "< 2N copies", "Halving Sum"],
    ["multiPop(k)", "O(N) pop all", "Max N pops", "O(1)", "Pop <= Push"],
    ["2-Ptr Window", "While r<N l++", "l <= N, r <= N", "O(1)/step", "Monotonic"],
    ["Mono Deque", "While pop_back", "Max N pops", "O(1)/elem", "1-In 1-Out"],
    ["Aggregate", "Sum all steps", "Total / N", "Exact Avg", "Global Bound"],
    ["Accounting", "Save credits", "1+2=3/push", "Pay Resize", "Non-Neg Bank"],
    ["Potential", "Phi(D_i)-Phi0", "C_i + dPhi", "Energy Fn", "Telescoping"],
]


class TC10AmortizedAnalysisEnglish(Scene):
    """4K English Complexity Part 10: Amortized Analysis."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "tc_10_amortized_analysis_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "Time Complexity Part 10: Amortized Analysis",
            "Dynamic Array 2x Doubling, Multi-Pop Stack, Monotonic Deque & 3 Proof Methods",
            "Amortized Data Structures",
            "Single-Op Spike vs N-Op Total Matrix",
            "1. Occasional Spike vs True Amortized Average",
            "N-1 cheap O(1) ops + 1 resize O(N) => Average O(1) per op!",
            "Amortized complexity measures guaranteed average over ANY op sequence!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Amort", formula="Total Cost of N Ops <= 2N  =>  2N / N = O(1) / op"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Methods: Aggregate (Total/N) | Accounting (Credit) | Potential", color="#C3E88D"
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
            "An inner while-loop inside a for-loop is ONLY O(N) total\nif each element enters once and leaves at most once!",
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
            col_widths=[1.10, 1.12, 1.16, 1.00, 1.04],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.4,
        )

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_amortized_intro")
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
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#C3E88D")
        self.play(Create(r_box), run_time=0.5)
        ui["wait_until"](t_end)

        # === SEGMENT 2: Dynamic Array 2x ===
        t0, t_end = ui["start_voice"]("seg_02_dynamic_array")
        ui["set_status"]("Dynamic Array 2x Doubling: Aggregate Cost = 2N / N = O(1)", "#C3E88D")
        sync_step(
            2, "#C3E88D", "2xGrow", "Copies: 1+2+..+N/2 < N | Total < 2N!",
            "Geometric doubling ensures copies never exceed total pushes!",
            "2. Dynamic Array push_back: O(1) Amortized",
            "Total work <= 2N across N pushes -> 2 ops average per push!",
            "2x resize spreads copy spikes cleanly across O(1) amortized pushes!",
            cells_specs=[((c, 2), v, "#C3E88D", "#142A24", "#C3E88D", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("vector::push", "O(N) resize", "N + <N = <2N", "O(1)", "2x Capacity"))],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Multi-Pop Stack ===
        t0, t_end = ui["start_voice"]("seg_03_multipop_stack")
        ui["set_status"]("Multi-Pop Stack: Total Pops <= Total Pushes => O(1)", "#82AAFF")
        b3 = make_range_box(cells, ("A", 4), ("E", 4), color="#82AAFF")
        sync_step(
            5, "#82AAFF", "StkPop", "Each item: 1 push + <=1 pop => N ops <= 2N!",
            "Single multiPop(k) can be O(N), yet N total ops are O(N)!",
            "3. Multi-Pop Stack: Guaranteed O(1) Amortized",
            "You can never pop an item that wasn't pushed first!",
            "One push + one pop lifetime cap guarantees 2N max work total!",
            cells_specs=[((c, 4), v, "#82AAFF", "#11223A", "#82AAFF", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("multiPop(k)", "O(N) pop all", "Max N pops", "O(1)", "Pop <= Push"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Two Pointers & Monotonic Deque ===
        t0, t_end = ui["start_voice"]("seg_04_two_pointers_deque")
        ui["set_status"]("Two Pointers & Monotonic Deque: Nested Look, O(N) Reality", "#FFD166")
        b4 = make_range_box(cells, ("A", 5), ("E", 6), color="#FFD166")
        sync_step(
            9, "#FFD166", "Deque", "for(r<N) while(dq...) pop_back => <= 2N total!",
            "Right pointer never moves back; deque pops at most N times total!",
            "4. Two Pointers & Monotonic Deque = O(N) Total",
            "Looks like O(N^2) visually, yet runs strictly in O(N)!",
            "Inner while-loop runs at most N times TOTAL across the whole array!",
            cells_specs=[((c, 6), v, "#FFD166", "#2A220A", "#FFD166", 6.4) for c, v in zip(("A", "B", "C", "D", "E"), ("Mono Deque", "While pop_back", "Max N pops", "O(1)/elem", "1-In 1-Out"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: 3 Proof Methods & QR ===
        t0, t_end = ui["start_voice"]("seg_05_amortized_summary_qr")
        ui["set_status"]("Aggregate, Accounting & Potential Methods Mastered", "#C792EA")
        b5 = make_range_box(cells, ("A", 7), ("E", 9), color="#C792EA")
        sync_step(
            12, "#C792EA", "Proofs", "Aggregate (Total/N) | Accounting | Potential (Phi)",
            "Save extra 2 credits per push to pay for future O(N) resize!",
            "5. Three Classic Amortized Proof Techniques",
            "Next Part 11: Class P, NP, NP-Complete & Pseudo-Polynomial!",
            "Aggregate, Accounting, and Potential prove true amortized bounds!",
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 16.0)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_tc_10_amortized_analysis.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR VISUALS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("TC Part 10: Amortized Bounds", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 2x Dynamic Array -> O(1) push\n"
            "• Multi-Pop Stack -> Max 2N ops\n"
            "• Monotonic Deque -> O(N) total\n"
            "• Aggregate, Accounting, Potential",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/010_005_amortized-analysis-and-aggregate-mechanics/10",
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
            Transform(ui["right_hdr_lbl"], Text("Study Amortized Analysis Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Amortized Mechanics!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "tc_10_amortized_analysis_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        TC10AmortizedAnalysisEnglish().render()
