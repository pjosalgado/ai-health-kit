# Recommended data structure

Use this internal structure when composing reports. Values must come from the attached workout or explicit answers; do not invent missing fields.

```yaml
report:
  title: "Workout analysis guide"
  date: "{{DATE}}"
  physical_context: "{{REPORTED_CONDITION}}"
  symptoms_and_limitations: "{{SYMPTOMS_AND_LIMITATIONS}}"
  medications_relevant_to_activity: "{{RELEVANT_MEDICATIONS_OR_NOT_REPORTED}}"
  professional_follow_up: "{{FOLLOW_UP_OR_NOT_REPORTED}}"
  general_alerts: "{{ALERTS_AND_GAPS}}"
  workouts:
    - name: "{{WORKOUT_NAME}}"
      exercises:
        - name: "{{NAME}}"
          image: "assets/{{IMAGE_OR_NULL}}"
          sets_reps_duration: "{{ORIGINAL}}"
          rest: "{{ORIGINAL_OR_NOT_REPORTED}}"
          risk_level: "lower_apparent_attention | attention | special_attention | inconclusive"
          rationale: "{{BRIEF_REASON}}"
          guidance: "{{BRIEF_GUIDANCE}}"
          alternative_to_discuss: "{{ALTERNATIVE_OR_DEFINE_WITH_PROFESSIONAL}}"
  summary:
    higher_attention: "{{LIST}}"
    lower_apparent_attention: "{{LIST}}"
    unknowns: "{{GAPS}}"
    professional_validation: "{{WHAT_TO_CONFIRM}}"
```
