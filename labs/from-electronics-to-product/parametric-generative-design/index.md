---
layout: default
title: 'Parametric and generative design: geometry with reasons'
description: Distinguish parameter-driven CAD, procedural variation and engineering generative optimization,
  with enclosure fit and bracket examples.
permalink: /labs/from-electronics-to-product/parametric-generative-design/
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
search_intent: Difference between parametric design and generative design for physical products and CAD
career_impact: mapped
career_skills:
- lead-decision
- delivery-testing
tags:
- physical-product-engineering
- parametric-design
- generative-design
- cad
- design-optimization
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: Model a fit relationship and formulate an optimization study with preserve zones, obstacles, loads
  and measurable objectives.
related:
- /labs/from-electronics-to-product/
- /labs/from-electronics-to-product/kinetic-design/
- /labs/from-electronics-to-product/rapid-prototyping/
- /labs/from-electronics-to-product/design-for-manufacture/
source_links:
- title: Autodesk Fusion — Parameters in Fusion
  url: https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MODIFY-PARAMETERS.htm
- title: Autodesk Fusion — Preserve geometry
  url: https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-PRESERVE-GEOM.htm
- title: Autodesk Fusion — Design conditions
  url: https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-DESIGN-CONDITIONS.htm
- title: Autodesk Fusion — Specify objectives
  url: https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-SPECIFY-OBJECTIVES.htm
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--parametric-generative-design.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Kinetic design: when motion carries information"
    url: "/labs/from-electronics-to-product/kinetic-design/"
  - type: "related_topic"
    title: "Rapid prototyping: build the question, not the final device"
    url: "/labs/from-electronics-to-product/rapid-prototyping/"
  - type: "related_topic"
    title: "Design for manufacture: can the next person build it?"
    url: "/labs/from-electronics-to-product/design-for-manufacture/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Industrial Design series

# Parametric and generative design: geometry with reasons

One of my favorite ideas in software architecture is to separate a rule from the specific value used today. Physical modeling has a similar opportunity. If I draw an enclosure with a fixed width, a new board may force me to modify many sketches. If the enclosure width is derived from the dimensions of the board and other requirements, changing one value can update the dependent geometry.

That is the point at which CAD becomes more interesting than drawing an attractive box.

## Parametric design is explicit dependency management

Start with the actual dimensions of the selected board. Suppose an example board is 50 mm wide. A hypothetical clearance of 0.5 mm on each side gives an inner width of 51 mm; if each wall is 2 mm thick, the outside width becomes 55 mm. This arithmetic is a geometric example, not a recommendation for print clearance or wall thickness.

```
inner_width = board_width + 2 * side_clearance
outer_width = inner_width + 2 * wall_thickness
```

These values can be named parameters in a CAD system, with dimensions and features referring to them. The same idea can control the sensor opening, mounting holes and cover depth. Reasoning about the dependency is more important than the particular CAD command. Changing the board requires us to inspect standoffs, connector positions and assembly access as well as the nominal width.

<figure>
  <img src="/assets/img/from-electronics-to-product/parametric-generative.webp" width="1200" height="760" loading="lazy" alt="Left: board in an enclosure with clearances on both sides. Right: a hypothetical bracket design space with two required attachment pads, a keep-clear obstacle and an applied load.">
  <figcaption>Original sketches contrast a parameter-driven fit with the inputs of a generative engineering study. No optimization output or simulation result is shown. <a href="/assets/img/from-electronics-to-product/parametric-generative.webp">Open full-size image</a>.</figcaption>
</figure>

## There are several meanings of generative design

A **procedural form** comes from rules that can generate variations, for example repetitions of folded ribs with different spacing. This can be useful for exploring aesthetics or a light surface. An **engineering generative study** uses defined conditions and goals to create or compare candidate geometries. In Autodesk's workflow, required attachment regions, external loads, structural constraints and goals such as reducing mass or increasing stiffness are explicit inputs. Areas that must remain empty serve as design constraints. These workflows are not equivalent to an image model inventing a futuristic shape.

A generated organic-looking geometry is not automatically lightweight, stiff, safe or printable. The result depends on the inputs and assumptions. Even an attractive simulation result needs engineering review and, when appropriate, physical verification.

For Bloom I would not begin with mechanical topology optimization of the entire enclosure. The basic shell does not yet have a validated form or production method. A small sensor bracket is a better hypothetical study: define its mounting interfaces, preserve the cable opening, identify representative loads and compare candidates against a straightforward bracket. This creates a meaningful baseline from which to reason.

## A first CAD experiment

Model a simple plate with a rectangular opening, and set the opening width from two named parameters, board width and side clearance. Make two variants using synthetic board widths of 50 and 56 mm. Inspect whether the layout still allows mounting screws and connectors. A sketch may regenerate successfully while a screwdriver can no longer reach its screw.

Then draw three bracket concepts by hand. State which physical regions must remain, what may be removed, which direction the reference load acts and what cannot collide with the design. Do not call the sketches optimized. To compare shapes technically later, we would add material properties, credible loads, manufacturing constraints and a suitable analysis method.

The result of this exercise is a model whose dimensions have reasons, not a folder of unrelated versions. That is the transferable skill I want to develop.

**Next:** [Rapid prototyping](/labs/from-electronics-to-product/rapid-prototyping/) — test the geometry with real materials before committing to a finished enclosure.

## References

- [Autodesk Fusion — Parameters in Fusion](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MODIFY-PARAMETERS.htm)
- [Autodesk Fusion — Preserve geometry](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-PRESERVE-GEOM.htm)
- [Autodesk Fusion — Design conditions](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-DESIGN-CONDITIONS.htm)
- [Autodesk Fusion — Specify objectives](https://help.autodesk.com/cloudhelp/ENU/Fusion-GenerativeDesign/files/GD-SPECIFY-OBJECTIVES.htm)
