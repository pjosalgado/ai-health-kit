# CRITICAL: Read this file FIRST before doing anything else

## Rules

1. Don't assume. Don't hide confusion. Surface tradeoffs.
2. Minimum code that solves the problem. Nothing speculative.
3. Touch only what you must. Clean up only your own mess.
4. Define success criteria. Loop until verified.

## First Step

Before doing anything, ask the user:

"What would you like to do?
1. Customize an agent or skill in this repository
2. Analyze a workout or build a meal plan using the skills from this repository

If option 2, share the workout images or the nutritional documents, or provide their path."

If option 1: proceed with the customization task.
If option 2: load the matching skill (`workout-analysis` or `meal-plan-builder`) with the `skill` tool and follow its workflow.

## Health safety

- Never remove or weaken the safety content of `workout-analysis`: the essential notice, the red-flag screening, the no-diagnosis rules and the rating scale.
- Never remove or weaken the `meal-plan-builder` rules that prevent inventing portions, quantities, equivalences or nutritional values.
- The skills' outputs are educational and preliminary; always keep the professional-validation guidance.

## Repository layout

- `.opencode/agents/` — custom agents (Markdown, auto-discovered)
- `.opencode/skills/` — skills (`<id>/SKILL.md`, auto-discovered)
- `opencode.json` — config; wires this file as `instructions`
