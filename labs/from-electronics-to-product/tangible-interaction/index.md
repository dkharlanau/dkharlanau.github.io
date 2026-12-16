---
layout: default
title: 'Tangible interaction: when a product does not need a screen'
description: Design and evaluate quiet physical feedback using a light, movement and manual controls instead
  of another screen notification.
permalink: /labs/from-electronics-to-product/tangible-interaction/
author: Dzmitryi Kharlanau
content_model: technical_guide
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of public technical references, original diagrams and proposed exercises.
  No physical implementation, measurements, test outcomes or production validation are claimed.
search_intent: How to design a screenless ambient physical interface with clear device states
career_impact: mapped
career_skills:
- ai-evaluation
- delivery-testing
tags:
- physical-product-engineering
- ambient-interface
- tangible-interaction
- interaction-design
- embedded-systems
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: Map intent to distinguishable physical cues and test interruption and misinterpretation.
related:
- /labs/from-electronics-to-product/
- /labs/from-electronics-to-product/cmf-design/
- /labs/from-electronics-to-product/kinetic-design/
- /labs/from-electronics-to-product/industrial-design/
source_links:
- title: Ishii and Ullmer — Tangible Bits, MIT Media Lab
  url: https://www.media.mit.edu/publications/tangible-bits-towards-seamless-interfaces-between-people-bits-and-atoms-2/
- title: W3C — Understanding Use of Color
  url: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color
- title: Google AI Edge — Pose Landmarker
  url: https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--tangible-interaction.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "CMF design: the material is part of the interface"
    url: "/labs/from-electronics-to-product/cmf-design/"
  - type: "related_topic"
    title: "Kinetic design: when motion carries information"
    url: "/labs/from-electronics-to-product/kinetic-design/"
  - type: "related_topic"
    title: "Industrial design: a useful object before a beautiful object"
    url: "/labs/from-electronics-to-product/industrial-design/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Industrial Design series

# Tangible interaction: when a product does not need a screen

The problem with many desktop applications is that they compete for the same resource: my attention. A notification can interrupt a complex task even when the information itself would be useful. This is one reason I want to explore physical computing. A small object might convey a simple state at the edge of my attention, without opening another dashboard.

At MIT, Hiroshi Ishii and Brygg Ullmer described both graspable physical interfaces and ambient displays. In the context of Bloom, I find the distinction useful. Turning a tangible control is an intentional input; a subtle change of light is an ambient output. Neither requires a menu.

## Give states meaning before choosing actuators

I would define only a few states initially. Quiet means that the device has no cue to provide. Notice means that a sustained, high-confidence change has met our proposed decision rule. Paused means that the user has intentionally disabled monitoring and can recognize that condition immediately. When nobody is present or the reading is uncertain, the device should not present a posture cue; this must not be confused with detection working correctly.

<figure>
  <img src="/assets/img/from-electronics-to-product/ambient-states.webp" width="1200" height="760" loading="lazy" alt="Three proposed interface states drawn with the same pivoting beam: quiet and level with light off; notice tilted with a soft light; paused level with a distinct physical pause mark.">
  <figcaption>Original state sketches for a candidate mechanism. The pause mark would need a real visible or tactile control; the physical states have not been implemented or tested. <a href="/assets/img/from-electronics-to-product/ambient-states.webp">Open full-size image</a>.</figcaption>
</figure>

A fixed light can be enough for the first version. A tilted beam is an alternative, not an accessory that must be added. It introduces physical constraints: more space, moving parts and potential noise. The design earns that complexity only if the resulting cue is more understandable or less disruptive.

The pause function should be explicit and easy to operate. I would keep the proposed camera shutter separate from the software's pause state, and make the actual monitoring status observable. An unpowered or failed device should never falsely indicate that it is collecting usable observations. These are requirements for implementation, not claims about the concept.

## Do not make color the only language

A red/green light seems intuitive until we consider users who cannot easily distinguish those colors or different lighting environments. WCAG's use-of-color criterion is written for web content, not a hardware certification standard, but its underlying accessibility concern is useful here. A distinguishable shape, pattern or physical marking can support a color cue. The alternatives themselves still need testing with users.

I would avoid rapid flashing, loud alarms and complex sequences to communicate ordinary states. If users need a manual, a phone app or repeated explanation to interpret an everyday cue, the interface may be too complicated for this use case. More critical messages should not rely on an ambiguous ambient cue.

## Separate observation from decision

A pose-estimation application may return body landmarks. That is an observation with uncertainty, not a medical judgment. A local state machine defines what persistence, confidence, cooldown and manual override mean. Arduino or another actuator controller then renders the chosen state. This separation lets me replace an observation method without redesigning the physical housing or every feedback rule.

## A first example: test the interaction without a camera

Ask someone to trigger quiet, notice and pause manually while you perform a normal desk task. Do not tell the participant when the changes will occur. Compare a fixed light with the paper-beam version. Record cues noticed, incorrect interpretations, interruptions and whether the pause is discoverable. This is a small formative exercise, not a representative user study. For the next step, compare the observations against the fixed-light baseline. If the light performs just as well, I would postpone the motor.

**Next:** [Kinetic design](/labs/from-electronics-to-product/kinetic-design/) — giving a physical state controlled movement.

## References

- [Ishii and Ullmer — Tangible Bits, MIT Media Lab](https://www.media.mit.edu/publications/tangible-bits-towards-seamless-interfaces-between-people-bits-and-atoms-2/)
- [W3C — Understanding Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color)
- [Google AI Edge — Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)
