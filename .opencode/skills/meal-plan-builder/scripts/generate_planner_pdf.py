#!/usr/bin/env python3
"""Generate the weekly planner in the approved visual format: A4 landscape, 2 pages, black and white."""
import json
import sys
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak

def safe(value):
    return (str(value).replace("&", "&amp;")
            .replace("<", "&lt;").replace(">", "&gt;"))

def build_card(day, data, width, styles):
    rows = [[Paragraph(safe(day.upper()), styles["day"])]]
    for meal in data.get("meals", []):
        body = (
            f"<b>{safe(meal.get('time', ''))} · {safe(meal.get('name', ''))}</b><br/>"
            f"{safe(meal.get('composition', ''))}"
        )
        rows.append([Paragraph(body, styles["meal"])])
    table = Table(rows, colWidths=[width], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E5E5E5")),
        ("BOX", (0, 0), (-1, -1), 0.65, colors.black),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return table

def add_footer_sections(story, title, items, styles):
    story.append(Paragraph(f"<b>{safe(title)}</b>", styles["section"]))
    for item in items:
        story.append(Paragraph("• " + safe(item), styles["note"]))

def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python generate_planner_pdf.py data.json output.pdf")

    with open(sys.argv[1], encoding="utf-8") as file:
        data = json.load(file)

    doc = SimpleDocTemplate(
        sys.argv[2],
        pagesize=landscape(A4),
        rightMargin=8*mm,
        leftMargin=8*mm,
        topMargin=7*mm,
        bottomMargin=7*mm,
        title=data.get("title", "Weekly Meal Planner"),
    )

    styles = getSampleStyleSheet()
    # Font sizes extracted from the reference PDF approved by the user.
    styles.add(ParagraphStyle(
        name="title2", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=17, leading=20, alignment=TA_LEFT, spaceAfter=1.5*mm,
    ))
    styles.add(ParagraphStyle(
        name="meta", parent=styles["Normal"], fontName="Helvetica",
        fontSize=9, leading=10.5, alignment=TA_LEFT, spaceAfter=2.5*mm,
    ))
    styles.add(ParagraphStyle(
        name="day", parent=styles["Normal"], fontName="Helvetica-Bold",
        fontSize=11.5, leading=13.5, alignment=TA_CENTER,
    ))
    styles.add(ParagraphStyle(
        name="meal", parent=styles["Normal"], fontName="Helvetica",
        fontSize=11.2, leading=13.1, spaceAfter=1.5,
    ))
    styles.add(ParagraphStyle(
        name="section", parent=styles["Normal"], fontName="Helvetica-Bold",
        fontSize=10.8, leading=12.5, spaceBefore=2.5*mm, spaceAfter=1.5*mm,
    ))
    styles.add(ParagraphStyle(
        name="note", parent=styles["Normal"], fontName="Helvetica",
        fontSize=9.8, leading=11.4, spaceAfter=0.8,
    ))

    story = []
    days = data.get("days", {})
    order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday",
    ]

    for page_idx, group in enumerate([order[:4], order[4:]]):
        story.append(Paragraph(
            safe(data.get("title", "WEEKLY MEAL PLANNER")),
            styles["title2"],
        ))
        period = "monday to thursday" if page_idx == 0 else "friday to sunday"
        story.append(Paragraph(f"PAGE {page_idx + 1}/2 · {period}", styles["meta"]))

        usable_width = landscape(A4)[0] - 16*mm
        gap = 3*mm
        col_width = (usable_width - gap*(len(group)-1)) / len(group)
        cards = [build_card(day, days.get(day, {}), col_width, styles) for day in group]

        row, widths = [], []
        for index, card in enumerate(cards):
            row.append(card)
            widths.append(col_width)
            if index < len(cards)-1:
                row.append("")
                widths.append(gap)

        grid = Table([row], colWidths=widths)
        grid.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))

        # 4 mm spacing before and after the tables, as in the approved PDF.
        story.append(Spacer(1, 4*mm))
        story.append(grid)
        story.append(Spacer(1, 4*mm))

        if page_idx == 0:
            add_footer_sections(
                story, "ATTENTION POINTS",
                data.get("attention_page1", []), styles,
            )
        else:
            add_footer_sections(
                story, "PRE-WORKOUT OPTIONS",
                data.get("pre_workout", []), styles,
            )
            add_footer_sections(
                story, "POST-WORKOUT OPTIONS",
                data.get("post_workout", []), styles,
            )

        if page_idx == 0:
            story.append(PageBreak())

    doc.build(story)

if __name__ == "__main__":
    main()
