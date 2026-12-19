---
layout: default
title: "Compare the Rule Before Choosing AI"
description: "Use a tabletop guide and six paper cases to compare a distance rule with a second signal. Count false cues, missed cues and late cues separately."
permalink: "/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review, offline comparison and negative control checked in Python, diagram inspected. No sensor, vision model or participant tested."
search_intent: "how to compare a sensor threshold and a second signal before choosing edge AI"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
primary_topic: "physical-product-engineering"
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/from-readings-to-states/
  - /labs/from-electronics-to-product/from-a-signal-to-a-business-event/
source_links:
  - title: "Edge Impulse: Model testing on held-out test data"
    url: https://docs.edgeimpulse.com/studio/projects/model-testing
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--compare-the-rule-before-choosing-ai.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Readings to States"
    url: "/labs/from-electronics-to-product/from-readings-to-states/"
  - type: "related_topic"
    title: "From a Signal to a Business Event"
    url: "/labs/from-electronics-to-product/from-a-signal-to-a-business-event/"
# ai-discovery-managed:end
---
# Compare the Rule Before Choosing AI

**From Electronics to Product · Module 04 · Lesson 11**

**Principle: start with the simplest rule that can see what matters.** If two situations look identical to your sensor but need different decisions, changing the threshold cannot tell them apart. Find the missing observation before adding a model.

## The problem: the guide lights up for the wrong thing

Put yourself back at the [tabletop parking guide](/labs/from-electronics-to-product/from-a-signal-to-a-business-event/). Its original job was to say when a cardboard box reached the mark. A distance sensor and a light were enough to try that idea. Now change the job. The guide sits at a sorting bench, where an operator wants a cue only when a tray of the right kind reaches the mark. A spare piece of cardboard can be at exactly the same distance as the tray. If both stay there for the same time, neither a narrower distance threshold nor a longer wait separates them.

I would ask the operator to show me those two situations side by side. Which difference can they see that the device cannot? Perhaps the right tray always has a tab at one corner. If we design the guide so the tab must reach a marked slot, the slot gives us a second observation. In the paper exercise, a reader simply writes “yes,” “no,” or “unknown” for the tab. A physical design might use a suitably placed switch, but the exercise does not need one. The point is to make a business distinction observable, not to add electronics for its own sake.

## Compare the same situations, not two demonstrations

Think through four cases before looking at code. The right tray arrives and both signs are clear. The cardboard scrap arrives with no tab. A right tray arrives, but the tab is hidden. A right tray arrives, and the tab takes too long to confirm. If your test only contains the first two, the extra signal looks like a clean win. The other two tell you what that extra signal costs the operator.

Use a separate answer key. For example, label the tray type on the back of each case card before writing the sensor observations on the front. The person scoring can read the back, but the program can use only the front. If you let the tab decide which trays are correct in the answer key, the tab rule will look better by definition. And for timing, start the clock at the same point for both designs. In the exercise it is the moment the object reaches the mark. Count wrong cues, missing cues and late cues separately. A light that eventually comes on may still miss the moment the operator needs it.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-11-rule-comparison.svg" width="480" height="330" loading="lazy" decoding="async" alt="A tray and a cardboard scrap both give a near reading. The second observation, whether the tray tab is present, distinguishes the two examples. An unknown tab gives no automatic cue and calls for manual review.">
  <figcaption>Equal distance is not equal evidence. The additional observation can help, but it introduces its own unknown and timing cases.</figcaption>
</figure>

## When a model might earn a place

If we can control the shape of the trays, I would try the tab or a mechanical guide first. A visual mark that a simple camera program can read is another option in a fixed scene. If trays vary too much for a tab or mark, image classification may help. That means a program looks at an image and estimates which class it belongs to. It needs input where the difference is visible, examples to learn from, and tests it did not learn from. It does not follow that a camera must replace the existing sensor. Distance might still tell the device *when* to look, while the camera helps decide *what* is there.

There are practical constraints before that step: lighting, the field of view, what the camera will capture and how long it takes before the operator receives a useful signal. On a real bench, I would test new trays and sessions, not just nearby frames from the same recording. Try changes in angle, lighting and worn markings. Check whether an unrecognised object can reach manual review, then measure delay with the actual device and cue. [Edge Impulse's model-testing guide](https://docs.edgeimpulse.com/studio/projects/model-testing) shows one way to evaluate held-out examples if you get that far. There is no model or camera in the exercise below.

The second signal is not a winner by default. If a wrong cue is cheap to correct but an operator gets stopped on a quarter of the good trays, the change may not pay off. If a wrong cue sends a tray down the wrong path, rejecting uncertain cases could make sense, as long as manual review is usable. Write those priorities before you compare results. Otherwise it is too easy to choose the metric that makes your preferred design look good.

## After listening: run six test cards

For the bench context in this exercise, the cue has to appear within **300 milliseconds** of arrival. That is a teaching constraint, not a measurement or a recommendation for a real product. Read the six rows in the Python example as paper cards. Each card has an answer agreed from the tray the operator placed, observations for the two rules, and example arrival-to-observation times. Use a stopwatch only if you build and measure a real setup later.

Both rules are given the same distance observations. The second rule is also given the tab observation. It must wait for both results, so the time to a positive cue is the later of the two. If the tab is unknown, the second rule sends the case for manual review, with no automatic cue. **The contrast tests the design of a rule, not the accuracy of any sensor, switch or camera.**

To repeat the comparison, save the example as <code>compare_cues.py</code> and run <code>python3 compare_cues.py</code> with Python 3.10 or later.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Case:
    name: str
    correct_tray_at_mark: bool
    near: bool
    tab: bool | None
    distance_ms: int
    tab_ms: int


cases = [
    Case("right tray",       True,  True,  True,  120, 180),
    Case("cardboard scrap",  False, True,  False, 120, 170),
    Case("hidden tab",       True,  True,  None,  120, 210),
    Case("tab read late",    True,  True,  True,  120, 380),
    Case("mark still clear", False, False, False, 120, 160),
    Case("ordinary tray",    True,  True,  True,  110, 150),
]


def distance_only(case):
    return ("CUE", case.distance_ms) if case.near else ("NO_CUE", None)


def distance_and_tab(case):
    if not case.near or case.tab is False:
        return "NO_CUE", None
    if case.tab is None:
        return "REVIEW", None
    return "CUE", max(case.distance_ms, case.tab_ms)


def score(rule, deadline_ms=300):
    result = dict(on_time=0, false=0, missed=0, late=0, review=0)
    for case in cases:
        answer, at = rule(case)
        if answer == "REVIEW":
            result["review"] += 1
        if case.correct_tray_at_mark:
            if answer != "CUE":
                result["missed"] += 1
            else:
                result["on_time" if at <= deadline_ms else "late"] += 1
        elif answer == "CUE":
            result["false"] += 1
    return result


baseline = score(distance_only)
alternative = score(distance_and_tab)
assert distance_only(cases[0]) == distance_only(cases[1])
assert distance_and_tab(cases[1]) == ("NO_CUE", None)
assert distance_and_tab(cases[2]) == ("REVIEW", None)
assert distance_and_tab(cases[3]) == ("CUE", 380)
assert baseline == dict(on_time=4, false=1, missed=0, late=0, review=0)
assert alternative == dict(on_time=2, false=0, missed=1, late=1, review=1)
assert score(distance_and_tab, deadline_ms=400)["late"] == 0
assert score(distance_and_tab, deadline_ms=400)["missed"] == 1
print("Distance only:", baseline)
print("Distance and tab:", alternative)
~~~

**Expected result:** the distance rule gives four timely correct cues and one false cue. The tab rule removes that false cue, but gives two timely correct cues, one missed cue and one late cue. The single manual review is also the missed cue for the hidden tab; do not add it as a second error. If you change the deadline to 400 milliseconds, the late cue becomes timely but the missed cue remains. That is a changed requirement, not a faster device.

Before choosing what to build, try to make the tab easier to observe. Then compare again with fresh cards, including other objects with a similar-looking tab, rather than assuming the tab identifies every tray. If manual review is not a viable fallback, improve the physical design before making an unknown reading a normal part of the workflow.

**Speak it through:** The tray and the scrap have the same distance reading. How would you explain which part of the problem needs a new observation, and which part only needs a better rule?

<details>
<summary>Check your explanation</summary>
<p>The distance rule cannot distinguish equal inputs. Try adding evidence, such as a marked tab, or simplifying the physical setup. Once the extra information is available, a simple rule can often use it. Compare false cues, missed cues and delays on the same labelled cases before choosing a model.</p>
</details>

**Remember: same reading, different decision? Find the missing signal.**

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added an illustrated distance-versus-tab comparison and an offline exercise for false, missed, late and manual-review outcomes.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-11) · [Next: Build for the day it fails](/labs/from-electronics-to-product/#lesson-12)
