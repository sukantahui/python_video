"""Bengali DSA Tutorial (4K): Strings, Trie (Prefix Tree), KMP (LPS Table) & Rabin-Karp Rolling Hash."""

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
    "seg_01_c_strings_trie",
    "seg_02_naive_vs_kmp",
    "seg_03_kmp_lps",
    "seg_04_rabin_karp",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_c_strings_trie": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Strings, Trie, KMP LPS ও Rabin-Karp।", 0.000, 13.642),
        ("Trie Node: 26 child pointers (a..z) + isEnd! 'CAT' ও 'CAR' share করে C->A!", 13.642, 22.440),
        ("Prefix & Word Search চলে word length O(L) সময়ে — Dictionary N যতই বড় হোক!", 22.440, 30.864),
    ],
    "seg_02_naive_vs_kmp": [
        ("Naive Match: Mismatch হলেই text pointer backtrack => Worst Time O(N * M)!", 0.000, 17.027),
        ("KMP Algorithm: Text pointer i কখনো backtrack করে না -> Linear O(N + M)!", 17.027, 30.744),
    ],
    "seg_03_kmp_lps": [
        ("LPS (Longest Proper Prefix = Suffix) for 'ABABCABAB': [0,0,1,2,0,1,2,3,4]!", 0.000, 18.097),
        ("Mismatch at j=4 ('C') => jump j = lps[3] = 2 (no reset to 0)!", 18.097, 26.056),
        ("'ABABCABAB' matched in Text at index 10 in O(N + M) Linear Time!", 26.056, 33.744),
    ],
    "seg_04_rabin_karp": [
        ("Rabin-Karp Rolling Hash (base=256, mod=101): Slide window in O(1) Hash Update!", 0.000, 18.516),
        ("Hash match হলেই exact compare => Average O(N + M) for Multi-Pattern Search!", 18.516, 32.544),
    ],
    "seg_05_summary_qr": [
        ("Summary: Autocomplete=Trie O(L) | KMP LPS=O(N+M) | Rolling Hash=Rabin-Karp!", 0.000, 14.040),
        ("পূর্ণাঙ্গ কোড ও KMP/Trie Visualizer পেতে QR Scan বা codernaccotax.co.in দেখুন!", 14.040, 22.488),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. C Strings ('\\0') & Trie Prefix Tree O(L):", "#82AAFF"),
    ("struct Trie { Trie *ch[26]; bool isEnd; };", "#C3E88D"),
    ("k = s[i] - 'a'; // 'cat' & 'car' share C->A!", "#7CE0F7"),
    ("// 2. KMP LPS Table Construction O(M):", "#FFD166"),
    ("if (pat[i] == pat[len]) lps[i++] = ++len;", "#C3E88D"),
    ("else if (len) len = lps[len - 1]; // Fallback", "#4ECDC4"),
    ("else lps[i++] = 0;", "#82AAFF"),
    ("// 3. KMP Linear Search O(N + M) [No Backtrack]:", "#C792EA"),
    ("if (txt[i] == pat[j]) { i++; j++; }", "#C792EA"),
    ("if (j == M) { emit(i - j); j = lps[j - 1]; }", "#FFD166"),
    ("else if (txt[i] != pat[j]) j ? j=lps[j-1] : i++;", "#82AAFF"),
    ("// 4. Rabin-Karp O(1) Rolling Hash Slide:", "#4ECDC4"),
    ("h = (256*(h - txt[i]*powD) + txt[i+M]) % 101;", "#C3E88D"),
    ("// Match hash first, verify exact chars on hit!", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Algo", "Structure/Rule", "Dry-Run Trace", "Key Gain", "Time"],
    ["C String", "Null '\\0' end", "strlen takes N", "Track Len", "O(N)"],
    ["TrieTree", "ch[26] + isEnd", "'CAT','CAR': C-A", "Dict Indep", "O(L)"],
    ["Naive", "Backtrack i & j", "Worst 'AAA..AB'", "Slow!", "O(N * M)"],
    ["KMP Rule", "i NEVER moves bk", "Precompute LPS", "Linear!", "O(N + M)"],
    ["KMP LPS", "Pref == Suffix", "ABABCABAB:00120..", "lps[3]=2", "O(M) Pre"],
    ["KMP Hit", "j=4 -> lps[3]=2", "Matched @ idx 10", "Zero Rst", "O(N + M)"],
    ["RabinKrp", "base=256, q=101", "O(1) Slide Hash", "Multi-Pat", "O(N+M)avg"],
    ["Summary", "Trie / KMP / RK", "Auto / Lin / Hash", "Optimal", "O(L)/O(N)"],
]


class DSAStringsTrieBengali(Scene):
    """4K Bengali DSA Tutorial: Strings, Trie, KMP & Rabin-Karp."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "15_dsa_strings_trie_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Strings, Trie, KMP & Rabin-Karp",
            "C Strings ('\\0'), Trie Prefix Tree, KMP LPS Jumps & Rolling Hash",
            "C Trie, LPS & Rolling Hash Code",
            "LPS Table & Pattern Match Trace",
            "1. C Strings ('\\0') & Trie Prefix Tree O(L)",
            "Trie Node: 26 child pointers (a..z) + isEnd flag",
            "CAT & CAR share C->A prefix; Search takes word length O(L)!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Trie", formula="'cat' & 'car' share C->A => O(L)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Trie=O(L) | KMP LPS=O(N+M) | Rabin-Karp=O(1) slide!", color="#C3E88D"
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
            "Autocomplete -> Trie O(L) | Deterministic Linear -> KMP LPS O(N+M)\nMulti-Pattern & Plagiarism Search -> Rabin-Karp Rolling Hash O(N+M)!",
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
            col_widths=[0.96, 1.18, 1.38, 0.94, 0.96],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: C Strings & Trie (33.078s) ===
        t0, t_end = ui["start_voice"]("seg_01_c_strings_trie")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 13.642)
        r_box = make_range_box(cells, ("A", 3), ("E", 3), color="#C3E88D")
        sync_step(
            2, "#C3E88D", "Trie", "C->A shared by 'CAT' & 'CAR' -> O(L) Search!",
            "Word length L only, independent of dictionary size N!",
            "1. Trie Prefix Sharing: Search Time = O(L)",
            "ch[26] + isEnd | Branch at 'T' and 'R'",
            "CAT & CAR share C->A; search runs in O(L) time!",
            cells_specs=[((c, 3), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("TrieTree", "ch[26] + isEnd", "'CAT','CAR': C-A", "Dict Indep", "O(L)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Naive vs KMP (31.598s) ===
        t0, t_end = ui["start_voice"]("seg_02_naive_vs_kmp")
        ui["set_status"]("Naive O(N*M) vs KMP Linear O(N + M)", "#FF6B6B")

        b2 = make_range_box(cells, ("A", 4), ("E", 5), color="#FF6B6B")
        sync_step(
            8, "#FF6B6B", "KMP", "Naive backtracks i => O(N*M) | KMP: O(N + M)!",
            "KMP NEVER moves text pointer i backwards!",
            "2. Naive Backtrack O(N*M) vs KMP O(N + M)",
            "i advances monotonically; LPS jumps j cleanly!",
            "Naive backtracks text i; KMP never moves i backwards!",
            cells_specs=[((c, 5), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("KMP Rule", "i NEVER moves bk", "Precompute LPS", "Linear!", "O(N + M)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: KMP LPS Table (34.681s) ===
        t0, t_end = ui["start_voice"]("seg_03_kmp_lps")
        ui["set_status"]("KMP LPS Table Jump on 'ABABCABAB'", "#7CE0F7")

        b3 = make_range_box(cells, ("A", 6), ("E", 7), color="#7CE0F7")
        sync_step(
            10, "#7CE0F7", "LPS", "pat='ABABCABAB': lps=[0,0,1,2,0,1,2,3,4]",
            "Mismatch at j=4 ('C') -> j = lps[3] = 2 -> Hit @ 10!",
            "3. KMP LPS Jump: j = lps[3] = 2 -> Match @ idx 10",
            "LPS = Longest Proper Prefix which is also Suffix",
            "Mismatch at j=4 jumps j=lps[3]=2 -> Match @ index 10!",
            cells_specs=[((c, 7), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("KMP Hit", "j=4 -> lps[3]=2", "Matched @ idx 10", "Zero Rst", "O(N + M)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Rabin-Karp Rolling Hash (33.448s) ===
        t0, t_end = ui["start_voice"]("seg_04_rabin_karp")
        ui["set_status"]("Rabin-Karp Rolling Hash: O(1) Window Slide", "#4ECDC4")

        b4 = make_range_box(cells, ("A", 8), ("E", 8), color="#4ECDC4")
        sync_step(
            12, "#4ECDC4", "Hash", "h = (256*(h - txt[i]*powD) + txt[i+M]) % 101",
            "Drop outgoing char + add incoming -> O(1) hash slide!",
            "4. Rabin-Karp Rolling Hash: Avg O(N + M)",
            "Exact char verify only when hashes collide/match!",
            "Rolling Hash slides in O(1) -> Great for multi-pattern match!",
            cells_specs=[((c, 8), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("RabinKrp", "base=256, q=101", "O(1) Slide Hash", "Multi-Pat", "O(N+M)avg"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR (23.113s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Strings, Trie & KMP Summary + Study QR", "#FFD166")

        b5 = make_range_box(cells, ("A", 9), ("E", 9), color="#FFD166")
        sync_step(
            1, "#FFD166", "Recap", "Trie O(L) | KMP LPS O(N+M) | Rabin-Karp O(N+M)",
            "Autocomplete=Trie | Linear=KMP | Multi-Pattern=RK!",
            "5. String Algorithms Cheat Sheet",
            "Trie + KMP + Rabin-Karp cover every string problem!",
            "Trie, KMP & Rabin-Karp master all string matching tasks!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Summary", "Trie / KMP / RK", "Auto / Lin / Hash", "Optimal", "O(L)/O(N)"))],
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 14.040)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_strings_trie_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR KMP & TRIE", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Strings, Trie & KMP Mastery", font_size=11.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Trie Prefix Tree: O(L) Search\n"
            "• KMP LPS Array: Zero Backtrack\n"
            "• Linear Match Time: O(N + M)\n"
            "• Rabin-Karp O(1) Rolling Hash",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/004_002_kmp-and-rabin-karp-pattern-matching/4",
            font="Consolas",
            font_size=3.9,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study KMP, Trie & Rabin-Karp", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for KMP/Trie Visualizer!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "15_dsa_strings_trie_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSAStringsTrieBengali().render()
