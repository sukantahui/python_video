"""Bengali DSA Tutorial (4K): DSU (Union-Find), Segment Tree, Lazy Propagation, Fenwick Tree (BIT) & B/B+ Trees."""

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
    "seg_01_dsu_union_find",
    "seg_02_segment_tree",
    "seg_03_lazy_fenwick",
    "seg_04_btree_indexing",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_dsu_union_find": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো DSU, Segment Tree, Fenwick BIT এবং B+ Tree।", 0.000, 16.305),
        ("DSU: Path Compression + Union by Rank => Amortized O(alpha(N)) ≈ O(1) Constant!", 16.305, 29.016),
    ],
    "seg_02_segment_tree": [
        ("Segment Tree (Size 4N): Left=2*idx, Right=2*idx+1 | Query & Update O(log N)!", 0.000, 11.676),
        ("Array [1,3,5,7,9,11]: Root Sum = 36 | Update idx 1 (3->10, +7)!", 11.676, 22.009),
        ("শুধু log N Ancestors আপডেট হয়ে নতুন Root Sum = 43 | Time O(log N)!", 22.009, 31.464),
    ],
    "seg_03_lazy_fenwick": [
        ("Lazy Propagation: lazy[]-তে pending update জমা রেখে Range Update O(log N)!", 0.000, 13.991),
        ("Fenwick BIT (1-indexed): i += i&(-i) Update | i -= i&(-i) Prefix Sum!", 13.991, 30.264),
    ],
    "seg_04_btree_indexing": [
        ("B-Tree Disk Indexing: Multi-way high fanout per disk page -> Height 3 to 4!", 0.000, 17.445),
        ("B+ Tree: Data pointers কেবল Linked Leaves-এ থাকায় SQL Range Scan বজ্রগতিতে চলে!", 17.445, 28.008),
    ],
    "seg_05_summary_qr": [
        ("Summary: DSU O(alpha N) | SegTree/BIT O(log N) | Database Disk Index = B+ Tree!", 0.000, 14.595),
        ("পূর্ণাঙ্গ C কোড ও Tree Visualizers পেতে QR Scan বা codernaccotax.co.in দেখুন!", 14.595, 23.016),
    ],
}

CODE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. DSU Path Compression + Union by Rank:", "#82AAFF"),
    ("int find(int x) { return p[x]==x ? x : p[x]=find(p[x]); }", "#C3E88D"),
    ("void unite(u,v) { attach small rank under big; }", "#7CE0F7"),
    ("// 2. Segment Tree (Size 4N) O(log N):", "#FFD166"),
    ("if (l == r) { st[idx] = val; return; }", "#C3E88D"),
    ("pos<=m ? upd(2*idx,l,m) : upd(2*idx+1,m+1,r);", "#4ECDC4"),
    ("st[idx] = st[2*idx] + st[2*idx+1]; // +7 => 36->43", "#82AAFF"),
    ("// 3. Lazy Propagation & Fenwick BIT O(log N):", "#C792EA"),
    ("lazy[2*idx] += lazy[idx]; // Defer push-down", "#C792EA"),
    ("void add(i, v) { for(;i<=N;i+=i&-i) bit[i]+=v; }", "#FFD166"),
    ("int sum(i) { for(;i>0;i-=i&-i) s+=bit[i]; }", "#4ECDC4"),
    ("// 4. B-Tree & B+ Tree Disk Indexing:", "#C3E88D"),
    ("// 100s keys per disk page => Height 3..4 for 1B!", "#7CE0F7"),
    ("// B+ Tree links all leaf pages for SQL ranges!", "#FF6B6B"),
]

SHEET_ROWS: list[list[str]] = [
    ["Structure", "Key Trick", "Dry-Run / Note", "Query", "Update"],
    ["DSU Plain", "Parent chain", "Can skew to line", "O(N)", "O(N)"],
    ["DSU Opt", "PathComp+Rank", "Flattens find()", "O(alpha)", "O(alpha)"],
    ["SegTree", "4N array 2i", "[1,3,5,7,9,11]=36", "O(logN)", "O(logN)"],
    ["Seg Upd", "idx1: 3->10 (+7)", "Root 36 -> 43!", "O(logN)", "O(logN)"],
    ["LazyProp", "Defer in lazy[]", "Range Add/Sum", "O(logN)", "O(logN)"],
    ["Fenwick", "1-idx i & (-i)", "O(N) tiny RAM", "O(logN)", "O(logN)"],
    ["B-Tree", "Page Fanout", "Billion rows H=3", "3-4 I/O", "DiskPage"],
    ["B+ Tree", "Linked Leaves", "Fast SQL Ranges", "O(log_M)", "DB Index"],
]


class DSADsuSegtreeBengali(Scene):
    """4K Bengali DSA Tutorial: DSU, Segment Tree, Fenwick BIT & B+ Tree."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "17_dsa_dsu_segtree_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "DSU, Segment Tree, BIT & B+ Tree",
            "Path Compression, 4N Segment Tree, Lazy Prop, Fenwick & DB Indexing",
            "C DSU, SegTree & Fenwick Code",
            "Range Query & Disk Index Matrix",
            "1. DSU (Union-Find): Path Compression + Rank",
            "Dynamic Connectivity & Kruskal MST => O(alpha(N)) ≈ O(1)",
            "Path Compression + Union by Rank achieves ~O(1) time!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="DSU", formula="p[x] = find(p[x]) => O(alpha(N))"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="DSU O(alpha) | SegTree/BIT O(log N) | B+Tree Disk Pages", color="#C3E88D"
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
            "Connectivity -> DSU O(alpha N) | Range Query/Add -> SegTree+Lazy O(logN)\nCompact Prefix Sum -> Fenwick BIT i&(-i) | DB Disk Index -> B+ Tree!",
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
            col_widths=[0.98, 1.24, 1.38, 0.90, 0.92],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: DSU (29.329s) ===
        t0, t_end = ui["start_voice"]("seg_01_dsu_union_find")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 16.305)
        r_box = make_range_box(cells, ("A", 2), ("E", 3), color="#C3E88D")
        sync_step(
            1, "#C3E88D", "DSU", "Path Compression + Union by Rank => O(alpha(N))",
            "Amortized ~O(1) constant time for Connectivity & MST!",
            "1. DSU Optimized: Amortized O(alpha(N)) ≈ O(1)",
            "find() flattens tree; smaller rank joins larger!",
            "Path Compression + Union by Rank gives amortized O(alpha(N))!",
            cells_specs=[((c, 3), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("DSU Opt", "PathComp+Rank", "Flattens find()", "O(alpha)", "O(alpha)"))],
            extra_anims=[Create(r_box)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Segment Tree (32.338s) ===
        t0, t_end = ui["start_voice"]("seg_02_segment_tree")
        ui["set_status"]("Segment Tree (4N): Range Query & Point Update O(log N)", "#7CE0F7")

        b2 = make_range_box(cells, ("A", 4), ("E", 5), color="#7CE0F7")
        sync_step(
            6, "#7CE0F7", "SegTr", "[1,3,5,7,9,11]: Root=36 | idx1 3->10 (+7) => 43!",
            "Left=2*idx, Right=2*idx+1 | Only log N ancestors update!",
            "2. Segment Tree: Root 36 -> 43 in O(log N)",
            "Size 4N | Point update propagates +7 up tree",
            "Updating idx 1 (3->10) refreshes log N ancestors -> Root=43!",
            cells_specs=[((c, 5), v, "#C3E88D", "#142A24", "#C3E88D", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Seg Upd", "idx1: 3->10 (+7)", "Root 36 -> 43!", "O(logN)", "O(logN)"))],
            extra_anims=[Transform(r_box, b2)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: Lazy Prop & Fenwick BIT (31.105s) ===
        t0, t_end = ui["start_voice"]("seg_03_lazy_fenwick")
        ui["set_status"]("Lazy Propagation & Compact Fenwick BIT (i & -i)", "#C792EA")

        b3 = make_range_box(cells, ("A", 6), ("E", 7), color="#C792EA")
        sync_step(
            9, "#C792EA", "Fenwick", "Lazy[node] defers update | BIT: i += i&(-i), -=",
            "Fenwick BIT gives Prefix Sum in O(log N) with O(N) RAM!",
            "3. Lazy Range Update & Fenwick BIT O(log N)",
            "1-indexed lowbit = i & (-i) -> Compact O(N) RAM",
            "Lazy Prop gives O(log N) range adds; Fenwick BIT uses O(N) RAM!",
            cells_specs=[((c, 7), v, "#4ECDC4", "#10292D", "#4ECDC4", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("Fenwick", "1-idx i & (-i)", "O(N) tiny RAM", "O(logN)", "O(logN)"))],
            extra_anims=[Transform(r_box, b3)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: B-Tree & B+ Tree (28.786s) ===
        t0, t_end = ui["start_voice"]("seg_04_btree_indexing")
        ui["set_status"]("Database Disk Indexing: B-Tree & B+ Tree", "#FFD166")

        b4 = make_range_box(cells, ("A", 8), ("E", 9), color="#FFD166")
        sync_step(
            13, "#FFD166", "B+Tree", "100s keys/disk page => H=3..4 | Linked Leaves!",
            "B+ Tree stores data in linked leaves -> Fast SQL Scans!",
            "4. B-Tree & B+ Tree: High Fanout Disk I/O",
            "Height O(log_M N) = 3..4 disk reads for billions!",
            "B+ Tree scans billions in 3-4 disk I/Os via linked leaves!",
            cells_specs=[((c, 9), v, "#FFD166", "#2A220A", "#FFD166", 6.6) for c, v in zip(("A", "B", "C", "D", "E"), ("B+ Tree", "Linked Leaves", "Fast SQL Ranges", "O(log_M)", "DB Index"))],
            extra_anims=[Transform(r_box, b4)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Summary & QR (23.655s) ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Advanced Trees Summary & Study QR Code", "#4ECDC4")

        sync_step(
            1, "#4ECDC4", "Recap", "DSU(alpha) | SegTree/BIT(logN) | B+Tree(Disk)",
            "Connectivity -> DSU | Range -> Seg/BIT | DB -> B+Tree",
            "5. Advanced Trees & Range Query Summary",
            "DSU + SegTree + Lazy + Fenwick BIT + B+ Tree",
            "Pick DSU, SegTree, Fenwick BIT or B+ Tree per workload!",
        )

        ui["wait_until"](t0 + 14.595)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_dsu_segtree_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR DSU & SEGTREE", font="Consolas", font_size=6.8, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("DSU, SegTree, BIT & B+ Tree", font_size=11.0, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• DSU PathComp+Rank: O(alpha(N))\n"
            "• Segment Tree & Lazy: O(log N)\n"
            "• Fenwick BIT: Lowbit i & (-i)\n"
            "• B+ Tree: High Fanout Disk I/O",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/006_002_segment-trees-and-lazy-propagation/6",
            font="Consolas",
            font_size=3.9,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, r_box, code_hl)),
            Transform(ui["right_hdr_lbl"], Text("Study DSU, SegTree & BIT Online", font_size=13.0, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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
        ui["set_trace"]("Scan QR or visit codernaccotax.co.in for Tree Visualizers!", "#FFD166")
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=0.90)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "17_dsa_dsu_segtree_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSADsuSegtreeBengali().render()
