"""English DSA Course Part 3 (4K): Hash Tables, Division Method (mod 7), Collision Resolution (Separate Chaining, Linear/Quadratic Probing, Double Hashing), Tombstone, Load Factor & DJB2."""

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
    "seg_01_intro_collision",
    "seg_02_chaining",
    "seg_03_open_addressing",
    "seg_04_tombstone_rehash",
    "seg_05_djb2_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_intro_collision": [
        ("Welcome to Coder & AccoTax! DSA Part 3: Hash Tables & Collision Resolution.", 0.000, 7.500),
        ("Hash Table: O(1) avg insert/search/delete | h(k) = k mod 7.", 7.500, 22.500),
        ("22->slot 1, 10->slot 3, 4->slot 4 | 15 mod 7 also hits slot 1 -> Collision!", 22.500, 33.984),
    ],
    "seg_02_chaining": [
        ("Separate Chaining: Each bucket holds a Linked List (15 -> 22 at slot 1)!", 0.000, 15.500),
        ("No primary clustering, yet pointers add RAM & lower cache locality.", 15.500, 28.104),
    ],
    "seg_03_open_addressing": [
        ("Open Addressing (Linear Probing): slot 1 busy -> 15 probes +1 to slot 2!", 0.000, 17.500),
        ("Linear creates clustering; fix with Quadratic (+i^2) or Double Hashing!", 17.500, 39.672),
    ],
    "seg_04_tombstone_rehash": [
        ("Delete Rule: Write TOMBSTONE (not EMPTY) so probe chain stays intact!", 0.000, 20.500),
        ("Load Factor alpha = n/m > 0.75 -> Double table size & Rehash all keys!", 20.500, 35.880),
    ],
    "seg_05_djb2_summary_qr": [
        ("String Hash DJB2: Avg O(1) lookup, Worst Case O(n) only if all collide!", 0.000, 23.000),
        ("Scan QR or visit codernaccotax.co.in for C Code & Live Rehashing Labs!", 23.000, 32.592),
    ],
}

HASH_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Hash Function (Division Method m=7):", "#82AAFF"),
    ("h(k) = k % 7  ->  22->1, 10->3, 4->4", "#C3E88D"),
    ("15 % 7 = 1  (Same index as 22 => COLLISION!)", "#FF6B6B"),
    ("// 2. Separate Chaining (Linked Lists):", "#7CE0F7"),
    ("bucket[1]: head -> [15] -> [22] -> NULL", "#7CE0F7"),
    ("// 3. Open Addressing (In-Array Probing):", "#FFD166"),
    ("Linear   : (h(k) + i) % 7   -> 15 lands at [2]", "#FFD166"),
    ("Quadratic: (h(k) + i*i) % 7 -> Breaks clusters", "#4ECDC4"),
    ("Double   : (h1(k) + i*h2(k)) % 7 -> 17->[6]!", "#82AAFF"),
    ("// 4. Tombstone Deletion & Rehashing:", "#C792EA"),
    ("delete(k): slot = TOMBSTONE (not EMPTY!)", "#C792EA"),
    ("alpha = n / m > 0.75 -> Double m & Rehash!", "#FFD166"),
    ("// 5. String Hash (DJB2) & Complexity:", "#F78C6C"),
    ("hash = hash*33 + c | Avg O(1), Worst O(n)", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Slot", "Key(s)", "Chaining", "LinearProbe", "Double/Status"],
    ["0", "--", "NULL", "EMPTY", "h(k)=k%7"],
    ["1", "22, 15", "15 -> 22", "22 (Home)", "COLLISION!"],
    ["2", "--", "NULL", "15 (1+1)", "Probed +1"],
    ["3", "10, 17", "10 -> 17", "10 (Home)", "h(17)=3"],
    ["4", "4", "4 -> NULL", "4 (Home)", "Clean"],
    ["5", "--", "NULL", "EMPTY", "Clean"],
    ["6", "--", "NULL", "17 (Dbl)", "h2(17)=3!"],
    ["Ctrl:", "alpha=n/m", "alpha>0.75", "TOMBSTONE", "Rehash O(n)"],
]


class DSAHashTablesEnglish(Scene):
    """4K English DSA Course Part 3: Hash Tables, Collision Resolution & Rehashing."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "03_dsa_hash_tables_english", SEGMENT_IDS)
        for sid in SEGMENT_IDS:
            cues = SEGMENT_CUES[sid]
            if cues:
                cues[-1] = (cues[-1][0], cues[-1][1], clip_map[sid][1])

        ui = setup_scene_chrome(
            self,
            root_dir,
            "DSA 03: Hash Tables & Collisions",
            "Division h(k), Chaining, Linear/Quadratic/Double Hash, Tombstone & Rehash",
            "Hash Functions & Probing Math",
            "Hash Table Buckets (m = 7, idx 0..6)",
            "Goal: Map any key directly to array slot for O(1) lookup!",
            "h(k) = k mod 7  |  22 -> 1, 10 -> 3, 4 -> 4",
            "Two keys hitting the same slot triggers a Hash Collision!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Mod 7", formula="h(15) = 15 % 7 = 1  (Collision with 22!)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Open Addressing: (h1(k) + i * step) % TableSize", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            HASH_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Avg Insert/Search/Delete: O(1) | Worst-Case (All Collide): O(n)\nKeep alpha = n/m <= 0.75 via Dynamic Rehashing to Prime Size!",
            font="Consolas",
            font_size=6.8,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def sync_step(line_idx: int, col: str, cell_ref: str, formula: str, syntax: str, mode_txt: str, vars_txt: str, trace_txt: str, cells_specs=None, extra_anims=None, run_time: float = 0.45):
            nt = Text(trace_txt, font_size=15.0, color=col).move_to(ui["trace_text"].get_center())
            nb = SurroundingRectangle(nt, color=col, buff=0.13, corner_radius=0.08)
            anims = [
                code_hl.animate.move_to(np.array([LEFT_X, code_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                Transform(fbar["name_lbl"], Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(fbar["name_box"].get_center())),
                Transform(fbar["formula_lbl"], Text(formula, font="Consolas", font_size=10.2, color=col, weight=BOLD).move_to(fbar["f_anchor"], aligned_edge=LEFT)),
                fbar["outer"].animate.set_stroke(col),
                Transform(sbar["syn_lbl"], Text(syntax, font="Consolas", font_size=6.7, color=col, weight=BOLD).move_to(sbar["s_anchor"], aligned_edge=LEFT)),
                sbar["outer"].animate.set_stroke(col),
                sbar["tag_box"].animate.set_stroke(col),
                Transform(ui["mode_txt"], Text(mode_txt, font_size=13.5, color=col, weight=BOLD).move_to(ui["mode_pill"].get_center())),
                Transform(ui["vars_txt"], Text(vars_txt, font="Consolas", font_size=13.0, color="#EAEAF2").move_to(ui["vars_pill"].get_center())),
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
            col_widths=[0.64, 0.96, 1.24, 1.24, 1.34],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.7,
        )

        # === SEGMENT 1: Division Hash & Collision at Slot 1 ===
        t0, t_end = ui["start_voice"]("seg_01_intro_collision")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 22.5)
        b_col = make_range_box(cells, ("A", 3), ("E", 3), color="#FF6B6B")
        sync_step(
            2, "#FF6B6B", "Slot1", "22%7=1, 10%7=3, 4%7=4 | 15%7=1 -> COLLISION!",
            "Two distinct keys (22 and 15) map to same bucket index 1",
            "Collision! Both 22 and 15 hash to slot 1 under k mod 7!",
            "10 -> slot 3, 4 -> slot 4, 15 clashes with 22 at slot 1",
            "Every hash table needs a clean collision resolution strategy!",
            cells_specs=[(("E", 3), "COLLISION!", "#FF6B6B", "#3A151B", "#FF6B6B", 6.7)],
            extra_anims=[Create(b_col)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Separate Chaining ===
        t0, t_end = ui["start_voice"]("seg_02_chaining")
        ui["set_status"]("Strategy 1: Separate Chaining (Bucket Linked Lists)", "#7CE0F7")

        ui["wait_until"](t0 + 3.0)
        b_chain = make_range_box(cells, ("C", 3), ("C", 6), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "Chain", "bucket[1] -> node(15) -> node(22) -> NULL",
            "Separate Chaining attaches dynamic linked list per bucket",
            "Separate Chaining: Slot 1 holds linked list 15 -> 22!",
            "Easy inserts/deletes; extra pointer memory & low cache hit",
            "No primary clustering, but pointers add per-node overhead!",
            cells_specs=[(("C", 3), "15 -> 22", "#7CE0F7", "#10253A", "#7CE0F7", 6.8), (("C", 5), "10 -> 17", "#7CE0F7", "#10253A", "#7CE0F7", 6.8)],
            extra_anims=[Transform(b_col, b_chain)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Open Addressing (Linear, Quadratic, Double Hashing) ===
        t0, t_end = ui["start_voice"]("seg_03_open_addressing")
        ui["set_status"]("Strategy 2: Open Addressing (Linear, Quadratic, Double)", "#FFD166")

        ui["wait_until"](t0 + 7.0)
        b_lin = make_range_box(cells, ("D", 3), ("D", 4), color="#FFD166")
        sync_step(
            6, "#FFD166", "Probe", "Linear: slot 1 busy -> 15 takes slot 2!",
            "Linear: (h(k) + i) % 7 -> Adjacent slots clump (Clustering)",
            "Linear Probing: 15 moves from busy slot 1 into slot 2!",
            "Fast cache locality, but creates Primary Clustering runs",
            "Quadratic Probing (+i^2) spreads collisions apart!",
            cells_specs=[(("D", 4), "15 (1+1)", "#FFD166", "#2A220A", "#FFD166", 6.8)],
            extra_anims=[Transform(b_col, b_lin)],
        )

        ui["wait_until"](t0 + 24.0)
        b_dbl = make_range_box(cells, ("D", 8), ("E", 8), color="#82AAFF")
        sync_step(
            8, "#82AAFF", "DblHsh", "17%7=3 (busy) | h2(17)=5-(17%5)=3 -> (3+3)=6!",
            "Double Hashing: (h1(k) + i * h2(k)) % m breaks clustering!",
            "Double Hashing: 17 skips slot 3 and jumps straight to slot 6!",
            "Custom step size h2(k) prevents both primary & secondary clumps",
            "Always ensure h2(k) != 0 and coprime to prime table size m!",
            cells_specs=[(("D", 8), "17 (Dbl)", "#82AAFF", "#121D35", "#82AAFF", 6.8), (("E", 8), "h2(17)=3!", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Transform(b_col, b_dbl)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: Tombstone Marker & Load Factor Rehashing ===
        t0, t_end = ui["start_voice"]("seg_04_tombstone_rehash")
        ui["set_status"]("Tombstone Deletion & Load Factor Rehashing (alpha > 0.75)", "#C792EA")

        b_tmb = make_range_box(cells, ("A", 9), ("E", 9), color="#C792EA")
        sync_step(
            10, "#C792EA", "Tomb", "Delete -> TOMBSTONE (Search skips, Insert reuses)",
            "Never mark deleted open-address slot EMPTY — breaks probe chain!",
            "Delete Rule: Write TOMBSTONE marker, never raw EMPTY!",
            "Search continues past TOMBSTONE; Insert can reuse the slot",
            "Otherwise later keys like 15 or 17 become unreachable!",
            cells_specs=[(("D", 9), "TOMBSTONE", "#C792EA", "#231538", "#C792EA", 6.6)],
            extra_anims=[Transform(b_col, b_tmb)],
        )

        ui["wait_until"](t0 + 20.5)
        sync_step(
            11, "#FFD166", "Rehash", "alpha = n / m > 0.75 -> Double m & Re-insert!",
            "Load Factor alpha = n/m > 0.75 triggers full Table Rehashing",
            "Load Factor alpha > 0.75 -> Resize 7 -> 17 & Rehash all keys!",
            "Amortized O(1) cost preserves lightning-fast lookup speeds",
            "Rehashing recomputes new indices under updated mod m!",
            cells_specs=[(("C", 9), "alpha>0.75", "#FFD166", "#2A220A", "#FFD166", 6.6), (("E", 9), "Rehash O(n)", "#C3E88D", "#142A24", "#C3E88D", 6.6)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: DJB2 String Hashing, Complexity & QR ===
        t0, t_end = ui["start_voice"]("seg_05_djb2_summary_qr")
        ui["set_status"]("String Hashing (DJB2), O(1) Avg vs O(n) Worst & QR", "#F78C6C")

        sync_step(
            13, "#F78C6C", "DJB2", "hash = 5381; hash = hash * 33 + ch;",
            "DJB2 mixes characters cleanly for compilers & symbol tables!",
            "DJB2 String Hash: Fast O(1) average lookup in dictionaries",
            "Worst Case O(n) only if adversarial keys collide in 1 bucket",
            "Use prime table size + good hash + alpha <= 0.75 for O(1)!",
            extra_anims=[FadeOut(b_col)],
        )

        ui["wait_until"](t0 + 22.5)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_hash_tables_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR HASHING NOTES", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Hash Tables & Hashing", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Division mod m & DJB2 String\n"
            "• Separate Chaining Linked Lists\n"
            "• Linear, Quadratic & Double Hash\n"
            "• Tombstone & Rehash (alpha>0.75)",
            font="Consolas",
            font_size=6.5,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/002_003_hash-tables-and-hashing/0",
            font="Consolas",
            font_size=7.0,
            color="#7CE0F7",
            weight=BOLD,
        )
        if url_txt.width > 5.75:
            url_txt.scale_to_fit_width(5.75)
        url_txt.move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study Hash Tables C Code", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for full C code!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "03_dsa_hash_tables_english", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        DSAHashTablesEnglish().render()
