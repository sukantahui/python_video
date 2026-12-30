"""Bengali C Language tutorial (4K): Infix to Postfix & Evaluation with Push/Pop Rules, Dual ^ & QR Reference."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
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

STUDY_PAGE_URL = "https://codernaccotax.co.in/isc-12/topic/expression-conversion-using-stack/12"

SEGMENT_IDS = [
    "seg_01_terminology",
    "seg_02_push_pop_rules",
    "seg_03_conv_exp",
    "seg_04_conv_lr",
    "seg_05_eval_trace",
    "seg_06_notes_qr",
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
    "seg_02_push_pop_rules": [
        ("এবার জরুরি নিয়ম—অপারেটর পেলে কখন Push ও কখন Pop?", 0.00, 5.65),
        ("নতুন অপারেটর এলেই সাথে সাথে Push হয় না—", 5.65, 10.04),
        ("তাকে হাতে রেখে Stack-এর মাথার সাথে তুলনা করতে হয়!", 10.04, 14.29),
        ("৪টি ক্ষেত্রে সরাসরি Push: (১) Stack খালি থাকলে,", 14.29, 19.12),
        ("(২) Stack-এর মাথায় '(' থাকলে,", 19.12, 22.45),
        ("(৩) নতুন অপারেটরের Precedence বড় হলে,", 22.45, 25.75),
        ("(৪) সমান Precedence-এ R->L অর্থাৎ Power ('^') হলে—", 25.75, 30.83),
        ("যেমন 2 ^ 3 ^ 2-তে উত্তর হয় 512, 64 নয়!", 30.83, 35.70),
        ("অন্য সব ক্ষেত্রে—Top বড়, বা সমান ও Left-to-Right হলে—", 35.70, 41.83),
        ("আগে Pop করুন, তারপর হাতের অপারেটরটি আবার মেলান।", 41.83, 47.67),
        ("সব Pop শেষ হলেই তবেই হাতের অপারেটর Push হবে!", 47.67, 51.000),
    ],
    "seg_03_conv_exp": [
        ("চলুন এই নিয়মে দেখি: 2 ^ 3 ^ 2 - 6 / 2 + 1।", 0.00, 8.61),
        ("প্রথমে 2 গেল Postfix-এ।", 8.61, 11.03),
        ("প্রথম '^' এলো—Stack খালি বলে সরাসরি Push হলো!", 11.03, 14.91),
        ("এরপর 3 গেল Postfix-এ। এবার এলো দ্বিতীয় '^'!", 14.91, 18.91),
        ("একে হাতে রেখে Top '^'-এর সাথে মেলান—", 18.91, 22.21),
        ("সমান Precedence কিন্তু Right-to-Left! তাই Pop নয়, Push!", 22.21, 29.05),
        ("এরপর 2 গেল Postfix-এ।", 29.05, 31.464),
    ],
    "seg_04_conv_lr": [
        ("এবার এলো '-' (prec=1)! হাতে রাখুন, এখনই Push নয়।", 0.00, 4.70),
        ("Top '^' (prec=3) বড় বলে প্রথম '^' Pop হলো!", 4.70, 9.44),
        ("নতুন Top আবার '^'—তাই দ্বিতীয় '^'-ও Pop হলো!", 9.44, 13.52),
        ("এখন Stack খালি, কেবল তখনই হাতের '-' Push হলো!", 13.52, 17.26),
        ("এরপর 6 Postfix-এ; আর '/' বড় বলে সরাসরি Push!", 17.26, 23.24),
        ("এবার '+' হাতে রেখে তুলনা: Top '/' বড় বলে Pop হলো;", 23.24, 28.58),
        ("নতুন Top '-' সমান ও Left-to-Right বলে '-' ও Pop হলো!", 28.58, 34.22),
        ("এবার খালি Stack-এ '+' Push। শেষে 1 ও '+' Pop হয়ে—", 34.22, 41.15),
        ("চূড়ান্ত Postfix: 2 3 2 ^ ^ 6 2 / - 1 + !", 41.15, 50.592),
    ],
    "seg_05_eval_trace": [
        ("এবার Value Stack দিয়ে হিসাব করে দেখি মান 510 কীভাবে আসে!", 0.00, 3.99),
        ("প্রথমে 2, 3, 2 Stack-এ push হলো।", 3.99, 8.21),
        ("প্রথম '^'-এ op2 = 2, op1 = 3 -> ডানে আগে 3^2 = 9 বসলো!", 8.21, 16.36),
        ("দ্বিতীয় '^'-এ op2 = 9, op1 = 2 -> 2^9 = 512 বসলো!", 16.36, 23.58),
        ("এরপর 6 ও 2 push হয়ে ভাগ করলে 6 / 2 = 3!", 23.58, 28.70),
        ("শেষে '-' মানে 512 - 3 = 509, আর 1 যোগ হয়ে উত্তর 510!", 28.70, 38.784),
    ],
    "seg_06_notes_qr": [
        ("তাহলে দেখলেন—কখন Push আর কখন বারবার Pop হবে", 0.00, 3.79),
        ("তা বুঝলে যেকোনো Expression সহজেই Convert করা যায়!", 3.79, 7.04),
        ("পুরো প্রক্রিয়ায় Time ও Space Complexity হলো O(n)।", 7.04, 11.48),
        ("সম্পূর্ণ Push ও Pop নিয়ম, নোটস ও প্রশ্নের জন্য", 11.48, 14.03),
        ("QR কোড স্ক্যান করুন বা ওয়েবসাইট লিংক ভিজিট করুন। ধন্যবাদ!", 14.03, 22.080),
    ],
}

CONV_C_LINES: list[tuple[str, str]] = [
    ("int prec(char op) {", "#82AAFF"),
    ("    if (op == '^') return 3;        // R->L", "#FFD166"),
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
    ("            while (top>=0 && peek()!='(' &&", "#FF6B6B"),
    ("                  (prec(peek())>prec(c) ||", "#FF6B6B"),
    ("                  (prec(peek())==prec(c) && c!='^')))", "#FFD166"),
    ("                post[k++] = pop();", "#FF6B6B"),
    ("            pushOp(c); // push ONLY after pops", "#C3E88D"),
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


def make_token_row(tokens: list[str], center_x: float, y: float, step: float = 0.55, width: float = 0.45) -> list[VGroup]:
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
    """4K Bengali C tutorial: Push vs Pop operator rules, Associativity (dual ^), Evaluation & QR link."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "10_infix_postfix_c_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Infix to Postfix & Evaluation in C",
            "Exact Push vs Pop Rules + L->R vs R->L Associativity (^)",
            "infix_postfix.c — Shunting-Yard Push/Pop Logic",
            "Core Terminology: Operands, Operators & Associativity",
            "Infix: A + B   |   Prefix: + A B   |   Postfix (RPN): A B +",
            "L->R: + - * /   |   R->L: ^ (Exponential: 2^3^2 = 512)",
            "Keep incoming operator IN HAND and compare with Stack Top!",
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
            CONV_C_LINES, LEFT_X, 1.56, row_step=0.144, font_size=7.3, left_pad=2.92, show_line_numbers=True
        )
        eval_mobs, eval_ys = make_aligned_code_block(
            EVAL_C_LINES, LEFT_X, 1.54, row_step=0.155, font_size=7.6, left_pad=2.90, show_line_numbers=True
        )

        code_hl = RoundedRectangle(
            width=5.92, height=0.145, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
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
                run_time=0.26,
            )

        def hl_eval(line_idx: int, col: str = "#FFD166") -> None:
            self.play(
                code_hl.animate.move_to(np.array([LEFT_X, eval_ys[line_idx], 0.0])).set_stroke(col).set_fill(col, opacity=0.18),
                run_time=0.26,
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

        # --- Stage 2: Crystal-Clear Push vs Pop Operator Decision Rules ---
        push_card = RoundedRectangle(width=3.04, height=1.88, corner_radius=0.10, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.8).move_to(
            np.array([RIGHT_X - 1.58, 0.98, 0.0])
        )
        push_hdr = Text("DIRECT PUSH (4 Cases)", font="Consolas", font_size=10.5, color="#C3E88D", weight=BOLD).move_to(np.array([RIGHT_X - 1.58, 1.70, 0.0]))
        push_body = Text(
            "1. Stack is EMPTY\n2. Stack Top is '('\n3. Incoming > Top prec\n4. Equal & R->L ('^'):\n   2^3^2 = 2^(3^2) = 512!\n   (NOT (2^3)^2 = 64)",
            font="Consolas",
            font_size=8.8,
            color="#EAEAF2",
            line_spacing=1.18,
        ).move_to(np.array([RIGHT_X - 1.58, 0.88, 0.0]))

        pop_card = RoundedRectangle(width=3.08, height=1.88, corner_radius=0.10, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#FF6B6B", stroke_width=1.8).move_to(
            np.array([RIGHT_X + 1.58, 0.98, 0.0])
        )
        pop_hdr = Text("POP LOOP (Keep in Hand!)", font="Consolas", font_size=10.2, color="#FF6B6B", weight=BOLD).move_to(np.array([RIGHT_X + 1.58, 1.70, 0.0]))
        pop_body = Text(
            "Do NOT push yet! While\nTop != '(' AND:\n• Top > Incoming prec, OR\n• Top == Incoming & L->R\n  (for + - * /):\n-> POP Top -> Output!\n-> Re-check NEW Top!",
            font="Consolas",
            font_size=8.6,
            color="#FFD1D1",
            line_spacing=1.16,
        ).move_to(np.array([RIGHT_X + 1.58, 0.86, 0.0]))

        loop_rule = RoundedRectangle(width=6.32, height=0.72, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.6).move_to(
            np.array([RIGHT_X, -0.34, 0.0])
        )
        loop_rule_txt = Text(
            "Rule Summary: Keep incoming op IN HAND -> POP all >= (except '^')\nONLY when Stack empty / '(' / incoming > top -> PUSH op in hand!",
            font="Consolas",
            font_size=8.7,
            color="#FFD166",
            line_spacing=1.22,
        ).move_to(loop_rule.get_center())
        rules_grp = VGroup(push_card, push_hdr, push_body, pop_card, pop_hdr, pop_body, loop_rule, loop_rule_txt)

        # === SEGMENT 2: Exact Push vs Pop Rules ===
        t0, t_end = ui["start_voice"]("seg_02_push_pop_rules")
        ui["set_status"]("Key Rule: When to PUSH vs When to POP an Operator", "#FFD166")
        self.play(FadeOut(term_grp), run_time=0.45)
        self.remove(term_grp)
        set_right_hdr("Operator Push / Pop Rules (In Hand vs Stack Top)", "#FFD166")
        ui["set_mode_vars"]("Key Insight: Operators are NOT always pushed at once!", "#FFD166", "Hold incoming operator IN HAND & compare with Stack Top")

        ui["wait_until"](t0 + 14.0)
        self.play(FadeIn(push_card), FadeIn(push_hdr), FadeIn(push_body), run_time=0.9)
        hl_conv(19, "#C3E88D")
        ui["wait_until"](t0 + 30.6)
        ui["set_mode_vars"]("Case 4 (R->L): 2 ^ 3 ^ 2 = 2 ^ 9 = 512 (NOT 64!)", "#FFD166", "Equal '^': DO NOT pop! Push 2nd '^' directly")
        self.play(Circumscribe(push_card, color="#C3E88D"), run_time=0.9)

        ui["wait_until"](t0 + 35.6)
        self.play(FadeIn(pop_card), FadeIn(pop_hdr), FadeIn(pop_body), run_time=0.9)
        hl_conv(16, "#FF6B6B")
        ui["set_mode_vars"]("Otherwise: POP Top, then re-compare SAME op in hand!", "#FF6B6B", "While top != '(' && (top > c || (top == c && c != '^'))")
        ui["wait_until"](t0 + 47.4)
        self.play(FadeIn(loop_rule), FadeIn(loop_rule_txt), run_time=0.75)
        ui["set_trace"]("Only AFTER popping finishes -> push incoming operator!", "#C3E88D")
        ui["wait_until"](t_end)

        # --- Stage 3 & 4: Infix -> Postfix Machine with Live "In Hand" Badge ---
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

        hand_bg = RoundedRectangle(width=1.42, height=0.32, corner_radius=0.07, fill_color="#1D2B4E", fill_opacity=0.98, stroke_color="#FFD166", stroke_width=1.7).move_to(
            np.array([STACK_X, 0.96, 0])
        ).set_z_index(8)
        hand_txt = Text("In Hand: --", font="Consolas", font_size=9.4, color="#FFD166", weight=BOLD).move_to(hand_bg.get_center()).set_z_index(10)
        hand_badge = VGroup(hand_bg, hand_txt).set_opacity(0.0)

        rule_card = RoundedRectangle(width=3.68, height=0.68, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.5).move_to(
            np.array([4.58, 0.56, 0])
        )
        rule_txt = Text("Rule: Hold op in hand & compare", font="Consolas", font_size=9.6, color="#FFD166", weight=BOLD).move_to(rule_card.get_center())

        out_card = RoundedRectangle(width=3.68, height=0.68, corner_radius=0.09, fill_color="#0F1D2B", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.6).move_to(
            np.array([4.58, -0.32, 0])
        )
        out_hdr = Text("Postfix Output:", font="Consolas", font_size=9.5, color="#9FB3E8").move_to(np.array([4.58, -0.10, 0]))
        out_val = Text("(empty)", font="Consolas", font_size=11.6, color="#C3E88D", weight=BOLD).move_to(np.array([4.58, -0.40, 0]))

        conv_ui = VGroup(*in_tiles, scan_ptr, bucket_walls, stk_lbl, hand_badge, rule_card, rule_txt, out_card, out_hdr, out_val)
        op_stack: list[VGroup] = []

        def set_rule(msg: str, col: str = "#FFD166") -> None:
            self.play(Transform(rule_txt, Text(msg, font="Consolas", font_size=9.5, color=col, weight=BOLD).move_to(rule_card.get_center())), run_time=0.25)

        def set_postfix(s: str) -> None:
            self.play(Transform(out_val, Text(s, font="Consolas", font_size=11.6, color="#C3E88D", weight=BOLD).move_to(out_val.get_center())), run_time=0.25)

        def show_hand(op: str, col: str = "#FFD166") -> None:
            nt = Text(f"In Hand: '{op}'", font="Consolas", font_size=9.4, color=col, weight=BOLD).move_to(hand_bg.get_center()).set_z_index(10)
            self.play(
                hand_bg.animate.set_fill("#1D2B4E", opacity=0.98).set_stroke(col, opacity=1.0),
                Transform(hand_txt, nt),
                run_time=0.28,
            )

        def hide_hand() -> None:
            self.play(hand_badge.animate.set_opacity(0.0), run_time=0.22)

        def move_scan(i: int) -> None:
            cx = in_tiles[i].get_center()[0]
            self.play(
                scan_ptr.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(in_tiles[i], color="#FFD166", scale_factor=1.10),
                run_time=0.33,
            )

        def push_op(tok: str, col: str = "#FFD166") -> None:
            idx = len(op_stack)
            box = make_stack_box(tok, col).move_to(np.array([STACK_X, 0.92, 0]))
            op_stack.append(box)
            self.play(FadeIn(box, scale=0.8), hand_badge.animate.set_opacity(0.0), run_time=0.22)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.35)

        def pop_op() -> None:
            box = op_stack.pop()
            self.play(box.animate.move_to(np.array([4.58, -0.32, 0])).set_opacity(0.0), run_time=0.36)
            self.remove(box)

        # === SEGMENT 3: Dual '^' R->L Trace (2 ^ 3 ^ 2) ===
        t0, t_end = ui["start_voice"]("seg_03_conv_exp")
        ui["set_status"]("Part A: Applying Push/Pop Rules to 2 ^ 3 ^ 2 - 6 / 2 + 1", "#7CE0F7")
        self.play(FadeOut(rules_grp), run_time=0.45)
        self.remove(rules_grp)
        set_right_hdr("Infix -> Postfix: 2 ^ 3 ^ 2 - 6 / 2 + 1", "#7CE0F7")
        self.play(FadeIn(conv_ui), run_time=0.7)
        ui["set_mode_vars"]("Scanning: 2 ^ 3 ^ 2 - 6 / 2 + 1", "#7CE0F7", "Stack: [ ]   |   Postfix: (empty)")

        ui["wait_until"](t0 + 8.5)
        hl_conv(9, "#C3E88D")
        set_rule("Operand '2' -> Send to Output", "#C3E88D")
        set_postfix("2")

        ui["wait_until"](t0 + 10.9)
        move_scan(1)
        show_hand("^", "#FFD166")
        hl_conv(19, "#C3E88D")
        set_rule("Stack EMPTY -> Direct PUSH '^'", "#C3E88D")
        push_op("^", "#FFD166")
        ui["set_mode_vars"]("Rule 1: Stack empty -> Direct PUSH '^'", "#FFD166", "Stack: [ ^ ]   |   Postfix: 2")

        ui["wait_until"](t0 + 14.8)
        move_scan(2)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3")

        ui["wait_until"](t0 + 18.8)
        move_scan(3)
        show_hand("^", "#4ECDC4")
        hl_conv(17, "#FFD166")
        set_rule("In Hand '^' == Top '^' & R->L -> NO POP!", "#FFD166")
        ui["set_trace"]("Rule 4 (R->L): '^' == '^' -> DO NOT pop 1st '^'! Push 2nd '^'!", "#FFD166")

        ui["wait_until"](t0 + 22.1)
        hl_conv(19, "#C3E88D")
        push_op("^", "#4ECDC4")
        ui["set_mode_vars"]("Rule 4 (R->L): Kept 1st '^', pushed 2nd '^'!", "#4ECDC4", "Stack: [ ^, ^ ]   |   Postfix: 2 3")

        ui["wait_until"](t0 + 28.9)
        move_scan(4)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Repeated POP Loop Trace (- 6 / 2 + 1) ===
        t0, t_end = ui["start_voice"]("seg_04_conv_lr")
        ui["set_status"]("Pop Loop: Hold Op IN HAND, Pop Older Ops, Then Push!", "#FF6B6B")

        # '-' arrives: hold in hand -> pop 1st '^' -> re-check NEW top '^' -> pop 2nd '^' -> push '-'
        move_scan(5)
        show_hand("-", "#FF6B6B")
        hl_conv(16, "#FF6B6B")
        set_rule("Hold '-' (1) vs Top '^' (3) -> POP '^'!", "#FF6B6B")
        ui["set_mode_vars"]("Hold '-': Pop Top '^' (3 > 1), then check NEW Top!", "#FF6B6B", "Stack: [ ^, ^ ]   |   In Hand: '-'   |   Postfix: 2 3 2")
        ui["set_trace"]("'-' waits IN HAND while Top '^' (prec 3 > 1) is popped!", "#FF6B6B")
        ui["wait_until"](t0 + 4.6)
        pop_op()
        set_postfix("2 3 2 ^")

        ui["wait_until"](t0 + 9.3)
        set_rule("Re-check '-' (1) vs NEW Top '^' (3) -> POP!", "#FF6B6B")
        pop_op()
        set_postfix("2 3 2 ^ ^")

        ui["wait_until"](t0 + 13.4)
        hl_conv(19, "#C3E88D")
        set_rule("Stack NOW empty -> PUSH '-' in hand!", "#C3E88D")
        push_op("-", "#FFD166")
        ui["set_mode_vars"]("Popped BOTH '^' -> ONLY NOW pushed '-'!", "#FFD166", "Stack: [ - ]   |   Postfix: 2 3 2 ^ ^")

        # '6', '/' (prec 2 > 1 -> Direct PUSH!)
        ui["wait_until"](t0 + 17.1)
        move_scan(6)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2 ^ ^ 6")
        move_scan(7)
        show_hand("/", "#7CE0F7")
        hl_conv(19, "#C3E88D")
        set_rule("Rule 3: '/' (2) > Top '-' (1) -> Direct PUSH!", "#7CE0F7")
        push_op("/", "#7CE0F7")
        ui["set_mode_vars"]("Rule 3: '/' (2) > '-' (1) -> Direct PUSH '/'", "#7CE0F7", "Stack: [ -, / ]   |   Postfix: 2 3 2 ^ ^ 6")

        # '2', '+' (prec=1): hold '+' in hand -> pop '/' (2>1) -> re-check '-' (1==1, L->R -> pop '-') -> push '+'
        ui["wait_until"](t0 + 23.1)
        move_scan(8)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2 ^ ^ 6 2")
        move_scan(9)
        show_hand("+", "#FF6B6B")
        hl_conv(16, "#FF6B6B")
        set_rule("Hold '+' (1) vs Top '/' (2) -> POP '/'!", "#FF6B6B")
        ui["set_mode_vars"]("Hold '+': Pop '/' (2 > 1), then check NEW Top '-'", "#FF6B6B", "Stack: [ -, / ]   |   In Hand: '+'   |   Postfix: 2 3 2 ^ ^ 6 2")
        pop_op()  # '/'
        set_postfix("2 3 2 ^ ^ 6 2 /")

        ui["wait_until"](t0 + 28.4)
        hl_conv(17, "#4ECDC4")
        set_rule("Re-check '+' vs NEW Top '-' (L->R) -> POP '-'!", "#4ECDC4")
        ui["set_trace"]("Same prec 1 & L->R (+ != '^'): '+' pops '-' before pushing!", "#4ECDC4")
        pop_op()  # '-'
        set_postfix("2 3 2 ^ ^ 6 2 / -")

        ui["wait_until"](t0 + 34.1)
        hl_conv(19, "#C3E88D")
        set_rule("Stack NOW empty -> PUSH '+' in hand!", "#C3E88D")
        push_op("+", "#FFD166")

        # '1', End -> pop '+'
        ui["wait_until"](t0 + 38.0)
        move_scan(10)
        hl_conv(9, "#C3E88D")
        set_postfix("2 3 2 ^ ^ 6 2 / - 1")
        hl_conv(22, "#C3E88D")
        set_rule("End of input -> POP remaining '+'", "#C3E88D")
        pop_op()
        set_postfix("2 3 2 ^ ^ 6 2 / - 1 +")
        ui["set_mode_vars"]("Final Postfix: 2 3 2 ^ ^ 6 2 / - 1 +", "#C3E88D", "Stack: [ ]   |   Ready to Evaluate!")
        ui["set_trace"]("Postfix: 2 3 2 ^ ^ 6 2 / - 1 +  (Push/Pop rules exact!)", "#C3E88D")
        ui["wait_until"](t_end)

        # === SEGMENT 5: Postfix Evaluation Trace -> 510 ===
        t0, t_end = ui["start_voice"]("seg_05_eval_trace")
        ui["set_status"]("Part B: Evaluating 2 3 2 ^ ^ 6 2 / - 1 +  ->  510", "#C3E88D")
        self.play(FadeOut(conv_ui), FadeOut(conv_mobs), run_time=0.45)
        self.remove(conv_ui, conv_mobs)

        self.play(
            Transform(ui["left_hdr_lbl"], Text("evalPostfix.c — With power() & Stack", font_size=14, color="#9FB3E8", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeIn(eval_mobs),
            code_hl.animate.stretch_to_fit_height(0.155).move_to(np.array([LEFT_X, eval_ys[10], 0.0])).set_stroke("#4ECDC4").set_fill("#4ECDC4", opacity=0.18),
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

        ui["wait_until"](t0 + 3.9)
        hl_eval(13, "#C3E88D")
        push_val_box(2, "#7CE0F7")
        move_escan(1)
        push_val_box(3, "#7CE0F7")
        move_escan(2)
        push_val_box(2, "#7CE0F7")
        ui["set_mode_vars"]("Pushed 2, 3, 2 onto Value Stack", "#7CE0F7", "Value Stack: [ 2, 3, 2 ]")

        ui["wait_until"](t0 + 8.1)
        move_escan(3)
        hl_eval(4, "#FFD166")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 2", "op1 (2nd pop): 3", "3 ^ 2 = 9  (R->L first!)")
        push_val_box(9, "#FFD166")
        ui["set_mode_vars"]("1st '^': right pair 3 ^ 2 = 9 pushed!", "#FFD166", "Value Stack: [ 2, 9 ]")

        ui["wait_until"](t0 + 16.2)
        move_escan(4)
        hl_eval(4, "#FFD166")
        pop_val_box()
        pop_val_box()
        set_alu("op2 (1st pop): 9", "op1 (2nd pop): 2", "2 ^ 9 = 512  (NOT 64!)")
        push_val_box(512, "#C3E88D")
        ui["set_mode_vars"]("2nd '^': 2 ^ 9 = 512 pushed! (Right-to-Left exact!)", "#C3E88D", "Value Stack: [ 512 ]")
        ui["set_trace"]("2 ^ 3 ^ 2 evaluated cleanly to 512!", "#C3E88D")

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

        # === SEGMENT 6: Complexity + Website Notes Link & QR Code ===
        t0, t_end = ui["start_voice"]("seg_06_notes_qr")
        ui["set_status"]("Full Notes, Push/Pop Rules & Practice Quiz on Website", "#7CE0F7")
        set_right_hdr("Study Complete Notes & Practice on Coder & AccoTax", "#7CE0F7")

        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(3)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(5)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_infix_postfix_notes.png")).set_z_index(6)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR FULL NOTES", font="Consolas", font_size=8.6, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(5)

        notes_hdr = Text("ISC 12 / DSA Study Notes & Practice", font_size=14.5, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(5)
        notes_pts = Text(
            "• Detailed Push / Pop Flow & Rules\n"
            "• Shunting-Yard Algorithm + C / Java\n"
            "• Dual ^ (R->L) & Brackets Examples\n"
            "• Time & Space: O(n) Single Pass",
            font="Consolas",
            font_size=8.8,
            color="#EAEAF2",
            line_spacing=1.30,
        ).move_to(np.array([RIGHT_X + 1.05, 0.68, 0.0])).set_z_index(5)

        url_pill = RoundedRectangle(
            width=6.04, height=0.38, corner_radius=0.07, fill_color="#0A1224", fill_opacity=0.98, stroke_color="#7CE0F7", stroke_width=1.3
        ).move_to(np.array([RIGHT_X, -0.56, 0.0])).set_z_index(5)
        url_txt = Text(
            "codernaccotax.co.in/isc-12/topic/expression-conversion-using-stack/12",
            font="Consolas",
            font_size=7.9,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(url_pill.get_center()).set_z_index(6)

        self.play(
            FadeOut(eval_ui),
            FadeOut(VGroup(*val_stack)),
            FadeOut(code_hl),
            FadeIn(notes_card),
            FadeIn(qr_bg),
            FadeIn(qr_img),
            FadeIn(qr_cap),
            FadeIn(notes_hdr),
            FadeIn(notes_pts),
            FadeIn(url_pill),
            FadeIn(url_txt),
            run_time=1.0,
        )
        ui["set_mode_vars"]("Single Pass Conversion & Evaluation -> Time & Space O(n)", "#C3E88D", "Rule: Pop >= (except R->L '^'), then push op in hand!")
        ui["set_trace"]("Scan QR or visit link above for full notes & quiz!", "#FFD166")
        ui["wait_until"](t0 + 11.4)
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.2)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "10_infix_postfix_c_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        InfixPostfixCBengali().render()
