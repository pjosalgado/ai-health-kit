# Skill package — Workout analysis

This package contains a skill for analyzing workouts based on the physical condition and limitations reported by the person, with PDF and Markdown report generation.

## Contents

- `SKILL.md`: operational instructions for the skill.
- `templates/workout_analysis_template.pdf`: neutral PDF visual template, no personal data.
- `templates/workout_analysis_template.md`: neutral Markdown template, no personal data.

## How to use

1. Provide/install the skill folder in a compatible skills environment.
2. Start a conversation asking for a workout analysis.
3. The skill identifies the workout (or reads the attachment), asks about the current physical condition and relevant limitations, and performs the analysis exercise by exercise.
4. When the files are requested, the skill generates filled PDF and Markdown with the data from that analysis.

## Usage limit

The skill does not replace clinical, physical therapy or in-person assessment. The AI only raises preliminary concerns and precautions. It is of the utmost necessity that health professionals follow the person and validate whether the observations and adaptations make sense.

The templates are structural. They do not contain personal or clinical information from the case used as a style reference.
