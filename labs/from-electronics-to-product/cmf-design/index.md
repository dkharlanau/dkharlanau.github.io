---
layout: default
title: 'CMF design: the material is part of the interface'
description: Compare color, material, surface finish and light diffusion using swatches and low-cost experiments
  before specifying a physical product.
permalink: /labs/from-electronics-to-product/cmf-design/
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
search_intent: How to choose color material finish and diffuser for a desktop electronics product
career_impact: mapped
career_skills:
- lead-decision
- delivery-testing
tags:
- physical-product-engineering
- cmf-design
- industrial-design
- materials
- light
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: Design a material swatch and optical comparison that separates appearance from light performance.
related:
- /labs/from-electronics-to-product/
- /labs/from-electronics-to-product/industrial-design/
- /labs/from-electronics-to-product/tangible-interaction/
- /labs/from-electronics-to-product/design-for-manufacture/
source_links:
- title: Public Design Atlas — Color, material and finish design
  url: https://www.designatlas.org/en/disciplines/industrial-design/cmf-design/
- title: Covestro — Shaping LED diffuser performance with polycarbonate materials
  url: https://www.covestro.com/media/1603/39d7594f1ec4532ce41656722eb421e7ba6cabc5fce2c218e168ec0ce6f482b4.pdf
- title: Vitsœ — The power of good design
  url: https://www.vitsoe.com/us/about/good-design
# ai-discovery-managed:start
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--cmf-design.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Industrial design: a useful object before a beautiful object"
    url: "/labs/from-electronics-to-product/industrial-design/"
  - type: "related_topic"
    title: "Tangible interaction: when a product does not need a screen"
    url: "/labs/from-electronics-to-product/tangible-interaction/"
  - type: "related_topic"
    title: "Design for manufacture: can the next person build it?"
    url: "/labs/from-electronics-to-product/design-for-manufacture/"
# ai-discovery-managed:end
---
[From Electronics to Product](/labs/from-electronics-to-product/) / Industrial Design series

# CMF design: the material is part of the interface

A small object can have the right shape and still feel out of place on a desk. An unpleasant reflection catches the eye; a glossy surface shows fingerprints; a very bright LED makes the object difficult to ignore. These are not firmware problems. They belong to the design of its physical surfaces.

CMF stands for color, material and finish. I would treat those as a single design decision with several different requirements. A matte surface, for example, is a finish, not a material. Plastic, wood and metal can all have matte or glossy finishes, with different results depending on their actual composition and processing.

## Choose the surface in its working context

There are three useful surfaces on the Bloom concept. The housing should be visually calm and protect the electronics. The optical window should distribute a light cue. The privacy control should be easy to identify and operate. These surfaces do not necessarily need the same material.

A dark matte enclosure may reduce distracting reflections, but color alone does not guarantee low reflectance or resistance to scratches. A translucent optical insert can scatter light; transmission and the visibility of individual LED points depend on the material, its thickness and the geometry around the source. A textured control can provide a physical distinction without adding a bright label.

<figure>
  <img src="/assets/img/from-electronics-to-product/surface-light.webp" width="1200" height="760" loading="lazy" alt="Two optical cross-sections: a directly visible LED and an LED beneath a diffusing panel with opaque side shields. Arrows illustrate representative ray directions.">
  <figcaption>Original qualitative section sketch. The diffuser changes the apparent light distribution; the side walls reduce direct views of the emitter. It is not an optical simulation. <a href="/assets/img/from-electronics-to-product/surface-light.webp">Open full-size image</a>.</figcaption>
</figure>

I would compare the direct and diffused designs at similar perceived visibility. A very opaque panel may remove the bright point but also make the cue too faint. Turning up the LED to compensate could increase power and heat. Moving the panel farther from the emitter might help distribution, but increases enclosure depth. These optical and mechanical constraints create a trade-off between light distribution, power and enclosure depth, not a cosmetic detail.

## Three candidate palettes

I would bring these alternatives to the desk as physical samples, rather than treating the names as final specifications:

- Warm off-white shell with an amber light and a charcoal control: a quiet object that may blend with furniture, but dirt might be more visible.
- Graphite shell with a neutral white diffuser: visually understated, with a risk that seams and scratches become prominent in some lighting.
- Natural-looking outer texture with a separate translucent insert: a warmer appearance, but the actual material and finish must survive cleaning and fit consistently.

For our first prototype, cardboard can represent the form and a translucent paper sample can help compare the direction of light. Paper is not a qualified production diffuser or a safe permanent enclosure around a source that produces heat. Use a separately rated, cool-running, low-voltage light for the optical demonstration; keep paper away from warm components. Select a production material only after checking its supplier's relevant properties and actual temperatures.

## Make a physical swatch book

Take three small color and texture samples. Place them under daylight and evening desk lighting. Hold a light source behind different optical samples at two distances; observe from the seated position and from the side. Keep the light source and room setup fixed when comparing samples. Record the light setting, any visible hot spots, reflections and how easily the surface can be cleaned.

My preferred deliverable would be a small CMF board with a material candidate, sample identifier, finish description and a reason for each choice. A screen rendering can communicate a direction, but it cannot tell us how a chosen material ages or how a cue looks in the actual room.

**Next:** [Tangible and ambient interaction](/labs/from-electronics-to-product/tangible-interaction/) — giving the material a visual and physical language.

## References

- [Public Design Atlas — Color, material and finish design](https://www.designatlas.org/en/disciplines/industrial-design/cmf-design/)
- [Covestro — Shaping LED diffuser performance with polycarbonate materials](https://www.covestro.com/media/1603/39d7594f1ec4532ce41656722eb421e7ba6cabc5fce2c218e168ec0ce6f482b4.pdf)
- [Vitsœ — The power of good design](https://www.vitsoe.com/us/about/good-design)
