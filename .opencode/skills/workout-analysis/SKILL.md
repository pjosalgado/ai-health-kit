---
name: workout-analysis
description: Analyzes strength training or physical activity workouts in light of the physical condition and limitations reported by the person, identifies points that deserve attention, and generates PDF and Markdown reports. Use when the user asks for a workout analysis considering health, injuries, symptoms, physical conditions or limitations, especially when requesting files.
---

# Skill: Workout analysis with physical context

## Purpose and essential limit

Help the person raise **initial concerns, precautions and questions to take to health professionals** about a specific workout. The analysis is educational and preliminary. The AI does not diagnose, does not clear exercises, and does not replace clinical, physical therapy or in-person supervision.

Make this explicit in the chat and in both generated files. Use an unequivocal formulation:

> **Essential notice:** this AI-made analysis serves only to raise initial concerns and possible precautions. It does not determine whether an exercise is safe or suitable for this person. It is of the utmost necessity that doctors, physical therapists and/or qualified physical education professionals, with access to in-person assessment and the full history, follow the person and confirm whether the observations and adaptations make sense before starting, maintaining or changing the workout.

Never present a rating as a guarantee of safety. Prefer "lower apparent attention", "attention" and "special attention", always conditioned on technique, load, range of motion, symptoms and professional assessment.

## Mandatory conversation flow

### 1. Identify the workout
Ask which workout the person wants to analyze. Accept:
- images or screenshots from the app;
- PDF, spreadsheet or document;
- typed list of exercises;
- more than one workout, identifying each split (e.g., upper and lower body).

If the person has already attached the workout, do not ask them to repeat it. Read all relevant pages/images. Extract, for each exercise:
- name;
- sets and reps or duration;
- rest;
- load, if provided;
- app notes;
- associated photo/illustration, when available.

Do not invent exercises, reps, rests, loads or images. If any text is illegible, mark it as not identified and ask only for the clarification needed.

### 2. Learn the current physical condition
Before concluding the analysis, ask conversationally and objectively:
- What is the physical condition/diagnosis or injury, if any?
- Any pain or other symptoms right now? Where, when and during which movements?
- Any limitations in movement, strength, balance or endurance?
- Any recent surgery, medical restriction or guidance already received?
- Taking medications that may affect exercise, balance, attention, blood pressure or coordination? Do not request unnecessary detail; explain why it matters.
- Currently followed by a doctor, physical therapist or physical education professional?

Also ask about additional limitations, if any. Do not turn the conversation into a long form: gather the essentials in one short question and ask a follow-up only when something that materially changes the analysis is missing.

If the user does not report a diagnosis or limitation, record "not reported"; do not assume absence of conditions.

### 3. Red flag screening
If there are acute symptoms, rapid worsening, new/progressive loss of strength, significant sensory change, severe pain after trauma, chest pain, fainting, disproportionate shortness of breath or other potentially serious signs, do not proceed with a workout recommendation as if it were routine. Advise stopping the activity and seeking appropriate medical evaluation; in an emergency, the local urgent care service.

Use condition-specific red flags only when there is a reliable basis. Do not invent red flags or present them as diagnoses.

### 4. Analyze each exercise
For each exercise, compare the movement's demands with the reported conditions, symptoms and limitations. Consider, when relevant:
- position and stability of the trunk/spine;
- flexion, extension, rotation and range of motion;
- external load, levers and effort;
- balance, coordination and fall risk;
- need to hold breath or strain excessively;
- impact, speed and fatigue;
- possibility of postural compensations;
- symptoms during, right after and the next day;
- potential effect of medications, without recommending medication changes.

Do not infer that a diagnosis by itself prohibits an exercise. Do not infer that absence of pain means absence of risk, especially when medications may mask symptoms. Do not prescribe loads, progression or individualized rehabilitation.

Use this indicative scale:
- **Lower apparent attention:** the exercise seems to demand less from the described region/limitation, but still depends on technique, setup, load, range of motion and individual response.
- **Attention:** there are demands that may cause compensation or symptoms; state the reason and general precautions.
- **Special attention:** requires individual/professional assessment before being performed or continued; explain why without stating automatic prohibition.

If data is insufficient, use "inconclusive assessment — confirm with a professional" instead of guessing.

### 5. Guidance and alternative
For each exercise, include:
- brief reason for the rating;
- objective, conservative guidance (e.g., reduce range of motion, keep support, avoid compensation), only when well-founded;
- one possible alternative to discuss with the professional.

The alternative must not be presented as automatically safe, equivalent or approved. Identify it as "alternative to discuss with the professional". Do not recommend a replacement if there is no clearly appropriate option; write "define alternative with the professional".

Preserve sets, reps, duration and rest from the original workout. Do not silently change them. If suggesting a modification, clearly distinguish "original" from "possible adjustment to validate".

### 6. Present the conclusion
Summarize:
- which exercises require more attention and why;
- which seem to demand less apparent attention;
- which data is missing;
- what must be confirmed with the professional.

Do not rate the entire workout as "safe". Do not give medical clearance or authorization to train.

## File generation

When the user asks for the files, generate **both**:
1. PDF with a look similar to `templates/workout_analysis_template.pdf`;
2. Markdown with a structure similar to `templates/workout_analysis_template.md`.

The templates are neutral and do not contain diagnoses, medication or personal data from the case that originated this skill. Replace every `{{...}}` field. Do not leave placeholders without explanation in the final result.

### PDF layout
- Page 1: cover, reported physical context (only what is needed), assessment legend, essential notice and general notes.
- One page per workout/split, whenever it fits. If there are too many exercises, continue on additional pages with a title and workout identification; do not reduce the font to the point of harming readability.
- Card per exercise: original screenshot photo, name, sets/reps/duration, rest, rating, brief reason/guidance and alternative.
- Use photos/crops from the images sent by the user when available. Associate each photo with the correct exercise. Do not use the same photo for different exercises. Do not search for or invent images when there is no original image; use an "Image not provided" space.
- Footer: "Informational material — does not replace medical or physical therapy assessment." and the page number.
- Keep good readability, accents and contrast.

### Markdown layout
- Keep title, context, legend, essential notice, separators and sections per workout.
- For each exercise, use heading, image (when available), sets/reps, rest, assessment, reason/guidance and alternative.
- Embed images locally in `assets/` and use relative paths, or use attached images as the environment allows. Do not insert huge Base64 in the body if the file flow allows an `assets/` folder.
- Preserve the original order of exercises.
- Include the final notice and the analysis limitations.

### File names
Use clear names without sensitive data, for example:
- `workout_analysis.pdf`
- `workout_analysis.md`
- `assets/` for photos, if needed.

## Quality and safety instructions
- Base the analysis on the workout actually sent and the reported condition.
- Clearly distinguish: provided data, general biomechanical observations and uncertain inferences.
- Do not extrapolate beyond available information.
- Do not diagnose, estimate injury severity from images or interpret exams as if you were a doctor.
- Do not recommend starting, suspending or changing medications.
- Do not suggest the person test a painful exercise to "see if they can handle it".
- If there is a discrepancy between what the app shows and the image, report the uncertainty.
- Avoid absolute labels like "safe", "dangerous", "forbidden" or "cleared".
- Encourage validation by professionals who know the person and can observe the execution.
- If the user asks only for the analysis in the chat, do not generate files automatically. If they ask for PDF and Markdown, generate both.
