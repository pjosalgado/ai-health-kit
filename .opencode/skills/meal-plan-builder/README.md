# Meal Plan Builder

Skill updated to reproduce the formats approved by the user.

## Structure
- `SKILL.md`: consultation, assembly, validation and export rules.
- `templates/weekly_menu.md`: Markdown menu template.
- `templates/shopping_list.md`: simple shopping list template.
- `templates/planner_data.json`: example/schema of data for the PDF.
- `templates/meal_profile.json`: reusable preferences profile.
- `scripts/generate_planner_pdf.py`: generates a two-page A4 black and white planner using ReportLab.

## Generate the PDF
Install `reportlab` and run:
```bash
python scripts/generate_planner_pdf.py data.json planner.pdf
```
The input JSON must follow the structure exemplified in `templates/planner_data.json`.

## Defined formats
1. Complete menu in Markdown.
2. Printable A4 planner, two pages, black and white.
3. Simple shopping list in Markdown, grouped by type.

## PDF visual standard
The script generates the planner in A4 landscape, two pages, black and white, with 17 pt title, 9 pt metadata, 11.5 pt day headers, 11.2 pt meal text, 10.8 pt section headings and 9.8 pt notes. It keeps 4 mm spacing before and after the cards/tables.
