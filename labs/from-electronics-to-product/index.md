---
layout: default
content_model: landing_page
title: "From Electronics to Product"
description: "A practical design lab for building useful physical devices with Arduino, ESP32, sensors, kinetic interfaces, 3D-printed enclosures and local AI."
permalink: /labs/from-electronics-to-product/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
last_modified_at: 2026-12-16
review_method: "Agent editorial review of the proposed learning programme, public technical references and evidence boundaries. No hardware construction, model accuracy or user outcomes are claimed."
search_intent: "How to turn an Arduino or ESP32 electronics prototype into a useful physical product"
hide_global_cta: true
career_impact: mapped
career_skills:
  - ai-evaluation
  - delivery-lifecycle
  - delivery-testing
tags:
  - electronics
  - embedded-systems
  - industrial-design
  - edge-ai
  - product-engineering
related:
  - /labs/
  - /labs/industrial-ai/
  - /labs/ai-ready/evals-reliability/
  - /labs/from-electronics-to-product/design-foundations/
source_links:
  - title: "Google AI Edge — Pose Landmarker"
    url: https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker
  - title: "Espressif — Arduino ESP32 GPIO API"
    url: https://docs.espressif.com/projects/arduino-esp32/en/latest/api/gpio.html
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product.json"
semantic_links:
  - type: "related_topic"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "AI Ready — Evals and Reliability"
    url: "/labs/ai-ready/evals-reliability/"
  - type: "related_topic"
    title: "Design fundamentals: learning to see a physical product"
    url: "/labs/from-electronics-to-product/design-foundations/"
# ai-discovery-managed:end
---
# From Electronics to Product

*Building useful physical devices, from cardboard to embedded intelligence.*

A blinking LED is a good first electronics experiment. But when does a circuit become a product? I want to explore the decisions between those two points: what a sensor can actually tell us, how a physical object should respond, and whether someone would want to keep using it after the novelty wears off.

As an enterprise architect learning electronics, I find the physical constraints particularly interesting. A misleading sensor reading, a noisy motor, a badly placed camera or an enclosure that cannot be repaired can undermine an otherwise good software design. This lab is a place to study those constraints through small, practical builds.

## Physical Product Design course

I want to turn this lab into a progressive studio course, not a collection of unrelated electronics tutorials. We will study physical products from first principles and apply each idea to the same small project. Start with pencil, paper and cardboard; introduce electronics, CAD and fabrication when they answer a concrete question.

**[Start Lesson 1 — Design fundamentals: learning to see a physical product](/labs/from-electronics-to-product/design-foundations/)**

The course roadmap below shows the release order. Only lessons with a link are available; the other topics are planned, not completed lessons. Each lesson will combine an explanation, a visual example, a home exercise and a tangible result for a design notebook.

1. **[Design Fundamentals](/labs/from-electronics-to-product/design-foundations/)** — analyze form, function, proportion and visual hierarchy; compare three cardboard silhouettes.
2. **Design Thinking & TRIZ** — observe a problem, define a requirement, resolve contradictions and explore alternatives; produce a design brief.
3. **Industrial Design** — shape a device around its environment and components; produce an annotated concept sketch.
4. **Human Factors** — study reach, visibility, comfort, privacy and understandable controls; run a simple usability walkthrough.
5. **CMF Design** — compare color, materials and finishes; create physical surface samples and a material decision.
6. **Physical Interaction** — communicate through light, sound, touch or motion without depending on a screen; test a cue with a manual prototype.
7. **Kinetic Design** — reason about pivots, linkages, leverage, friction and safe motion; build a cardboard mechanism.
8. **Parametric Design** — learn CAD dimensions, constraints, component clearances and iteration; model a small enclosure.
9. **Product Engineering** — connect electronics, firmware and sensing to the physical interface; build a minimal functional prototype and test its failures.
10. **Manufacturing** — evaluate 3D printing, assembly, tolerances, maintenance, cost and repeatability; document a manufacturable revision and its tests.

The final goal is a functional prototype supported by a design record. No professional certification or completed hardware is claimed. For additional foundation study, the [Open University Design course](https://www.open.edu/openlearn/science-maths-technology/design-innovation/design/content-section-0) offers free learning and a statement of participation; the [MIT Product Design and Development course](https://ocw.mit.edu/courses/15-783j-product-design-and-development-spring-2006/) is freely accessible without a certificate.

## The first project: Bloom

A small screenless desk companion that estimates sustained changes in a seated user's position and work rhythm. Rather than interrupting the user with another notification, it communicates through indirect light and, in a later prototype, a slow mechanical movement.

<figure>
  <img src="/assets/img/from-electronics-to-product/kinetic-concepts.webp" width="1440" height="720" loading="lazy" alt="Four proposed desk sensor designs: sliding plates, a circular iris, a balanced beam and a translucent folded shell.">
  <figcaption>AI-generated industrial design concepts: Horizon, Iris, Balance and Fold. These illustrate possible forms; none is a manufactured or tested device.</figcaption>
</figure>

I would start with one useful interaction: a gentle cue when a calibrated position changes for a sustained period. Ordinary movement should not trigger a warning. The device should also stop monitoring when nobody is present or when its camera is covered. It should not grade people as having medically good or bad posture.

### Prototype before the enclosure

<figure>
  <img src="/assets/img/from-electronics-to-product/cardboard-prototype.webp" width="1440" height="737" loading="lazy" alt="A proposed cardboard prototype with a removable side panel, separate USB camera, Arduino board and diffused light strip.">
  <figcaption>AI-generated build concept, not a photograph or wiring diagram. Removable cardboard panels allow camera placement and light diffusion to change before committing to a printed enclosure.</figcaption>
</figure>

The first architecture is deliberately modest: a USB camera connected to a personal computer, a local pose-estimation application, and an Arduino that receives simple state commands and drives a light. Google’s Pose Landmarker can estimate body landmarks from images or video; it does not establish safe posture, pain or clinical outcomes. An ultrasonic distance sensor may help detect presence, but a change in distance alone is not evidence of a posture change.

Before adding ESP32 connectivity, a servo or an embedded AI board, I would test three scenarios: ordinary movement, deliberately sustained changes and absence from the frame. Record missed cues, false cues and interruptions. A low-confidence observation should produce no posture cue. The proposed privacy boundary is local processing, no retained camera frames, and a visible physical camera shutter; those properties still need implementation and verification.

## Design is part of the interface

The design alternatives test a different question from the sensor: what should the user notice without looking away from their work?

- **Horizon:** two sliding surfaces reveal a warm light through a changing gap. Study guides, friction and a linkage.
- **Iris:** an aperture changes the visible amount of diffused light. Study a two-blade cardboard mechanism before attempting multiple linked blades.
- **Balance:** a lightweight beam on a pivot changes its orientation. Study one unambiguous state-to-angle mapping, mechanical limits and quiet movement.
- **Fold:** a translucent folded shell changes shape or light diffusion. Study material stiffness, repeated folding and attachment points.

Balance is my first mechanical candidate: it needs only one pivot and a lightweight moving part. Iris is attractive, but more blades introduce alignment and friction problems. A fixed light strip remains the baseline; moving parts have to demonstrate a benefit rather than simply look interesting.

## Engineering build sequence

The build sequence complements the design course with electronics and firmware practice. It is a proposed programme, not a completed set of tested lessons. Each stage ends with evidence that determines whether to continue.

1. **From a problem to a requirement.** Define the user, situation, useful action and a success criterion. Reject features that do not change the outcome.
2. **Electronics from first principles.** Understand voltage, current, resistance, power, GPIO, buttons and low-voltage circuits. Build and measure a small light circuit before connecting more components.
3. **Sensors and uncertainty.** Compare distance, motion, light and camera observations. Calibrate, collect examples and test false positives as well as missed detections.
4. **Embedded software.** Model states, timing, debouncing, serial messages and recovery. Make the simplest firmware respond deterministically before adding Wi-Fi.
5. **Tangible and ambient interaction.** Explore light, sound, touch and mechanical motion as interfaces. Compare a quiet cue with a conventional notification.
6. **Kinetic mechanisms.** Prototype pivots, linkages, sliding panels and folded shapes. Test travel, backlash, noise, clearances, load and safe behavior on loss of power.
7. **Industrial design and CMF.** Study proportions, color, materials and finish. Build several inexpensive cardboard models and compare camera placement, stability, visual comfort and access to controls.
8. **CAD and additive manufacturing.** Measure the actual components, model mounts and removable covers, allow for printing tolerances, then print a small fit-test before a full enclosure.
9. **Edge AI and connected devices.** Compare local computer vision with a simpler sensor baseline. Define confidence, latency, privacy and failure policies before selecting a processing board.
10. **From prototype to product.** Test repeatability, heat, power, assembly, repair, maintenance, cost and actual use. Record what failed and what the next revision changes.

All electrical and motion experiments begin with isolated low-voltage equipment. Keep moving parts lightweight, guard pinch points and verify power requirements before connecting actuators. A concept rendering is not a circuit diagram, fabrication drawing or safety assessment.

## A first design exercise

Imagine a device that correctly detects a sustained change in position, but the light is too bright during a video call. Three responses are possible: reduce brightness, change the direction of the light, or suppress the cue during calls. Which changes the physical design, which changes the software policy, and what evidence would show that the interruption has actually decreased?

Try a paper enclosure with a translucent strip at two different angles. Compare it from your seating position under different lighting conditions before choosing a diffuser or placing an order for 3D printing. This does not require AI or a working camera. It tests the interaction independently of the sensing system.

## Evidence and next steps

At launch, the programme and design concepts are documented; no physical Bloom unit or pose model has been validated. Future build notes should record circuit revisions, firmware, test conditions, observed failures, costs and enclosure measurements separately from proposals. Useful outcomes include fewer unwanted interruptions, a clear user-controlled privacy boundary and a device that is easy to assemble and repair. These are hypotheses to test, not claimed results.

- [From Sensor to Enterprise](/labs/industrial-ai/) follows physical observations into manufacturing and enterprise systems.
- [Evals and Reliability](/labs/ai-ready/evals-reliability/) provides a practical way to define model failure cases and evidence gates.
- [Decision Design](/ddd/) and [TRIZ](/triz/) offer reusable methods for comparing options and investigating contradictions.
- [All learning labs](/labs/) provides the wider learning map.

Technical starting points: [Google AI Edge Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker) for body-landmark estimates and [Espressif’s Arduino ESP32 GPIO documentation](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/gpio.html) for digital input and output. Both were consulted for this initial design outline on 16 December 2026.
