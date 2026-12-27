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
last_modified_at: 2026-12-27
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

**Principle: design the shape around what people need to see, reach and remove.** An enclosure is part of the interface. It determines which information people can see, how they approach the controls, and whether they can maintain the device later. When we put electronics inside a box, we are making decisions that go beyond the appearance of the object. A beautiful shape can hide a useful function as easily as a poor program can.

Think about the tabletop parking guide from the previous lessons. It has a distance sensor, a board, a cable and a status cue. We already know what its messages mean. A nearby box asks us to pause, a current clear observation lets us move the cardboard box, and missing evidence asks us to check the bay. Now we want to turn those components into something that looks like a finished desk object. We might put the board at the back, hide the wires with a wall and place the display behind a small window. Everything fits on the drawing. Yet when we place the object on the desk and stand in front of it, we can only see the upper line of the message. The lower line, which tells us what to do, is hidden behind the edge of the window.

## The problem: a good signal behind a bad edge

This is the difference between the space a product occupies and the space people use around it. We can draw the enclosure exactly from the front and measure it with a ruler. But the user does not always look at that front view. They may approach the guide from above, from the side, or from a chair. A control that seems conveniently placed when we hold the object in our hands may become difficult to reach when it is sitting at the far end of the desk. Start with the place and the task before working on the enclosure.

For a first prototype, put a written message on a piece of cardboard. Place it at the intended position on the desk. Look at it from the places where you would normally use it, before adding any electronics. The context here is an unpowered paper mock-up of a small tabletop learning guide, not a certified enclosure or a safety device. Our aim is to understand visibility, access and maintenance in a harmless model. We are not using paper to prove that electrical or thermal protection is adequate.

Introduce a simple idea called a sight line. Imagine a straight line between your eye and a point on the message. If the line crosses an opaque wall, you cannot see that point. If the line passes above the wall, the point may be visible. The height of the window's edge, the depth of the card behind it and the height of your eye determine the result. In a flat side drawing, we can understand the basic geometry without a complicated three-dimensional model.

Say the bottom line of text is twenty millimetres above the desk, and the label sits sixty millimetres behind the front edge of the box. Compare two illustrative viewpoints, both one hundred millimetres in front of that edge. The first eye position is one hundred and eighty millimetres above the desk; the second is seventy millimetres above it. At the front edge, the line from the higher eye to the lower text passes eighty millimetres above the desk. The line from the lower eye passes at about thirty-nine millimetres. A lip forty-five millimetres high leaves the first line clear, but blocks the second. Reducing the lip to twenty-five millimetres clears both in this simple drawing. These are not recommended dimensions or measured human eye positions. They are numbers for understanding a relationship.

To improve visibility we could remove part of the front wall, bring the label toward the front or change the angle of the label. None of those choices requires us to make the text brighter. We might choose a slightly larger opening instead of removing the lip completely, if we need that lip for support. But the opening has thickness, edges and different viewing angles. A real design should be tested with the complete text and the other walls in place. A clear line to one point does not prove that the whole message will be readable.

Aircraft displays and workstation screens are different from our cardboard guide, but considering intended eye position is not limited to any one technology. The FAA's Human Factors Criteria for Displays discusses design criteria for displays. We can borrow the idea of checking actual viewing positions without treating aviation requirements as certification for a desk object. And OSHA's workstation guidance reminds us that even a clear screen becomes harder to read when light reflects from it.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-07-sight-line.svg" width="480" height="346" loading="lazy" decoding="async" alt="Two side sketches from the same eye position. In A, the top front lip intersects the sight line to the card. In B, the lip is removed from that line and the card is visible.">
  <figcaption>The eye and the card can stay in the same place. In the lower sketch, only the front edge changes. The dashed segment is the part of the view blocked in the first sketch. Not to scale.</figcaption>
</figure>

## Give the box three jobs

The first job is to provide information. It includes the light, words, sensor opening, perhaps a symbol or a scale. If the information is on the outside, it should be visible from the normal position of the person using it. If the sensor is inside, it still needs a clear route to observe the thing it measures. A decorative grille is not automatically invisible to an ultrasonic sensor, a camera or a light sensor. Its effect depends on how the module works. Avoid covering a sensor simply because the front view looks better with a continuous surface; check the component's documentation and compare the actual reading with and without the intended cover later.

The second job is interaction. Put a paper button beside the display. A person wants to acknowledge a reminder or choose a mode. Draw the button as a paper circle on the front, then use a finger to see whether reaching it covers the words. We can even use a paper outline of a hand to compare alternative positions without electronics. The button is not just a point. The finger arrives along a path, touches an area and then moves away. The surrounding space may need to accept that movement as well. A decorative recess can make a control harder to reach; a raised tab might make it easier to locate but also easier to press accidentally. We should decide which problem matters in the intended use.

One person may operate the guide with the right hand and another with the left. If the control is on a side wall, the direction of approach will be different. A control on the front might be easy to see, but the user may cover the display exactly when it is giving feedback. For a design with only one occasional button, I would keep its purpose and location obvious and leave clear space between it and the information area. The paper comparison does not tell us how much force the final switch needs or which shape is comfortable for everyone. It tells us which candidates are worth developing.

The third job is service. We need to assemble the object, connect it when the eventual electrical design has been checked, and take it apart for repair. A cable comes into the case through a physical plug. The plug needs a path to enter and leave, and the cable may need more room to curve without being pulled against an edge. A board needs room for the components on top, pins below, and whatever holds it in place. A removable cover needs room to lift. None of those requirements is visible in the footprint of the closed case.

Picture the enclosure as a little room. People need a window to see into it, space at the door to use the handle, and a path for the furniture to leave when it needs repair. A room exactly the size of a chair could still fail as a place to keep that chair, because the door is too narrow to remove it. In the electronics enclosure the cable and board create the same problem. We can draw their paths with paper templates before we decide how to build the final case. Lesson 09 will turn those paths into measurements and a small fit test. Here we are choosing where those paths belong.

## Give each layer a purpose

Separate the parts of the tabletop guide in an exploded drawing. At the bottom there is a base that supports the assembly. Above it, a board rests on its planned supports. A removable cover gives access to the board. At the front, the display or label has its own opening and support. The cable exits through a chosen side of the case, and there is room to remove the plug without forcing it against a wall. A paper model can represent those parts with different colors and thicknesses even though none of them is electrically active.

This view makes it easier to choose materials. The base may need to be stiff because it supports the object. The front surface may need to be smooth because it carries a label. A curved wall might only need to maintain an outline, while separate internal supports bear the load. If I try to make every part from one thick, difficult-to-bend material, I may make assembly harder for no useful reason. If I make every part from a thin decorative material, walls may flex and look uneven. We should choose the structure and finish for their jobs, not because a single material looks attractive in a photograph.

Cardboard is interesting for learning this distinction. Corrugated cardboard gets much of its stiffness from the corrugated layer between the outer sheets. It is relatively light and useful for testing volume. It does not naturally make every smooth curve, and exposed cut edges show its internal structure. Dense thin card can make a smooth facing panel or a curved cover over appropriate support. A separate surface sample lets us see what a finish looks like before applying it to the entire object. Think of a model building: the ribs establish the shape, the skin makes the surface. They can have separate responsibilities. Even if the surface looks smooth, we still need to check how it behaves at the seams and corners and whether it can be installed and removed.

There is an equally important constraint once the electronics become real. Cardboard and ordinary paper are combustible. A low operating voltage by itself does not establish that a device cannot overheat, short circuit or start a fire. A cover that looks protective can retain heat, obstruct ventilation or let an internal part touch a conductive connector. For this exercise, use only paper copies of the electronics, with no power. Before selecting materials for powered hardware, establish the component manufacturer's electrical, mechanical and thermal requirements, actual load and cooling needs, insulation, cable protection and a suitable enclosure. A paper model is not a safe operating enclosure merely because the board fits. If high heat, moving mechanisms or exposed conductors are involved, competent verification and appropriate physical protection are necessary. The mock-up cannot resolve those requirements.


<figure>
<img src="/assets/img/from-electronics-to-product/lesson-07-exploded-paper-model.svg" width="960" height="560" loading="lazy" decoding="async" alt="Exploded paper enclosure with separate rigid base, board template and supports, removable cover, front label and control, and unplugged cable template. Access paths are identified for the eye, hand, board and cable.">
<figcaption>Separate the structural parts from the surface and the access paths. The illustration is an unpowered paper concept, not a wiring or machining plan.</figcaption>
</figure>

## Make a rounded corner without fighting the material

There is a small design choice that can save a surprising amount of work at the cutting table. A rounded edge and a rounded surface are not always the same thing. Take a desk object with a flat top and bottom, both shaped like the same rounded rectangle. Its vertical side wall can be made from a strip of thin card because it bends around the perimeter in only one direction. The top and bottom do not need to bend at all.

Now try to cover a ball with that same strip. The surface curves across the strip as well as along it. A flat sheet cannot follow that shape without changing its dimensions somewhere, making folds or being divided into pieces. Geometry, not the quality of the adhesive, is part of the problem. Designers call surfaces that can be flattened without stretching or tearing *developable surfaces*. The [Rhino surface development guide](https://docs.mcneel.com/rhino/8/help/en-us/commands/unrollsrf.htm) explains why cylinders can be unrolled but doubly curved surfaces generally cannot.

For a paper desk housing, I would start with two matching flat outlines and a continuous smooth side wall. The stiff card or corrugated board can establish the shape of the top and bottom. Small internal ribs can support the wall instead of asking the decorative skin to bridge a large empty space. Thin dense card is a candidate for the curved wall; it may take a more even curve than a thick sheet. Corrugated board consists of liners around a fluted core, as described by the [European Federation of Corrugated Board Manufacturers](https://www.fefco.org/node/1716). Its behaviour when bent depends on the material and the direction of the flutes. Test scraps in both directions before choosing a wall material.

How much card do we need? We can calculate a first estimate from the shape. Use a teaching outline eighty millimetres wide and fifty millimetres deep, with a ten-millimetre corner radius. Each long straight section is sixty millimetres, and each short straight section is thirty. Together the four straight sections give one hundred and eighty millimetres.

Each rounded corner is one quarter of a circle with a ten-millimetre radius. Put all four corners together and you get a full circle. Its length is about sixty-three millimetres. The complete perimeter is therefore about two hundred and forty-three millimetres. If we choose an eight-millimetre overlap along a straight back wall, the strip estimate becomes about two hundred and fifty-one millimetres. The [arc-length relationship](https://openstax.org/books/precalculus-2e/pages/5-1-angles) is the small bit of mathematics behind that calculation.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-07-rounded-wall.svg" width="960" height="640" loading="lazy" decoding="async" alt="Rounded rectangle plan with 80 by 50 millimetre reference dimensions, 10 millimetre corner radius and straight sides 60 and 30. Four quarter circles combine into one circle. An exploded view shows two matching flat ribs, a separate smooth side strip and an overlap on a straight back edge. A flat strip has a nominal 242.83 millimetre path plus 8 millimetre overlap.">
  <figcaption>The ideal side-wall reference develops into a rectangular strip. The same thickness reference must be used around the complete outline. The drawing is an unpowered design exercise, not a printable cutting template.</figcaption>
</figure>

The estimate is not the final cut length. We must decide which surface the eighty and fifty describe. A strip wrapped outside an inner cardboard rib travels farther than a line around the inside of the strip. If we specify the outer size of the product, the internal support must be smaller. The material can also compress or spring back as it bends. A radius measured on the inner face is not automatically the radius of the middle or outside face.

A simple experiment is more useful than a guess about material thickness. Wrap a small scrap gently around a cylindrical object with the intended corner size. Release it and inspect the face for creases, cracking or separation. Use two unpowered paper outlines held at the intended spacing, and wrap a temporary strip around their edges. Mark where the ends meet while keeping the sides straight. Leave the seam on a flat side where it can be supported, rather than trying to join two pieces at a curved corner. Once the dry fit looks right, choose an adhesive suitable for that material from its instructions. Confirm on a scrap that it does not wrinkle the visible surface. A wet adhesive can change the shape of a thin paper wall.

To solve a rough corner, correct the template, check whether the sheet can follow the curve, and establish a smooth support before applying a finish. A decorative covering cannot make an unsupported cavity rigid. Nor should it hide a service opening or connect surfaces that need to move independently. Keep this experiment on the unpowered mock-up. Nothing about a smooth cardboard surface proves that it is suitable around live electronics, a hot component or a moving mechanism.

## Treat the finish as an engineering choice

Suppose we have found a shape that works from both intended viewing positions. We still need to choose how the surface looks and feels. Make two copies of the same label, one from plain matte paper and one covered with shiny transparent tape. In ordinary light they could both be readable. Under a lamp, the shiny sample might reflect a bright light exactly where the words are. The shape has not changed. The surface has changed the information reaching our eyes.

A matte surface tends to scatter reflected light more diffusely, whereas a glossy surface can produce a more concentrated reflection. This does not mean every matte surface is easy to read or every glossy surface is a bad choice. A transparent cover may protect a label from wear, and a textured surface may be difficult to clean. The environment and task matter. Instead of redesigning the whole box to solve glare, first change one sample at the same location, under the same light, from the same position. This helps isolate the cause.

We can use the same approach for touch. A removable cover may have a small tab that makes it easy to open. Perhaps the tab is smooth and difficult to grasp. A slight texture on that area could make it easier to find. Putting the same texture on the entire housing might make it look busy and add no useful improvement elsewhere. We can try a flat paper patch and a softly ridged paper patch on the same unpowered test tab. That tells us which idea we want to explore. It does not measure strength, friction, wear or cleaning performance of a final material.

In product design people sometimes use the word affordance for the actions a thing makes possible. A raised edge may afford lifting. A handle may afford grasping. A visible mark can help someone discover that a flat square is a control. The mark is a cue to the action, not the physical ability itself. This connects to the cue design from the previous lesson. A label explains what an action means; the shape should make it discoverable and physically possible. When these agree, the product is easier to understand.

## What to keep in a first prototype

Test one small paper case before investing time in a beautiful full housing. Start with two alternatives of the front edge, keep the same label and compare the standing and seated positions. Mark a possible control and try reaching it from both sides. Put a paper rectangle representing the board on the proposed base, use another piece for the cover, and see if the plug and board copies can leave in the intended sequence. Then compare surface samples without moving the enclosure. Take a photo or make a sketch of each change and note which requirement it improved. There is no need to solve every question with a single mock-up.

The order matters. If the label is blocked by the wall, selecting a new finish will not restore the missing line of sight. If the cable cannot be disconnected, a softer material on the handle will not make the service path clear. If the grip is fine but the surface catches a reflection, we can work on the label rather than changing the whole case. Separating these questions makes each design decision smaller and less expensive. It also prevents two changed variables from making us misunderstand why one version works better.

We can even calculate a few geometric questions offline. A simple side-view calculation can tell us whether a straight sight line crosses the top of a rectangular lip. A drawing can show whether the projected hand area overlaps the label. A paper service path can compare available space against required clearance. These are checks of assumptions, not actual readings from a person or proof of physical fit. If the drawing passes, the next step is to check the actual paper model under intended conditions. If the drawing fails, we can often improve the plan before cutting anything.

The three words to remember are eye, hand and cable. The eye needs a clear view of the message. The hand needs enough space to perform an action without hiding the information. The cable and the components need a path for installation and removal. Then check the surface and the material separately. When a prototype fails, ask which of these responsibilities failed before changing the design. That is how an enclosure becomes part of a useful product instead of just a box around electronics.

## After listening: compare two paper cases

You need paper or spare cardboard, tape, a pencil and the cue card from Lesson 06. A folded strip can act as the edge of the case. Use a paper footprint for the board and another strip for the cable and plug. If you use real parts to trace their outline, unplug the board first and set it aside before cutting. No powered electronics are needed for this exercise.

1. **Choose the viewing positions.** Put the guide on the desk where it might sit. Mark your usual standing position, then find a lower view, such as sitting. Keep the desk location and the same written cue for both cases.
2. **Make case A.** Put the words behind a short folded lip. Raise it until it hides the needed line from the standing point. Move to the seated point without moving the guide. Record exactly which words you can still read. If nothing is hidden, note that rather than expecting the drawing to predict your desk.
3. **Make case B.** Move the lip out of the line of sight or bring the card forward. From the same two marks, read the whole cue. Put a paper control beside it and touch the dot once in each position. See whether your hand hides the action while you do that. If it does, try moving the control without changing the card again.
4. **Check the service path.** Push the mock-up back to its normal desk position. Try to bring the paper plug straight out, then lift the flap or slide the paper board along its intended path. Mark any wall or edge it hits. Move the case back as a contrasting check: did the path fail because of the case or its placement?
5. **Choose one change.** Keep the form that leaves the cue readable and the service path clear. If one design reads better but takes more desk space, record the space it needs. Fix a blocked action before adjusting color or adding a moving part.

**Worked example:** the standing viewer can see “NO READING” in case A but the lip blocks “CHECK THE BAY.” They can't get the intended next action without leaning forward. In case B that second line is readable, but the back wall still blocks the paper plug. The useful change is the new front edge **and** a clear cable exit. Fixing one does not prove that the entire design is ready.


### Check the drawn paths before cutting

Save the Python example as `shape_checks.py` and run `python3 shape_checks.py`. It uses only standard-library arithmetic; it requires no hardware, CAD package or network. All numbers describe an illustrative side-view and front-view paper model, not an Arduino board, a SPINE part, or actual measurements of a person's hand or eye. The drawn front lip is five millimetres thick; we check both edges, and both text points, from both planned viewpoints. The two-millimetre reserve is an example geometry assumption, not a manufacturing or ergonomic standard. The hand rectangles are projected masks in one front view, not physical volumes. The three service clearances are independent straight-line paper paths for the plug, cover and tray; they are deliberately not a fit proof or a cutting template.

~~~python
from fractions import Fraction as F


def height_at(x, eye, target):
    # Side-view coordinates in millimetres; x increases into the case.
    ex, ez = eye
    tx, tz = target
    assert ex < x < tx
    return F(ez) + F(x - ex, tx - ex) * (tz - ez)


def sight_margin(eye, target, lip):
    x0, x1, height = lip
    assert x0 <= x1
    # A straight line has its minimum height at one of the lip edges.
    return min(height_at(x0, eye, target), height_at(x1, eye, target)) - height


def readable_geometry(eyes, targets, lip, margin=2):
    # This is line clearance only, not actual readability.
    return all(sight_margin(e, t, lip) >= margin for e in eyes for t in targets)


def hand_clear(label, hand, margin=2):
    # Both rectangles are projections in the same view, not physical volumes.
    lx0, ly0, lx1, ly1 = label
    hx0, hy0, hx1, hy1 = hand
    assert lx0 < lx1 and ly0 < ly1 and hx0 < hx1 and hy0 < hy1
    # At least one axis must have the intended gap.
    return max(lx0 - hx1, hx0 - lx1, ly0 - hy1, hy0 - ly1) >= margin


def service_clear(available, required, margin=2):
    # One independent straight path per step, with a chosen reserve.
    assert len(available) == len(required) == 3
    return all(a - r >= margin for a, r in zip(available, required))


EYES = ((-100, 180), (-100, 70))
TARGETS = ((60, 20), (60, 35))
TALL = (0, 5, 45)
LOW = (0, 5, 25)
LABEL = (10, 8, 60, 24)  # front projection, illustrative
RIGHT = (62, 8, 80, 24)
LEFT = (-10, 8, 8, 24)
OVERLAP = (50, 14, 70, 30)
NEEDED = (18, 30, 35)  # paper plug, cover lift, tray path
AVAILABLE = (21, 33, 38)


def candidate(lip, masks, room):
    return (readable_geometry(EYES, TARGETS, lip),
            all(hand_clear(LABEL, mask) for mask in masks),
            service_clear(room, NEEDED))


if __name__ == "__main__":
    assert height_at(0, EYES[0], TARGETS[0]) == 80
    assert height_at(0, EYES[1], TARGETS[0]) == F(155, 4)
    assert sight_margin(EYES[0], TARGETS[0], TALL) == 30
    assert sight_margin(EYES[1], TARGETS[0], TALL) == F(-125, 16)
    assert readable_geometry((EYES[0],), TARGETS, TALL)
    assert not readable_geometry(EYES, TARGETS, TALL)
    assert readable_geometry(EYES, TARGETS, LOW)
    # A thicker lip can block the same line at its far edge.
    assert readable_geometry((EYES[1],), (TARGETS[0],), (0, 0, 35))
    assert not readable_geometry((EYES[1],), (TARGETS[0],), (0, 10, 35))
    assert not readable_geometry(EYES, TARGETS, (0, 5, 37))
    assert hand_clear(LABEL, RIGHT)
    assert hand_clear(LABEL, LEFT)
    assert not hand_clear(LABEL, OVERLAP)
    assert not hand_clear(LABEL, (60, 8, 80, 24))  # no reserve
    assert not hand_clear(LABEL, (61, 8, 80, 24))  # one mm reserve
    assert hand_clear(LABEL, (10, 26, 60, 40))
    assert hand_clear(LABEL, (10, -6, 60, 6))
    assert service_clear(AVAILABLE, NEEDED)
    assert not service_clear((18, 33, 38), NEEDED)
    assert not service_clear((21, 30, 38), NEEDED)
    assert not service_clear((21, 33, 35), NEEDED)
    assert service_clear((20, 32, 37), NEEDED)
    assert not service_clear((20, 31, 37), NEEDED)
    assert candidate(TALL, (RIGHT, LEFT), AVAILABLE) == (False, True, True)
    assert candidate(LOW, (RIGHT, OVERLAP), AVAILABLE) == (True, False, True)
    assert candidate(LOW, (RIGHT, LEFT), (21, 33, 28)) == (True, True, False)
    assert candidate(LOW, (RIGHT, LEFT), AVAILABLE) == (True, True, True)
    # Same nominal opening, but lower target point is not visible.
    assert not readable_geometry((EYES[1],), ((60, 35), (60, 20)), TALL)
    assert readable_geometry((EYES[1],), ((60, 35),), TALL)
    print("29 illustrative geometry checks passed; no physical fabrication or fit tested.")
~~~

Predict which candidate fails when the lip is tall, when one hand overlaps the label, and when the service path is short. Expect 29 illustrative checks, including exact clearance boundaries and separate paths. Eleven deliberately faulty variants were rejected locally. If the numbers pass, move to the paper exercises above and below with actual unpowered templates. If they fail, change one thing and recompute. A clear projected line cannot establish legibility, sensor performance, temperature, structural integrity or safety.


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


### Calculate a rounded-wall estimate

Use Python 3 and no hardware. The plan dimensions belong to a single mathematical reference surface, not to the external and internal faces at once. The assumed overlap must fit a straight portion of the selected back side. This is an ideal geometric estimate, not a bend allowance for real card. In the last numerical cases, the reference outline is offset by one millimetre in all directions; this illustrates the difference between two geometric surfaces, not a material-specific correction.

~~~python
import math

def wrap(w, d, r, overlap):
    # All dimensions on ONE flat plan reference, in millimetres.
    if not all(type(x) in (int, float) and math.isfinite(x)
               for x in (w, d, r, overlap)):
        raise ValueError("finite numeric dimensions required")
    if w <= 0 or d <= 0 or not 0 <= r <= min(w, d)/2:
        raise ValueError("impossible rounded outline")
    if overlap < 0 or overlap > w - 2*r:
        raise ValueError("overlap cannot fit the chosen straight side")
    straight = 2*(w-2*r) + 2*(d-2*r)
    curved = 2*math.pi*r
    return straight, curved, straight+curved+overlap

straight, arc, length = wrap(80, 50, 10, 8)
checks = [
    straight == 180,
    math.isclose(arc, 20*math.pi),
    math.isclose(length, 188+20*math.pi),
    round(length, 2) == 250.83,
    wrap(80, 50, 0, 8) == (260, 0, 268),
    math.isclose(wrap(80, 50, 10, 0)[2], length-8),
    math.isclose(wrap(80, 50, 10, 12)[2], length+4),
    math.isclose(wrap(160, 100, 20, 16)[2], 2*length),
    # Compare ideal parallel outlines 1 mm outward/inward.
    math.isclose(wrap(82, 52, 11, 8)[2]-length, 2*math.pi),
    math.isclose(length-wrap(78, 48, 9, 8)[2], 2*math.pi),
    math.isclose(wrap(80, 50, 25, 0)[2], 60+50*math.pi),
    wrap(80, 50, 10, 60)[2] > length,
]
for check in checks:
    assert check
bad = [
    (80, 50, 26, 8), (80, 50, -1, 8), (0, 50, 0, 0),
    (80, -50, 10, 8), (80, 50, 10, -1), (80, 50, 10, 61),
    (80, 50, 10, float("nan")), (80, 50, True, 8),
]
for args in bad:
    try:
        wrap(*args)
    except ValueError:
        pass
    else:
        raise AssertionError(("accepted invalid outline", args))
print(f"{len(checks)+len(bad)} paper geometry checks passed; strip {length:.2f} mm")
~~~

Expected: `20 paper geometry checks passed; strip 250.83 mm`. Start with a trial strip and mark the actual overlap during dry fitting. Compare two scraps at the same corner radius and record whether they crease or spring back. Do not cut the final material from the calculated value alone. No structural strength, physical fit, adhesive or safety result is claimed.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-27">2026-12-27</time><span>Added the rounded-wall design principle, ideal strip length, three-dimensional paper illustration and 20 offline geometry checks. No real material bend, cut, adhesive or powered-enclosure test performed.</span></li>
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the spoken lesson with sight-line reasoning, interaction and service paths, material responsibilities, and finish comparison. Added an exploded paper illustration and 29 offline checks; 11 faulty variants rejected. No physical model, hardware fit or participant results claimed.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a surface comparison for reading in two lighting conditions and finding a grip by touch.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added side views and a paper enclosure test for sight lines, reach and cable clearance.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-07)
