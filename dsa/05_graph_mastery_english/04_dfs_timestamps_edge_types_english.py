"""English Graph Mastery Part 04 (4K): Step-by-Step DFS, Graphical Call Stack, Timestamps & 4 Edge Types."""

from pathlib import Path
import sys
from manim import *

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from common.gm04_dfs_shared import play_gm04_dfs_lesson

SEGMENT_CUES = {
    "seg_01_intro_concept": [
        ("Welcome to Coder & AccoTax! Graph Mastery Part 4: DFS, Timestamps & 4 Edge Types.", 0.000, 12.000),
        ("LIFO Call Stack plunges deep before backtracking | WHITE -> GRAY (Stack) -> BLACK.", 12.000, 33.000),
    ],
    "seg_02_init_push_a": [
        ("Step 1: Init all WHITE, timer=0, Stack Empty | Start dfs(A) -> PUSH A.", 0.000, 12.000),
        ("Stack: [ A ] (TOP=A), color[A]=GRAY, tin[A]=1, Order: [ A ].", 12.000, 27.984),
    ],
    "seg_03_push_b_c": [
        ("Step 2: A->B (Tree Edge) -> PUSH B, tin[B]=2 | Stack: [ A, B ].", 0.000, 18.000),
        ("B->C (Tree Edge) -> PUSH C, tin[C]=3 | Stack: [ A, B, C ] (All active GRAY!).", 18.000, 36.048),
    ],
    "seg_04_back_edge_pop_c": [
        ("Step 3: C->A touches active GRAY A on Stack -> Back Edge (Directed Cycle!).", 0.000, 19.000),
        ("C has no unvisited neighbors -> color[C]=BLACK, tout[C]=4, POP C -> [ A, B ].", 19.000, 32.400),
    ],
    "seg_05_pop_b_forward_edge_pop_a": [
        ("Step 4: POP B (tout=5, BLACK) -> A->C sees C=BLACK & tin[A]<tin[C] => Forward Edge!", 0.000, 28.000),
        ("A finishes: tout[A]=6, color[A]=BLACK, POP A -> Stack Empty!", 28.000, 41.016),
    ],
    "seg_06_cross_edge_d": [
        ("Step 5: D is still WHITE -> PUSH D, tin[D]=7 | D->C (C=BLACK, tin[D]>tin[C]) => Cross Edge!", 0.000, 31.000),
        ("D finishes: color[D]=BLACK, tout[D]=8, POP D -> Stack Empty, DFS Complete!", 31.000, 45.600),
    ],
    "seg_07_edge_rules_parenthesis": [
        ("Parenthesis Theorem: C[3,4] inside B[2,5] inside A[1,6] | Disjoint D[7,8]!", 0.000, 20.000),
        ("Rules: WHITE=Tree | GRAY=Back(Cycle) | BLACK(tin[u]<tin[v])=Forward | (>)=Cross!", 20.000, 42.240),
    ],
    "seg_08_complexity_qr": [
        ("Complexity: Time O(V + E), Call Stack Space O(V)!", 0.000, 18.000),
        ("Scan QR or visit codernaccotax.co.in for full C code & the Interactive DFS Studio!", 18.000, 33.456),
    ],
}


class GM04DFSTimestampsEdgeTypesEnglish(Scene):
    """4K English Graph Mastery Part 04: Graphical Call Stack, Timestamps & 4 Edge Types."""

    def construct(self):
        play_gm04_dfs_lesson(
            self,
            ROOT_DIR,
            "gm_04_dfs_en",
            "04_dfs_timestamps_edge_types_english",
            SEGMENT_CUES,
            {
                "title": "Graph Mastery 04: DFS & Edge Types",
                "subtitle": "Step-by-Step Graphical Call Stack, tin/tout & 4 Edge Classifications",
                "left_hdr": "C 3-Color DFS & Timestamps",
                "right_hdr": "Live DFS Graph, Call Stack & Array Trace",
                "init_mode": "Step 0: color[]=WHITE, timer=0, Stack=[ ]",
                "init_vars": "Stack: LIFO | WHITE -> GRAY -> BLACK",
                "init_trace": "Every PUSH sets GRAY + tin; every POP sets BLACK + tout!",
                "s1_status": "Part 4: Depth-First Search (LIFO Call Stack & 3 Colors)",
                "s1_vars": "DFS plunges deep down one branch before backtracking!",
                "s2_status": "Step 1: Initialize Arrays -> Start dfs(A) & PUSH A",
                "s3_status": "Step 2: Tree Edges A->B & B->C (PUSH B, PUSH C)",
                "s4_status": "Step 3: Back Edge C->A (Cycle!) & POP C",
                "s4_trace": "GRAY ancestor proves Directed Cycle: A -> B -> C -> A!",
                "s5_status": "Step 4: POP B -> Forward Edge A->C -> POP A",
                "s5_trace": "C is BLACK & tin[A]=1 < tin[C]=3 -> Forward Edge!",
                "s6_status": "Step 5: PUSH D -> Cross Edge D->C -> POP D (Done!)",
                "s6_trace": "tin[D]=7 > tin[C]=3 (BLACK) -> Separate Cross Edge!",
                "s7_status": "Parenthesis Theorem & All 4 Edge Classification Rules",
                "s7_trace": "Tree=Green | Back=Red(Cycle) | Forward=Cyan | Cross=Gold",
                "s8_status": "Complexity: Time O(V + E), Call Stack Space O(V)",
                "s8_trace": "Each node PUSH/POP 1x (V), each edge checked 1x (E)!",
                "qr_hdr": "Study DFS & Edge Types Online",
                "qr_title": "DFS Stack & Edge Rules",
                "qr_bullets": (
                    "• LIFO Stack: PUSH->GRAY(tin), POP->BLACK(tout)\n"
                    "• Back Edge (GRAY): Proves Directed Cycle!\n"
                    "• Forward Edge (BLACK, tin[u] < tin[v])\n"
                    "• Cross Edge (BLACK, tin[u] > tin[v])"
                ),
                "qr_trace": "Scan QR or visit codernaccotax.co.in for Interactive DFS Studio!",
            },
        )


if __name__ == "__main__":
    with tempconfig({"quality": "fourk_quality", "disable_caching": True, "disable_caching_warning": True, "preview": False}):
        GM04DFSTimestampsEdgeTypesEnglish().render()
