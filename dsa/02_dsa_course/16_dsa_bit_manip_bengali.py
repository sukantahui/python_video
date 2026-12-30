"""Bengali DSA Tutorial (4K): Bit Manipulation & Bitmasking (Two's Complement, XOR, Bit Ops, Kernighan & Subsets)."""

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
    "seg_01_bitwise_twos",
    "seg_02_bit_checks",
    "seg_03_kernighan_pow2",
    "seg_04_bitmask_subsets",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_bitwise_twos": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Bit Manipulation — O(1) CPU Tricks।", 0.000, 20.178),
        ("Bitwise (&, |, ^, ~, <<, >>) & Two's Complement (-N = ~N+1): <<1 = *2, >>1 = /2!", 20.178, 31.435),
        ("XOR Magic (a^a=0, a^0=a): [4,1,2,1,2] => Unique = 4 | Time O(n), Space O(1)!", 31.435, 42.048),
    ],
    "seg_02_bit_checks": [
        ("K-th Bit O(1) Formulas (mask = 1<<k): Check (n>>k)&1, Set n|mask!", 0.000, 15.908),
        ("Clear n & ~mask | Toggle n ^ mask (Bit manipulation at hardware speed)!", 15.908, 23.381),
        ("Example n=10 (1010): Set bit 0 => 11 (1011) | Clear bit 3 => 3 (0011)!", 23.381, 32.976),
    ],
    "seg_03_kernighan_pow2": [
        ("Kernighan Trick: n&(n-1) clears lowest set bit | Pow2: n>0 && !(n&(n-1))!", 0.000, 16.764),
        ("n=12 (1100): 12&11=8 (1000) -> 8&7=0 => Popcount=2 in 2 steps (not 32)!", 16.764, 33.130),
        ("Lowest Set Bit for Fenwick BIT: n & (-n) isolates rightmost 1 bit!", 33.130, 37.944),
    ],
    "seg_04_bitmask_subsets": [
        ("Bitmask Subsets: 0 to (2^n - 1) integers encode every subset uniquely!", 0.000, 16.609),
        ("{A, B, C} -> 8 Masks (0..7): Mask 5 (101) picks bits 0 & 2 => {A, C}!", 16.609, 24.665),
        ("Iterative loop 0..(1<<n)-1 => All subsets in O(n * 2^n) without recursion!", 24.665, 33.000),
    ],
    "seg_05_summary_qr": [
        ("Summary: XOR Unique | (1<<k) Ops | Kernighan n&(n-1) | Bitmask 0..(1<<n)-1!", 0.000, 14.595),
        ("পূর্ণাঙ্গ C কোড ও Bitwise Visualizer পেতে QR Scan বা codernaccotax.co.in দেখুন!", 14.595, 23.712),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Two's Complement & XOR Unique O(n) / O(1):", "#82AAFF"),
    ("// -N = ~N + 1 | x<<1 = x*2 | x>>1 = x/2", "#C3E88D"),
    ("int singleNum(int a[]) { x ^= a[i]; return x; }", "#7CE0F7"),
    ("// 2. K-th Bit O(1) Ops (mask = 1 << k):", "#FFD166"),
    ("getBit = (n >> k) & 1;   setBit = n | (1 << k);", "#C3E88D"),
    ("clrBit = n & ~(1 << k);  togBit = n ^ (1 << k);", "#4ECDC4"),
    ("// 3. Kernighan Popcount & Power-of-2:", "#C792EA"),
    ("bool isPow2(int n) { return n>0 && !(n&(n-1)); }", "#C792EA"),
    ("while (n) { n &= (n - 1); cnt++; } // 12->8->0", "#82AAFF"),
    ("int lowbit(int n) { return n & (-n); } // BIT", "#FFD166"),
    ("// 4. Bitmask Subsets 0..(1<<n)-1 O(n * 2^n):", "#4ECDC4"),
    ("for (int mask = 0; mask < (1 << n); mask++)", "#C3E88D"),
    ("  if ((mask >> i) & 1) emit(arr[i]); // 5->{A,C}", "#7CE0F7"),
    ("// Iterative subsets without recursion stack!", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Bit Pattern", "Formula / Op", "Binary Trace", "Result", "Cost"],
    ["2's Comp", "-N = ~N + 1", "x<<1=*2, >>1=/2", "CPU Fast", "O(1)"],
    ["XOR Magic", "a^a=0, a^0=a", "[4,1,2,1,2]", "Unique=4", "O(n)/O(1)"],
    ["Set / Clr", "n|(1<<k), &~", "10(1010) b0->11", "b3->3", "O(1)"],
    ["Power of 2", "n>0 && !(n&n-1)", "16(10000)&15", "== 0", "O(1)"],
    ["Kernighan", "n &= (n - 1)", "12(1100)->8->0", "2 steps!", "O(popcnt)"],
    ["LowBit", "n & (-n)", "12 & -12 = 4", "BIT Idx", "O(1)"],
    ["Bitmask", "(mask >> i)&1", "Mask 5 = 101", "{A, C}", "O(n*2^n)"],
    ["Summary", "XOR/Shift/Mask", "No Recursion!", "HW Speed", "O(1) Ops"],
]


class DSABitManipBengali(Scene):
    """4K Bengali DSA Tutorial: Bit Manipulation & Bitmasking."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "16_dsa_bit_manip_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Bit Manipulation & Bitmasking",
            "Two's Complement, XOR Unique, K-th Bit Ops, Kernighan & Subsets",
            "C O(1) Bitwise & Mask Tricks",
            "Binary Trace & Bit Registers",
            "1. Bitwise Ops, 2's Complement & XOR Unique O(n)",
            "-N = ~N + 1 | a^a = 0, a^0 = a | [4,1,2,1,2] -> 4",
            "XOR cancels pairs to find unique 4 in O(n) Time & O(1) Space!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="XOR", formula="4 ^ 1 ^ 2 ^ 1 ^ 2 == 4 (O(1) Sp)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="-N=~N+1 | n&(n-1) clears lowest 1-bit | Mask 0..(1<<n)-1", color="#C3E88D"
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
            "Unique Elem -> XOR | K-th Bit -> (1<<k) | Popcount -> n &= (n-1)\nFenwick Lowest Bit -> n & (-n) | Subsets -> Loop mask 0..(1<<n)-1!",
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
            col_widths=[1.02, 1.24, 1.30, 0.92, 0.94],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Two's Complement & XOR (44.449s) ===
        t0, t_end = ui["start_voice"]("seg_01_bitwise_twos")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 20.178)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#FFD166")
        sync_step(
            2, "#FFD166", "XOR", "[4, 1, 2, 1, 2] => Pairs cancel -> Unique = 4!",
            "a ^ a = 0, a ^ 0 = a => O(n) Time, O(1) Space!",
            "1. XOR Cancels Pairs: Unique = 4 (O(1) Sp)",
            "1^1 = 0, 2^2 = 0 => Only 4 remains!",
            "Pairs cancel via XOR leaving unique 4 in O(1) space!",
            cells_specs=[((c, 3), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("XOR Magic", "a^a=0, a^0=a", "[4,1,2,1,2]", "Unique=4", "O(n)/O(1)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: K-th Bit Ops (33.892s) ===
        t0, t_end = ui["start_voice"]("seg_02_bit_checks")
        ui["set_status"]("Check, Set, Clear & Toggle K-th Bit in O(1)", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 4), ("E", 4), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "BitOps", "n=10(1010): Set bit 0 => 11 | Clr bit 3 => 3",
            "Check:(n>>k)&1 | Set:n|(1<<k) | Clr:n&~(1<<k) | Tog:^",
            "2. K-th Bit O(1) Hardware Operations",
            "10(1010)|(1<<0) = 11(1011) | & ~(1<<3) = 3(0011)",
            "n=10 (1010): Set bit 0 => 11 (1011) | Clear bit 3 => 3!",
            cells_specs=[((c, 4), v, "#7CE0F7", "#11223A", "#7CE0F7", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Set / Clr", "n|(1<<k), &~", "10(1010) b0->11", "b3->3", "O(1)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Kernighan & Pow2 (38.998s) ===
        t0, t_end = ui["start_voice"]("seg_03_kernighan_pow2")
        ui["set_status"]("Brian Kernighan Trick & Power-of-2 Test", "#C3E88D")

        b3 = make_range_box(cells, ("A", 5), ("E", 7), color="#C3E88D")
        sync_step(
            8, "#C3E88D", "Kernig", "n=12(1100): 12&11=8(1000) -> 8&7=0 => 2 bits!",
            "n&(n-1) clears rightmost 1-bit | Lowbit = n&(-n)!",
            "3. Kernighan Popcount (2 Steps) & Pow2 Test",
            "isPow2: n>0 && !(n&(n-1)) | Fenwick Lowbit: n&(-n)",
            "Kernighan n=12 (1100): 2 steps (12->8->0) instead of 32!",
            cells_specs=[((c, 6), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Kernighan", "n &= (n - 1)", "12(1100)->8->0", "2 steps!", "O(popcnt)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Bitmask Subsets (33.917s) ===
        t0, t_end = ui["start_voice"]("seg_04_bitmask_subsets")
        ui["set_status"]("Bitmask Subset Generation: 0..(1<<n)-1", "#4ECDC4")

        b4 = make_range_box(cells, ("A", 8), ("E", 8), color="#4ECDC4")
        sync_step(
            12, "#4ECDC4", "Mask5", "{A, B, C}: Mask 5 (101 binary) => {A, C}!",
            "Loop mask = 0..(1<<n)-1 enumerates 2^n subsets!",
            "4. Bitmask Subsets: O(n * 2^n) Iterative",
            "Mask 5 = 101 picks index 0 ('A') & 2 ('C')!",
            "Mask 5 (101 binary) picks bits 0 & 2 -> Subset {A, C}!",
            cells_specs=[((c, 8), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Bitmask", "(mask >> i)&1", "Mask 5 = 101", "{A, C}", "O(n*2^n)"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR (24.371s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Bitwise Tricks Summary & Study QR Code", "#FFD166")

        b5 = make_range_box(cells, ("A", 9), ("E", 9), color="#FFD166")
        sync_step(
            13, "#FFD166", "Recap", "XOR | (1<<k) | Kernighan n&(n-1) | Bitmask",
            "Hardware-speed O(1) ops & iterative subsets!",
            "5. Bit Manipulation & Bitmask Cheat Sheet",
            "Unique=XOR | Pow2=!(n&(n-1)) | Subsets=0..(1<<n)-1",
            "Master hardware-speed O(1) bitwise ops and bitmask subsets!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Summary", "XOR/Shift/Mask", "No Recursion!", "HW Speed", "O(1) Ops"))],
            extra_anims=[Transform(r_box, b5)],
        )

        ui["wait_until"](t0 + 14.595)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_bit_manip_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR BIT HACKS", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Bit Manipulation Mastery", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• 2's Complement & XOR Unique\n"
            "• K-th Bit Check / Set / Clear\n"
            "• Brian Kernighan n & (n - 1)\n"
            "• Bitmask Subsets 0..(1<<n)-1",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/005_002_essential-bit-hacks-and-brian-kernighan/5",
            font="Consolas",
            font_size=3.9,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Bit Hacks & Masks Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Bitwise Visualizer!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "16_dsa_bit_manip_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSABitManipBengali().render()
