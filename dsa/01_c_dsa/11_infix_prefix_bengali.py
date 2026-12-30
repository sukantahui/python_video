"""Bengali Language-Agnostic DSA tutorial (4K): Infix to Prefix (Mirror Method) & Prefix Evaluation."""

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

SEGMENT_IDS = [
    "seg_01_intro",
    "seg_02_mirror_rules",
    "seg_03_conv_trace1",
    "seg_04_conv_trace2",
    "seg_05_eval_trace",
    "seg_06_notes_qr",
]

SEGMENT_CUES: dict[str, list[tuple[str, float, float]]] = {
    "seg_01_intro": [
        ("Coder and AccoTax-এ স্বাগতম।", 0.00, 2.02),
        ("আজ আমরা যেকোনো ভাষার জন্য অ্যালগরিদম ব্যবহার করে", 2.02, 4.62),
        ("Infix থেকে Prefix ও Prefix Evaluation শিখবো।", 4.62, 11.32),
        ("Prefix বা Polish Notation-এ Operator থাকে Operand-এর আগে,", 11.32, 15.44),
        ("যেমন + A B। এতে কোনো bracket লাগে না।", 15.44, 18.73),
        ("আজকের pseudocode আপনি C, Java, Python বা C++ যেকোনো ভাষায় লিখতে পারবেন!", 18.73, 25.440),
    ],
    "seg_02_mirror_rules": [
        ("Infix থেকে Prefix-এর সহজ পদ্ধতি হলো Mirror Method—৪টি ধাপে:", 0.00, 5.91),
        ("(১) উল্টে লিখুন, (২) '(' ও ')' বদলান,", 5.91, 13.50),
        ("(৩) পরিবর্তিত Postfix চালান, (৪) উত্তর আবার উল্টে দিন!", 13.50, 20.34),
        ("উন্টে দেওয়ায় দিক বদলে যায়—তাই Push ও Pop নিয়ম:", 20.34, 26.14),
        ("+ - * /-এ সমান Precedence হলে Pop নয়, কেবল Top > হলেই Pop!", 26.14, 33.08),
        ("কিন্তু '^' (Power)-এ সমান হলেও Pop হবে—2^3^2 -> ^ 2 ^ 3 2 = 512!", 33.08, 42.360),
    ],
    "seg_03_conv_trace1": [
        ("চলুন উদাহরণে দেখি: 2 ^ 3 ^ 2 - ( 6 - 2 )।", 0.00, 8.96),
        ("ধাপ ১ ও ২: উল্টে ও bracket বদলে পাই ( 2 - 6 ) - 2 ^ 3 ^ 2।", 8.96, 18.50),
        ("ধাপ ৩: '(' Stack-এ, 2 আউটপুটে, '-' Stack-এ ও 6 আউটপুটে।", 18.50, 26.07),
        ("')' এলে '-' পপ হয়ে 2 6 -, ও দুটি bracket বাদ হলো!", 26.07, 33.18),
        ("এরপর খালি Stack-এ '-' push ও 2 আউটপুটে গেল।", 33.18, 37.560),
    ],
    "seg_04_conv_trace2": [
        ("এবার মন দিন: প্রথম '^' এলো—'-'-এর চেয়ে বড় বলে push, ও 3 আউটপুটে।", 0.00, 8.56),
        ("এবার এলো দ্বিতীয় '^'! হাতে রেখে Top-এর সাথে মেলান—", 8.56, 13.24),
        ("Top-ও '^', সমান ও Power হওয়ায় প্রথম '^' পপ হলো!", 13.24, 18.54),
        ("এরপর দ্বিতীয় '^' push, শেষে 2 আউটপুটে ও বাকি সব পপ হয়ে—", 18.54, 26.53),
        ("মাঝের উত্তর: 2 6 - 2 3 ^ 2 ^ -।", 26.53, 33.06),
        ("ধাপ ৪ (উল্টে দিন): আসল Prefix হলো - ^ 2 ^ 3 2 - 6 2 !", 33.06, 40.224),
    ],
    "seg_05_eval_trace": [
        ("এবার Prefix Evaluation! স্ক্যান হবে ডান দিক থেকে বাম দিকে।", 0.00, 8.82),
        ("সতর্কতা: ১ম পপ op1 (বাঁদিক), আর ২য় পপ op2 (ডানদিক)!", 8.82, 21.29),
        ("ডান থেকে: 2 ও 6 push; '-' এলে op1=6, op2=2 -> 6 - 2 = 4!", 21.29, 31.77),
        ("এরপর 2, 3, 2 push। ১ম '^'-এ 3^2 = 9, ২য় '^'-এ 2^9 = 512!", 31.77, 44.54),
        ("শেষে '-' মানে 512 - 4, চূড়ান্ত উত্তর 508!", 44.54, 50.280),
    ],
    "seg_06_notes_qr": [
        ("Mirror Method ও R->L Evaluation বুঝলে যেকোনো ভাষায় কোড সহজ!", 0.00, 7.28),
        ("উভয় অ্যালগরিদমেরই Time ও Space Complexity হলো O(n)।", 7.28, 13.69),
        ("সম্পূর্ণ নোটস, Direct Method ও প্রশ্নের জন্য", 13.69, 17.39),
        ("QR কোড স্ক্যান করুন বা ওয়েবসাইট লিংক ভিজিট করুন। ধন্যবাদ!", 17.39, 24.552),
    ],
}

CONV_PSEUDO_LINES: list[tuple[str, str]] = [
    ("function prec(op):", "#82AAFF"),
    ("    if op == '^': return 3        // R->L", "#FFD166"),
    ("    if op in ('*','/'): return 2  // L->R", "#4ECDC4"),
    ("    if op in ('+','-'): return 1  // L->R", "#4ECDC4"),
    ("    return 0", "#F78C6C"),
    ("", "#E2E8F0"),
    ("function infixToPrefix(infix):", "#82AAFF"),
    ("    rev = reverse(infix)          // Step 1", "#7CE0F7"),
    ("    swap '(' <-> ')' in rev       // Step 2", "#7CE0F7"),
    ("    stack = [], out = \"\"", "#E2E8F0"),
    ("    for c in rev:                 // Step 3", "#C792EA"),
    ("        if isOperand(c): out += c", "#C3E88D"),
    ("        else if c == '(': stack.push('(')", "#4ECDC4"),
    ("        else if c == ')':", "#4ECDC4"),
    ("            while stack.top() != '(': out += stack.pop()", "#4ECDC4"),
    ("            stack.pop()           // discard '('", "#8D9EC4"),
    ("        else:                     // Flip equal rule!", "#FFCB6B"),
    ("            while not stack.empty() and stack.top()!='(' and", "#FF6B6B"),
    ("                  (prec(top) > prec(c) or", "#FF6B6B"),
    ("                  (prec(top) == prec(c) and c == '^')):", "#FFD166"),
    ("                out += stack.pop()", "#FF6B6B"),
    ("            stack.push(c)", "#C3E88D"),
    ("    while not stack.empty(): out += stack.pop()", "#C3E88D"),
    ("    return reverse(out)           // Step 4!", "#FFD166"),
]

EVAL_PSEUDO_LINES: list[tuple[str, str]] = [
    ("function apply(op1, op, op2):", "#82AAFF"),
    ("    if op == '^': return op1 ^ op2", "#FFD166"),
    ("    if op == '+': return op1 + op2", "#C3E88D"),
    ("    if op == '-': return op1 - op2", "#FFD166"),
    ("    if op == '*': return op1 * op2", "#7CE0F7"),
    ("    return op1 / op2", "#F78C6C"),
    ("", "#E2E8F0"),
    ("function evalPrefix(prefix):", "#82AAFF"),
    ("    stack = []", "#7CE0F7"),
    ("    for i from len(prefix)-1 down to 0: // Right->Left!", "#C792EA"),
    ("        c = prefix[i]", "#E2E8F0"),
    ("        if isOperand(c): stack.push(int(c))", "#C3E88D"),
    ("        else:", "#FFD166"),
    ("            op1 = stack.pop() // 1st pop = LEFT!", "#4ECDC4"),
    ("            op2 = stack.pop() // 2nd pop = RIGHT!", "#FF6B6B"),
    ("            stack.push(apply(op1, c, op2))", "#FFD166"),
    ("    return stack.pop()        // Final Result", "#C3E88D"),
]

STACK_X = 1.55
SLOT_YS = [-0.42, -0.14, 0.14, 0.42]


def make_token_row(tokens: list[str], center_x: float, y: float, step: float = 0.55, width: float = 0.45) -> list[VGroup]:
    """Build a row of token tiles centered at center_x."""
    start_x = center_x - ((len(tokens) - 1) * step) / 2.0
    tiles: list[VGroup] = []
    for i, tok in enumerate(tokens):
        col = "#7CE0F7" if tok.isdigit() else ("#4ECDC4" if tok in "()" else "#FFD166")
        bg = RoundedRectangle(width=width, height=0.38, corner_radius=0.06, fill_color="#111D38", fill_opacity=0.96, stroke_color=col, stroke_width=1.7).move_to(
            np.array([start_x + i * step, y, 0.0])
        )
        t = Text(tok, font="Consolas", font_size=12.8, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
        tiles.append(VGroup(bg, t).set_z_index(5))
    return tiles


def make_stack_box(txt_str: str, color: str = "#FFD166") -> VGroup:
    """Build a compact element box supporting up to 4 items inside the Stack bucket."""
    bg = RoundedRectangle(width=1.06, height=0.25, corner_radius=0.05, fill_color="#132242", fill_opacity=0.96, stroke_color=color, stroke_width=1.7)
    t = Text(txt_str, font="Consolas", font_size=11.8, color="#FFFFFF", weight=BOLD).move_to(bg.get_center())
    return VGroup(bg, t).set_z_index(5)


class InfixPrefixBengali(Scene):
    """4K Bengali Language-Agnostic tutorial on Infix to Prefix (Mirror Method) & Prefix Evaluation."""

    def construct(self):
        root_dir = ROOT_DIR
        clip_map = load_audio_clips(root_dir / "media" / "audio" / "11_infix_prefix_bengali", SEGMENT_IDS)
        ui = setup_scene_chrome(
            self,
            root_dir,
            "Infix to Prefix & Evaluation (Any Language)",
            "Standard Algorithm (C / Java / Python / C++) + Mirror Method",
            "algorithm.pseudo — infixToPrefix() (Language-Agnostic)",
            "Prefix Notation & Any-Language Algorithm Overview",
            "Infix: A + B   |   Prefix (Polish): + A B   |   Postfix: A B +",
            "Mirror: Reverse -> Swap ( ) -> Modified Stack -> Reverse",
            "Write once from pseudocode in C, Java, Python, or C++!",
            SEGMENT_CUES,
            clip_map,
        )

        # --- Left Panel ---
        top_pill = RoundedRectangle(
            width=5.88, height=0.38, corner_radius=0.08, fill_color="#131E36", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, 1.93, 0.0]))
        top_pill_txt = Text(
            "Any Language: C, Java, Python, C++ | Mirror + Flip Equal",
            font="Consolas",
            font_size=8.9,
            color="#7CE0F7",
            weight=BOLD,
        ).move_to(top_pill.get_center())

        conv_mobs, conv_ys = make_aligned_code_block(
            CONV_PSEUDO_LINES, LEFT_X, 1.56, row_step=0.144, font_size=7.2, left_pad=2.92, show_line_numbers=True
        )
        eval_mobs, eval_ys = make_aligned_code_block(
            EVAL_PSEUDO_LINES, LEFT_X, 1.50, row_step=0.195, font_size=8.0, left_pad=2.90, show_line_numbers=True
        )

        code_hl = RoundedRectangle(
            width=5.92, height=0.144, corner_radius=0.03, fill_color="#FFD166", fill_opacity=0.18, stroke_color="#FFD166", stroke_width=1.0
        ).move_to(np.array([LEFT_X, conv_ys[6], 0.0])).set_z_index(1)

        comp_box = RoundedRectangle(
            width=5.88, height=0.56, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.94, stroke_color="#4ECDC4", stroke_width=1.3
        ).move_to(np.array([LEFT_X, -2.35, 0.0]))
        comp_txt = Text(
            "Infix -> Prefix: Time O(n), Space O(n) (Reverse + Stack)\nPrefix Eval:     Time O(n), Space O(n) (Scan Right->Left)",
            font="Consolas",
            font_size=8.9,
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

        # --- Stage 1: Intro & Language-Agnostic Overview ---
        t2_cards = VGroup()
        for cx, ttl, ex, desc, col in [
            (1.22, "INFIX", "A + B", "Operator BETWEEN\nNeeds ( ) & rules", "#FFD166"),
            (3.35, "PREFIX", "+ A B", "Operator BEFORE\n(Polish Notation!)", "#C3E88D"),
            (5.48, "POSTFIX", "A B +", "Operator AFTER\n(RPN, left->right)", "#7CE0F7"),
        ]:
            c = RoundedRectangle(width=1.96, height=1.16, corner_radius=0.09, fill_color="#0F172A", fill_opacity=0.96, stroke_color=col, stroke_width=1.8).move_to(
                np.array([cx, 1.18, 0.0])
            )
            h = Text(ttl, font="Consolas", font_size=11.0, color=col, weight=BOLD).move_to(np.array([cx, 1.54, 0.0]))
            e = Text(ex, font="Consolas", font_size=14.0, color="#FFFFFF", weight=BOLD).move_to(np.array([cx, 1.22, 0.0]))
            d = Text(desc, font_size=9.5, color="#C8D2EC", line_spacing=1.12).move_to(np.array([cx, 0.84, 0.0]))
            t2_cards.add(VGroup(c, h, e, d))

        lang_box = RoundedRectangle(width=6.32, height=0.96, corner_radius=0.10, fill_color="#111D38", fill_opacity=0.95, stroke_color="#4ECDC4", stroke_width=1.6).move_to(
            np.array([RIGHT_X, -0.22, 0.0])
        )
        lang_txt = Text(
            "Language-Agnostic Stack Algorithm (No Syntax Lock-In!)\n"
            "• C: char stack[] + strrev()    • Java: Stack<Character> + StringBuilder\n"
            "• Python: list stack + [::-1]   • C++: std::stack<char> + std::reverse()",
            font="Consolas",
            font_size=8.6,
            color="#B5F5EC",
            line_spacing=1.22,
        ).move_to(lang_box.get_center())
        intro_grp = VGroup(t2_cards, lang_box, lang_txt)

        # === SEGMENT 1: Intro ===
        t0, t_end = ui["start_voice"]("seg_01_intro")
        self.play(
            FadeIn(ui["title"], shift=DOWN * 0.12),
            Create(ui["title_accent"]),
            FadeIn(ui["status"]),
            FadeIn(VGroup(ui["left_card"], ui["left_hdr"], ui["left_hdr_lbl"], top_pill, top_pill_txt, conv_mobs, comp_box, comp_txt)),
            FadeIn(VGroup(ui["right_card"], ui["right_hdr"], ui["right_hdr_lbl"])),
            FadeIn(VGroup(ui["mode_pill"], ui["mode_txt"], ui["vars_pill"], ui["vars_txt"], ui["trace_box"], ui["trace_text"])),
            run_time=1.0,
        )
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in t2_cards], lag_ratio=0.25), Create(code_hl), run_time=1.4)
        ui["wait_until"](t0 + 18.6)
        self.play(FadeIn(lang_box), FadeIn(lang_txt), run_time=0.8)
        ui["wait_until"](t_end)

        # --- Stage 2: 4-Step Mirror Method + Flipped Equal Rule ---
        m_box = RoundedRectangle(width=6.32, height=0.82, corner_radius=0.09, fill_color="#111D38", fill_opacity=0.96, stroke_color="#7CE0F7", stroke_width=1.5).move_to(
            np.array([RIGHT_X, 1.54, 0.0])
        )
        m_txt = Text(
            "4-Step Mirror Method:\n"
            "1. Reverse Infix  ->  2. Swap '(' <-> ')'  ->  3. Modified Scan  ->  4. Reverse Out",
            font="Consolas",
            font_size=8.5,
            color="#7CE0F7",
            line_spacing=1.22,
            weight=BOLD,
        ).move_to(m_box.get_center())

        flip_l = RoundedRectangle(width=3.04, height=1.28, corner_radius=0.09, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.6).move_to(
            np.array([RIGHT_X - 1.58, 0.34, 0.0])
        )
        flip_l_txt = Text(
            "+ - * / (Originally L->R)\nIN REVERSED SCAN:\nPop ONLY top > c!\n(Equal: DO NOT POP -> PUSH)\nEx: 10-4+2 -> + - 10 4 2 = 8",
            font="Consolas",
            font_size=8.2,
            color="#EAEAF2",
            line_spacing=1.18,
        ).move_to(flip_l.get_center())

        flip_r = RoundedRectangle(width=3.08, height=1.28, corner_radius=0.09, fill_color="#0F172A", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.6).move_to(
            np.array([RIGHT_X + 1.58, 0.34, 0.0])
        )
        flip_r_txt = Text(
            "^ Power (Originally R->L)\nIN REVERSED SCAN:\nPop top >= c! (Equal ^ pops!)\n2^3^2 -> rev: 2 3 ^ 2 ^\nReverse: ^ 2 ^ 3 2 = 512!",
            font="Consolas",
            font_size=8.2,
            color="#C3E88D",
            line_spacing=1.18,
        ).move_to(flip_r.get_center())

        m_rule = RoundedRectangle(width=6.32, height=0.46, corner_radius=0.08, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.4).move_to(
            np.array([RIGHT_X, -0.56, 0.0])
        )
        m_rule_txt = Text(
            "Pop while:  prec(top) > prec(c)  OR  (prec(top) == prec(c) && c == '^')",
            font="Consolas",
            font_size=8.6,
            color="#FFD166",
            weight=BOLD,
        ).move_to(m_rule.get_center())
        mirror_grp = VGroup(m_box, m_txt, flip_l, flip_l_txt, flip_r, flip_r_txt, m_rule, m_rule_txt)

        # === SEGMENT 2: Mirror Method & Flipped Push/Pop Rules ===
        t0, t_end = ui["start_voice"]("seg_02_mirror_rules")
        ui["set_status"]("4-Step Mirror Method & Flipped Associativity Rule", "#FFD166")
        self.play(FadeOut(intro_grp), run_time=0.45)
        self.remove(intro_grp)
        set_right_hdr("Mirror Method: Why Reversing Flips the Equal Rule", "#FFD166")
        self.play(FadeIn(m_box), FadeIn(m_txt), run_time=0.8)
        hl_conv(7, "#7CE0F7")
        ui["set_mode_vars"]("Mirror flips direction: L->R becomes R->L, R->L becomes L->R", "#FFD166", "Pop only > for + - * /   |   Pop >= for '^'")

        ui["wait_until"](t0 + 20.2)
        self.play(FadeIn(flip_l), FadeIn(flip_l_txt), run_time=0.8)
        hl_conv(18, "#FF6B6B")
        ui["wait_until"](t0 + 32.9)
        self.play(FadeIn(flip_r), FadeIn(flip_r_txt), FadeIn(m_rule), FadeIn(m_rule_txt), run_time=0.85)
        hl_conv(19, "#FFD166")
        ui["set_trace"]("Key: Reversing flips rule -> POP equal ONLY when c == '^'!", "#FFD166")
        ui["wait_until"](t_end)

        # --- Stage 3 & 4: Mirror Conversion Machine ---
        # Orig: 2 ^ 3 ^ 2 - ( 6 - 2 )  ->  Rev+Swap: ( 2 - 6 ) - 2 ^ 3 ^ 2
        orig_tokens = ["2", "^", "3", "^", "2", "-", "(", "6", "-", "2", ")"]
        rev_tokens = ["(", "2", "-", "6", ")", "-", "2", "^", "3", "^", "2"]
        in_tiles = make_token_row(orig_tokens, RIGHT_X, 1.66, step=0.55, width=0.45)
        scan_ptr = Arrow(np.array([in_tiles[0].get_center()[0], 1.16, 0]), np.array([in_tiles[0].get_center()[0], 1.44, 0]), buff=0.02, color="#FFD166", stroke_width=2.6, max_tip_length_to_length_ratio=0.32).set_z_index(8)

        bucket_walls = VMobject(color="#4ECDC4", stroke_width=2.8)
        bucket_walls.set_points_as_corners([
            np.array([STACK_X - 0.62, 0.72, 0]),
            np.array([STACK_X - 0.62, -0.58, 0]),
            np.array([STACK_X + 0.62, -0.58, 0]),
            np.array([STACK_X + 0.62, 0.72, 0]),
        ]).set_z_index(4)
        stk_lbl = Text("Operator Stack", font="Consolas", font_size=10.2, color="#4ECDC4", weight=BOLD).move_to(np.array([STACK_X, -0.73, 0]))

        hand_bg = RoundedRectangle(width=1.42, height=0.30, corner_radius=0.07, fill_color="#1D2B4E", fill_opacity=0.98, stroke_color="#FFD166", stroke_width=1.7).move_to(
            np.array([STACK_X, 0.96, 0])
        ).set_z_index(8)
        hand_txt = Text("In Hand: --", font="Consolas", font_size=9.2, color="#FFD166", weight=BOLD).move_to(hand_bg.get_center()).set_z_index(10)
        hand_badge = VGroup(hand_bg, hand_txt).set_opacity(0.0)

        rule_card = RoundedRectangle(width=3.68, height=0.66, corner_radius=0.09, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#FFD166", stroke_width=1.5).move_to(
            np.array([4.58, 0.56, 0])
        )
        rule_txt = Text("Step 1-2: Reverse & Swap ( )", font="Consolas", font_size=9.4, color="#FFD166", weight=BOLD).move_to(rule_card.get_center())

        out_card = RoundedRectangle(width=3.68, height=0.72, corner_radius=0.09, fill_color="#0F1D2B", fill_opacity=0.96, stroke_color="#C3E88D", stroke_width=1.6).move_to(
            np.array([4.58, -0.32, 0])
        )
        out_hdr = Text("Intermediate Output:", font="Consolas", font_size=9.2, color="#9FB3E8").move_to(np.array([4.58, -0.09, 0]))
        out_val = Text("(empty)", font="Consolas", font_size=11.4, color="#C3E88D", weight=BOLD).move_to(np.array([4.58, -0.40, 0]))

        conv_ui = VGroup(*in_tiles, bucket_walls, stk_lbl, hand_badge, rule_card, rule_txt, out_card, out_hdr, out_val)
        op_stack: list[VGroup] = []

        def set_rule(msg: str, col: str = "#FFD166") -> None:
            self.play(Transform(rule_txt, Text(msg, font="Consolas", font_size=9.3, color=col, weight=BOLD).move_to(rule_card.get_center())), run_time=0.24)

        def set_out(s: str, col: str = "#C3E88D") -> None:
            self.play(Transform(out_val, Text(s, font="Consolas", font_size=11.4, color=col, weight=BOLD).move_to(out_val.get_center())), run_time=0.24)

        def show_hand(op: str, col: str = "#FFD166") -> None:
            nt = Text(f"In Hand: '{op}'", font="Consolas", font_size=9.2, color=col, weight=BOLD).move_to(hand_bg.get_center()).set_z_index(10)
            self.play(hand_bg.animate.set_fill("#1D2B4E", opacity=0.98).set_stroke(col, opacity=1.0), Transform(hand_txt, nt), run_time=0.26)

        def move_scan(i: int) -> None:
            cx = in_tiles[i].get_center()[0]
            self.play(
                scan_ptr.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(in_tiles[i], color="#FFD166", scale_factor=1.10),
                run_time=0.30,
            )

        def push_op(tok: str, col: str = "#FFD166") -> None:
            idx = len(op_stack)
            box = make_stack_box(tok, col).move_to(np.array([STACK_X, 0.92, 0]))
            op_stack.append(box)
            self.play(FadeIn(box, scale=0.8), hand_badge.animate.set_opacity(0.0), run_time=0.20)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.32)

        def pop_op(discard: bool = False) -> None:
            box = op_stack.pop()
            if discard:
                self.play(FadeOut(box, shift=UP * 0.25), run_time=0.28)
            else:
                self.play(box.animate.move_to(np.array([4.58, -0.32, 0])).set_opacity(0.0), run_time=0.34)
            self.remove(box)

        # === SEGMENT 3: Mirror Reverse + Swap + Part 1 Trace ===
        t0, t_end = ui["start_voice"]("seg_03_conv_trace1")
        ui["set_status"]("Part A: Mirror Method on 2 ^ 3 ^ 2 - ( 6 - 2 )", "#7CE0F7")
        self.play(FadeOut(mirror_grp), run_time=0.4)
        self.remove(mirror_grp)
        set_right_hdr("Infix -> Prefix: 2 ^ 3 ^ 2 - ( 6 - 2 )", "#7CE0F7")
        self.play(FadeIn(conv_ui), run_time=0.65)
        ui["set_mode_vars"]("Original Infix: 2 ^ 3 ^ 2 - ( 6 - 2 )", "#7CE0F7", "Step 1: Reverse string   |   Step 2: Swap '(' <-> ')'")

        # Animate token row flipping & swapping to ( 2 - 6 ) - 2 ^ 3 ^ 2
        ui["wait_until"](t0 + 8.9)
        hl_conv(8, "#7CE0F7")
        rev_tiles = make_token_row(rev_tokens, RIGHT_X, 1.66, step=0.55, width=0.45)
        self.play(*[Transform(old, new) for old, new in zip(in_tiles, rev_tiles)], run_time=1.0)
        self.play(FadeIn(scan_ptr), run_time=0.3)
        ui["set_mode_vars"]("Rev + Swap: ( 2 - 6 ) - 2 ^ 3 ^ 2", "#4ECDC4", "Now run modified scan left-to-right!")
        ui["set_trace"]("Swapped '( )': ( 2 - 6 ) - 2 ^ 3 ^ 2 -> Scan L->R!", "#4ECDC4")

        # '(' '2' '-' '6' ')'
        ui["wait_until"](t0 + 18.4)
        hl_conv(12, "#4ECDC4")
        push_op("(", "#4ECDC4")
        move_scan(1)
        hl_conv(11, "#C3E88D")
        set_out("2")
        move_scan(2)
        hl_conv(21, "#C3E88D")
        push_op("-", "#FFD166")
        move_scan(3)
        hl_conv(11, "#C3E88D")
        set_out("2 6")

        ui["wait_until"](t0 + 26.0)
        move_scan(4)
        hl_conv(14, "#4ECDC4")
        set_rule("')' -> Pop '-' & discard '( )'", "#4ECDC4")
        pop_op()  # '-'
        set_out("2 6 -")
        pop_op(discard=True)  # '('
        ui["set_mode_vars"]("')' popped '-' -> Output: 2 6 -", "#4ECDC4", "Stack: [ ]   |   Out: 2 6 -")

        # '-' '2'
        ui["wait_until"](t0 + 33.1)
        move_scan(5)
        hl_conv(21, "#C3E88D")
        set_rule("Stack empty -> Push '-'", "#FFD166")
        push_op("-", "#FFD166")
        move_scan(6)
        hl_conv(11, "#C3E88D")
        set_out("2 6 - 2")
        ui["wait_until"](t_end)

        # === SEGMENT 4: Dual '^' Equal Pop + Reverse Output ===
        t0, t_end = ui["start_voice"]("seg_04_conv_trace2")
        ui["set_status"]("Mirror Dual '^': Equal '^' POPS in Reversed Scan!", "#FFD166")

        # 1st '^' (> '-') -> Push, '3'
        move_scan(7)
        hl_conv(21, "#C3E88D")
        set_rule("1st '^' (3) > '-' (1) -> Direct PUSH!", "#FFD166")
        push_op("^", "#FFD166")
        move_scan(8)
        hl_conv(11, "#C3E88D")
        set_out("2 6 - 2 3")
        ui["set_mode_vars"]("Pushed 1st '^', sent '3' -> Out: 2 6 - 2 3", "#FFD166", "Stack: [ -, ^ ]   |   Out: 2 6 - 2 3")

        # 2nd '^' (in hand -> equal '^' & c=='^' -> POP 1st '^', push 2nd '^'!)
        ui["wait_until"](t0 + 8.5)
        move_scan(9)
        show_hand("^", "#FF6B6B")
        hl_conv(19, "#FFD166")
        set_rule("In Hand '^' == Top '^' -> POP 1st '^'!", "#FF6B6B")
        ui["set_mode_vars"]("Flipped Rule (c == '^'): POP equal 1st '^' first!", "#FF6B6B", "Stack: [ -, ^ ]   |   In Hand: '^'")
        ui["set_trace"]("Because expression is reversed, equal '^' MUST pop first!", "#FFD166")
        ui["wait_until"](t0 + 13.1)
        pop_op()
        set_out("2 6 - 2 3 ^")

        ui["wait_until"](t0 + 18.4)
        hl_conv(21, "#C3E88D")
        set_rule("Now push 2nd '^' -> Next '2'", "#FFD166")
        push_op("^", "#4ECDC4")
        move_scan(10)
        hl_conv(11, "#C3E88D")
        set_out("2 6 - 2 3 ^ 2")
        hl_conv(22, "#C3E88D")
        pop_op()  # 2nd '^'
        set_out("2 6 - 2 3 ^ 2 ^")
        pop_op()  # '-'
        set_out("2 6 - 2 3 ^ 2 ^ -")
        ui["set_mode_vars"]("Intermediate Out: 2 6 - 2 3 ^ 2 ^ -", "#4ECDC4", "Step 4: Reverse Intermediate Output -> Prefix!")

        # Step 4: Reverse Intermediate Output -> - ^ 2 ^ 3 2 - 6 2
        ui["wait_until"](t0 + 32.9)
        hl_conv(23, "#FFD166")
        set_rule("STEP 4: Reverse Intermediate Output!", "#C3E88D")
        self.play(Transform(out_hdr, Text("FINAL PREFIX (Reversed!):", font="Consolas", font_size=9.2, color="#FFD166", weight=BOLD).move_to(out_hdr.get_center())), run_time=0.25)
        set_out("- ^ 2 ^ 3 2 - 6 2", "#FFD166")
        ui["set_mode_vars"]("FINAL PREFIX:  - ^ 2 ^ 3 2 - 6 2", "#C3E88D", "2^3^2 -> ^ 2 ^ 3 2   |   (6-2) -> - 6 2")
        ui["set_trace"]("Prefix Result: - ^ 2 ^ 3 2 - 6 2  (No brackets, exact!)", "#C3E88D")
        self.play(Circumscribe(out_card, color="#C3E88D"), run_time=0.9)
        ui["wait_until"](t_end)

        # === SEGMENT 5: Prefix Evaluation (Scan Right -> Left, 1st pop=op1, 2nd pop=op2) ===
        t0, t_end = ui["start_voice"]("seg_05_eval_trace")
        ui["set_status"]("Part B: Evaluating Prefix - ^ 2 ^ 3 2 - 6 2 (Scan R->L)", "#C3E88D")
        self.play(FadeOut(conv_ui), FadeOut(scan_ptr), FadeOut(conv_mobs), run_time=0.45)
        self.remove(conv_ui, scan_ptr, conv_mobs)

        self.play(
            Transform(ui["left_hdr_lbl"], Text("algorithm.pseudo — evalPrefix() (Scan R->L)", font_size=14, color="#9FB3E8", weight=BOLD).move_to(ui["left_hdr"].get_center()).set_z_index(2)),
            FadeIn(eval_mobs),
            code_hl.animate.stretch_to_fit_height(0.19).move_to(np.array([LEFT_X, eval_ys[9], 0.0])).set_stroke("#4ECDC4").set_fill("#4ECDC4", opacity=0.18),
            run_time=0.55,
        )
        set_right_hdr("Prefix Eval (Right -> Left): - ^ 2 ^ 3 2 - 6 2", "#4ECDC4")

        pref_tokens = ["-", "^", "2", "^", "3", "2", "-", "6", "2"]
        pref_tiles = make_token_row(pref_tokens, RIGHT_X, 1.66, step=0.64, width=0.52)
        eval_scan = Arrow(np.array([pref_tiles[-1].get_center()[0], 1.16, 0]), np.array([pref_tiles[-1].get_center()[0], 1.44, 0]), buff=0.02, color="#4ECDC4", stroke_width=2.6, max_tip_length_to_length_ratio=0.32).set_z_index(8)

        val_bucket = bucket_walls.copy()
        val_lbl = Text("Value Stack (Max 4)", font="Consolas", font_size=9.8, color="#4ECDC4", weight=BOLD).move_to(np.array([STACK_X, -0.73, 0]))
        alu_card = RoundedRectangle(width=3.68, height=1.52, corner_radius=0.10, fill_color="#111A2E", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.6).move_to(
            np.array([4.58, 0.12, 0])
        )
        alu_hdr = Text("Prefix ALU (1st=op1, 2nd=op2!)", font="Consolas", font_size=9.6, color="#7CE0F7", weight=BOLD).move_to(np.array([4.58, 0.64, 0]))
        alu_pop1 = Text("op1 (1st pop): --", font="Consolas", font_size=10.6, color="#4ECDC4").move_to(np.array([4.58, 0.30, 0]))
        alu_pop2 = Text("op2 (2nd pop): --", font="Consolas", font_size=10.6, color="#FF6B6B").move_to(np.array([4.58, 0.00, 0]))
        alu_res = Text("op1 <op> op2 = --", font="Consolas", font_size=12.0, color="#FFD166", weight=BOLD).move_to(np.array([4.58, -0.38, 0]))
        eval_ui = VGroup(*pref_tiles, eval_scan, val_bucket, val_lbl, alu_card, alu_hdr, alu_pop1, alu_pop2, alu_res)

        self.play(FadeIn(eval_ui), run_time=0.6)
        ui["set_mode_vars"]("CRITICAL: Scan R->L! 1st pop = op1 (LEFT), 2nd = op2", "#FF6B6B", "Unlike Postfix! Prefix pops op1 BEFORE op2")
        ui["set_trace"]("Scan Right->Left: 1st pop is op1 (left), 2nd pop is op2 (right)!", "#FF6B6B")
        val_stack: list[VGroup] = []

        def move_escan(i: int) -> None:
            cx = pref_tiles[i].get_center()[0]
            self.play(
                eval_scan.animate.put_start_and_end_on(np.array([cx, 1.16, 0]), np.array([cx, 1.44, 0])),
                Indicate(pref_tiles[i], color="#4ECDC4", scale_factor=1.10),
                run_time=0.28,
            )

        def push_val_box(v: int, col: str = "#7CE0F7") -> None:
            idx = len(val_stack)
            box = make_stack_box(str(v), col).move_to(np.array([STACK_X, 0.92, 0]))
            val_stack.append(box)
            self.play(FadeIn(box, scale=0.8), run_time=0.18)
            self.play(box.animate.move_to(np.array([STACK_X, SLOT_YS[idx], 0])), run_time=0.28)

        def pop_val_box() -> None:
            box = val_stack.pop()
            self.play(FadeOut(box, shift=RIGHT * 0.55), run_time=0.24)
            self.remove(box)

        def set_alu(p1: str, p2: str, res: str) -> None:
            self.play(
                Transform(alu_pop1, Text(p1, font="Consolas", font_size=10.6, color="#4ECDC4", weight=BOLD).move_to(alu_pop1.get_center())),
                Transform(alu_pop2, Text(p2, font="Consolas", font_size=10.6, color="#FF6B6B", weight=BOLD).move_to(alu_pop2.get_center())),
                Transform(alu_res, Text(res, font="Consolas", font_size=11.8, color="#C3E88D", weight=BOLD).move_to(alu_res.get_center())),
                run_time=0.28,
            )

        # Scan R->L: idx 8 ('2'), idx 7 ('6'), idx 6 ('-')
        ui["wait_until"](t0 + 21.2)
        hl_eval(11, "#C3E88D")
        push_val_box(2, "#7CE0F7")
        move_escan(7)
        push_val_box(6, "#7CE0F7")
        move_escan(6)
        hl_eval(13, "#4ECDC4")
        pop_val_box()  # 6 (op1)
        hl_eval(14, "#FF6B6B")
        pop_val_box()  # 2 (op2)
        set_alu("op1 (1st pop): 6", "op2 (2nd pop): 2", "6 - 2 = 4")
        push_val_box(4, "#C3E88D")
        ui["set_mode_vars"]("'-' popped op1=6, op2=2 -> 6 - 2 = 4 pushed!", "#C3E88D", "Value Stack: [ 4 ]")

        # idx 5 ('2'), idx 4 ('3'), idx 3 ('^') -> 3^2 = 9; idx 2 ('2'), idx 1 ('^') -> 2^9 = 512
        ui["wait_until"](t0 + 31.6)
        move_escan(5)
        hl_eval(11, "#C3E88D")
        push_val_box(2, "#7CE0F7")
        move_escan(4)
        push_val_box(3, "#7CE0F7")
        move_escan(3)
        hl_eval(1, "#FFD166")
        pop_val_box()  # 3 (op1)
        pop_val_box()  # 2 (op2)
        set_alu("op1 (1st pop): 3", "op2 (2nd pop): 2", "3 ^ 2 = 9")
        push_val_box(9, "#FFD166")

        move_escan(2)
        hl_eval(11, "#C3E88D")
        push_val_box(2, "#7CE0F7")
        move_escan(1)
        hl_eval(1, "#FFD166")
        pop_val_box()  # 2 (op1)
        pop_val_box()  # 9 (op2)
        set_alu("op1 (1st pop): 2", "op2 (2nd pop): 9", "2 ^ 9 = 512  (NOT 64!)")
        push_val_box(512, "#C3E88D")
        ui["set_mode_vars"]("Dual '^' R->L eval: 3^2 = 9 -> 2^9 = 512!", "#FFD166", "Value Stack: [ 4, 512 ]")

        # idx 0 ('-') -> op1=512, op2=4 -> 512 - 4 = 508!
        ui["wait_until"](t0 + 44.4)
        move_escan(0)
        hl_eval(16, "#C3E88D")
        pop_val_box()  # 512 (op1)
        pop_val_box()  # 4 (op2)
        set_alu("op1 (1st pop): 512", "op2 (2nd pop): 4", "512 - 4 = 508  (Answer!)")
        push_val_box(508, "#C3E88D")
        ui["set_mode_vars"]("Final Answer: 2^3^2 - (6 - 2) = 512 - 4 = 508!", "#C3E88D", "Value Stack Top = 508  (Final Result!)")
        ui["set_trace"]("Exact Result = 508! Right->Left Scan + op1 first!", "#C3E88D")
        self.play(Indicate(val_stack[-1], color="#C3E88D"), Circumscribe(alu_card, color="#C3E88D"), run_time=0.95)
        ui["wait_until"](t_end)

        # === SEGMENT 6: Complexity + Website Notes Link & QR ===
        t0, t_end = ui["start_voice"]("seg_06_notes_qr")
        ui["set_status"]("Summary: Any Language O(n) + Website Notes & QR", "#7CE0F7")
        set_right_hdr("Study Prefix Notes, Direct Method & Quiz Online", "#7CE0F7")

        notes_card = RoundedRectangle(
            width=6.32, height=2.66, corner_radius=0.12, fill_color="#111D38", fill_opacity=0.96, stroke_color="#4ECDC4", stroke_width=1.8
        ).move_to(np.array([RIGHT_X, 0.58, 0.0])).set_z_index(3)

        qr_bg = RoundedRectangle(
            width=1.96, height=1.96, corner_radius=0.10, fill_color="#FFFFFF", fill_opacity=1.0, stroke_color="#7CE0F7", stroke_width=2.0
        ).move_to(np.array([RIGHT_X - 1.92, 0.78, 0.0])).set_z_index(5)
        qr_img = ImageMobject(str(root_dir / "assets" / "qr_infix_prefix_notes.png")).set_z_index(6)
        qr_img.height = 1.78
        qr_img.move_to(qr_bg.get_center())
        qr_cap = Text("SCAN FOR PREFIX NOTES", font="Consolas", font_size=8.4, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X - 1.92, -0.26, 0.0])
        ).set_z_index(5)

        notes_hdr = Text("ISC 12 / DSA Prefix Notes & Practice", font_size=14.2, color="#FFD166", weight=BOLD).move_to(
            np.array([RIGHT_X + 1.05, 1.48, 0.0])
        ).set_z_index(5)
        notes_pts = Text(
            "• Mirror Method vs Direct R->L Scan\n"
            "• Any Language: C, Java, Python, C++\n"
            "• Dual ^ & Bracket Reversal Traces\n"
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
            "codernaccotax.co.in/isc-12/topic/expression-conversion-using-stack/17",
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
        ui["set_mode_vars"]("Infix->Prefix & Eval run in O(n) Time & O(n) Space!", "#C3E88D", "Works cleanly in C, Java, Python, C++ & Exam Pseudocode")
        ui["set_trace"]("Scan QR or visit link above for Prefix notes & quiz!", "#FFD166")
        ui["wait_until"](t0 + 13.6)
        self.play(Circumscribe(qr_bg, color="#FFD166"), Circumscribe(url_pill, color="#7CE0F7"), run_time=1.2)
        ui["wait_until"](t_end + 0.8)

        export_srt_copies(self, root_dir, "11_infix_prefix_bengali", ui["voice_spans"], SEGMENT_CUES)


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": True}):
        InfixPrefixBengali().render()
