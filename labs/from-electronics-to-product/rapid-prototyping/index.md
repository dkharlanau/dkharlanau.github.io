---
layout: default
title: 'Rapid prototyping: build the question, not the final device'
description: Plan deliberately small cardboard, CAD and 3D-print experiments for ergonomics, fit, optical behavior
  and assembly.
permalink: /labs/from-electronics-to-product/rapid-prototyping/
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
search_intent: How to prototype an Arduino enclosure with cardboard CAD and 3D printed fit tests
career_impact: mapped
career_skills:
- delivery-lifecycle
- delivery-testing
tags:
- physical-product-engineering
- rapid-prototyping
- cardboard
- 3d-printing
- cad
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: Choose a prototype matched to one uncertainty and design a simple clearance coupon with explicit acceptance
  criteria.
related:
- /labs/from-electronics-to-product/
- /labs/from-electronics-to-product/industrial-design/
- /labs/from-electronics-to-product/cmf-design/
- /labs/from-electronics-to-product/design-for-manufacture/
source_links:
- title: Prusa Knowledge Base — Modeling with 3D printing in mind
  url: https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135
- title: Design Council — The Double Diamond
  url: https://www.designcouncil.org.uk/resources/the-double-diamond/
- title: Autodesk Fusion — Parameters in Fusion
  url: https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MODIFY-PARAMETERS.htm
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--rapid-prototyping.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Industrial design: a useful object before a beautiful object"
    url: "/labs/from-electronics-to-product/industrial-design/"
  - type: "related_topic"
    title: "CMF design: the material is part of the interface"
    url: "/labs/from-electronics-to-product/cmf-design/"
  - type: "related_topic"
    title: "Design for manufacture: can the next person build it?"
    url: "/labs/from-electronics-to-product/design-for-manufacture/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Industrial Design series

# Rapid prototyping: build the question, not the final device

As a beginner in physical prototyping, I would rather make three rough cardboard models than spend an evening refining a CAD surface before knowing where the camera should be. A prototype is useful when it answers a specific question about the design problem. The closer it looks to a finished product, the easier it becomes to forget which questions it has not answered.

In the context of Bloom, its sensing, light, form and mechanism can be investigated independently. I do not need a pose-estimation model to see whether a paper mock-up occupies too much space. Nor do I need a complete enclosure to discover if a mounting hole has the wrong clearance.

## Four prototype steps, each with a different question

A paper silhouette or folded cardboard enclosure tests shape, position and sightlines. A functional breadboard tests circuitry and firmware with the enclosure absent. A mechanical coupon tests one feature, such as a screw mount or sliding joint. An integrated prototype combines those decisions and reveals interactions, such as a cable interfering with a mechanism or a bright point becoming visible through a gap.

<figure>
  <img src="/assets/img/from-electronics-to-product/cardboard-prototype.webp" width="1440" height="737" loading="lazy" alt="Proposed cardboard desktop housing with an open side panel, visible board and separate camera and light assemblies.">
  <figcaption>AI-generated cardboard build concept, not a photograph of a completed prototype or a wiring diagram. The removable panel shows the intent to change components easily. <a href="/assets/img/from-electronics-to-product/cardboard-prototype.webp">Open full-size image</a>.</figcaption>
</figure>

For low-cost mock-ups, I would get a metal ruler, cardboard or foam board, paper tape, a pencil and a cutting mat. Work unpowered while measuring or cutting; never cut near live electronics. Material samples and a separate low-voltage light let us investigate the optical direction without committing to electrical integration. Do not treat cardboard as an enclosure for warm electronics or for unattended operation.

## A printer is not a guarantee of fit

Even though the CAD dimensions are exact, the result of additive manufacturing depends on the printer, material, orientation, settings and geometry of the part. This is especially relevant to two parts that must slide into each other. The Prusa modeling guide explains why fit needs testing rather than relying on a universal clearance.

<figure>
  <img src="/assets/img/from-electronics-to-product/fit-coupon.webp" width="1200" height="760" loading="lazy" alt="Three hypothetical slot widths, 10.2, 10.4 and 10.6 mm, tested with the same 10.0 mm nominal tab to compare total clearance.">
  <figcaption>Original illustrated coupon plan. The proposed total clearance values of 0.2, 0.4 and 0.6 mm are experimental inputs, not universal recommendations. Gaps are exaggerated for readability. <a href="/assets/img/from-electronics-to-product/fit-coupon.webp">Open full-size image</a>.</figcaption>
</figure>

This fit-test example compares three proposed total clearances of 0.2, 0.4 and 0.6 mm for a nominal 10 mm tab. Make the tab and slots with the same printer, material, settings and intended orientation for a fair first comparison. Measure what actually came out, noting whether each candidate inserts freely, sticks or has excessive play. If the part needs repeatable removal, test several cycles. If the orientation or material changes, repeat the relevant test. A snug fit once does not guarantee long-term reliability.

## Record a test before building a revision

I would write one short entry per experiment: question, version, component dimensions, build method, acceptance condition, actual observation and decision. A simple fit experiment might have the acceptance condition that the tab inserts and removes by hand without binding or visible damage. The observation must be recorded after the test, not invented at design time.

When the early evidence is consistent, build an integrated prototype with a removable cover and measure what changes. If the camera sees too little from the intended position, return to the form experiment instead of redesigning everything. If the light looks too bright, return to the surface test. This keeps the cost of learning small.

**Next:** [Design for manufacture and assembly](/labs/from-electronics-to-product/design-for-manufacture/) — turn a successful prototype into a repeatable construction.

## References

- [Prusa Knowledge Base — Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)
- [Design Council — The Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/)
- [Autodesk Fusion — Parameters in Fusion](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MODIFY-PARAMETERS.htm)
