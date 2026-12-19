---
layout: default
title: "A Cue Someone Can Understand"
description: "Design a parking guide cue that distinguishes a clear bay, a nearby box and a missing reading without relying on color."
permalink: /labs/from-electronics-to-product/a-cue-someone-can-understand/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial review of indicator states and a repeatable offline comparison. No physical test or participant result claimed."
search_intent: "design clear status indicators without relying on color"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/from-readings-to-states/
  - /labs/from-electronics-to-product/timing-without-freezing-the-device/
source_links:
  - title: "W3C: Understanding Use of Color"
    url: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--a-cue-someone-can-understand.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Readings to States"
    url: "/labs/from-electronics-to-product/from-readings-to-states/"
  - type: "related_topic"
    title: "Timing Without Freezing the Device"
    url: "/labs/from-electronics-to-product/timing-without-freezing-the-device/"
# ai-discovery-managed:end
---
# A Cue Someone Can Understand

**From Electronics to Product · Module 02 · Lesson 06**

**Principle: give different cues when you need people to do different things.** If one dark light can mean both “the bay is clear” and “the sensor has no reading,” the person looking at it cannot tell which action fits. The electronics can be working exactly as designed and still leave the person guessing.

## The problem: one dark light, three possible meanings

Put a box in front of the tabletop parking guide from the last two lessons. When the box is near, the light pulses. Now imagine arriving halfway through the pulse, while the light is dark. You did not see the previous flash. The light looks exactly as it would if the box had been removed. It also looks the same if the sensor stopped reporting.

In this context, a person checking a tabletop guide may only glance at it. A pulse is useful for getting attention. It is a poor way to tell someone what to do if they only catch one moment of it. You could ask them to watch the light for longer, but that is a new requirement for the person using the product. Before you choose another pattern, ask whether they naturally look at the guide long enough to see it.

## Start with the action, then choose the cue

In our model, if the box is close, pause. If a fresh reading says the bay is clear, you can move the box. If the guide has no usable reading, look at the bay yourself. Those are three different actions, so I'd write those words on paper before changing any electronics.

For example, try “BOX NEAR — PAUSE,” “BAY CLEAR — MOVE THE BOX” and “NO READING — CHECK THE BAY.” Keep the state and action together. “Unknown” is an honest name inside the program, but it doesn't tell a person what to do. A label that says “Check the bay” gives them a next step without making up a distance.

You can still put a color beside the words. Imagine a green label for a clear bay and amber when the guide is unsure. Now take a black-and-white picture. If the words remain readable, the action survives the loss of color. If people have to remember which shade of gray was green, color was doing a job it could not do alone. The [W3C guidance on use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) makes this point for web interfaces. Here we borrow the design idea; we are not testing a physical device against a web standard.

## A cue also needs current evidence

There is one constraint the clearest label cannot solve: it still needs a current reading. The words create a second risk. A status display can freeze with “BAY CLEAR” still on it. We should not trust that message after the device stops receiving reports. Lesson 05 kept track of how long the input had been quiet. Reuse that rule when deciding what words to show. During startup, the guide starts with “NO READING,” not “BAY CLEAR.”

What if the display itself stops updating? An indicator can't prove its own condition just by showing the same green mark. On a computer, a disconnected or expired status view should show that it can't confirm the bay. An LED going dark on a device with no power does not supply a new reading. For the tabletop exercise, the rule is simple: if you cannot see a current cue, check the bay directly. This is a learning device for a box, not a parking aid rated for a real vehicle.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-06-cue-cards.svg" width="480" height="300" loading="lazy" decoding="async" alt="Three cue cards: a close box means pause; a fresh clear reading means move the box; no usable reading means check the bay yourself.">
  <figcaption>Read the state and the action together. None of these cards needs color to tell you what to do.</figcaption>
</figure>

## After listening: compare two cues on the same cases

You need paper and a pen. No new board, screen or parts are required. Make three cards with the labels above. For the light-only version, use two paper marks: a filled circle for lit and an empty circle for dark.

1. Pick three cases: the box is near during the dark part of the pulse; the bay is clear with a fresh reading; the report has expired. In the light-only version, all three have a dark circle.
2. If someone is available, show one case at a time for one second and ask, “What would you do next?” Don't explain the legend before the first attempt. Write down what they say. Then repeat with the labeled cards in a different order. If you're working alone, do the same comparison on paper and treat it as a design check, not feedback from another person.
3. Run a negative case. Show “BAY CLEAR” and then reveal that it is an old message. The expected action changes to “CHECK THE BAY.” If your design still looks confidently clear, revise how it shows freshness before you adjust its colors.
4. Recheck with a black-and-white photo or a grayscale drawing. Look for a clear action in each card without its color. If words are hard to read at the normal viewing distance, fix placement and size before adding detail.

**Expected design comparison:** one dark frame is compatible with all three cases. The three labeled cards give different actions. This does not predict how quickly a person will read them or prove the words will work in bright light. The observation above is the next check for that.

### Prototype the cue without changing the wiring

Feed the state from Lesson 04 and the freshness decision from Lesson 05 into a separate cue function. To try it on your computer, save this as `cue.py` and run `python3 cue.py`. The function takes a state and a flag that says whether the current report can still be used. The flag is a practice input here; the real firmware would compare against its last report time.

~~~python
def cue(state, fresh):
    if not fresh or state not in ("clear", "present"):
        return "NO READING", "CHECK THE BAY"
    if state == "present":
        return "BOX NEAR", "PAUSE"
    return "BAY CLEAR", "MOVE THE BOX"


assert cue("present", True) == ("BOX NEAR", "PAUSE")
assert cue("clear", True) == ("BAY CLEAR", "MOVE THE BOX")
assert cue("unknown", True) == ("NO READING", "CHECK THE BAY")
assert cue("clear", False) == ("NO READING", "CHECK THE BAY")
assert cue("present", False) == ("NO READING", "CHECK THE BAY")
assert cue("unexpected", True) == ("NO READING", "CHECK THE BAY")
assert len({cue(s, True)[1] for s in ("present", "clear", "unknown")}) == 3

print("7 cue checks passed")
~~~

On the existing board, you could keep the LED as an attention cue and print the two words or phrases in the Serial Monitor first. Print when the text changes, not for every loop pass. That is enough to check the state-to-message mapping without adding a display. A separate interface would still need its own way to stop showing stale information if the connection drops.

**Speak it through:** Someone sees an unlit LED and says the bay is clear. What else could be happening? How would you change the interface before you order another part?

<details>
<summary>Check your explanation</summary>
<p>A dark frame could be a gap in a pulse, a clear reading, missing input or loss of power. Keep the light for attention, and show the action with a current status. If the status cannot be confirmed, ask the person to check the bay.</p>
</details>

**Remember: attention is not an instruction.** A cue is useful when someone can tell what to do next.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a one-glance comparison, grayscale cue cards and an offline test for stale and uncertain readings.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-06)
