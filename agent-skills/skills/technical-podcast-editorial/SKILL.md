---
name: technical-podcast-editorial
description: Use when writing or revising a technical learning article that must work as a solo spoken episode, or when assessing an existing manuscript for natural delivery and understanding. Keep the article, speech and technical evidence aligned.
---
# Technical Podcast Editorial

## Purpose
Make one engineering principle understandable on first hearing, technically useful, and comfortable to speak. Preserve the expert's reasoning rather than merely expand prose or hit a word count.

## Use when
Prepare, revise, or ear-edit the site's written learning manuscripts; turn complex engineering content into a professional spoken explanation; review a short voice sample when the author provides one.

## Do not use when
The reader only needs a reference table, actual audio production, a generic SEO rewrite, or a new course outside the approved scope. Do not claim the author recorded or approved a script unless supported.

## Required inputs
The canonical article and its place in the curriculum, the intended learner and concrete outcome, existing technical evidence, and the intended recording boundary. Retain all current practice, source and URL requirements.

## Workflow
1. Identify the decision the listener must understand. State the principle early, then create a useful question or tension from a realistic case. No generic greetings, biography, or stock opening.
2. Draw one small mental scene. Introduce each new component when it first matters. Explain one choice, why it works, why a plausible alternative fails, and how to verify it. Use a worked example with an observable outcome.
3. Develop one clear arc. Return to the same case when adding complexity; use a second example only if it contributes a new distinction. Separate narration from lists, source citations, code and interactive exercises. Read explanations of essential visuals as prose; never require the listener to see the diagram.
4. Mentally read the narrative aloud. Vary sentence patterns and transitions, remove repeated "imagine", "suppose", "I would" and interchangeable conclusions when they add nothing. Replace long clusters of acronyms, units or conditions with short explanations and natural pauses. Keep meaning and precision.
5. Optionally run `python3 scripts/audit_podcast_manuscripts.py --output /tmp/ear-edit-signals.json` in the site repository to locate repeated transitions, overlong sentences and visual-only references. Treat the output as editing candidates, not a score or a substitute for the ear edit. Test the explanation without the source: can a learner name the principle, assign responsibilities, make the decision and identify failing evidence? Maintain a teach-back question and the technical exercise separately.
6. Record the exact narrative boundary and words, intended audience and reading estimate. Use the learning-resource publication skill for discoverability and release checks. If actual audio exists, compare a short recording for clarity, breathing, pronunciation and pace. A text review alone does not prove these.

## Decision rules
- Natural semi-formal English, approximately B2 language, not a cap on technical depth. Define unfamiliar terms; avoid ornamental jargon.
- Evidence before claims. Never invent a personal experience, source, model benchmark, physical test, customer project or approval.
- Aim for at least ten minutes for substantive episodes when the material supports it; typically 1,300–2,400 spoken words. Longer is valid only when each segment adds a useful distinction. Cut repeated reasoning instead of padding duration.
- Keep the principal idea understandable without reading a table, equation, URL or code. Explain the significance of a number, then retain exact figures in practice or visual material.
- If the author actually struggles with a passage, revise it. Do not optimize solely for a score, word count, or repeated template.

## Output format
One ready-to-read narrative, separate technical practice with evidence and scope, an accurate manifest entry, and a short review note identifying the strongest passage and any remaining spoken-delivery risk.

## Quality gates
Confirm sources and existing route, preserve practice and anchors, check the actual script with the ear-edit and teach-back, run applicable technical checks, keep the record of limitations. Do not publish until all repository checks and exact deployment verification pass.

## References
- [Editorial method](references/method.md)
- [Review template](references/templates.md)
- [Examples](references/examples.md)
