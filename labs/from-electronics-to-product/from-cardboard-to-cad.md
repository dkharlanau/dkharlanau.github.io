---
layout: default
title: "From Cardboard to CAD"
description: "Measure a tabletop enclosure from three references. Test board clearance, the cable plug and the tray path on paper before modelling the case."
permalink: "/labs/from-electronics-to-product/from-cardboard-to-cad/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review, example arithmetic checked offline and diagram inspected. No physical fit, CAD model, or printing result claimed."
search_intent: "how to measure an electronics enclosure and use a paper fit coupon before modelling in CAD"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/shape-is-part-of-the-interface/
  - /labs/from-electronics-to-product/make-motion-earn-its-place/
source_links:
  - title: "FreeCAD: Features and parametric modelling"
    url: https://www.freecad.org/features/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--from-cardboard-to-cad.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Shape Is Part of the Interface"
    url: "/labs/from-electronics-to-product/shape-is-part-of-the-interface/"
  - type: "related_topic"
    title: "Make Motion Earn Its Place"
    url: "/labs/from-electronics-to-product/make-motion-earn-its-place/"
# ai-discovery-managed:end
---
# From Cardboard to CAD

**From Electronics to Product · Module 03 · Lesson 09**

**Principle: model the space a part needs to move, not just the space it fills.** A board can fit inside an enclosure and still be impossible to install, plug in or remove. A small test piece will tell you more about those problems than a beautiful drawing of the whole case.

## The problem: the board fits, but the plug doesn't

The tabletop parking guide from [Lesson 07](/labs/from-electronics-to-product/shape-is-part-of-the-interface/) has a board, a removable panel and a cable. On the sketch, the board fits between the rails. The cable hole looks large enough. Then you put the case in its usual place near a wall. The plug can't travel far enough to come out straight. If you start pulling the tray while the cable is still attached, you may drag the connector sideways. The board outline didn't tell you any of that.

There are three spaces to check. The first is the part's footprint: the space it occupies from above. The second is the opening and the clear approach the plug needs. The third is the route the board or tray takes when it comes out. Different views answer different questions. The context matters here: the guide normally stays near the wall, so test it there rather than moving it to an empty desk for a better result. From above you can see if your plug hits the wall. From the side you can see if the opening is too high. Trace the movement before you add details.

## Pick three references and stick to them

A **datum** is a reference you measure from. On a paper enclosure, the left inside wall is a useful first reference. Measure sideways from it to the centre of the connector. The inside floor is your second reference. Measure up from it to the connector centre with the board resting on its planned supports. Use the front face of the enclosure as the third reference. Measure along the depth of the case from there. Repeat each measurement after lifting and replacing the board template. If the numbers change, check that you used the same edge and that the template did not move.

Don't mix inside and outside faces. The constraint is that the plug and tray must clear the case where it actually sits. A wall thickness that looks small on paper can shift the opening if you transfer a dimension from the wrong side. Draw the connector and its supports before you finish the wall. And trace your actual plug body if you have it. The metal tip may enter the socket while the wider part behind it cannot pass through the opening. Use an unplugged board and cable for any tracing, then put both aside before cutting.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-09-fit-paths.svg" width="480" height="390" loading="lazy" decoding="async" alt="Three top views of a paper enclosure show a 50 millimetre board between 52 millimetre rails, a plug needing 22 millimetres where only 16 are available, and a clear path for the tray to slide out.">
  <figcaption>The example board fits between the rails, but the plug is short of straight space by 6 millimetres. The tray needs its own path. Example dimensions only; not to scale.</figcaption>
</figure>

## Make the smallest part that answers the question

A **fit coupon** is a small test piece, not the whole enclosure. For this guide, use a strip of cardboard with a connector opening and two marks that line up with the inside floor and the left wall. Pass a paper copy of the plug through the slot. Push a second strip toward it to stand in for the desk wall. You can change the opening or move the whole guide without redoing the case.

You can carry the same measurements into computer-aided design, or CAD. In a parametric tool such as [FreeCAD](https://www.freecad.org/features/), the dimensions drive the drawing. Start with one flat sketch, set the wall outline and the opening width and height, and locate the opening centre from the same references you used on paper. Then add the wall thickness. Change one dimension and see whether the slot moves the way you intended. Leave the full housing and printing until you know the small part answers the question. A drawing that closes neatly is not a test of your board, cable or material.

## After listening: build one paper fit coupon

A pencil, ruler and scrap paper or cardboard are enough. The numbers below belong to the teaching example. They are neither a board specification nor a rule for every material.

1. **Draw the fit from above.** Mark a board width of 50 millimetres. Set the rails 52 millimetres apart so a centred board has one millimetre of clearance on each side. Now replace the paper board with a 51 millimetre version. It still fits on paper, but it leaves only half a millimetre per side. It no longer meets the planned margin.
2. **Mark the opening.** Use the left inside edge and the floor as references. Keep the plug's wider body on the template. Does it pass through without turning? If the body catches despite the tip fitting, change the opening before you redraw the board.
3. **Try the straight unplug path.** Mark 22 millimetres of required straight room outside the case for the sample plug and the motion of unplugging. Put a paper wall 16 millimetres away, then move it to 24. The first position is 6 millimetres short; the second has 2 millimetres to spare in this model. Check your own cable separately, including its exit direction and the space it needs without being forced into a sharp bend.
4. **Slide the tray out.** Keep the case and paper wall where they would sit. Move the tray along its intended path. Mark what hits first. The plug can clear its path while the tray still hits an edge in another direction. Note the blocked movement; don't just write “doesn't fit.”

**Speak it through:** The board fits with room to spare, but the guide has to sit next to a wall. What two paths do you check, and what would you change if only the plug path fails?

<details>
<summary>Check your explanation</summary>
<p>Check straight access to the plug and a separate path to remove the tray after unplugging. If only the plug fails, test moving the guide or putting the opening on a different face. Check the cable and the opening again before changing the board footprint.</p>
</details>

**Remember: sits, plugs, slides.** Verify all three before you commit to the full case.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a measured paper exercise and CAD workflow for board clearance, connector access and tray removal.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-09)
