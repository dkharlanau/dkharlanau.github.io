---
layout: default
title: "Design fundamentals: learning to see a physical product"
description: "Learn form, function, proportions, visual hierarchy and interaction through a hands-on cardboard design exercise for a screenless desk device."
permalink: /labs/from-electronics-to-product/design-foundations/
author: Dzmitryi Kharlanau
content_model: technical_guide
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
last_modified_at: 2026-12-16
review_method: "Agent editorial review against the Open University's design course, Design Council and Vitsœ. Original conceptual comparison and proposed home exercise; no physical tests or user outcomes are claimed."
search_intent: "Learn physical product design fundamentals: form, function, proportions and visual hierarchy with a cardboard prototype"
career_impact: mapped
career_skills:
  - lead-decision
  - delivery-lifecycle
tags:
  - physical-product-engineering
  - industrial-design
  - design-fundamentals
  - prototyping
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: "Analyze an everyday object, sketch three alternatives and choose a physical form based on observable trade-offs."
related:
  - /labs/from-electronics-to-product/
  - /labs/industrial-ai/
  - /labs/ai-ready/evals-reliability/
source_links:
  - title: "The Open University — Design thinking"
    url: https://www.open.edu/openlearn/science-maths-technology/design-innovation/design-thinking/content-section-overview
  - title: "Design Council — The Double Diamond"
    url: https://www.designcouncil.org.uk/resources/the-double-diamond/
  - title: "Vitsœ — The power of good design"
    url: https://www.vitsoe.com/us/about/good-design
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--design-foundations.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "AI Ready — Evals and Reliability"
    url: "/labs/ai-ready/evals-reliability/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Lesson 1

# Design fundamentals: learning to see a physical product

*Physical Product Design — Lesson 1 · 20–30 minutes with a paper exercise*

Take an ordinary desk lamp. The switch, the base, the angle of the shade and the route of the cable all influence the experience of using it. Changing the shape of the base can affect stability. Moving the switch can turn an easy action into an awkward one. A small change in the shade can remove glare without changing the electronics.

This is where industrial design becomes interesting to me: the shape is not a wrapper around the technical solution. It is part of the solution.

In this lesson, we will learn to look at objects as a designer would, before opening a CAD tool or buying a sensor. The result will be a small design brief, three sketches and a decision about which physical form to test next.

## Read a product in context: three layers

Pick a mouse, a remote control or a lamp from your desk. Look at it from your usual working position, then pick it up.

- **Function:** what task does this object make possible? Which parts enable it? A lamp provides light; its hinge changes where the light falls.
- **Form:** how are those parts arranged in three dimensions? Consider the overall silhouette, size, proportions and placement of controls.
- **Interaction:** what can a person understand and do without instructions? What signals that an action succeeded? A knob can suggest rotation, but its shape alone cannot tell the user which direction increases brightness.

These layers depend on one another. If a button is moved to the underside of a device, its electrical behavior may remain identical while its usability changes considerably. If a sensor needs an unobstructed view, a beautiful shell that covers its opening defeats the function.

The distinction matters when designing connected products. A circuit can pass its functional test and still make a poor object.

## Learn the visual vocabulary

The Open University's introductory design material covers composition, including proportion, symmetry, repetition and emphasis. These are not rules for making everything look the same; they are tools for controlling how a person reads an object.

**Proportion** is the relationship between dimensions. A tall narrow object and a low wide object can occupy similar desk areas, but look and behave differently. The center of mass and support area influence tipping; silhouette alone cannot establish stability. Decide which proportions make sense before adding detail.

**Visual hierarchy** means that some features attract attention before others. A large bright control becomes prominent; a tiny recessed control is less visually obvious. Give prominence to the action a person needs most, not necessarily to the largest component inside.

**Rhythm and repetition** can communicate a family of related features: evenly spaced slots may create a calm surface. But every slot also creates questions about dirt, light leakage or manufacturing. Repetition should not replace engineering judgment.

**Balance and negative space** concern the distribution of visual mass and empty areas. An asymmetric enclosure can feel balanced and work well if its base, internal weight and controls are considered. Leaving a quiet area around a control can make it easier to find.

**Affordances and signifiers** help us distinguish what an object actually allows from the clues that communicate it. A recessed surface may be pressable; a contrasting ring or label indicates where to press. Neither is useful if the person cannot operate the control or understand its result.

Dieter Rams's work, discussed by Vitsœ, is a useful reminder that clarity and restraint are connected to usefulness. My interpretation is not to copy a product's appearance, but to ask whether each detail earns its place.

## One need, three forms and their constraints

Consider Bloom, our proposed screenless desk companion. The initial design hypothesis is that a quiet visual cue could help a person notice a sustained change in their seated position without adding another screen. It is not a medical posture assessment.

The simplest version might have just a light and a pause control, with sensing added later. We can compare a tower, a low wedge and a suspended form without implementing the sensor.

<figure>
  <img src="/assets/img/from-electronics-to-product/design-foundations.webp" width="1440" height="800" loading="lazy" alt="Three desk device design sketches with the same functions: a tower with a high sensor, a wedge with a low sensor, and a raised disc with a supporting stem. Each has a proposed cue outlet and pause control.">
  <figcaption>Original teaching illustration, not dimensioned CAD. Three forms preserve the same basic functions while changing sensor height, cue direction, support and control placement. <a href="/assets/img/from-electronics-to-product/design-foundations.webp">View full-size illustration.</a></figcaption>
</figure>

- The tower offers a high sensor position but needs a sufficiently stable support and sensible cable routing.
- The wedge keeps the body low and provides a sloped surface for a control. A monitor stand or coffee cup could obstruct its sensor.
- A raised disc separates the sensing and interface area from the base. This may create space underneath, but the stem introduces another structural and assembly question.

None is automatically better. Suppose a user moves their keyboard or adds a second monitor. Which layout has fewer dependencies on the original desk arrangement? Suppose the light is distracting during a call. Would you lower its intensity, change its direction, or change the interaction policy? These are different design decisions.

The Design Council's Double Diamond separates investigation of the problem from exploration of solutions. Here, the cardboard models are a way to avoid committing to one form before understanding the desk environment.

## Studio exercise: five steps from sketch to model

You need paper, a pencil, a ruler, card or scrap packaging and tape. No electronics or 3D printer are needed.

1. Choose the place where the device would actually sit. Measure the available footprint and identify two things that might block its sensor or cue.
2. Write one sentence describing a useful outcome. For example: “I can notice a gentle cue while typing, and pause it without searching for a control.” This is a proposed requirement, not a validated user need.
3. Draw three silhouettes, each inside the same footprint limit. Mark a potential sensor opening, a cue outlet, a pause control and a cable exit. Keep the function constant.
4. Fold or tape three rough cardboard models. Mark the controls with paper. Use a colored paper strip to represent light rather than powering anything. Place each on the desk in the intended position.
5. From your chair, observe which mock-up makes the control easier to reach and the cue easier to see. Move a cup or notebook to a normal position and repeat. Note that the model does not prove real sensor coverage, brightness, mechanical stability or safety.

Keep an evidence sheet with four entries for each concept:

- Is the physical control visible and reachable?
- Is the proposed sensor position obstructed?
- Is the cue surface visible from the working position?
- What changes if the desk layout changes?

Use **yes / no / uncertain** and a brief observation instead of inventing numerical preference scores. If an important criterion is uncertain, write the smallest next test that would resolve it.

Choose one concept to develop, and write down why the other two were not selected. If none works, change the functional arrangement instead of polishing the silhouette. Save photographs or sketches, measurements and the decision in a design notebook.

## Before you move on

Ask yourself three questions.

- Could you explain why a technically functional circuit is not yet a usable product?
- Which design change would help a cue stay visible without increasing its brightness?
- If a taller enclosure looks better but blocks part of the monitor, what observation would change your preference?

A useful first design decision includes the need, alternatives, evidence and remaining uncertainty. The goal is not a beautiful rendering. It is a specific reason to build the next version.

**Next in the planned course:** Design Thinking & TRIZ — how to discover an actual problem, separate a requirement from a proposed solution, and generate alternatives. Return to the [course roadmap](/labs/from-electronics-to-product/#physical-product-design-course) as the next lessons are released.

The same decision structure applies outside hardware; compare [Decision Design](/ddd/) and [TRIZ](/triz/) for ways of making trade-offs explicit.

## References and further learning

- [The Open University — Design thinking](https://www.open.edu/openlearn/science-maths-technology/design-innovation/design-thinking/content-section-overview): introductory composition and design activities, with a free statement of participation after completion.
- [Design Council — The Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/): an approach to alternating exploration and focused decisions.
- [Vitsœ — The power of good design](https://www.vitsoe.com/us/about/good-design): Dieter Rams's principles and the relationship between usefulness, clarity and restraint.

The illustration and exercise are original examples for this course. Bloom remains a proposed concept; all physical and behavioral claims need validation.
