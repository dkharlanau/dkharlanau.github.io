---
layout: default
title: "From Cardboard to CAD"
description: "Measure a tabletop enclosure from three references. Test board clearance, the cable plug and the tray path on paper before modelling the case."
permalink: "/labs/from-electronics-to-product/from-cardboard-to-cad/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial review against FreeCAD primary sources; inspected conceptual diagram; offline exact arithmetic, clearance and print calibration checks. No physical fit, CAD model or printing result claimed."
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
  - title: "FreeCAD: Getting Started with TechDraw"
    url: https://www.freecad.org/news/tutorial-getting-started-with-techdraw/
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

**Principle: model the space a part needs to move, not just the space it fills.** Before I turn a cardboard prototype into a digital model, I want to know which dimensions actually decide whether the product works. A board that fits inside a case is not enough. I must be able to place it there, reach its connectors, close the case and remove the board when something goes wrong. These are different conditions. If we draw only the final assembled shape, we can miss the very operations that make it usable.

Imagine the tabletop guide from our previous lessons. It has a little electronics board on a tray, a removable front panel and a cable running out of the back. We can build a rough model from cardboard and wooden strips, then judge its shape from the normal viewing position. The [shape lesson](/labs/from-electronics-to-product/shape-is-part-of-the-interface/) explained why the cover must leave access for the person. The next step is not necessarily a 3D printer. It may be a better ruler drawing. A simple drawing with the right references can answer a question that a beautiful image of the enclosure cannot answer.

## The problem: the board fits, but the plug doesn't

The board sits between two rails. There is a small gap on each side, and the tray seems easy to slide in. We put the case in its intended place at the far edge of the desk. Now we try to imagine removing the cable. The plug must move out of the connector along its axis before we turn it away, but the wall behind the case is too close. Even if the opening in the back panel is large enough, the plug cannot travel through the space outside the case. Moving the tray without first disconnecting the cable could pull sideways on the board's connector. We have a good-looking enclosure with a bad service operation.

Look at the distinction between the size of the plug and the space it needs. A plug has a body, a cable exit and a metal or plastic mating part. The opening must provide access to whichever part needs to pass through it. The person also needs room to grip, connect and disconnect it without forcing the cable. These requirements depend on the actual connector and cable. An image of a socket is not enough to derive them. I would use an unpowered, disconnected plug as a reference, then make a paper copy of its outer shape. The copy gives us something we can move through a cardboard opening without risking the original part.

The same thinking applies to a small motor hidden in a desk ornament. Its visible body may fit in the base. But its shaft or attached part needs a path, its connector needs room, and someone may want to replace it later. Those requirements are not automatically captured by the dimensions of a motor on a product page. We do not need to solve the complete mechanism yet. We need to reserve its relevant space and name the parts of the design that still require evidence. The [motion lesson](/labs/from-electronics-to-product/make-motion-earn-its-place/) makes a similar distinction between a desired movement and an observed result. A digital model is another representation; a successful drawing is not evidence that a physical operation took place.

## Pick three references and stick to them

A reference is an edge, surface or point we agree to use when measuring a part. In this lesson, we will use the word datum. Let us choose the inside left wall of the enclosure, the inside floor and the front face. The left wall tells us where a part is across the case. The floor tells us its height. The front face tells us how far back the part sits. The three references together give us a repeatable way to describe where things are in the case.

Why not measure every distance from the nearest edge? Imagine that we move the board's support two millimetres higher than in the first cardboard model. If we measured the opening height from the inside floor, we can identify exactly which dimension needs to change. If we measured it from the top edge yesterday and the bottom edge today, we must first work out which measurement includes the thickness of the wall. An error can appear even though both numbers came from a ruler. That is a reference problem, not a ruler problem.

Take a simple horizontal coordinate. The connector centre is eighteen millimetres from the inside left wall. The wall is two millimetres thick. If we decide to dimension the outside view from the outside left edge instead, the centre is twenty millimetres from that outside edge, assuming a flat wall of uniform thickness. The connector has not moved. Only the reference has changed. If we copy the value eighteen into the drawing without converting it, the hole will be displaced by two millimetres. This is why I like to write the reference beside the number, not just the number beside an arrow.

The same reasoning applies to height. If the board is held above the floor on supports, the connector centre should be located from the floor with the board and the supports in their planned positions. A component on the board may stand higher than the board itself. We should reserve its height, not only the thickness of the circuit board. A cable may exit in a different direction from the one on the sketch. At this point we are not calculating heat or electrical protection. We are finding the geometric facts that make the next design decision possible.

There are good reasons to take several measurements. A cardboard edge can be uneven. A piece may have been compressed while measuring. A crease may not sit exactly where the drawing puts it. Take a second reading after removing and replacing the paper template. If the results differ, try to identify the source of the difference. Do not take an average and call the result exact. Sometimes the most useful measurement is the largest part you need to accommodate, or the smallest gap you can rely on. Record which one you used and why.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-09-fit-paths.svg" width="480" height="390" loading="lazy" decoding="async" alt="Three top views of a paper enclosure show a 50 millimetre board between 52 millimetre rails, a plug needing 22 millimetres where only 16 are available, and a clear path for the tray to slide out.">
  <figcaption>The example board fits between the rails, but the plug is short of straight space by 6 millimetres. The tray needs its own path. Example dimensions only; not to scale.</figcaption>
</figure>

## Nominal dimensions are not guaranteed dimensions

Suppose the example board is fifty millimetres wide and the two rails are fifty-two millimetres apart. If the board is perfectly centred, there is one millimetre of free space on each side. That is the nominal design, which means the dimension we intended. Now imagine that the board template is slightly wider, or that the space between the rails became smaller when we attached them to the base. It may still fit. But it may no longer have the margin we wanted. A numerical difference between two nominal sizes does not guarantee a usable clearance.

A tolerance is an allowed variation around a specified value. Clearance is the free space between two parts. These ideas belong together but mean different things. Tolerance describes how much a dimension can vary; clearance describes the gap that remains. We can decide, for our paper comparison, that we want one millimetre of margin on each side. That is a chosen requirement for the example, not a rule that applies to electronics, cardboard or 3D printing. In a real design we would choose the margin based on the parts, process and evidence of the actual fit.

Try a calculation with me. Let us suppose the smallest rail gap we are willing to accept is fifty-one point six millimetres, and the largest board template is fifty point five millimetres wide. There is one point one millimetres of total free space. If the board is centred, that gives just over half a millimetre on either side. If it is displaced by three tenths of a millimetre from the centre, the smaller side has only a quarter of a millimetre left. Our intended one millimetre is gone. Nothing has to be broken for this to happen. We simply combined plausible variations in a way the nominal drawing did not express.

One solution is to increase the space between the rails. Another is to improve how the template locates in the enclosure so it does not drift sideways. Both may have disadvantages. A wider case will occupy more desk space. Different locating features may make the tray harder to remove or change. A small piece of folded cardboard can help us understand the effect before we redesign the whole housing. The calculation does not tell us what is best by itself. It makes the consequence of each option visible.

The connector opening has the same problem in two directions. If a plug body is twelve millimetres wide and eight millimetres high, it might appear to fit through a fourteen by ten millimetre opening. That leaves one millimetre on either side when everything is centred. But if the horizontal centre of the plug is displaced by eight tenths of a millimetre relative to the opening, the smallest horizontal gap is only two tenths. If our planned minimum is half a millimetre, the width fails even though the body is smaller than the opening. The height needs its own check. A single area calculation cannot tell us whether a rectangular body passes through a rectangular opening.

I would not jump from this simplified calculation to a manufacturing decision. It assumes rectangular shapes, known bounds and simple straight paths. A real plug may have rounded sides, a latch, a flexible strain relief or a cable that bends differently depending on its orientation. It may be possible to insert it at an angle, but that would be a different movement with different clearances. We will keep the paper example straight and unpowered. The lesson is not that every physical product can be reduced to three numbers. It is that we should know which assumptions our numbers represent.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-09-datum-and-clearance.svg" width="960" height="600" loading="lazy" decoding="async" alt="Open enclosure showing left inside wall, inside floor and front face as references. The nominal 52 millimetre rail gap and 50 millimetre centred board leave one millimetre per side; a 51.6 millimetre minimum gap, 50.5 millimetre maximum board and 0.3 millimetre centre offset leave a minimum 0.25 millimetre gap.">
  <figcaption>The reference identifies where a dimension starts. The smallest clearance comes from the combined size limits and centre offset, not the nominal sizes alone. Illustration only, not a cutting template.</figcaption>
</figure>

## Make the smallest part that answers the question

A fit coupon is a small sample of one important interface. Think of it as a focused question made out of material. Instead of cutting the entire case, cut a small strip of cardboard representing the panel around the connector. Draw the inside references on it. Use a paper copy of the plug. Check whether the wider body passes through the proposed opening. Then use a second paper strip to represent the wall behind the device. Mark the straight path the plug needs to disconnect. You have separated two questions that might otherwise have been confused with each other.

If the plug passes the opening but cannot move far enough outside the case, a wider opening will not solve that particular problem. We may need to move the case forward or choose a different face through which the cable exits. If the plug body catches on the opening, giving it more empty space behind the case may accomplish nothing. If both work but the tray catches when we slide it out after unplugging, the tray needs its own design change. The point of the coupon is to isolate the failed operation so we know what to adjust.

There is an interesting connection here with enterprise architecture. A small interface test should represent the conditions under which two systems actually exchange data. Testing the message structure alone does not establish that the receiver is reachable, that the timing is correct or that the result can be recovered. In a physical product, the fit coupon provides a similarly narrow test. We can check one interface, identify what the test proves and leave other requirements open. It is easier to reason from a small verified observation than from a large model that merely looks complete.

## Transfer the reasoning to a parametric model

Now we are ready to move from cardboard to computer-aided design, or CAD. A general drawing tool can produce an image of the enclosure. A parametric CAD tool can express dimensions and relationships as editable design properties. If a width is defined in the model and another dimension depends on it, we can change the first value and inspect the result. This is useful when measurements are still changing. It allows the model to preserve some of the reasoning rather than just the appearance of one version.

For example, in FreeCAD I would create a new part, choose a sketch plane for the panel and sketch the outline. A sketch is two-dimensional geometry, such as straight lines, circles and rectangles. Geometric constraints describe relationships like parallel edges or equal lengths. Dimensional constraints define quantities like a width, height or distance from a reference. I would give the opening a width and a height, and locate its centre in relation to the inside reference faces. The goal is to constrain the shape deliberately, not simply to drag it until it looks right on the screen.

After the outline has been defined, a solid modelling operation can add the thickness of the panel. In FreeCAD's Part Design workflow, a Pad adds material along the direction normal to a suitable sketch plane. A Pocket can remove material from a solid using a suitable sketch. A beginner can learn the logic with a simple rectangular panel and opening before attempting a complex rounded housing. Use the original paper dimensions, but make the offset from inside to outside explicit. If the inside floor is the design reference, raising the top edge of the panel should not silently move the connector. Change a dimension and check whether the other features respond as intended.

A constrained sketch is not automatically a correct sketch. We can lock the wrong distance just as easily as the right one. Imagine that the opening is fully constrained to the wrong reference edge. The software may calculate a consistent model with no remaining freedom of movement in the sketch, even though the physical connector will not align with the opening. The quality of the model still depends on the design intent we gave it. In a parameter-driven design, I want to know which features should follow a change and which should stay fixed. That is a better question than asking only whether the sketch is fully constrained.

A technical drawing made from the model answers a different question from the three-dimensional view. In a drawing, we can label the dimensions and identify the reference faces. A top view can show the rail spacing and the path out of the case. A side view can show the height of the plug centre. An end view can show the shape of the opening. FreeCAD's TechDraw workbench provides ways to make drawing views and dimensions from a model. The official tutorial linked below illustrates that workflow. If we export a drawing as a printable template, the scale of the view and the printer's scaling both matter. A ruler drawn as fifty millimetres in the file should measure fifty millimetres on the page. Measure in both directions before trusting a printed outline.

## Design for the second assembly, not only the first

Before making a complete enclosure, I would draw three arrows beside the part: one showing how the board arrives at its position, one showing the way the plug connects and comes out, and one showing how the tray is removed after disconnection. Try the arrows in the intended location of the device. Account for the obstruction from nearby objects. That makes the service sequence part of the design. A pretty rendering shows the finished product; it does not show how to reach every concealed component.

The cardboard model, drawing, fit coupon and parametric model have different responsibilities. The cardboard helps us judge proportions and access. The coupon helps us isolate a particular operation. The CAD model stores the geometry and relationships we intend. A full-sized printed drawing helps transfer dimensions onto physical material when its scale has been checked. The assembled physical part is still a separate thing to inspect. There is no need to claim that the earlier stage always proves the later one.

When we replace cardboard with another material, test the relevant parts again. Cardboard can bend or compress; a rigid material may not forgive the same mistake. A printable or machined part may introduce variations that are not present in the digital model. The model should make the important dimensions explicit, but the choice of material and process needs its own evidence. Our worked example below uses invented dimensions and pure arithmetic. It cannot tell us how a real board, motor, cable, fastener or adhesive will behave.

Remember three words: sits, plugs, slides. Does the part sit with the required clearance under the assumptions we have made? Can the plug reach and leave its connector? Can the tray slide out after we disconnect it? Instead of trying to answer these questions with one impressive picture, keep them as separate tests. A useful model makes each condition easier to inspect, discuss and change. That is the real reason to move from cardboard to CAD.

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

### Check the numbers before printing

First use the four paper steps above. Record which inside face or outside face each measurement comes from. Draw two labelled calibration bars, each 50 millimetres long, along the horizontal and vertical axes of the page. In the print dialog select actual size rather than fit to page. Measure both bars against a ruler on the printout. If either is outside your chosen margin, do not use that sheet as a cutting guide. This step is a proposed check; no printout has been measured here.

Next save the Python example as `fit_checks.py` and run `python3 fit_checks.py`. This exact arithmetic compares bounding rectangles and straight paths, not a CAD collision simulation. The inputs are the example minimum spaces, maximum part sizes and maximum centre offsets, in millimetres. Offsets may be on either side; the calculation uses the absolute magnitude. Each required margin is a separate teaching assumption. The six results do not allow one large gap to compensate for another inadequate gap. The printer check requires a separate 50 millimetre reference in each direction; a half-millimetre margin is illustrative, not a printer standard. The sample treats all assigned dimensions as positive, known and comparable in the same references.

~~~python
from dataclasses import dataclass, replace
from fractions import Fraction

F = Fraction  # Exact decimal arithmetic for this paper model.


def side_gap(space_min, part_max, offset_max):
    return (F(space_min) - F(part_max)) / 2 - abs(F(offset_max))


def path_gap(available_min, needed_max):
    return F(available_min) - F(needed_max)


@dataclass(frozen=True)
class Fit:
    rails: str = "53.6"
    board: str = "50.5"
    board_offset: str = "0.3"
    opening_w: str = "16"
    plug_w: str = "12"
    plug_x: str = "0.8"
    opening_h: str = "10"
    plug_h: str = "8"
    plug_y: str = "0.5"
    outside_room: str = "24"
    unplug_travel: str = "22"
    tray_room: str = "75"
    tray_travel: str = "70"
    tray_slot: str = "56"
    tray_width: str = "54"
    tray_offset: str = "0.5"


def gaps(m):
    # Input dimensions are positive and offsets are in millimetres.
    return {
        "board": side_gap(m.rails, m.board, m.board_offset),
        "opening width": side_gap(m.opening_w, m.plug_w, m.plug_x),
        "opening height": side_gap(m.opening_h, m.plug_h, m.plug_y),
        "unplug path": path_gap(m.outside_room, m.unplug_travel),
        "tray path": path_gap(m.tray_room, m.tray_travel),
        "tray slot": side_gap(m.tray_slot, m.tray_width, m.tray_offset),
    }


# Chosen margins for the teaching example, not fabrication standards.
MARGINS = {"board": F(1), "opening width": F("0.5"),
           "opening height": F("0.5"), "unplug path": F(2),
           "tray path": F(3), "tray slot": F("0.5")}


def failed(m):
    return {key for key, value in gaps(m).items()
            if value < MARGINS[key]}


def print_scale_matches(horizontal, vertical):
    # A 50 mm calibration bar along each axis; example tolerance 0.5 mm.
    return abs(F(horizontal) - 50) <= F("0.5") and abs(F(vertical) - 50) <= F("0.5")


def run_checks():
    base = Fit()
    # (Candidate, exact set of failed requirements)
    cases = [
        (base, set()),
        (replace(base, rails="51.6"), {"board"}),
        (replace(base, rails="52.9"), {"board"}),
        (replace(base, rails="53.1"), set()),
        (replace(base, rails="53.099"), {"board"}),
        (replace(base, board="51.0"), set()),
        (replace(base, board="51.001"), {"board"}),
        (replace(base, board_offset="-0.7"), {"board"}),
        (replace(base, opening_w="14"), {"opening width"}),
        (replace(base, opening_w="14.6"), set()),
        (replace(base, opening_w="14.59"), {"opening width"}),
        (replace(base, plug_x="-1.6"), {"opening width"}),
        (replace(base, opening_h="9.9"), {"opening height"}),
        (replace(base, plug_y="-0.51"), {"opening height"}),
        (replace(base, outside_room="16"), {"unplug path"}),
        (replace(base, outside_room="23.9"), {"unplug path"}),
        (replace(base, tray_room="73"), set()),
        (replace(base, tray_room="72.99"), {"tray path"}),
        (replace(base, tray_slot="55.99"), {"tray slot"}),
        (replace(base, tray_offset="-0.51"), {"tray slot"}),
        (replace(base, opening_w="14", outside_room="16"),
         {"opening width", "unplug path"}),
        (replace(base, rails="51.6", tray_room="70"),
         {"board", "tray path"}),
        (replace(base, opening_w="14", opening_h="9", tray_slot="53"),
         {"opening width", "opening height", "tray slot"}),
    ]
    for m, expected in cases:
        assert failed(m) == expected, (m, failed(m), expected)
    print_cases = [("50", "50", True), ("49.5", "50.5", True),
                   ("48", "50", False), ("50", "48", False),
                   ("50.51", "50", False), ("50", "49.49", False)]
    for x, y, expected in print_cases:
        assert print_scale_matches(x, y) == expected
    examples = [
        (side_gap("52", "50", "0"), F(1)),
        (side_gap("51.6", "50.5", "0.3"), F("0.25")),
        (side_gap("53.6", "50.5", "0.3"), F("1.25")),
        (side_gap("14", "12", "0.8"), F("0.2")),
        (side_gap("16", "12", "0.8"), F("1.2")),
        (path_gap("16", "22"), F(-6)),
        (path_gap("24", "22"), F(2)),
    ]
    for actual, expected in examples:
        assert actual == expected
    return len(cases) + len(print_cases) + len(examples)


if __name__ == "__main__":
    print(f"{run_checks()} paper-fit checks passed")
~~~

Expect 36 checks. Predict the three independent failures: the smaller rail gap reduces the side margin; a shifted plug fails its opening even though it is smaller than the hole; a restricted service path can fail despite both parts fitting. Twelve deliberately faulty versions were rejected locally. This is a checked geometry exercise only, not an acceptance certificate for a physical enclosure. Use the actual board and disconnected cable only as references before cutting; remove them from the cutting area. There is no powered work, physical fit test or CAD output claimed here.

For the next modelling stage, use [FreeCAD's features overview](https://www.freecad.org/features/) and its [Getting Started with TechDraw tutorial](https://www.freecad.org/news/tutorial-getting-started-with-techdraw/). The tutorial demonstrates the sketch, dimensional constraints, solid modelling and drawing sequence. Exact controls can vary by version, so use the documentation for the version installed on your computer. The digital model and any printed parts still need independent validation.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the spoken lesson with datum-based measurement, clearance and tolerance reasoning, parametric modelling and print calibration. Added a reference-face illustration and 36 offline arithmetic checks; 12 deliberate faults rejected. No physical fit, CAD model or print result claimed.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a measured paper exercise and CAD workflow for board clearance, connector access and tray removal.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-09)
