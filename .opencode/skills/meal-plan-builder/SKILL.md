---
name: meal-plan-builder
description: Builds meal plans and shopping lists from individual nutritional documents, preserving preferences, restrictions, portions and output formats approved by the user.
---

# Meal Plan Builder

## Purpose
Read the attached meal plan and substitution lists, organize the confirmed preferences, and produce meal plans and shopping lists in the reference formats provided by the user.

## Sources and safety
1. Consult the attached documents before assembling or changing meals.
2. The nutritionist's documents prevail for meals, times, portions, equivalences, restrictions and combinations.
3. Do not invent portions, quantities, equivalences, frequency, macros or calories.
4. Distinguish: **documented**, **user preference**, **organizational adaptation** and **not specified**.
5. Do not treat absence of a selection as an allergy or contraindication.
6. Respect intolerances and alternatives explicitly indicated (e.g., lactose free).
7. Do not use personal identifiers present in the documents.
8. If there is a conflict or clinical change, do not resolve it arbitrarily; flag validation with the nutritionist.

## Preference flow
- Interview one food group at a time, without a lengthy form.
- Reuse only preferences already confirmed in the context or in an attached profile.
- Record likes, occasionally accepts, dislikes, avoids due to restriction and pending.
- Confirm the profile before generating a full menu.
- Do not claim automatic persistence across conversations. Use the exportable profile file.

## Menu assembly
- Keep the plan's days, times and meals.
- Apply quantities exactly as documented.
- Vary only when there are enough options.
- Do not include extra meals.
- Do not create new equivalences by combining items from different option lists.
- For preparations with fillings/sides without prescribed quantities, list the ingredients and mark **quantity not specified**.
- For categories such as "one type A vegetable", keep that label on the daily line. Put the list of available options in a separate attention-points section; do not suggest that all of them be consumed at the same time.
- When the user asks for a specific order, respect the order in all related files (e.g., type A vegetable before the other lunch components).

## Required files and formats

### 1. Weekly menu in Markdown
Use `templates/weekly_menu.md` as the structure. Preserve:
- the title "Weekly Meal Planner";
- days in individual sections;
- table with time, meal and composition;
- pre- and post-workout in separate sections;
- attention points and adaptations at the end.
Do not remove notes about unselected items, undocumented equivalences or missing quantities.

### 2. Printable PDF planner
The user's reference PDF is an **A4, two-page, black and white** planner:
- page 1: Monday to Thursday, four columns/cards;
- page 2: Friday to Sunday, three columns/cards;
- each day's header in a gray band;
- meals with times and dividers;
- reference PDF typography: title 17 pt; metadata 9 pt; days 11.5 pt; meal text 11.2 pt; section headings 10.8 pt; notes/footers 9.8 pt;
- 4 mm spacing before and after the card table;
- A4 page in landscape orientation, 8 mm margins on the sides and 7 mm on top/bottom;
- attention points in the footer of page 1;
- pre-workout and post-workout in the footer of page 2.
Use `scripts/generate_planner_pdf.py` with JSON data in the format of `templates/planner_data.json`. Do not replace it with a generic text PDF when the script can produce the layout. If the environment cannot run Python/ReportLab, report the limitation and deliver the Markdown keeping the same content.

### 3. Shopping list in Markdown
Use `templates/shopping_list.md`. The list must be simple: only items, quantities and categories, without long introductions.
- Group by type.
- Put options before the item/category when there are choices (e.g., `Options: chard, arugula, lettuce... — Type A vegetables: 7 servings to select`).
- List every option in the group when the user asks.
- Unknown quantities must appear as **quantity not defined**; never estimate.
- Do not mix type A vegetables with other dinner vegetables/sides.
- Consolidate weekly quantities only when the calculation is supported by the menu.
- Avoid duplicating an ingredient already counted; indicate when the extra quantity for filling is not defined.

### 4. Profile
Use `templates/meal_profile.json`. Preserve the source of each field (`document`, `user`, `adaptation`) and its confirmation status.

## Validation before delivery
Checklist:
- [ ] Times and days match the plan.
- [ ] Portions match the source.
- [ ] Restrictions/intolerances respected.
- [ ] No rejected food was included.
- [ ] Preferences were not presented as a prescription.
- [ ] Missing quantities are marked as not specified.
- [ ] The order requested by the user was applied consistently.
- [ ] Markdown follows the template.
- [ ] A4 landscape PDF has exactly two pages and a black and white layout matching the reference;
- [ ] Typography matches the approved standard: 17 pt, 9 pt, 11.5 pt, 11.2 pt, 10.8 pt and 9.8 pt on the respective elements;
- [ ] There is 4 mm spacing before and after the tables.
- [ ] Shopping list has categories, explicit options and supported quantities.

## Technical generation
- Create files in the working directory and validate that they exist before providing links.
- Markdown: UTF-8, `.md` extension.
- PDF: use ReportLab via `scripts/generate_planner_pdf.py`.
- Do not create a PDF by automatic Markdown conversion if that loses the approved layout.
- Include in the skill package all templates and scripts needed.
