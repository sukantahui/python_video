"""Bengali C Language tutorial (4K): Infix to Postfix Conversion & Postfix Evaluation (Terminology + Stack Trace)."""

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
    "seg_02_conv_paren",
    "seg_03_conv_prec",
    "seg_04_eval_intro",
    "seg_05_eval_trace",
    "seg_06_complexity",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_terminology": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.09),
        ("আজ আমরা Stack-এর সবচেয়ে গুরুত্বপূর্ণ ব্যবহার—", 2.09, 5.07),
        ("Infix থেকে Postfix ও Postfix evaluation শিখবো।", 5.07, 9.61),
        ("প্রথমে মূল terminology-গুলো বুঝে নিন:", 9.61, 12.08),
        ("যে সংখ্যার উপর কাজ হয় তা Operand,", 12.08, 15.09),
        ("আর যোগ-বিয়োগ-গুণ চিহ্ন হলো Operator।", 15.09, 17.86),
        ("Operator মাঝখানে থাকলে (A + B) তাকে বলে Infix;", 17.86, 23.16),
        ("আগে থাকলে Prefix,", 23.16, 24.86),
        ("আর শেষে থাকলে Postfix বা Reverse Polish Notation।", 24.86, 28.89),
        ("Postfix-এ কোনো bracket লাগে না।", 28.89, 31.44),
        ("কোন কাজ আগে হবে তা ঠিক করে Precedence—", 31.44, 35.01),
        ("Power (^) সবচেয়ে বড়, তারপর * ও /, শেষে + ও -;", 35.01, 40.09),
        ("সমান precedence-এ বাম থেকে ডানে কাজকে বলে Associativity!", 40.09, 45.240),
    ],
    "seg_02_conv_paren": [
        ("এবার পুরো উদাহরণে দেখুন:", 0.00, 1.90),
        ("Infix expression হলো: ( 2 + 3 ) * 4 - 6।", 1.90, 9.39),
        ("এখানে বাঁদিকে Operator Stack ও ডানদিকে Postfix তৈরি হবে।", 9.39, 14.90),
        ("প্রথম token '('—তাই সরাসরি Stack-এ push হলো।", 14.90, 19.67),
        ("পরের token 2 একটি Operand—তা সোজা Postfix-এ চলে যায়।", 19.67, 25.34),
        ("তারপর + Stack-এ push হলো, এবং 3 গেল Postfix-এ।", 25.34, 30.10),
        ("এবার এলো close bracket ')'!", 30.10, 31.87),
        ("নিয়ম: ')' পেলেই '(' না আসা পর্যন্ত pop করে Postfix-এ পাঠাবো—", 31.87, 38.71),
        ("তাই + বেরিয়ে Postfix হলো 2 3 +, আর দুটি bracket-ই বাদ হলো!", 38.71, 44.184),
    ],
    "seg_03_conv_prec": [
        ("এবার পরের token *—Stack খালি থাকায় এটি push হলো,", 0.00, 6.05),
        ("আর Operand 4 সরাসরি Postfix-এ গিয়ে হলো 2 3 + 4।", 6.05, 10.98),
        ("এবার মন দিয়ে দেখুন পরের token - !", 10.98, 13.27),
        ("নতুন operator-এর precedence <= top হলে top-কে pop করতে হয়।", 13.27, 20.99),
        ("এখানে * (prec=2) > - (prec=1), তাই * pop হয়ে Postfix-এ যায়,", 20.99, 25.65),
        ("তারপর - Stack-এ বসবে!", 25.65, 28.22),
        ("এরপর 6 যাবে Postfix-এ, আর শেষে Stack খালি করতে - pop হয়—", 28.22, 32.36),
        ("ফলে চূড়ান্ত Postfix হলো: 2 3 + 4 * 6 - !", 32.36, 39.648),
    ],
    "seg_04_eval_intro": [
        ("কম্পিউটার এই Postfix expression কীভাবে হিসাব করে?", 0.00, 5.11),
        ("এবার Stack-এ operator নয়, সংখ্যার মান (Operand) রাখা হয়!", 5.11, 10.63),
        ("বাম থেকে ডানে token পড়ুন—Operand পেলে Stack-এ push করুন।", 10.63, 17.69),
        ("Operator পেলে দুটি সংখ্যা pop করে হিসাব করুন ও উত্তর push করুন!", 17.69, 24.864),
    ],
    "seg_05_eval_trace": [
        ("চলুন 2 3 + 4 * 6 - হিসাব করে দেখি!", 0.00, 4.68),
        ("প্রথমে 2 ও 3 সংখ্যা বলে Value Stack-এ push হলো।", 4.68, 8.95),
        ("এরপর + এলে 3 ও 2 pop হয়ে 2 + 3 = 5 Stack-এ বসলো।", 8.95, 15.71),
        ("তারপর 4 push হলো, আর * এলে 5 * 4 = 20 Stack-এ গেল।", 15.71, 22.49),
        ("সবচেয়ে জরুরি সতর্কতা: 6 push হলো, তারপর এলো - !", 22.49, 28.39),
        ("প্রথম pop-টি হলো op2 = 6, আর দ্বিতীয় pop-টি হলো op1 = 20—", 28.39, 33.04),
        ("তাই হিসাব হবে op1 - op2, মানে 20 - 6 = 14!", 33.04, 43.60),
        ("শেষ উত্তর হলো 14!", 43.60, 46.248),
    ],
    "seg_06_complexity": [
        ("Infix-এ bracket ও precedence জটিল হলেও Postfix দ্রুত কাজ করে।", 0.00, 8.39),
        ("পুরো expression মাত্র একবার বাম থেকে ডানে scan করা হয়,", 8.39, 12.87),
        ("তাই Conversion ও Evaluation-এর time ও space O(n)!", 12.87, 19.69),
        ("আরও শিখতে visit করুন www.codernaccotax.co.in।", 19.69, 26.32),
        ("ধন্যবাদ!", 26.32, 27.600),
    ],
}

CONV_C_LINES: list[tuple[str, str]] = [
    ("int prec(char op) {", "#82AAFF"),
    ("    if (op == '^') return 3;", "#FFD166"),
    ("    if (op == '*' || op == '/') return 2;", "#FFD166"),
    ("    if (op == '+' || op == '-') return 1;", "#FFD166"),
    ("    return 0;", "#F78C6C"),
    ("}", "#82AAFF"),
    ("void infixToPostfix(char* in, char* post) {", "#82AAFF"),
    ("    for (int i = 0; in[i]; i++) {", "#C792EA"),
    ("        char c = in[i];", "#E2E8F0"),
    ("        if (isdigit(c)) post[k++] = c;", "#C3E88D"),
    ("        else if (c == '(') pushOp('(');", "#7CE0F7"),
    ("        else if (c == ')') {", "#4ECDC4"),
    ("            while (peek() != '(') post[k++] = pop();", "#4ECDC4"),
    ("            pop(); // discard '('", "#8D9EC4"),
    ("        } else {", "#FFCB6B"),
    ("            while (top>=0 && prec(peek())>=prec(c))", "#FF6B6B"),
    ("                post[k++] = pop();", "#FF6B6B"),
    ("            pushOp(c);", "#FFD166"),
    ("        }", "#FFCB6B"),
    ("    }", "#C792EA"),
    ("    while (top >= 0) post[k++] = pop();", "#C3E88D"),
    ("}", "#82AAFF"),
]

EVAL_C_LINES: list[tuple[str, str]] = [
    ("int apply(int op1, char op, int op2) {", "#82AAFF"),
    ("    if (op == '+') return op1 + op2;", "#C3E88D"),
    ("    if (op == '-') return op1 - op2;", "#FFD166"),
    ("    if (op == '*') return op1 * op2;", "#7CE0F7"),
    ("    return op1 / op2;", "#F78C6C"),
    ("}", "#82AAFF"),
    ("int evalPostfix(char* post) {", "#82AAFF"),
    ("    for (int i = 0; post[i]; i++) {", "#C792EA"),
    ("        char c = post[i];", "#E2E8F0"),
    ("        if (isdigit(c))", "#C3E88D"),
    ("            pushVal(c - '0');", "#C3E88D"),
    ("        else {", "#FFD166"),
    ("            int op2 = popV(); // popped 1st!", "#FF6B6B"),
    ("            int op1 = popV(); // popped 2nd!", "#4ECDC4"),
    ("            pushVal(apply(op1, c, op2));", "#FFD166"),
    ("        }", "#FFD166"),
    ("    }", "#C792EA"),
    ("    return popV(); // final result", "#C3E88D"),
    ("}", "#82AAFF"),
]

STACK_X = 1.55
SLOT_YS = [-0.36, 0.04, 0.44]


def make_token_row(tokens: list[str], center_x: float, y: float, step: float = 0.62, width: float = 0.52) -> list[VGroup]:
    """Build a row of token tiles centered at center_x."""
    start_x = center_x - ((len(tokens) - 1) * step) / 2.0
    tiles: list[VGroup] = []
    for i, tok in enumerate(tokens):
        col = "#7CE0F7" if tok.isdigit() else ("#4ECDC4" if tok in "()" else "#FFD166")
        bg = RoundedRectangle(width=width, height=0.40, corner_radius=0.06, fill_color="#111D38", fill_opacity=0.96, stroke_color=col, stroke_width=1.7).move_to(
            np.array([start_x + i * step, y, 0.0])
        )
        t = Text(tok, font="Consolas", font_size=13.5, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
        tiles.append(VGroup(bg, t).set_z_index(5))
    return tiles


def make_stack_box(txt_str: str, color: str = "#FFD166") -> VGroup:
    """Build an element box inside the Stack bucket."""
    bg = RoundedRectangle(width=1.06, height=0.34, corner_radius=0.06, fill_color="#132242", fill_opacity=0.96, stroke_color=color, stroke_width=1.8)
    t = Text(txt_str, font="Consolas", font_size=13.0, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
    return VGroup(bg, t).set_z_index(5)


class InfixPostfixCBengali(Scene):
    """4K Bengali C tutorial explaining Infix/Prefix/Postfix terminology, conversion & evaluation."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "infix_postfix_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Infix to Postfix & Evaluation in C",
            "Terminology (Operand, Operator, Precedence) + Stack Trace",
            "infix_postfix.c — Precedence & Infix->Postfix",
            "Core Terminology: Operands, Operators & Notations",
            "Infix: A + B   |   Prefix: + A B   |   Postfix (RPN): A B +",
            "Precedence: ^ (3) > * / (2) > + - (1)   |   Parentheses: ( )",
            "Postfix needs NO parentheses and evaluates left-to-right with a Stack!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel: Top Precedence Pill + Code Block + Complexity Card ---
        prec_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        prec_txt = Text(
            "( )  |  ^ (3, R->L)  |  * / (2, L->R)  |  + - (1, L->R)",
            font="Consolas",
            font_size=9.5,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(prec_pill.get_center())

        conv_mobs, conv_ys = make_aligned_code_block(
            CONV_C_LINES, LEFT_X, 1.56, row_step=0.155, font_size=7.6, left_pad=2.92, show_line_numbers=True
        )
        eval_mobs, eval_ys = make_aligned_code_block(
            EVAL_C_LINES, LEFT_X, 1.50, row_step=0.180, font_size=8.4, left_pad=2.88, show_line_numbers=True
        )

        code_hl = RoundedRectangle(
            width=5.92, height=0.155, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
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
                run_time=0.3,
            )

        def hl_eval(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, eval_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.3,
            )

        def set_right_hdr(text: str, col: str = "#9FB3E8") -> None:
            self.play(
                Transform(
                    ui["right_hdr_lbl"],
                    Text(text, font_size=14, color=col, weight=BOLD).move_to(ui["right_hdr"].get_center()).set_z_index(2),
                ),
                run_time=0.4,
            )

        # --- Right Stage 1 (Terminology Guide) ---
        t1_box = RoundedRectangle(width=6.32, height=0.68, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.95, stroke_color="#7CE0F7", stroke_width=1.5).move_to(
            np.array([RIGHT_X, 1.56, 0.0])
        )
        t1_txt = Text(
            "1. Operand vs Operator:   In   2 + 3  ->  2, 3 = Operands (Values)   |   + = Operator",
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
            c = RoundedRectangle(width=1.96, height=1.08, corner_radius=0.09, fill_color="#0F172A", fill_opacity=0.96, stroke_color=col, stroke_width=1.6).move_to(
                np.array([cx, 0.56, 0.0])
            )
            h = Text(ttl, font="Consolas", font_size=11.0, color=col, weight=BOLD).move_to(np.array([cx, 0.90, 0.0]))
            e = Text(ex, font="Consolas", font_size=13.5, color="#FFFFFF", weight=BOLD).move_to(np.array([cx, 0.60, 0.0]))
            d = Text(desc, font_size=9.5, color="#C8D2EC", line_spacing=1.12).move_to(np.array([cx, 0.24, 0.0]))
            t2_cards.add(VGroup(c, h, e, d))

        t3_box = RoundedRectangle(width=6.32, height=0.72, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.5).move_to(
            np.array([RIGHT_X, -0.44, 0.0])
        )
        t3_txt = Text(
            "3. Precedence (Priority):  ^ (3, High)  >  * / (2, Mid)  >  + - (1, Low)\n4. Associativity:  * / + - are Left-to-Right (equal/lower pops top);  ^ is R->L",
            font="Consolas",
            font_size=8.9,
            color="#B5F5EC",
            line_spacing=1.22,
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
            run_time=1.1,
        )
        self.play(FadeIn(t1_box), FadeIn(t1_txt), Create(code_hl), run_time=0.8)
        ui["wait_until"](t0 + 17.6)
        self.play(LaggedStart(*[FadeIn(card, shift=UP * 0.12) for card in t2_cards], lag_ratio=0.35), run_time=2.2)
        ui["wait_until"](t0 + 31.2)
        self.play(FadeIn(t3_box), FadeIn(t3_txt), Indicate(prec_pill, color="#4ECDC4"), run_time=1.1)
        ui["wait_until"](t_end)

        # --- Right Stage 2: Infix -> Postfix Machine ---
        in_tokens = ["(", "2", "+", "3", ")", "*", "4", "-", "6"]
        in_tiles = make_token_row(in_tokens, RIGHT_X, 1.66, step=0.62, width=0.52)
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
        rule_txt = Text("Rule: Scan left to right", font="Consolas", font_size=10.2, color="#FFD166", weight=BOLD).move_to(rule_card.get_center())

        out_card = RoundedRectangle(width=3.68, height=0.68, corner_radius=0.09, fill_color="#0F1D2B", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.6).move_to(
            np.array([4.58, -0.32, 0])
        )
        out_hdr = Text("Postfix Output:", font="Consolas", font_size=9.5, color="#9FB3E8").move_to(np.array([4.58, -0.10, 0]))
        out_val = Text("(empty)", font="Consolas", font_size=13.5, color="#C3E88D", weight=BOLD).move_to(np.array([4.58, -0.40, 0]))

        conv_ui = VGroup(*in_tiles, scan_ptr, bucket_walls, stk_lbl, rule_card, rule_txt, out_card, out_hdr, out_val)
        op_stack: list[VGroup] = []

        def set_rule(msg: str, col: str = "#FFD166") -> None:
            self.play(Transform(rule_txt, Text(msg, font="Consolas", font_size=10.0, color=col, weight=BOLD).move_to(rule_card.get_center())), run_time=0.28)

        def set_postfix(s: str) -> None:
            self.play(Transform(out_val, Text(s, font="Consolas", font_size=13.5, color="#C3E88D", weight=BOLD).move_to(out_val.get_center())), run_time=0.28)

        def move_scan(i: int) -> None:
            cx = in_tiles[i].get_center()[0]
            self.play(
                scan_ptr.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(in_tiles[i], color="#FFD166", scale_factor=1.10),
                run_time=0.38,
            )

        def push_op(tok: str, col: str = "#FFD166") -> None:
            idx = len(op_stack)
            box = make_stack_box(tok, col).move_to(np.array([STACK_X, 0.92, 0]))
            op_stack.append(box)
            self.play(FadeIn(box, scale=0.8), run_time=0.25)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.4)

        def pop_op(discard: bool = False) -> None:
            box = op_stack.pop()
            if discard:
                self.play(FadeOut(box, shift=UP * 0.25), run_time=0.35)
            else:
                self.play(box.animate.move_to(np.array([4.58, -0.32, 0])).set_opacity(0.0), run_time=0.45)
            self.remove(box)

        # === SEGMENT 2: Infix -> Postfix Part 1: ( 2 + 3 ) ===
        t0, t_end = ui["start_voice"]("seg_02_conv_paren")
        ui["set_status"]("Part A: Infix ( 2 + 3 ) * 4 - 6  ->  Postfix", color="#7CE0F7")
        self.play(FadeOut(term_grp), run_time=0.5)
        self.remove(term_grp)
        set_right_hdr("Infix -> Postfix Trace: ( 2 + 3 ) * 4 - 6", "#7CE0F7")
        self.play(FadeIn(conv_ui), run_time=0.85)
        ui["set_mode_vars"]("Scanning: ( 2 + 3 ) * 4 - 6", "#7CE0F7", "Stack: [ ]   |   Postfix: (empty)")

        ui["wait_until"](t0 + 14.7)
        # '('
        hl_conv(10, "#7CE0F7")
        set_rule("'(' -> Push onto Stack", "#4ECDC4")
        push_op("(", "#4ECDC4")
        ui["set_mode_vars"]("Token '(' pushed onto Operator Stack", "#4ECDC4", "Stack: [ ( ]   |   Postfix: ")

        ui["wait_until"](t0 + 19.5)
        # '2'
        move_scan(1)
        hl_conv(9, "#C3E88D")
        set_rule("Operand '2' -> Send to Postfix", "#C3E88D")
        set_postfix("2")
        ui["set_mode_vars"]("Operand 2 goes straight to Postfix output", "#C3E88D", "Stack: [ ( ]   |   Postfix: 2")

        ui["wait_until"](t0 + 25.1)
        # '+' and '3'
        move_scan(2)
        hl_conv(17, "#FFD166")
        set_rule("Operator '+' -> Push onto Stack", "#FFD166")
        push_op("+", "#FFD166")
        move_scan(3)
        hl_conv(9, "#C3E88D")
        set_rule("Operand '3' -> Send to Postfix", "#C3E88D")
        set_postfix("2 3")
        ui["set_mode_vars"]("Pushed '+', sent '3' -> Postfix: 2 3", "#FFD166", "Stack: [ (, + ]   |   Postfix: 2 3")

        ui["wait_until"](t0 + 30.0)
        # ')'
        move_scan(4)
        hl_conv(12, "#4ECDC4")
        set_rule("')' -> Pop until '(' & Discard ( )", "#4ECDC4")
        ui["wait_until"](t0 + 38.4)
        pop_op(discard=False)  # '+'
        set_postfix("2 3 +")
        hl_conv(13, "#8D9EC4")
        pop_op(discard=True)   # '('
        ui["set_mode_vars"]("')' popped '+' to Postfix & discarded '('", "#C3E88D", "Stack: [ ]   |   Postfix: 2 3 +")
        ui["set_trace"]("Parentheses are completely eliminated in Postfix: 2 3 +", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 3: Infix -> Postfix Part 2: * 4 - 6 ===
        t0, t_end = ui["start_voice"]("seg_03_conv_prec")
        ui["set_status"]("Precedence Rule: Higher/Equal Top Pops Before Push", color="#FFD166")
        move_scan(5)
        hl_conv(17, "#FFD166")
        set_rule("Stack empty -> Push '*'", "#FFD166")
        push_op("*", "#FFD166")
        ui["wait_until"](t0 + 6.0)
        move_scan(6)
        hl_conv(9, "#C3E88D")
        set_rule("Operand '4' -> Send to Postfix", "#C3E88D")
        set_postfix("2 3 + 4")
        ui["set_mode_vars"]("Pushed '*', sent '4' -> Postfix: 2 3 + 4", "#FFD166", "Stack: [ * ]   |   Postfix: 2 3 + 4")

        ui["wait_until"](t0 + 11.0)
        move_scan(7)
        hl_conv(15, "#FF6B6B")
        set_rule("prec('*')=2 >= prec('-')=1 -> POP '*'", "#FF6B6B")
        ui["set_trace"]("Lower '-' cannot sit on higher '*' -> pop '*' first!", color="#FF6B6B")
        ui["wait_until"](t0 + 20.8)
        pop_op(discard=False)  # '*'
        set_postfix("2 3 + 4 *")
        hl_conv(17, "#FFD166")
        push_op("-", "#FFD166")
        ui["set_mode_vars"]("Popped '*' to Postfix, then pushed '-'", "#FFD166", "Stack: [ - ]   |   Postfix: 2 3 + 4 *")

        ui["wait_until"](t0 + 28.0)
        move_scan(8)
        hl_conv(9, "#C3E88D")
        set_rule("Operand '6' -> Send to Postfix", "#C3E88D")
        set_postfix("2 3 + 4 * 6")
        hl_conv(20, "#C3E88D")
        set_rule("End of expr -> Pop remaining '-'", "#C3E88D")
        pop_op(discard=False)  # '-'
        set_postfix("2 3 + 4 * 6 -")
        ui["set_mode_vars"]("Final Postfix Output:  2 3 + 4 * 6 -  (No Brackets!)", "#C3E88D", "Stack: [ ]   |   Postfix: 2 3 + 4 * 6 -")
        ui["set_trace"]("Conversion complete! Next: Evaluate 2 3 + 4 * 6 - using Value Stack", color="#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Postfix Evaluation Intro ===
        t0, t_end = ui["start_voice"]("seg_04_eval_intro")
        ui["set_status"]("Part B: Postfix Evaluation Using Operand Value Stack", color="#4ECDC4")
        self.play(FadeOut(conv_ui), FadeOut(conv_mobs), run_time=0.55)
        self.remove(conv_ui, conv_mobs)

        self.play(
            Transform(ui["left_hdr_lbl"], Text("evalPostfix.c — C Stack Evaluator", font_size=14, color="#9FB3E8", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeIn(eval_mobs),
            code_hl.animate.move_to(np.array([LEFT_X, eval_ys[6], 0.0])).set_stroke("#4ECDC4").set_fill("#4ECDC4", opacity=0.18),
            run_time=0.65,
        )
        set_right_hdr("Postfix Evaluation: 2 3 + 4 * 6 -", "#4ECDC4")

        post_tokens = ["2", "3", "+", "4", "*", "6", "-"]
        post_tiles = make_token_row(post_tokens, RIGHT_X, 1.66, step=0.72, width=0.56)
        eval_scan = Arrow(np.array([post_tiles[0].get_center()[0], 1.16, 0]), np.array([post_tiles[0].get_center()[0], 1.44, 0]), buff=0.02, color="#4ECDC4", stroke_width=2.6, max_tip_length_to_length_ratio=0.32).set_z_index(8)

        val_bucket = bucket_walls.copy()
        val_lbl = Text("Value Stack", font="Consolas", font_size=10.2, color="#4ECDC4", weight=BOLD).move_to(np.array([STACK_X, -0.73, 0]))
        alu_card = RoundedRectangle(width=3.68, height=1.52, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.6).move_to(
            np.array([4.58, 0.12, 0])
        )
        alu_hdr = Text("Evaluation ALU (Order Matters!)", font="Consolas", font_size=10.0, color="#7CE0F7", weight=BOLD).move_to(np.array([4.58, 0.64, 0]))
        alu_pop2 = Text("op2 (1st pop): --", font="Consolas", font_size=10.8, color="#FF6B6B").move_to(np.array([4.58, 0.30, 0]))
        alu_pop1 = Text("op1 (2nd pop): --", font="Consolas", font_size=10.8, color="#4ECDC4").move_to(np.array([4.58, 0.00, 0]))
        alu_res = Text("op1 <op> op2 = --", font="Consolas", font_size=12.5, color="#FFD166", weight=BOLD).move_to(np.array([4.58, -0.38, 0]))
        eval_ui = VGroup(*post_tiles, eval_scan, val_bucket, val_lbl, alu_card, alu_hdr, alu_pop2, alu_pop1, alu_res)

        self.play(FadeIn(eval_ui), run_time=0.8)
        ui["set_mode_vars"]("Rule: Push Operands | Operator pops op2, op1 -> push result", "#4ECDC4", "Value Stack: [ ]   |   Scan: 2 3 + 4 * 6 -")
        ui["set_trace"]("CRITICAL: 1st pop is op2 (right operand), 2nd pop is op1 (left)!", color="#FF6B6B")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Evaluation Live Trace (2 3 + 4 * 6 - -> 14) ===
        t0, t_end = ui["start_voice"]("seg_05_eval_trace")
        ui["set_status"]("Evaluating 2 3 + 4 * 6 -  Step by Step", color="#C3E88D")
        val_stack: list[VGroup] = []

        def move_escan(i: int) -> None:
            cx = post_tiles[i].get_center()[0]
            self.play(
                eval_scan.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(post_tiles[i], color="#4ECDC4", scale_factor=1.10),
                run_time=0.35,
            )

        def push_val_box(v: int, col: str = "#7CE0F7") -> None:
            idx = len(val_stack)
            box = make_stack_box(str(v), col).move_to(np.array([STACK_X, 0.92, 0]))
            val_stack.append(box)
            self.play(FadeIn(box, scale=0.8), run_time=0.22)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.38)

        def pop_val_box() -> None:
            box = val_stack.pop()
            self.play(FadeOut(box, shift=RIGHT * 0.6), run_time=0.32)
            self.remove(box)

        def set_alu(p2: str, p1: str, res: str) -> None:
            self.play(
                Transform(alu_pop2, Text(p2, font="Consolas", font_size=10.8, color="#FF6B6B", weight=BOLD).move_to(alu_pop2.get_center())),
                Transform(alu_pop1, Text(p1, font="Consolas", font_size=10.8, color="#4ECDC4", weight=BOLD).move_to(alu_pop1.get_center())),
                Transform(alu_res, Text(res, font="Consolas", font_size=12.5, color="#C3E88D", weight=BOLD).move_to(alu_res.get_center())),
                run_time=0.35,
            )

        # Push 2, 3
        ui["wait_until"](t0 + 4.5)
        hl_eval(10, "#C3E88D")
        push_val_box(2, "#7CE0F7")
        move_escan(1)
        push_val_box(3, "#7CE0F7")
        ui["set_mode_vars"]("Pushed operands 2 and 3 onto Value Stack", "#7CE0F7", "Value Stack: [ 2, 3 ]")

        # '+' -> 2 + 3 = 5
        ui["wait_until"](t0 + 8.8)
        move_escan(2)
        hl_eval(12, "#FF6B6B")
        pop_val_box()  # 3 (op2)
        pop_val_box()  # 2 (op1)
        set_alu("op2 (1st pop): 3", "op1 (2nd pop): 2", "2 + 3 = 5")
        hl_eval(14, "#C3E88D")
        push_val_box(5, "#C3E88D")
        ui["set_mode_vars"]("'+' popped op2=3, op1=2  ->  2 + 3 = 5 pushed!", "#C3E88D", "Value Stack: [ 5 ]")

        # Push 4, '*' -> 5 * 4 = 20
        ui["wait_until"](t0 + 15.6)
        move_escan(3)
        hl_eval(10, "#C3E88D")
        push_val_box(4, "#7CE0F7")
        move_escan(4)
        hl_eval(14, "#FFD166")
        pop_val_box()  # 4
        pop_val_box()  # 5
        set_alu("op2 (1st pop): 4", "op1 (2nd pop): 5", "5 * 4 = 20")
        push_val_box(20, "#FFD166")
        ui["set_mode_vars"]("'*' popped op2=4, op1=5  ->  5 * 4 = 20 pushed!", "#FFD166", "Value Stack: [ 20 ]")

        # Push 6, '-' -> 20 - 6 = 14 (highlight op1 - op2 order!)
        ui["wait_until"](t0 + 22.3)
        move_escan(5)
        hl_eval(10, "#C3E88D")
        push_val_box(6, "#7CE0F7")
        ui["wait_until"](t0 + 27.8)
        move_escan(6)
        hl_eval(12, "#FF6B6B")
        pop_val_box()  # 6 (op2)
        hl_eval(13, "#4ECDC4")
        pop_val_box()  # 20 (op1)
        set_alu("op2 (1st pop): 6", "op1 (2nd pop): 20", "20 - 6 = 14  (NOT 6-20!)")
        hl_eval(17, "#C3E88D")
        push_val_box(14, "#C3E88D")
        ui["set_mode_vars"]("'-' computes op1 - op2 = 20 - 6 = 14! Final Answer = 14", "#C3E88D", "Value Stack Top = 14  (Answer!)")
        ui["set_trace"]("Final Result: (2 + 3) * 4 - 6  ==  2 3 + 4 * 6 -  ==  14!", color="#C3E88D")
        self.play(Indicate(val_stack[-1], color="#C3E88D"), Circumscribe(alu_card, color="#C3E88D"), run_time=1.2)
        ui["wait_until"](t_end)

        # === SEGMENT 6: Complexity & Outro ===
        t0, t_end = ui["start_voice"]("seg_06_complexity")
        ui["set_status"]("Summary: Single Left-to-Right Pass = O(n) Time & O(n) Space", color=GREEN_C)
        ui["set_mode_vars"]("Both Conversion & Evaluation run in O(n) Time & O(n) Space!", GREEN_C, "Used in Compilers, Calculators & Expression Parsers")
        ui["set_trace"]("Learn more at www.codernaccotax.co.in", color=GREEN_C)
        ui["wait_until"](t0 + 18.5)
        self.play(
            Circumscribe(comp_box, color=GREEN_C),
            Indicate(ui["brand_ur"], scale_factor=1.12, color="#7CE0F7"),
            Circumscribe(ui["trace_box"], color=GREEN_C),
            run_time=1.3,
        )
        ui["wait_until"](t_end)
        self.wait(0.8)

        export_srt_copies(self, root_dir, "infix_postfix_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        InfixPostfixCBengali().render()
