"""Shared Manim Excel Spreadsheet Grid, Formula Bar (fx), and Range Highlight primitives."""

import numpy as np
from manim import *


def make_excel_formula_bar(
    center_x: float,
    y: float,
    width: float = 5.92,
    height: float = 0.44,
    cell_ref: str = "B7",
    formula: str = "=SUM(B2:B6)",
) -> dict:
    """Create an Excel-style Name Box + fx icon + Formula Bar widget."""
    outer = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.07,
        fill_color="#0F182D",
        fill_opacity=0.96,
        stroke_color="#4ECDC4",
        stroke_width=1.4,
    ).move_to(np.array([center_x, y, 0.0]))

    name_w = 0.72
    fx_w = 0.46
    left_edge = center_x - width * 0.5

    name_box = RoundedRectangle(
        width=name_w,
        height=height - 0.08,
        corner_radius=0.05,
        fill_color="#172442",
        fill_opacity=0.98,
        stroke_color="#58C4DD",
        stroke_width=1.1,
    ).move_to(np.array([left_edge + name_w * 0.5 + 0.05, y, 0.0]))

    name_lbl = Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(
        name_box.get_center()
    )

    fx_x = left_edge + name_w + fx_w * 0.5 + 0.12
    fx_lbl = Text("fx", font="Consolas", font_size=12.0, color="#4ECDC4", weight=BOLD).move_to(
        np.array([fx_x, y, 0.0])
    )
    sep = Line(
        np.array([fx_x + fx_w * 0.48, y - height * 0.34, 0.0]),
        np.array([fx_x + fx_w * 0.48, y + height * 0.34, 0.0]),
        color="#324370",
        stroke_width=1.3,
    )

    f_start_x = fx_x + fx_w * 0.62
    formula_lbl = Text(formula, font="Consolas", font_size=10.5, color="#FFFFFF", weight=BOLD).move_to(
        np.array([f_start_x + 0.12, y, 0.0]), aligned_edge=LEFT
    )

    group = VGroup(outer, name_box, name_lbl, fx_lbl, sep, formula_lbl).set_z_index(4)
    return {
        "group": group,
        "outer": outer,
        "name_box": name_box,
        "name_lbl": name_lbl,
        "fx_lbl": fx_lbl,
        "formula_lbl": formula_lbl,
        "f_anchor": np.array([f_start_x + 0.12, y, 0.0]),
    }


def set_formula_bar(
    scene: Scene,
    fbar: dict,
    cell_ref: str,
    formula: str,
    color: str = "#FFD166",
    run_time: float = 0.32,
) -> None:
    """Animate updating the Excel Name Box and Formula Bar text."""
    new_name = Text(cell_ref, font="Consolas", font_size=10.5, color="#FFD166", weight=BOLD).move_to(
        fbar["name_box"].get_center()
    )
    new_form = Text(formula, font="Consolas", font_size=10.5, color=color, weight=BOLD).move_to(
        fbar["f_anchor"], aligned_edge=LEFT
    )
    scene.play(
        Transform(fbar["name_lbl"], new_name),
        Transform(fbar["formula_lbl"], new_form),
        fbar["outer"].animate.set_stroke(color),
        run_time=run_time,
    )


def make_excel_sheet(
    col_labels: list[str],
    col_widths: list[float],
    row_count: int,
    rows_data: list[list[str]],
    center_x: float,
    top_y: float,
    row_h: float = 0.35,
    font_size: float = 9.4,
) -> tuple[VGroup, dict[tuple[str, int], tuple[Rectangle, Text, np.ndarray]]]:
    """Build an addressible Excel worksheet grid with column/row headers."""
    row_hdr_w = 0.42
    total_w = row_hdr_w + sum(col_widths)
    x_left = center_x - total_w * 0.5

    # X centers for row header and data columns
    col_xs: list[float] = []
    cur_x = x_left + row_hdr_w
    for cw in col_widths:
        col_xs.append(cur_x + cw * 0.5)
        cur_x += cw

    sheet_grp = VGroup()
    cells: dict[tuple[str, int], tuple[Rectangle, Text, np.ndarray]] = {}

    # Top-left corner + Column Letters (A, B, C, ...)
    corner = Rectangle(
        width=row_hdr_w,
        height=row_h,
        fill_color="#162238",
        fill_opacity=0.98,
        stroke_color="#324370",
        stroke_width=1.2,
    ).move_to(np.array([x_left + row_hdr_w * 0.5, top_y, 0.0]))
    sheet_grp.add(corner)

    for ci, (cname, cw, cx) in enumerate(zip(col_labels, col_widths, col_xs)):
        hdr = Rectangle(
            width=cw,
            height=row_h,
            fill_color="#1A2942",
            fill_opacity=0.98,
            stroke_color="#4ECDC4",
            stroke_width=1.2,
        ).move_to(np.array([cx, top_y, 0.0]))
        lbl = Text(cname, font="Consolas", font_size=font_size + 0.6, color="#7CE0F7", weight=BOLD).move_to(
            hdr.get_center()
        )
        sheet_grp.add(hdr, lbl)

    # Data rows 1..row_count
    for r_idx in range(row_count):
        r_num = r_idx + 1
        ry = top_y - (r_idx + 1) * row_h

        rh = Rectangle(
            width=row_hdr_w,
            height=row_h,
            fill_color="#162238",
            fill_opacity=0.98,
            stroke_color="#324370",
            stroke_width=1.1,
        ).move_to(np.array([x_left + row_hdr_w * 0.5, ry, 0.0]))
        rlbl = Text(str(r_num), font="Consolas", font_size=font_size, color="#8D9EC4", weight=BOLD).move_to(
            rh.get_center()
        )
        sheet_grp.add(rh, rlbl)

        row_vals = rows_data[r_idx] if r_idx < len(rows_data) else []
        for ci, (cname, cw, cx) in enumerate(zip(col_labels, col_widths, col_xs)):
            val = row_vals[ci] if ci < len(row_vals) else ""
            is_hdr_row = r_num == 1
            bg_c = "#142038" if is_hdr_row else "#0D1526"
            txt_c = "#FFD166" if is_hdr_row else "#EAEAF2"
            weight_v = BOLD if is_hdr_row else NORMAL

            rect = Rectangle(
                width=cw,
                height=row_h,
                fill_color=bg_c,
                fill_opacity=0.96,
                stroke_color="#2A3958",
                stroke_width=1.0,
            ).move_to(np.array([cx, ry, 0.0])).set_z_index(4)
            pos = rect.get_center().copy()
            txt = Text(val, font="Consolas", font_size=font_size, color=txt_c, weight=weight_v).move_to(pos).set_z_index(5)
            sheet_grp.add(rect, txt)
            cells[(cname, r_num)] = (rect, txt, pos)

    cells["_grp"] = sheet_grp
    return sheet_grp, cells


def update_excel_cell(
    scene: Scene,
    cells: dict,
    addr: tuple[str, int],
    val: str,
    text_color: str = "#C3E88D",
    fill_color: str = "#142A24",
    stroke_color: str = "#C3E88D",
    font_size: float = 9.4,
    run_time: float = 0.35,
) -> None:
    """Animate updating an Excel cell value, text color, and highlight border."""
    rect, txt, pos = cells[addr]
    new_txt = Text(val, font="Consolas", font_size=font_size, color=text_color, weight=BOLD).move_to(pos).set_z_index(7)
    if not txt.submobjects:
        grp = cells.get("_grp")
        if grp is not None and txt in grp.submobjects:
            grp.remove(txt)
        scene.remove(txt)
        if grp is not None:
            grp.add(new_txt)
        cells[addr] = (rect, new_txt, pos)
        scene.play(
            rect.animate.set_fill(fill_color, opacity=0.95).set_stroke(stroke_color, width=2.0),
            FadeIn(new_txt),
            run_time=run_time,
        )
    else:
        scene.play(
            rect.animate.set_fill(fill_color, opacity=0.95).set_stroke(stroke_color, width=2.0),
            Transform(txt, new_txt),
            run_time=run_time,
        )


def make_range_box(
    cells: dict,
    top_left: tuple[str, int],
    bottom_right: tuple[str, int],
    color: str = "#FFD166",
    stroke_width: float = 2.6,
) -> RoundedRectangle:
    """Return a selection border tightly framing a rectangular cell range."""
    r1 = cells[top_left][0]
    r2 = cells[bottom_right][0]
    x_min = r1.get_left()[0]
    x_max = r2.get_right()[0]
    y_max = r1.get_top()[1]
    y_min = r2.get_bottom()[1]
    return (
        RoundedRectangle(
            width=x_max - x_min + 0.04,
            height=y_max - y_min + 0.04,
            corner_radius=0.04,
            fill_opacity=0.0,
            stroke_color=color,
            stroke_width=stroke_width,
        )
        .move_to(np.array([(x_min + x_max) * 0.5, (y_min + y_max) * 0.5, 0.0]))
        .set_z_index(8)
    )


def make_syntax_bar(
    center_x: float,
    y: float,
    width: float = 5.88,
    height: float = 0.36,
    syntax: str = "=TRIM(text)",
    color: str = "#FFD166",
) -> dict:
    """Create a dedicated SYNTAX bar displaying the formal Excel function signature."""
    outer = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.07,
        fill_color="#141F38",
        fill_opacity=0.96,
        stroke_color=color,
        stroke_width=1.3,
    ).move_to(np.array([center_x, y, 0.0]))

    tag_w = 0.86
    left_edge = center_x - width * 0.5
    tag_box = RoundedRectangle(
        width=tag_w,
        height=height - 0.08,
        corner_radius=0.05,
        fill_color="#232B45",
        fill_opacity=0.98,
        stroke_color=color,
        stroke_width=1.0,
    ).move_to(np.array([left_edge + tag_w * 0.5 + 0.05, y, 0.0]))
    tag_lbl = Text("SYNTAX", font="Consolas", font_size=8.5, color=color, weight=BOLD).move_to(
        tag_box.get_center()
    )

    s_anchor = np.array([left_edge + tag_w + 0.16, y, 0.0])
    syn_lbl = Text(syntax, font="Consolas", font_size=9.2, color="#FFFFFF", weight=BOLD).move_to(
        s_anchor, aligned_edge=LEFT
    )
    group = VGroup(outer, tag_box, tag_lbl, syn_lbl).set_z_index(4)
    return {
        "group": group,
        "outer": outer,
        "tag_box": tag_box,
        "tag_lbl": tag_lbl,
        "syn_lbl": syn_lbl,
        "s_anchor": s_anchor,
    }


def set_syntax_bar(
    scene: Scene,
    sbar: dict,
    syntax: str,
    color: str = "#FFD166",
    font_size: float = 9.0,
    run_time: float = 0.28,
) -> None:
    """Animate updating the dedicated SYNTAX signature bar."""
    new_syn = Text(syntax, font="Consolas", font_size=font_size, color=color, weight=BOLD).move_to(
        sbar["s_anchor"], aligned_edge=LEFT
    )
    scene.play(
        Transform(sbar["syn_lbl"], new_syn),
        sbar["outer"].animate.set_stroke(color),
        sbar["tag_box"].animate.set_stroke(color),
        run_time=run_time,
    )
