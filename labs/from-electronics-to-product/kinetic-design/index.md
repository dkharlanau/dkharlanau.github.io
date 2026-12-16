---
layout: default
title: 'Kinetic design: when motion carries information'
description: Explore pivots, linkages, sliding motion, flexible folds and torque through quiet, mechanically
  simple desktop device concepts.
permalink: /labs/from-electronics-to-product/kinetic-design/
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
search_intent: How to design a simple kinetic mechanism for an interactive electronics product
career_impact: mapped
career_skills:
- lead-decision
- delivery-testing
tags:
- physical-product-engineering
- kinetic-design
- mechanisms
- prototyping
- physical-computing
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: Explain torque and motion constraints and select a hand-tested mechanism before adding an actuator.
related:
- /labs/from-electronics-to-product/
- /labs/from-electronics-to-product/tangible-interaction/
- /labs/from-electronics-to-product/parametric-generative-design/
- /labs/from-electronics-to-product/rapid-prototyping/
source_links:
- title: Carnegie Mellon University — Introduction to Mechanisms
  url: https://www.cs.cmu.edu/~rapidproto/mechanisms/index.html
- title: Ishii and Ullmer — Tangible Bits, MIT Media Lab
  url: https://www.media.mit.edu/publications/tangible-bits-towards-seamless-interfaces-between-people-bits-and-atoms-2/
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--kinetic-design.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Tangible interaction: when a product does not need a screen"
    url: "/labs/from-electronics-to-product/tangible-interaction/"
  - type: "related_topic"
    title: "Parametric and generative design: geometry with reasons"
    url: "/labs/from-electronics-to-product/parametric-generative-design/"
  - type: "related_topic"
    title: "Rapid prototyping: build the question, not the final device"
    url: "/labs/from-electronics-to-product/rapid-prototyping/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Industrial Design series

# Kinetic design: when motion carries information

I find moving objects interesting because the movement itself can be an interface. A small beam changing its angle, two surfaces revealing a gap or a translucent shell changing its shape can represent a change of state without a numerical display. I do not want to build a robot with eyes just because the kit contains a servo. I want a movement that has a purpose.

In the context of a quiet desk, the first Bloom design sketches include several ways to achieve this. A central question is how few mechanical constraints and moving parts we need to communicate one useful state.

## Four movement principles

The simplest is a **pivot**: a body rotates around a fixed axis, like a small balance beam. A **slider** moves along a guide, allowing two surfaces to reveal or hide an illuminated gap. A **linkage** connects rigid parts to transform one motion into another; additional joints give useful freedom in some designs but can also introduce play, friction and alignment problems. A **flexible fold** achieves motion through bending instead of a discrete hinge. It might simplify a mechanism but introduces questions about stiffness, repeated deformation and material fatigue.

<figure>
  <img src="/assets/img/from-electronics-to-product/kinetic-concepts.webp" width="1440" height="720" loading="lazy" alt="Four proposed forms: Horizon sliding panels, Iris circular aperture, Balance pivoting beam and Fold translucent shell.">
  <figcaption>AI-generated concept illustration from the Bloom design exploration. These are visual proposals, not tested mechanisms or engineering drawings. <a href="/assets/img/from-electronics-to-product/kinetic-concepts.webp">Open full-size image</a>.</figcaption>
</figure>

For my first experiment I would choose Balance: a very light paper beam on a central pivot. It has one degree of freedom in the intended planar motion. We can set a target angle and check whether the position is recognizable, before deciding how to produce motion electrically. An iris may look more intriguing, but the additional interacting blades make it a poor first mechanical experiment.

## Understand why the motor needs torque

A force applied at some distance from a pivot produces a turning effect. Its torque magnitude equals the force multiplied by the perpendicular distance from the pivot to the line of action of that force. If a perpendicular force of 0.5 N acts with a 0.04 m moment arm, the resulting torque is 0.02 N·m. This numerical example is illustrative, not a motor specification.

<figure>
  <img src="/assets/img/from-electronics-to-product/pivot-torque.webp" width="1200" height="760" loading="lazy" alt="A tilted beam on a pivot with a downward force near its right end. The horizontal perpendicular distance from the pivot to the line of action is the moment arm r.">
  <figcaption>Original static sketch of a torque contribution. Actual actuator torque also depends on mass distribution, friction, motion, linkage geometry and other loads. <a href="/assets/img/from-electronics-to-product/pivot-torque.webp">Open full-size image</a>.</figcaption>
</figure>

A balanced beam may reduce the gravitational torque compared with a heavy off-center beam. That does not remove the need to account for starting friction, acceleration and the maximum load. Servo stall torque is not a continuous operating recommendation. I would use the selected actuator's documentation, verify its power supply and electrical interface, and test its unloaded travel before adding a lightweight mechanism. The Arduino GPIO pin would only provide the appropriate control signal, not motor power.

## Design the limits before designing the motion

I would set a small angular range, include mechanical clearances, and consider the consequence of a jam or loss of power before connecting the actuator. Physical stops should prevent unsafe travel but not make the motor repeatedly push against them. Avoid exposed pinch points and sharp edges. Test by hand first; do not use fingers to obstruct a powered motor. The passive resting state should be predictable and should not falsely indicate a successful posture observation. Guards, safe loads and power behavior are part of validation, not things a sketch can prove.

A practical comparison is to film a paper beam at three representative angles from the working position. Can the angle be recognized in peripheral vision? Is a smaller angle sufficient? Does it introduce distraction? The first deliverable is a manual mechanism, a proposed movement envelope and a list of failures to check. Only then would I consider a servo.

**Next:** [Parametric and generative design](/labs/from-electronics-to-product/parametric-generative-design/) — making shape decisions explicit in CAD.

## References

- [Carnegie Mellon University — Introduction to Mechanisms](https://www.cs.cmu.edu/~rapidproto/mechanisms/index.html)
- [Ishii and Ullmer — Tangible Bits, MIT Media Lab](https://www.media.mit.edu/publications/tangible-bits-towards-seamless-interfaces-between-people-bits-and-atoms-2/)
