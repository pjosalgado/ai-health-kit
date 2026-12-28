# AI Health Kit

A toolkit of AI agents and skills for OpenCode focused on personal health workflows.

## Skills

| Skill | Purpose |
|--------|---------|
| `workout-analysis` | Analyzes workouts in light of the reported physical condition and limitations; generates PDF and Markdown reports. |
| `meal-plan-builder` | Builds weekly meal plans and shopping lists from nutritional documents, preserving preferences, restrictions and portions. |

Both skills are educational: they do not diagnose and do not replace medical, nutritional or physical therapy professionals. Their safety disclaimers must be preserved — see `AGENTS.md`.

## Structure

```text
.
├── AGENTS.md                 # AI instructions (wired via opencode.json)
├── opencode.json             # OpenCode config
├── LICENSE
└── .opencode/
    ├── agents/               # Custom agents (auto-discovered)
    └── skills/               # Skills (auto-discovered)
```

- Agents: `.opencode/agents/<name>.md` — the Markdown body becomes the system prompt.
- Skills: `.opencode/skills/<id>/SKILL.md` — kebab-case ID, max 3 words, aligned with the directory name.

Both are discovered automatically; no registration in `opencode.json` is needed.

## Extending

New agent:

```md
---
description: What the agent does
mode: subagent
---

System prompt here.
```

New skill: create `.opencode/skills/<id>/SKILL.md` with `name` and `description` frontmatter. The `description` is required for the model to discover the skill. Keep supporting files (`templates/`, `scripts/`, `references/`) beside the `SKILL.md`.

## Quick Start

1. Clone this repository into your project (or open it directly)
2. Run your agent — it will ask whether you want to:
   - Customize an agent/skill in this repository
   - Analyze a workout or build a meal plan using the skills
