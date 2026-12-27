"""Bengali C Language tutorial (4K): Infix to Postfix & Evaluation with L->R and R->L Associativity (Dual ^)."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from common.project_paths import setup_project_paths

ROOT_DIR = setup_project_paths()

import warnings
import av
import numpy as np
from manim import *
from digital_logic_common import (
    LEFT_X,
    RIGHT_X,
    export_srt_copies,
    load_audio_clips,
    make_aligned_code_block,
    setup_scene_chrome,
)

warnings.filterwarnings("ignore", category=av.error.UnusedOptionWarning)
config.disable_caching_warning = True

SEGMENT_IDS = [
    "seg_01_terminology",
    "seg_02_associativity",
    "seg_03_conv_exp",
    "seg_04_conv_lr",
    "seg_05_eval_trace",
    "seg_06_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_terminology": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 1.95),
        ("আজ আমরা Stack-এ Infix থেকে Postfix ও Evaluation শিখবো।", 1.95, 7.19),
        ("মূল টার্ম: সংখ্যা হলো Operand, আর চিহ্ন হলো Operator।", 7.19, 12.66),
        ("মাঝে থাকলে Infix, আগে Prefix, আর শেষে Postfix।", 12.66, 17.67),
        ("কোন কাজ আগে হবে তা ঠিক করে Precedence: ^ > * / > + -।", 17.67, 27.86),
        ("সমান Precedence-এ কাজ কোন দিকে এগোবে তাই Associativity!", 27.86, 33.50),
        ("+ - * / হলো Left-to-Right, কিন্তু ^ হলো Right-to-Left!", 33.50, 38.760),
    ],
    "seg_02_associativity": [
        ("এই Associativity-র পার্থক্যটা ভালো করে বুঝুন!", 0.00, 2.89),
        ("Left-to-Right হওয়ায় 10 - 4 + 2-তে আগে বিয়োগ হয়।", 2.89, 8.43),
        ("কিন্তু দুটি Exponential পাশাপাশি থাকলে, যেমন 2 ^ 3 ^ 2—", 8.43, 13.37),
        ("Right-to-Left নিয়মে ডান দিক থেকে আগে 3^2 = 9 হয়,", 13.37, 17.46),
        ("তারপর 2^9 = 512! ভুল করে বাম থেকে করলে হতো 64।", 17.46, 23.86),
        ("তাই C-তে সমান Precedence-এ কেবল L->R হলে pop হয়,", 23.86, 28.82),
        ("কিন্তু '^' পেলে pop না করে সরাসরি push হয়!", 28.82, 33.336),
    ],
    "seg_03_conv_exp": [
        ("চলুন দুটি Exponential যুক্ত উদাহরণে দেখি:", 0.00, 3.51),
        ("2 ^ 3 ^ 2 - 6 / 2 + 1।", 3.51, 8.79),
        ("প্রথমে 2 গেল Postfix-এ, আর প্রথম '^' Stack-এ বসলো।", 8.79, 13.38),
        ("এরপর 3 গেল Postfix-এ। এবার এলো দ্বিতীয় '^'!", 13.38, 17.22),
        ("Stack-এর মাথায়ও '^'—সমান Precedence, কিন্তু Right-to-Left!", 17.22, 22.46),
        ("তাই প্রথম '^' pop হলো না, দ্বিতীয়টিও Stack-এ push হলো!", 22.46, 26.00),
        ("এরপর 2 গেল Postfix-এ।", 26.00, 28.104),
    ],
    "seg_04_conv_lr": [
        ("এবার এলো '-' (prec=1), আর Stack-এ '^'-এর prec=3!", 0.00, 6.55),
        ("তাই দুটি '^'-ই pop হয়ে Postfix হলো 2 3 2 ^ ^,", 6.55, 14.91),
        ("আর '-' Stack-এ বসলো।", 14.91, 16.91),
        ("এরপর 6 Postfix-এ, আর '/' বড় বলে Stack-এ গেল।", 16.91, 21.31),
        ("শেষে এলো '+'! '/' বড় বলে আগে pop হলো;", 21.31, 24.91),
        ("'-' ও '+' সমান ও Left-to-Right বলে '-' ও pop হলো!", 24.91, 29.56),
        ("শেষে 1 ও '+' বসে চূড়ান্ত Postfix হলো:", 29.56, 33.66),
        ("2 3 2 ^ ^ 6 2 / - 1 + !", 33.66, 41.616),
    ],
    "seg_05_eval_trace": [
        ("এবার Value Stack দিয়ে হিসাব করে দেখি মান 510 কীভাবে আসে!", 0.00, 3.99),
        ("প্রথমে 2, 3, 2 Stack-এ push হলো।", 3.99, 8.21),
        ("প্রথম '^'-এ op2 = 2, op1 = 3 -> ডানে আগে 3^2 = 9 বসলো!", 8.21, 16.36),
        ("দ্বিতীয় '^'-এ op2 = 9, op1 = 2 -> 2^9 = 512 বসলো!", 16.36, 23.58),
        ("এরপর 6 ও 2 push হয়ে ভাগ করলে 6 / 2 = 3!", 23.58, 28.70),
        ("শেষে '-' মানে 512 - 3 = 509, আর 1 যোগ হয়ে উত্তর 510!", 28.70, 38.784),
    ],
    "seg_06_complexity": [
        ("তাহলে দেখলেন—দুটি Exponential থাকলে", 0.00, 3.08),
        ("Right-to-Left নিয়মে উত্তর 512 হয়, 64 নয়!", 3.08, 8.59),
        ("একবার scan হয় বলে Time ও Space Complexity হলো O(n)।", 8.59, 16.57),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in। ধন্যবাদ!", 16.57, 23.880),
    ],
}

CONV_C_LINES: list[tuple[str, str]] = [
    ("int prec(char op) {", "#82AAFF"),
    ("    if (op == '^') return 3;       // Right->Left", "#FFD166"),
    ("    if (op == '*' || op == '/') return 2; // L->R", "#4ECDC4"),
    ("    if (op == '+' || op == '-') return 1; // L->R", "#4ECDC4"),
    ("    return 0;", "#F78C6C"),
    ("}", "#82AAFF"),
    ("void infixToPostfix(char* in, char* post) {", "#82AAFF"),
    ("    for (int i = 0; in[i]; i++) {", "#C792EA"),
    ("        char c = in[i];", "#E2E8F0"),
    ("        if (isdigit(c)) post[k++] = c;", "#C3E88D"),
    ("        else if (c == '(') pushOp('(');", "#7CE0F7"),
    ("        else if (c == ')') {", "#4ECDC4"),
    ("            while (peek() != '(') post[k++] = pop();", "#4ECDC4"),
    ("            pop();", "#8D9EC4"),
    ("        } else {", "#FFCB6B"),
    ("            while (top>=0 && (prec(peek())>prec(c) ||", "#FF6B6B"),
    ("                  (prec(peek())==prec(c) && c!='^')))", "#FFD166"),
    ("                post[k++] = pop();", "#FF6B6B"),
    ("            pushOp(c);", "#FFD166"),
    ("        }", "#FFCB6B"),
    ("    }", "#C792EA"),
    ("    while (top >= 0) post[k++] = pop();", "#C3E88D"),
    ("}", "#82AAFF"),
]

EVAL_C_LINES: list[tuple[str, str]] = [
    ("int power(int b, int e) {", "#82AAFF"),
    ("    int r = 1; while (e-- > 0) r *= b; return r;", "#FFD166"),
    ("}", "#82AAFF"),
    ("int apply(int op1, char op, int op2) {", "#82AAFF"),
    ("    if (op == '^') return power(op1, op2);", "#FFD166"),
    ("    if (op == '+') return op1 + op2;", "#C3E88D"),
    ("    if (op == '-') return op1 - op2;", "#FFD166"),
    ("    if (op == '*') return op1 * op2;", "#7CE0F7"),
    ("    return op1 / op2;", "#F78C6C"),
    ("}", "#82AAFF"),
    ("int evalPostfix(char* post) {", "#82AAFF"),
    ("    for (int i = 0; post[i]; i++) {", "#C792EA"),
    ("        char c = post[i];", "#E2E8F0"),
    ("        if (isdigit(c)) pushVal(c - '0');", "#C3E88D"),
    ("        else {", "#FFD166"),
    ("            int op2 = popV(); // 1st pop!", "#FF6B6B"),
    ("            int op1 = popV(); // 2nd pop!", "#4ECDC4"),
    ("            pushVal(apply(op1, c, op2));", "#FFD166"),
    ("        }", "#FFD166"),
    ("    }", "#C792EA"),
    ("    return popV(); // final result", "#C3E88D"),
    ("}", "#82AAFF"),
]

STACK_X = 1.55
SLOT_YS = [-0.36, 0.04, 0.44]


def make_token_row(tokens: list[str], center_x: float, y: float, step: float = 0.55, width: float = 0.46) -> list[VGroup]:
    """Build a row of token tiles centered at center_x."""
    start_x = center_x - ((len(tokens) - 1) * step) / 2.0
    tiles: list[VGroup] = []
    for i, tok in enumerate(tokens):
        col = "#7CE0F7" if tok.isdigit() else ("#4ECDC4" if tok in "()" else "#FFD166")
        bg = RoundedRectangle(width=width, height=0.39, corner_radius=0.06, fill_color="#111D38", fill_opacity=0.96, stroke_color=col, stroke_width=1.7).move_to(
            np.array([start_x + i * step, y, 0.0])
        )
        t = Text(tok, font="Consolas", font_size=13.0, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
        tiles.append(VGroup(bg, t).set_z_index(5))
    return tiles


def make_stack_box(txt_str: str, color: str = "#FFD166") -> VGroup:
    """Build an element box inside the Stack bucket."""
    bg = RoundedRectangle(width=1.06, height=0.34, corner_radius=0.06, fill_color="#132242", fill_opacity=0.96, stroke_color=color, stroke_width=1.8)
    t = Text(txt_str, font="Consolas", font_size=13.0, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
    return VGroup(bg, t).set_z_index(5)


class InfixPostfixCBengali(Scene):
    """4K Bengali C tutorial on Infix/Postfix with L->R & R->L Associativity and dual '^' example."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "infix_postfix_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Infix to Postfix & Evaluation in C",
            "Precedence + Associativity (L->R vs R->L for ^) + Stack Trace",
            "infix_postfix.c — Precedence & Associativity",
            "Core Terminology: Operands, Operators & Associativity",
            "Infix: A + B   |   Prefix: + A B   |   Postfix (RPN): A B +",
            "L->R: + - * /   |   R->L: ^ (Exponential: 2^3^2 = 512)",
            "Associativity resolves equal precedence: L->R pops, R->L pushes!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel ---
        prec_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        prec_txt = Text(
            "^ (3, R->L)  |  * / (2, L->R)  |  + - (1, L->R)  |  c!='^'",
            font="Consolas",
            font_size=9.2,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(prec_pill.get_center())

        conv_mobs, conv_ys = make_aligned_code_block(
            CONV_C_LINES, LEFT_X, 1.56, row_step=0.149, font_size=7.4, left_pad=2.92, show_line_numbers=True
        )
        eval_mobs, eval_ys = make_aligned_code_block(
            EVAL_C_LINES, LEFT_X, 1.54, row_step=0.155, font_size=7.6, left_pad=2.90, show_line_numbers=True
        )

        code_hl = RoundedRectangle(
            width=5.92, height=0.15, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, conv_ys[6], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Infix -> Postfix: Time O(n), Space O(n) (Operator Stack)\nPostfix Eval:     Time O(n), Space O(n) (Value Stack)",
            font="Consolas",
            font_size=9.0,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(comp_box.get_center())

        def hl_conv(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, conv_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.28,
            )

        def hl_eval(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, eval_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.28,
            )

        def set_right_hdr(text: str, col: str = "#9FB3E8") -> None:
            self.play(
                Transform(
                    ui["right_hdr_lbl"],
                    Text(text, font_size=14, color=col, weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2),
                ),
                run_time=0.35,
            )

        # --- Stage 1: Terminology Guide ---
        t1_box = RoundedRectangle(width=6.32, height=0.62, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.95, stroke_color="#7CE0F7", stroke_width=1.5).move_to(
            np.array([RIGHT_X, 1.58, 0.0])
        )
        t1_txt = Text(
            "1. Operand vs Operator:  2 + 3 -> 2, 3 = Operands  |  + = Operator",
            font="Consolas",
            font_size=9.6,
            color="#EAEAF2",
            weight=BOLD,
        ).move_to(t1_box.get_center())

        t2_cards = VGroup()
        for cx, ttl, ex, desc, col in [
            (1.22, "INFIX", "A + B", "Operator BETWEEN\nNeeds ( ) & rules", "#FFD166"),
            (3.35, "PREFIX", "+ A B", "Operator BEFORE\n(Polish Notation)", "#7CE0F7"),
            (5.48, "POSTFIX", "A B +", "Operator AFTER (RPN)\nNO ( ), Stack Fast!", "#C3E88D"),
        ]:
            c = RoundedRectangle(width=1.96, height=1.04, corner_radius=0.09, fill_color="#0F172A", fill_opacity=0.96, stroke_color=col, stroke_width=1.6).move_to(
                np.array([cx, 0.62, 0.0])
            )
            h = Text(ttl, font="Consolas", font_size=11.0, color=col, weight=BOLD).move_to(np.array([cx, 0.94, 0.0]))
            e = Text(ex, font="Consolas", font_size=13.5, color="#FFFFFF", weight=BOLD).move_to(np.array([cx, 0.64, 0.0]))
            d = Text(desc, font_size=9.5, color="#C8D2EC", line_spacing=1.12).move_to(np.array([cx, 0.29, 0.0]))
            t2_cards.add(VGroup(c, h, e, d))

        t3_box = RoundedRectangle(width=6.32, height=0.76, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.5).move_to(
            np.array([RIGHT_X, -0.40, 0.0])
        )
        t3_txt = Text(
            "3. Precedence:  ^ (3)  >  * / (2)  >  + - (1)\n4. Associativity:  L->R (* / + -)  vs  R->L (^ Exponential)",
            font="Consolas",
            font_size=9.2,
            color="#B5F5EC",
            line_spacing=1.24,
        ).move_to(t3_box.get_center())
        term_grp = VGroup(t1_box, t1_txt, t2_cards, t3_box, t3_txt)

        # === SEGMENT 1: Terminology ===
        t0, t_end = ui["start_voice"]("seg_01_terminology")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], prec_pill, prec_txt, conv_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(FadeIn(t1_box), FadeIn(t1_txt), Create(code_hl), run_time=0.7)
        ui["wait_until"](t0 + 12.5)
        self.play(LaggedStart(*[FadeIn(card, shift=UP * 0.12) for card in t2_cards], lag_ratio=0.3), run_time=1.9)
        ui["wait_until"](t0 + 27.5)
        self.play(FadeIn(t3_box), FadeIn(t3_txt), Circumscribe(prec_pill, color="#4ECDC4"), run_time=1.1)
        ui["wait_until"](t_end)

        # --- Stage 2: Associativity Deep Dive (L->R vs R->L for ^) ---
        lr_card = RoundedRectangle(width=2.96, height=1.78, corner_radius=0.10, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8).move_to(
            np.array([RIGHT_X - 1.62, 0.96, 0.0])
        )
        lr_hdr = Text("LEFT-TO-RIGHT (L->R)", font="Consolas", font_size=10.5, color="#4ECDC4", weight=BOLD).move_to(np.array([RIGHT_X - 1.62, 1.62, 0.0]))
        lr_body = Text(
            "Operators:  +  -  *  /\n\n10 - 4 + 2\n= (10 - 4) + 2\n= 6 + 2 = 8",
            font="Consolas",
            font_size=10.0,
            color="#EAEAF2",
            line_spacing=1.16,
        ).move_to(np.array([RIGHT_X - 1.62, 0.86, 0.0]))

        rl_card = RoundedRectangle(width=3.14, height=1.78, corner_radius=0.10, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.8).move_to(
            np.array([RIGHT_X + 1.58, 0.96, 0.0])
        )
        rl_hdr = Text("RIGHT-TO-LEFT (R->L)", font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(np.array([RIGHT_X + 1.58, 1.62, 0.0]))
        rl_body = Text(
            "Operator: ^ (Exponential)\n\n2 ^ 3 ^ 2\nRIGHT: 2 ^ (3^2) = 512 (OK)\nWRONG: (2^3) ^ 2 = 64  (X)",
            font="Consolas",
            font_size=9.5,
            color="#C3E88D",
            line_spacing=1.16,
        ).move_to(np.array([RIGHT_X + 1.58, 0.86, 0.0]))

        assoc_rule = RoundedRectangle(width=6.32, height=0.72, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.6).move_to(
            np.array([RIGHT_X, -0.34, 0.0])
        )
        assoc_rule_txt = Text(
            "C Stack Rule on Equal Precedence (prec(peek()) == prec(c)):\nL->R (c != '^') -> POP top!   |   R->L (c == '^') -> PUSH directly!",
            font="Consolas",
            font_size=9.0,
            color="#FFD166",
            line_spacing=1.22,
        ).move_to(assoc_rule.get_center())
        assoc_grp = VGroup(lr_card, lr_hdr, lr_body, rl_card, rl_hdr, rl_body, assoc_rule, assoc_rule_txt)

        # === SEGMENT 2: Associativity Comparison ===
        t0, t_end = ui["start_voice"]("seg_02_associativity")
        ui["set_status"]("Associativity: Left-to-Right (+ - * /) vs Right-to-Left (^)", "#FFD166")
        self.play(FadeOut(term_grp), run_time=0.45)
        self.remove(term_grp)
        set_right_hdr("Associativity Matters: 2 ^ 3 ^ 2 = 512, NOT 64!", "#FFD166")
        self.play(FadeIn(lr_card), FadeIn(lr_hdr), FadeIn(lr_body), run_time=0.7)
        ui["set_mode_vars"]("L->R (+ - * /): Equal precedence evaluates left first", "#4ECDC4", "10 - 4 + 2  =  (10 - 4) + 2  =  8")
        ui["wait_until"](t0 + 8.3)
        self.play(FadeIn(rl_card), FadeIn(rl_hdr), FadeIn(rl_body), run_time=0.75)
        ui["set_mode_vars"]("R->L (^ Power): Dual ^ evaluates right-to-left (2^(3^2))", "#FFD166", "2 ^ 3 ^ 2  =  2 ^ 9  =  512  (NOT (2^3)^2 = 64!)")
        ui["wait_until"](t0 + 23.7)
        self.play(FadeIn(assoc_rule), FadeIn(assoc_rule_txt), run_time=0.7)
        hl_conv(16, "#FFD166")
        ui["set_trace"]("In C: prec(peek()) == prec(c) && c != '^' handles R->L for '^'!", "#FFD166")
        ui["wait_until"](t_end)

        # --- Stage 3: Infix -> Postfix Machine for Dual '^' Expression ---
        # 2 ^ 3 ^ 2 - 6 / 2 + 1  (11 tokens)
        in_tokens = ["2", "^", "3", "^", "2", "-", "6", "/", "2", "+", "1"]
        in_tiles = make_token_row(in_tokens, RIGHT_X, 1.66, step=0.55, width=0.45)
        scan_ptr = Arrow(np.array([in_tiles[0].get_center()[0], 1.16, 0]), np.array([in_tiles[0].get_center()[0], 1.44, 0]), buff=0.02, color="#FFD166", stroke_width=2.6, max_tip_length_to_length_ratio=0.32).set_z_index(8)

        bucket_walls = VMobject(color="#4ECDC4", stroke_width=2.8)
        bucket_walls.set_points_as_corners([
            np.array([STACK_X - 0.62, 0.72, 0]),
            np.array([STACK_X - 0.62, -0.58, 0]),
            np.array([STACK_X + 0.62, -0.58, 0]),
            np.array([STACK_X + 0.62, 0.72, 0]),
        ]).set_z_index(4)
        stk_lbl = Text("Operator Stack", font="Consolas", font_size=10.2, color="#4ECDC4", weight=BOLD).move_to(np.array([STACK_X, -0.73, 0]))

        rule_card = RoundedRectangle(width=3.68, height=0.68, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.5).move_to(
            np.array([4.58, 0.56, 0])
        )
        rule_txt = Text("Rule: Scan left to right", font="Consolas", font_size=9.8, color="#FFD166", weight=BOLD).move_to(rule_card.get_center())

        out_card = RoundedRectangle(width=3.68, height=0.68, corner_radius=0.09, fill_color="#0F1D2B", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.6).move_to(
            np.array([4.58, -0.32, 0])
        )
        out_hdr = Text("Postfix Output:", font="Consolas", font_size=9.5, color="#9FB3E8").move_to(np.array([4.58, -0.10, 0]))
        out_val = Text("(empty)", font="Consolas", font_size=11.6, color="#C3E88D", weight=BOLD).move_to(np.array([4.58, -0.40, 0]))

        conv_ui = VGroup(*in_tiles, scan_ptr, bucket_walls, stk_lbl, rule_card, rule_txt, out_card, out_hdr, out_val)
        op_stack: list[VGroup] = []

        def set_rule(msg: str, col: str = "#FFD166") -> None:
            self.play(Transform(rule_txt, Text(msg, font="Consolas", font_size=9.6, color=col, weight=BOLD).move_to(rule_card.get_center())), run_time=0.26)

        def set_postfix(s: str) -> None:
            self.play(Transform(out_val, Text(s, font="Consolas", font_size=11.6, color="#C3E88D", weight=BOLD).move_to(out_val.get_center())), run_time=0.26)

        def move_scan(i: int) -> None:
            cx = in_tiles[i].get_center()[0]
            self.play(
                scan_ptr.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(in_tiles[i], color="#FFD166", scale_factor=1.10),
                run_time=0.35,
            )

        def push_op(tok: str, col: str = "#FFD166") -> None:
            idx = len(op_stack)
            box = make_stack_box(tok, col).move_to(np.array([STACK_X, 0.92, 0]))
            op_stack.append(box)
            self.play(FadeIn(box, scale=0.8), run_time=0.22)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.35)

        def pop_op() -> None:
            box = op_stack.pop()
            self.play(box.animate.move_to(np.array([4.58, -0.32, 0])).set_opacity(0.0), run_time=0.38)
            self.remove(box)

        # === SEGMENT 3: Dual '^' R->L Trace (2 ^ 3 ^ 2) ===
        t0, t_end = ui["start_voice"]("seg_03_conv_exp")
        ui["set_status"]("Part A: Dual Exponential Trace  2 ^ 3 ^ 2 - 6 / 2 + 1", "#7CE0F7")
        self.play(FadeOut(assoc_grp), run_time=0.45)
        self.remove(assoc_grp)
        set_right_hdr("Infix -> Postfix: 2 ^ 3 ^ 2 - 6 / 2 + 1", "#7CE0F7")
        self.play(FadeIn(conv_ui), run_time=0.75)
        ui["set_mode_vars"]("Scanning Dual Exponential: 2 ^ 3 ^ 2 - 6 / 2 + 1", "#7CE0F7", "Stack: [ ]   |   Postfix: (empty)")

        ui["wait_until"](t0 + 8.7)
        # '2', first '^'
        hl_conv(9, "#C3E88D")
        set_rule("Operand '2' -> Send to Postfix", "#C3E88D")
        set_postfix("2")
        move_scan(1)
        hl_conv(18, "#FFD166")
        set_rule("1st '^' -> Stack empty, Push '^'", "#FFD166")
        push_op("^", "#FFD166")
        ui["set_mode_vars"]("Sent '2', pushed 1st '^' (prec=3, R->L)", "#FFD166", "Stack: [ ^ ]   |   Postfix: 2")

        ui["wait_until"](t0 + 13.3)
        # '3', second '^' (CRITICAL R->L!)
        move_scan(2)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3")
        ui["wait_until"](t0 + 17.0)
        move_scan(3)
        hl_conv(16, "#FFD166")
        set_rule("2nd '^' meets '^': R->L -> DO NOT POP!", "#FFD166")
        ui["set_trace"]("Equal '^' with c == '^' (R->L): Push 2nd '^' without popping!", "#FFD166")
        ui["wait_until"](t0 + 22.3)
        hl_conv(18, "#FFD166")
        push_op("^", "#4ECDC4")
        ui["set_mode_vars"]("R->L rule kept 1st '^' and pushed 2nd '^'!", "#4ECDC4", "Stack: [ ^, ^ ]   |   Postfix: 2 3")

        ui["wait_until"](t0 + 25.8)
        move_scan(4)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Precedence + L->R Trace (- 6 / 2 + 1) ===
        t0, t_end = ui["start_voice"]("seg_04_conv_lr")
        ui["set_status"]("Precedence (^ > / > - +) & L->R Associativity (- vs +)", "#4ECDC4")

        # '-' arrives (prec=1 < 3) -> pops BOTH '^'!
        move_scan(5)
        hl_conv(15, "#FF6B6B")
        set_rule("'-' (1) < '^' (3) -> Pop BOTH '^'!", "#FF6B6B")
        ui["set_trace"]("'-' has lower prec=1 than '^' (3), so both '^' pop first!", "#FF6B6B")
        ui["wait_until"](t0 + 6.4)
        pop_op()
        set_postfix("2 3 2 ^")
        pop_op()
        set_postfix("2 3 2 ^ ^")
        hl_conv(18, "#FFD166")
        push_op("-", "#FFD166")
        ui["set_mode_vars"]("Popped both '^' -> pushed '-' onto Stack", "#FFD166", "Stack: [ - ]   |   Postfix: 2 3 2 ^ ^")

        ui["wait_until"](t0 + 16.8)
        # '6', '/'
        move_scan(6)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2 ^ ^ 6")
        move_scan(7)
        hl_conv(18, "#7CE0F7")
        set_rule("'/' (2) > '-' (1) -> Push '/'", "#7CE0F7")
        push_op("/", "#7CE0F7")
        ui["set_mode_vars"]("Sent '6', pushed '/' (prec=2 > '-' prec=1)", "#7CE0F7", "Stack: [ -, / ]   |   Postfix: 2 3 2 ^ ^ 6")

        ui["wait_until"](t0 + 21.2)
        # '2', '+'
        move_scan(8)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2 ^ ^ 6 2")
        move_scan(9)
        hl_conv(15, "#FF6B6B")
        set_rule("'+' pops '/' (2>1), then L->R pops '-' (1==1)!", "#FF6B6B")
        ui["set_trace"]("'+' pops higher '/', then equal L->R '-' (+ != '^')!", "#4ECDC4")
        pop_op()  # '/'
        set_postfix("2 3 2 ^ ^ 6 2 /")
        ui["wait_until"](t0 + 24.8)
        hl_conv(16, "#4ECDC4")
        pop_op()  # '-'
        set_postfix("2 3 2 ^ ^ 6 2 / -")
        hl_conv(18, "#FFD166")
        push_op("+", "#FFD166")

        ui["wait_until"](t0 + 29.5)
        # '1', End
        move_scan(10)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2 ^ ^ 6 2 / - 1")
        hl_conv(21, "#C3E88D")
        set_rule("End -> Pop '+'! Conversion Done", "#C3E88D")
        pop_op()
        set_postfix("2 3 2 ^ ^ 6 2 / - 1 +")
        ui["set_mode_vars"]("Final Postfix: 2 3 2 ^ ^ 6 2 / - 1 +", "#C3E88D", "Stack: [ ]   |   Ready to Evaluate!")
        ui["set_trace"]("Postfix: 2 3 2 ^ ^ 6 2 / - 1 +  (Both '^' grouped right!)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Postfix Evaluation Trace -> 510 ===
        t0, t_end = ui["start_voice"]("seg_05_eval_trace")
        ui["set_status"]("Part B: Evaluating 2 3 2 ^ ^ 6 2 / - 1 +  ->  510", "#C3E88D")
        self.play(FadeOut(conv_ui), FadeOut(conv_mobs), run_time=0.45)
        self.remove(conv_ui, conv_mobs)

        self.play(
            Transform(ui["left_hdr_lbl"], Text("evalPostfix.c — With power() & Stack", font_size=14, color="#9FB3E8", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeIn(eval_mobs),
            code_hl.animate.move_to(np.array([LEFT_X, eval_ys[10], 0.0])).set_stroke("#4ECDC4").set_fill("#4ECDC4", opacity=0.18),
            run_time=0.55,
        )
        set_right_hdr("Postfix Evaluation: 2 3 2 ^ ^ 6 2 / - 1 +", "#4ECDC4")

        post_tokens = ["2", "3", "2", "^", "^", "6", "2", "/", "-", "1", "+"]
        post_tiles = make_token_row(post_tokens, RIGHT_X, 1.66, step=0.55, width=0.45)
        eval_scan = Arrow(np.array([post_tiles[0].get_center()[0], 1.16, 0]), np.array([post_tiles[0].get_center()[0], 1.44, 0]), buff=0.02, color="#4ECDC4", stroke_width=2.6, max_tip_length_to_length_ratio=0.32).set_z_index(8)

        val_bucket = bucket_walls.copy()
        val_lbl = Text("Value Stack", font="Consolas", font_size=10.2, color="#4ECDC4", weight=BOLD).move_to(np.array([STACK_X, -0.73, 0]))
        alu_card = RoundedRectangle(width=3.68, height=1.52, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.6).move_to(
            np.array([4.58, 0.12, 0])
        )
        alu_hdr = Text("Evaluation ALU (op1 <op> op2)", font="Consolas", font_size=10.0, color="#7CE0F7", weight=BOLD).move_to(np.array([4.58, 0.64, 0]))
        alu_pop2 = Text("op2 (1st pop): --", font="Consolas", font_size=10.8, color="#FF6B6B").move_to(np.array([4.58, 0.30, 0]))
        alu_pop1 = Text("op1 (2nd pop): --", font="Consolas", font_size=10.8, color="#4ECDC4").move_to(np.array([4.58, 0.00, 0]))
        alu_res = Text("op1 <op> op2 = --", font="Consolas", font_size=12.2, color="#FFD166", weight=BOLD).move_to(np.array([4.58, -0.38, 0]))
        eval_ui = VGroup(*post_tiles, eval_scan, val_bucket, val_lbl, alu_card, alu_hdr, alu_pop2, alu_pop1, alu_res)

        self.play(FadeIn(eval_ui), run_time=0.6)
        val_stack: list[VGroup] = []

        def move_escan(i: int) -> None:
            cx = post_tiles[i].get_center()[0]
            self.play(
                eval_scan.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(post_tiles[i], color="#4ECDC4", scale_factor=1.10),
                run_time=0.30,
            )

        def push_val_box(v: int, col: str = "#7CE0F7") -> None:
            idx = len(val_stack)
            box = make_stack_box(str(v), col).move_to(np.array([STACK_X, 0.92, 0]))
            val_stack.append(box)
            self.play(FadeIn(box, scale=0.8), run_time=0.18)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.30)

        def pop_val_box() -> None:
            box = val_stack.pop()
            self.play(FadeOut(box, shift=RIGHT * 0.55), run_time=0.26)
            self.remove(box)

        def set_alu(p2: str, p1: str, res: str) -> None:
            self.play(
                Transform(alu_pop2, Text(p2, font="Consolas", font_size=10.8, color="#FF6B6B", weight=BOLD).move_to(alu_pop2.get_center())),
                Transform(alu_pop1, Text(p1, font="Consolas", font_size=10.8, color="#4ECDC4", weight=BOLD).move_to(alu_pop1.get_center())),
                Transform(alu_res, Text(res, font="Consolas", font_size=12.0, color="#C3E88D", weight=BOLD).move_to(alu_res.get_center())),
                run_time=0.30,
            )

        # Push 2, 3, 2
        ui["wait_until"](t0 + 3.9)
        hl_eval(13, "#C3E88D")
        push_val_box(2, "#7CE0F7")
        move_escan(1)
        push_val_box(3, "#7CE0F7")
        move_escan(2)
        push_val_box(2, "#7CE0F7")
        ui["set_mode_vars"]("Pushed 2, 3, 2 onto Value Stack", "#7CE0F7", "Value Stack: [ 2, 3, 2 ]")

        # 1st '^': op2=2, op1=3 -> 3^2 = 9
        ui["wait_until"](t0 + 8.1)
        move_escan(3)
        hl_eval(4, "#FFD166")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 2", "op1 (2nd pop): 3", "3 ^ 2 = 9  (R->L first!)")
        push_val_box(9, "#FFD166")
        ui["set_mode_vars"]("1st '^': right pair 3 ^ 2 = 9 pushed!", "#FFD166", "Value Stack: [ 2, 9 ]")

        # 2nd '^': op2=9, op1=2 -> 2^9 = 512
        ui["wait_until"](t0 + 16.2)
        move_escan(4)
        hl_eval(4, "#FFD166")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 9", "op1 (2nd pop): 2", "2 ^ 9 = 512  (NOT 64!)")
        push_val_box(512, "#C3E88D")
        ui["set_mode_vars"]("2nd '^': 2 ^ 9 = 512 pushed! (Right-to-Left exact!)", "#C3E88D", "Value Stack: [ 512 ]")
        ui["set_trace"]("2 ^ 3 ^ 2 evaluated cleanly to 512!", "#C3E88D")

        # Push 6, 2; '/' -> 6 / 2 = 3
        ui["wait_until"](t0 + 23.4)
        move_escan(5)
        hl_eval(13, "#C3E88D")
        push_val_box(6, "#7CE0F7")
        move_escan(6)
        push_val_box(2, "#7CE0F7")
        move_escan(7)
        hl_eval(8, "#7CE0F7")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 2", "op1 (2nd pop): 6", "6 / 2 = 3")
        push_val_box(3, "#7CE0F7")
        ui["set_mode_vars"]("'/' computed op1 / op2 = 6 / 2 = 3", "#7CE0F7", "Value Stack: [ 512, 3 ]")

        # '-' -> 512 - 3 = 509; Push 1, '+' -> 510!
        ui["wait_until"](t0 + 28.6)
        move_escan(8)
        hl_eval(6, "#FF6B6B")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 3", "op1 (2nd pop): 512", "512 - 3 = 509")
        push_val_box(509, "#FFD166")
        move_escan(9)
        push_val_box(1, "#7CE0F7")
        move_escan(10)
        hl_eval(5, "#C3E88D")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 1", "op1 (2nd pop): 509", "509 + 1 = 510  (Answer!)")
        hl_eval(20, "#C3E88D")
        push_val_box(510, "#C3E88D")
        ui["set_mode_vars"]("Final Answer: 2^3^2 - 6/2 + 1 = 512 - 3 + 1 = 510!", "#C3E88D", "Value Stack Top = 510  (Final Result!)")
        ui["set_trace"]("Exact Result = 510! Both R->L (^) and L->R (+ - /) worked!", "#C3E88D")
        self.play(Indicate(val_stack[-1], color="#C3E88D"), Circumscribe(alu_card, color="#C3E88D"), run_time=1.0)
        ui["wait_until"](t_end)

        # === SEGMENT 6: Complexity & Outro ===
        t0, t_end = ui["start_voice"]("seg_06_complexity")
        ui["set_status"]("Summary: R->L for ^, L->R for + - * /  |  Time & Space O(n)", color=GREEN_C)
        ui["set_mode_vars"]("Single Pass Conversion & Evaluation -> Time & Space O(n)", GREEN_C, "2^3^2 = 512 (R->L)  |  c!='^' distinguishes R->L vs L->R")
        ui["set_trace"]("Learn more C & DSA at www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 16.4)
        self.play(
            Circumscribe(comp_box, color=GREEN_C),
            Circumscribe(ui["brand_ur"], color="#7CE0F7"),
            Circumscribe(ui["trace_box"], color=GREEN_C),
            run_time=1.2,
        )
        ui["wait_until"](t_end + 0.7)

        export_srt_copies(self, root_dir, "infix_postfix_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        InfixPostfixCBengali().render()
