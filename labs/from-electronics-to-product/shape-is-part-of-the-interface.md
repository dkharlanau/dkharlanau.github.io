---
layout: default
title: "Shape Is Part of the Interface"
description: "Compare two paper enclosures for a tabletop parking guide. Check the sight line, reach and service clearance, then test glare and grip before choosing a finish."
permalink: /labs/from-electronics-to-product/shape-is-part-of-the-interface/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review; drawing geometry and image layout checked offline. No physical mock-up or participant result claimed."
search_intent: "how to test a product enclosure for sight lines and control access with a paper mock-up"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/a-cue-someone-can-understand/
  - /labs/from-electronics-to-product/when-a-reading-can-be-trusted/
source_links:
  - title: "OSHA: Workstation Lighting and Glare"
    url: https://www.osha.gov/etools/computer-workstations/workstation-environment
  - title: "FAA: Human Factors Criteria for Displays"
    url: https://hf.tc.faa.gov/publications/2007-human-factors-criteria-for-displays/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--shape-is-part-of-the-interface.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "A Cue Someone Can Understand"
    url: "/labs/from-electronics-to-product/a-cue-someone-can-understand/"
  - type: "related_topic"
    title: "When a Reading Can Be Trusted"
    url: "/labs/from-electronics-to-product/when-a-reading-can-be-trusted/"
# ai-discovery-managed:end
---
# Shape Is Part of the Interface

**From Electronics to Product · Module 03 · Lesson 07**

**Principle: design the shape around what people need to see, reach and remove.** A box can protect the electronics and still make the product harder to use. Before choosing a material or opening a drawing tool, try the shape with a piece of paper and the actions you expect someone to take.

## The problem: a good signal behind a bad edge

In Lesson 06, the parking guide used a clear message: pause, move the box or check the bay. The first comparison keeps the same cue and changes only the shape around it. Put the guide on a low desk and imagine checking it while standing a step away. On a sketch, a small front window looks tidy. With the guide below your eyes, the top edge of that window may hide the lower line of the message. The electronics works. The enclosure hides the answer.

That is a different problem from choosing a brighter light. Stand where the person actually looks from. Draw a line from their eye to the part of the message they need. If the edge of the case cuts across that line, more brightness will not move the edge. You can bring the cue closer to the front or tilt it up toward the person. If you move it to the top, check a second position too. The top of a low box can be easy to see while standing and hard to see from a chair across the desk.

## Give the box three jobs

For this tabletop guide, I'd test three actions in the same context: read the cue at a glance, touch a marked control if the design needs one, and take the board out later without pulling the cable sideways. The control is just a paper dot for now. It helps test whether a hand would cover the cue. It is not a request to wire up a switch.

The cable adds a constraint you won't see in a neat front view. The plug needs room to enter and leave in the right direction. If the back of the case sits close to a wall, a rear exit can make a compact object need a bigger footprint. A side exit might solve that and leave the sensor face alone, but now the plug may stick into the space where a hand rests. Draw the plug with its cable on the sketch, not just the hole. Use the size and exit direction of your own cable rather than treating the diagram as a drilling plan.

Finally, imagine that the board needs replacing. Which part comes off first? Can the plug come out, and then the board, along a clear path? A removable flap or tray is only helpful if it has room to move where the guide is used. Mark the order on the paper: unplug, open, slide. If the cardboard props have to bend to make it work, find where the path crosses an edge. Changing that edge now takes a minute. Changing it after choosing fasteners or making a case costs more work.

The [FAA's human-factors guide to displays](https://hf.tc.faa.gov/publications/2007-human-factors-criteria-for-displays/) discusses looking at a display from the intended eye position. We borrow that idea for a small desk object, not an aviation standard for the project. The useful habit is to test where people actually look from, including the places where your first sketch is weakest.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-07-sight-line.svg" width="480" height="346" loading="lazy" decoding="async" alt="Two side sketches from the same eye position. In A, the top front lip intersects the sight line to the card. In B, the lip is removed from that line and the card is visible.">
  <figcaption>The eye and the card can stay in the same place. In the lower sketch, only the front edge changes. The dashed segment is the part of the view blocked in the first sketch. Not to scale.</figcaption>
</figure>

Once the box passes those checks, try it under the light you actually use. On the same front panel, a bare label can be readable while a shiny cover over the same words catches a bright reflection. That's a surface question, not another shape question. The same idea applies to what you touch. A small patch on a pull tab may be enough to tell your finger where to go; a rough finish everywhere may add nothing. Test what each patch is meant to help someone do.

## After listening: compare two paper cases

You need paper or spare cardboard, tape, a pencil and the cue card from Lesson 06. A folded strip can act as the edge of the case. Use a paper footprint for the board and another strip for the cable and plug. If you use real parts to trace their outline, unplug the board first and set it aside before cutting. No powered electronics are needed for this exercise.

1. **Choose the viewing positions.** Put the guide on the desk where it might sit. Mark your usual standing position, then find a lower view, such as sitting. Keep the desk location and the same written cue for both cases.
2. **Make case A.** Put the words behind a short folded lip. Raise it until it hides the needed line from the standing point. Move to the seated point without moving the guide. Record exactly which words you can still read. If nothing is hidden, note that rather than expecting the drawing to predict your desk.
3. **Make case B.** Move the lip out of the line of sight or bring the card forward. From the same two marks, read the whole cue. Put a paper control beside it and touch the dot once in each position. See whether your hand hides the action while you do that. If it does, try moving the control without changing the card again.
4. **Check the service path.** Push the mock-up back to its normal desk position. Try to bring the paper plug straight out, then lift the flap or slide the paper board along its intended path. Mark any wall or edge it hits. Move the case back as a contrasting check: did the path fail because of the case or its placement?
5. **Choose one change.** Keep the form that leaves the cue readable and the service path clear. If one design reads better but takes more desk space, record the space it needs. Fix a blocked action before adjusting color or adding a moving part.

**Worked example:** the standing viewer can see “NO READING” in case A but the lip blocks “CHECK THE BAY.” They can't get the intended next action without leaning forward. In case B that second line is readable, but the back wall still blocks the paper plug. The useful change is the new front edge **and** a clear cable exit. Fixing one does not prove that the entire design is ready.

**Speak it through:** A colleague says a smaller window will look cleaner. What two viewing positions would you test? If the window passes, what would you check before gluing the case?

<details>
<summary>Check your explanation</summary>
<p>Test the normal standing and seated points with the same words. Then try the control without covering the cue and take the paper plug and board out in the intended order. A good front view cannot tell you whether the hand or service path is clear.</p>
</details>

**Remember: eye, hand, cable.** Check what people see, what they touch and what has to come out before you commit to the shape. The next lesson asks whether movement improves any of those interactions.

## After listening: test the finish separately

**Keep the shape fixed and change one surface at a time.** An opening can be wide enough and still be hard to read if it reflects the desk lamp. The tab can be easy to reach and still be awkward to pick up if your finger slides off it. Neither problem tells you to redesign the whole box.

Paper or card is the material in this mock-up. The finish is what the eye sees or the finger touches at a particular spot. Start with two small samples, not two new cases. A scrap of smooth tape can stand in for a glossy surface and a piece of plain paper can stand in for a matte one. For the grip trial, use a flat patch and a folded paper patch with soft ridges. These samples help you choose what to try next. They do not imitate the strength, cleaning properties or feel of a final product.

1. **Compare how the label reads.** Copy the same words in the same size onto two pieces of paper. Put smooth clear tape over one label if you have it; leave the other bare. Put each label in exactly the same place on the case. Keep the light and your position fixed. Read the full action without tilting the box or leaning. Run both samples under ordinary room light. Then repeat from the same spot with your usual desk lamp as a second lighting condition. If the lamp makes one patch harder to read, mark where the bright reflection falls. If you can't make a shiny patch from scraps, use the same label with the lamp in two positions and record that you tested lighting, not finishes.
2. **Compare how the tab feels.** With the mock-up unpowered and empty, put the flat patch on the paper tab and lift it using the same part of your finger each time. Repeat with the softly ridged patch in the same place. Keep the tab shape and pull direction fixed. Ask whether you could find the patch and start the lift without moving the case or shifting your hand. Swap the sample order and try again. If the whole shape moved or the folded sample got in the way, record it instead of crediting the texture.
3. **Make one small design choice.** Record the sample, viewing position or hand position, light, intended action and what happened. If your reading improves but your grip does not, you can change just the label area. If both finishes work in both conditions, keep the simpler one. If neither works, change the angle or placement and test again. Do not carry over a pass from one position or task to the other.

**Worked example, not a test result:** suppose both labels are readable in room light, but the taped label hides the action under the lamp. The bare label stays readable. Suppose the softly ridged patch is easier to locate by touch, but makes no difference to opening the flap. A useful next move is a matte label, not a rough finish on the whole enclosure. Rerun the label check at the desk, and keep the simpler tab unless a second grip test gives you a reason to change it.

For the glare principle, see [OSHA's guide to workstation lighting and glare](https://www.osha.gov/etools/computer-workstations/workstation-environment). It discusses displays and lighting, not this prototype. Reading a paper label in two conditions is a useful design check, not a product or accessibility certification.


## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a surface comparison for reading in two lighting conditions and finding a grip by touch.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added side views and a paper enclosure test for sight lines, reach and cable clearance.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-07)
