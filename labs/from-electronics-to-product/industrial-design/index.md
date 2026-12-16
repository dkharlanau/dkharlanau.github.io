---
layout: default
title: 'Industrial design: a useful object before a beautiful object'
description: Learn how function, context, proportions and product semantics turn an electronics prototype into
  an object people can understand and use.
permalink: /labs/from-electronics-to-product/industrial-design/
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
search_intent: How to design the physical form and interaction of an electronics product
career_impact: mapped
career_skills:
- lead-decision
- delivery-lifecycle
tags:
- physical-product-engineering
- industrial-design
- ergonomics
- product-design
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: Compare three enclosure concepts against a real usage scenario before choosing a form.
related:
- /labs/from-electronics-to-product/
- /labs/from-electronics-to-product/cmf-design/
- /labs/from-electronics-to-product/tangible-interaction/
- /labs/from-electronics-to-product/rapid-prototyping/
source_links:
- title: IDSA — What Is Industrial Design?
  url: https://www.idsa.org/about-idsa/advocacy/what-industrial-design/
- title: Design Council — The Double Diamond
  url: https://www.designcouncil.org.uk/resources/the-double-diamond/
- title: Vitsœ — The power of good design
  url: https://www.vitsoe.com/us/about/good-design
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--industrial-design.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "CMF design: the material is part of the interface"
    url: "/labs/from-electronics-to-product/cmf-design/"
  - type: "related_topic"
    title: "Tangible interaction: when a product does not need a screen"
    url: "/labs/from-electronics-to-product/tangible-interaction/"
  - type: "related_topic"
    title: "Rapid prototyping: build the question, not the final device"
    url: "/labs/from-electronics-to-product/rapid-prototyping/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Industrial Design series

# Industrial design: a useful object before a beautiful object

A circuit board can work perfectly and still be a poor product. This distinction interests me because it is familiar from enterprise architecture: a technically correct solution may be unsuitable for the process in which it is used. In a physical product, the equivalent constraints are very concrete. The device occupies space, casts light, makes noise, can fall over and may be difficult to open.

I am exploring industrial design through a small desktop companion called Bloom. Its proposed purpose is to provide gentle feedback when a person's seated position changes for a sustained period. It is a concept, not a built or clinically validated device. I want to establish a method that could also apply to a desk timer, an air-quality monitor or a small industrial status indicator.

## First, define the object in its environment

Before drawing a housing, I would place three paper shapes next to a monitor and look at them from the position where I actually work. A desktop product must compete for space with a keyboard, cup, microphone and cables. A camera needs a useful view. A light must be visible without illuminating the user's face during a call.

The Design Council's Double Diamond offers a useful separation between investigating the problem and exploring solutions. For Bloom, I would investigate the working environment first, then compare different designs for the same need instead of immediately refining the first attractive sketch.

<figure>
  <img src="/assets/img/from-electronics-to-product/form-function.webp" width="1200" height="760" loading="lazy" alt="Three side-view concepts: a tall tower, a low wedge and a raised camera module; arrows show approximate sightlines.">
  <figcaption>Original concept sketches, not dimensioned CAD. The forms trade camera height, stability and the ability to reposition components. <a href="/assets/img/from-electronics-to-product/form-function.webp">Open full-size image</a>.</figcaption>
</figure>

A tall tower makes it easier to raise the sensor, but its mass distribution and base matter. A low wedge can keep the device stable, yet the camera may be too low or blocked. An independently adjustable sensor creates flexibility at the cost of an extra mechanical joint. The best alternative depends on the measurement position, not on which sketch looks most futuristic.

## Five practical principles

- **Form follows a task.** Each visible feature should support sensing, feedback, handling, protection or maintenance. A slot without a function is decoration.
- **Visual hierarchy.** The most important action should be the easiest to discover. On Bloom, a physical pause control should be distinguishable from the camera opening and from decorative surfaces.
- **Proportion and stability.** Start with the size of the real components. Then decide how much volume is required for cables, air circulation and attachment points. Avoid assuming the outer shape can be changed independently of the inside.
- **Affordance and feedback.** A ridged control may suggest turning; a recessed button may protect against accidental activation. Test whether someone understands what the control does and can tell whether it worked. Do not rely on appearance alone.
- **Restraint.** A minimal design is not an object with all its useful controls removed. I prefer an explicit privacy control to a seamless housing that hides whether the camera is active.

Dieter Rams's approach to usefulness, clarity and care for detail is a useful reference. I interpret it as a reminder to remove unnecessary decisions for the user, rather than copying the appearance of a famous product.

## A small studio experiment: three steps

Start with three non-electronic paper mock-ups with an identical footprint limit. For example, give the same hypothetical 100 × 100 mm desk space to each form. Mark the imaginary camera, power connection and light outlet. Put each beside the screen and move the keyboard, chair and coffee cup as you normally would. Record which positions block the camera, which controls are reachable, and which shape tips easily when lightly touched.

Change one condition: an external display is added on the other side of the desk. Does the original winner still work? This is a cheap way to reveal whether the design depends on a specific room layout.

As the next step, choose one form, document two rejected alternatives and keep the evidence behind that choice. I would keep photos and measurements with the project rather than treating a polished rendering as evidence of usability.

**Next:** [Color, materials and finish](/labs/from-electronics-to-product/cmf-design/) — how a surface becomes part of the interface.

## References

- [IDSA — What Is Industrial Design?](https://www.idsa.org/about-idsa/advocacy/what-industrial-design/)
- [Design Council — The Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/)
- [Vitsœ — The power of good design](https://www.vitsoe.com/us/about/good-design)
