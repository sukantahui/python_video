"""Bengali DSA Tutorial (4K): Binary Tree Properties (Height, Balanced, Diameter) & BST Core (Search, Insert, Validate Range Trap, LCA in BST vs General BT)."""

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
    "seg_01_height_balance",
    "seg_02_diameter_bst",
    "seg_03_bst_validate_trap",
    "seg_04_lca_bst_bt",
    "seg_05_summary_qr",
]

SEGMENT_CUES = {
    "seg_01_height_balance": [
        ("Coder & AccoTax-এ স্বাগতম! আজ শিখবো Binary Tree Properties, BST ও LCA.", 0.000, 8.685),
        ("Height = 1 + max(left child, right child) | Balanced Check |lh - rh| <= 1 O(N)!", 8.685, 35.664),
    ],
    "seg_02_diameter_bst": [
        ("Diameter = যেকোনো 2 nodes-এর longest path (leftHeight + rightHeight) O(N)!", 0.00, 16.00),
        ("BST Property: Left Subtree < Root < Right Subtree -> Inorder gives Sorted!", 16.00, 29.040),
    ],
    "seg_03_bst_validate_trap": [
        ("BST Search/Insert = O(log N) balanced, কিন্তু sorted input-এ Skewed = O(N)!", 0.00, 17.98),
        ("Validate Trap: শুধু local child নয়, Ancestor (min, max) range pass করুন!", 17.98, 38.976),
    ],
    "seg_04_lca_bst_bt": [
        ("BST LCA: p, q দুই পাশে split হলেই সেই node LCA in O(H)!", 0.00, 21.75),
        ("General Binary Tree LCA: যে node-এর left ও right child non-NULL পায়, সে LCA O(N)!", 21.75, 33.888),
    ],
    "seg_05_summary_qr": [
        ("Summary: Height/Diameter/BT LCA = O(N) | BST Search/LCA = O(H) | Base NULL->0!", 0.00, 17.50),
        ("সম্পূর্ণ C code ও tree trace পেতে QR code scan বা codernaccotax.co.in visit করুন!", 17.50, 26.160),
    ],
}

TREE_REF_LINES: list[tuple[str, str]] = [
    ("// 1. Height & Balanced Check O(N):", "#82AAFF"),
    ("h = 1 + max(height(left), height(right));", "#C3E88D"),
    ("if (abs(lh - rh) > 1) return -1; // Unbal!", "#FF6B6B"),
    ("// 2. Diameter & BST Invariant:", "#7CE0F7"),
    ("diam = max(diam, lh + rh);  // Bottom-up O(N)", "#7CE0F7"),
    ("BST: Left < Node < Right -> Inorder=Sorted!", "#C3E88D"),
    ("// 3. Validate BST Ancestor Range Trap:", "#FFD166"),
    ("isBST(node, min, max): min < val < max", "#FFD166"),
    ("Ex: root 50 -> left 30 -> right 55 INVALID!", "#FF6B6B"),
    ("// 4. Lowest Common Ancestor (LCA):", "#C792EA"),
    ("BST: split(p < root < q) -> root in O(H)!", "#C792EA"),
    ("BT : if (L != NULL && R != NULL) return root;", "#4ECDC4"),
    ("// 5. Skewed Tree vs Base Case Guard:", "#F78C6C"),
    ("if (root == NULL) return 0; // Skewed -> O(N)", "#F78C6C"),
]

SHEET_ROWS: list[list[str]] = [
    ["Operation", "Tree / BST Rule", "Time", "Space", "Key Insight"],
    ["Height", "1 + max(lh, rh)", "O(N)", "O(H)", "NULL -> 0"],
    ["Balanced?", "abs(lh - rh) <= 1 (else -1)", "O(N)", "O(H)", "1-Pass Check"],
    ["Diameter", "max(diam, lh + rh) per node", "O(N)", "O(H)", "May skip root"],
    ["BST Insert", "Go left/right by val vs root", "O(H)", "O(H)", "Sorted->Skew!"],
    ["Valid BST", "Pass (min, max) down tree", "O(N)", "O(H)", "50->30->55 Bad"],
    ["Inorder", "Left -> Node -> Right", "O(N)", "O(H)", "Sorted Output"],
    ["BST LCA", "First node between p & q", "O(H)", "O(1)*", "Split Point"],
    ["BT LCA", "Both L & R return non-NULL", "O(N)", "O(H)", "Postorder DFS"],
]


class DSATreesBSTCoreBengali(Scene):
    """4K Bengali DSA Tutorial: Binary Tree Height, Balance, Diameter, BST Validate & LCA."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "07_dsa_trees_bst_core_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Binary Tree & BST Core Patterns",
            "Height, Balanced Check, Diameter, Validate Range Trap & LCA (BST vs BT)",
            "Recursive Tree & BST Logic",
            "Tree & BST Complexity Matrix (Rows 1..9)",
            "Height = 1 + max(left child, right child); Leaf has 0 children!",
            "Bottom-Up DFS solves Height, Balance & Diameter cleanly in O(N)",
            "Always check root == NULL base case before reading node->left!",
            SEGMENT_CUES,
            clip_map,
        )

        fbar = make_excel_formula_bar(
            LEFT_X, 1.96, width=5.88, height=0.42, cell_ref="Tree", formula="height = 1 + max(left child, right child)"
        )
        sbar = make_syntax_bar(
            LEFT_X, 1.50, width=5.88, height=0.35, syntax="Balanced Tree: |lh - rh| <= 1 at EVERY node (O(N))", color="#C3E88D"
        )
        code_mobs, code_ys = make_aligned_code_block(
            TREE_REF_LINES, LEFT_X, 1.08, row_step=0.205, font_size=6.4, left_pad=2.88, show_line_numbers=True
        )
        code_hl = RoundedRectangle(
            width=5.92, height=0.205, corner_radius=0.03, fill_color="#C3E88D", fill_opacity=0.18, stroke_color="#C3E88D", stroke_width=1.0
        ).move_to(np.array([LEFT_X, code_ys[0], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Balanced BST Height H = O(log N) | Skewed BST H = O(N)\nValidate BST MUST pass (min, max) range down — not local child only!",
            font="Consolas",
            font_size=6.6,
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
            col_widths=[0.96, 2.02, 0.64, 0.64, 1.16],
            row_count=9,
            rows_data=SHEET_ROWS,
            center_x=RIGHT_X,
            top_y=1.90,
            row_h=0.29,
            font_size=6.6,
        )

        # === SEGMENT 1: Height & Balanced Check ===
        t0, t_end = ui["start_voice"]("seg_01_height_balance")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], fbar["group"], sbar["group"], code_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"], sheet_grp)),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=0.9,
        )

        ui["wait_until"](t0 + 21.541)
        b_hb = make_range_box(cells, ("A", 2), ("E", 3), color="#C3E88D")
        sync_step(
            2, "#C3E88D", "Bal", "if (abs(lh - rh) > 1) return -1;  // Fast O(N)",
            "Returning -1 bottom-up avoids O(N^2) repeated height calls!",
            "Balanced Tree: |leftHeight - rightHeight| <= 1 at ALL nodes",
            "Height = 1 + max(left child, right child) in 1 DFS pass",
            "Return -1 early on first unbalanced child subtree -> O(N)!",
            cells_specs=[(("C", 2), "O(N)", "#C3E88D", "#142A24", "#C3E88D", 6.8), (("C", 3), "O(N)", "#C3E88D", "#142A24", "#C3E88D", 6.8)],
            extra_anims=[Create(b_hb)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 2: Diameter & BST Invariant ===
        t0, t_end = ui["start_voice"]("seg_02_diameter_bst")
        ui["set_status"]("Tree Diameter O(N) & BST Sorted Inorder Property", "#7CE0F7")

        b_dm = make_range_box(cells, ("A", 4), ("E", 4), color="#7CE0F7")
        sync_step(
            4, "#7CE0F7", "Diam", "diam = max(diam, lh + rh);  // May skip root!",
            "Longest path between ANY 2 nodes computed during height DFS",
            "Diameter = max(lh + rh) across all nodes -> single O(N) pass",
            "BST: Left Subtree < Node < Right Subtree -> Inorder = Sorted!",
            "Inorder traversal (Left-Node-Right) sorts BST automatically!",
            cells_specs=[(("B", 4), "max(diam, lh + rh) per node", "#7CE0F7", "#10253A", "#7CE0F7", 6.5)],
            extra_anims=[Transform(b_hb, b_dm)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 3: BST Skew Trap & Validate Range Trap ===
        t0, t_end = ui["start_voice"]("seg_03_bst_validate_trap")
        ui["set_status"]("BST Search/Skewed Trap & Validate (min, max) Range", "#FF6B6B")

        ui["wait_until"](t0 + 17.98)
        b_val = make_range_box(cells, ("A", 6), ("E", 6), color="#FF6B6B")
        sync_step(
            8, "#FF6B6B", "Valid", "root 50 -> left child 30 -> right child 55 BAD!",
            "55 > 30 locally, BUT 55 > ancestor 50! Violates BST rule!",
            "Validate BST Trap: Local child compare FAILS on deep nodes!",
            "Always pass (min, max) bounds: min < node->val < max",
            "Balanced BST = O(log N), but sorted inputs skew to O(N)!",
            cells_specs=[(("E", 6), "50->30->55 Bad", "#FF6B6B", "#3A151B", "#FF6B6B", 6.5)],
            extra_anims=[Transform(b_hb, b_val)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 4: LCA in BST vs General Binary Tree ===
        t0, t_end = ui["start_voice"]("seg_04_lca_bst_bt")
        ui["set_status"]("Lowest Common Ancestor (LCA): BST O(H) vs BT O(N)", "#C792EA")

        b_lca = make_range_box(cells, ("A", 8), ("E", 9), color="#C792EA")
        sync_step(
            11, "#C792EA", "LCA", "BST: Split O(H) | BT: L!=NULL && R!=NULL -> O(N)",
            "BST goes left if p,q < root, right if p,q > root, else return root",
            "BST LCA stops at the exact split node in O(H) time & O(1) iter!",
            "General BT LCA uses Postorder DFS checking both children",
            "If both left & right child return non-NULL -> root is LCA!",
            cells_specs=[(("C", 8), "O(H)", "#C3E88D", "#142A24", "#C3E88D", 6.8), (("C", 9), "O(N)", "#C792EA", "#231538", "#C792EA", 6.8)],
            extra_anims=[Transform(b_hb, b_lca)],
        )
        ui["wait_until"](t_end)

        # === SEGMENT 5: Base Case & QR ===
        t0, t_end = ui["start_voice"]("seg_05_summary_qr")
        ui["set_status"]("Tree / BST Patterns Summary & Study QR", "#FFD166")

        ui["wait_until"](t0 + 17.50)
        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(10)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(11)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_dsa_trees_bst_core_notes.png")).set_z_index(12)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR TREE & BST NOTES", font="Consolas", font_size=6.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(11)

        notes_hdr = Text("Binary Tree & BST Core", font_size=11.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(11)
        notes_pts = Text(
            "• Height, Balance & Diameter O(N)\n"
            "• BST Inorder Sorted & Skew Trap\n"
            "• Validate BST: Ancestor (min,max)\n"
            "• LCA: BST O(H) vs General BT O(N)",
            font="Consolas",
            font_size=6.4,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(11)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(11)
        url_txt = Text(
            "codernaccotax.co.in/dsa/topic/002_001_trees-bst-avl/4",
            font="Consolas",
            font_size=4.6,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(12)

        self.play(
            FadeOut(VGroup(sheet_grp, code_hl, b_hb)),
            Transform(ui["right_hdr_lbl"], Text("Study Tree & BST C Code", font_size=13.2, color="#7CE0F7", weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2)),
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

        export_srt_copies(self, root_dir, "07_dsa_trees_bst_core_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        DSATreesBSTCoreBengali().render()
