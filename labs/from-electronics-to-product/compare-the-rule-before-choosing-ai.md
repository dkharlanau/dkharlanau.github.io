---
layout: default
title: "Compare the Rule Before Choosing AI"
description: "Use a tabletop guide and six paper cases to compare a distance rule with a second signal. Count false cues, missed cues and late cues separately."
permalink: "/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-27
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and primary source review, original two-rule and extended three-design offline comparisons executed in Python, both diagrams inspected. No sensor, trained vision model, participant, memory or latency benchmark tested."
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
  - title: "OpenCV — Detection of ArUco markers"
    url: https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html
  - title: "LiteRT for Microcontrollers"
    url: https://developers.google.com/edge/litert/microcontrollers/overview
  - title: "Python 3.12: monotonic time"
    url: https://docs.python.org/3.12/library/time.html#time.monotonic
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

**Principle: start with the simplest rule that can see what matters.** Intelligence in a product begins with information. If two situations look exactly the same to a sensor but require different decisions, we cannot solve the problem by changing the software alone. The device needs a better observation, a better physical design, or perhaps both.

## The problem: the guide lights up for the wrong thing

Return to the [tabletop parking guide](/labs/from-electronics-to-product/from-a-signal-to-a-business-event/) from our earlier lessons. It originally had a straightforward purpose. When someone moved a cardboard box to the mark, an ultrasonic distance sensor and a small electronic board helped the person recognise that position. The board confirmed the state and switched on an LED. We did not need to identify the box.

Now put the guide at a sorting bench. The operator wants the light only when the correct kind of tray reaches the mark. Someone leaves a scrap of cardboard in the same position. Both objects are ten centimetres from the sensor, both stay there for the same amount of time, and both give the same distance measurements. The device lights up for both, even though the operator would like different results.

Is this a bad sensor? Not necessarily. It measures distance, and the distance is the same in both cases. The problem is that we have changed the meaning of the requested decision without changing what the device can observe. Moving the threshold from eleven to ten centimetres does not help if both objects are ten centimetres away. Waiting for three measurements instead of two may improve stability, but it does not establish which object is there.

Before I think about AI, I want to know what a person notices when they identify the correct tray. Perhaps all the trays have a small tab in the same corner. The piece of cardboard does not. With a simple physical guide, the tab can be made to line up with a slot. A switch or an optical sensor placed at the slot could detect that additional feature. The distance signal tells us that something has reached the mark. The tab signal tells us something about its shape. Now a simple rule can combine those two observations.

Here is a particularly useful way to think about electronics. A component has a physical property it responds to, and the program receives a representation of that response. A distance sensor does not return the meaning of an object. A switch does not return the word correct. It reports a condition at its position. The program can interpret both readings only within the assumptions of the design. A wrong tray with a similar tab could still be accepted. So the mechanical shape, location of the switch and the set of objects that can reach the guide matter as much as the code.

A physical change can sometimes remove the uncertainty more cheaply than a second sensor. If the sorting tray fits into a particular shape and the wrong object cannot fit, the shape itself does part of the work. A simple jig, a fixed support that positions the tray, can make the sensor readings more repeatable. It must also be easy for the operator to use. A perfectly precise slot that makes people struggle with every tray might be a poor product even if it solves the technical classification problem.

## Compare the same situations, not two demonstrations

We can test that design on paper before changing the electronics. Take a right tray with a visible tab, the cardboard scrap without one, a right tray whose tab is hidden and another right tray whose tab takes too long to confirm. Establish the expected answer independently, based on which tray the operator actually placed. Do not let the sensor reading define whether the tray is correct. Otherwise the rule that uses that sensor would win by definition.

The distance-only rule will give a cue for every object that reaches the mark. It can be fast and simple, but it will accept the wrong object. The second rule checks distance and tab together. It should reject the scrap, but it may leave the operator waiting when the tab cannot be observed. If the tab appears later than the deadline, a correct cue is no longer a useful timely cue. In an actual product, an old positive result should not light the display for another object.

This is the difference between a technical demonstration and a comparison. A demonstration of the second rule might show two correctly classified objects. A comparison asks both designs to deal with the same cases, including failures. We record four things: correct cues delivered on time, false cues for the wrong object, missed cues for the right object, and late cues. When the system cannot decide, we also record a request for review. That review may be a missed automatic cue for a good tray. It is not an additional object or a second error to add to the same case.

The cost of those outcomes determines what we build. At a desk where a person checks each tray individually, an occasional review may be easy. On a busy line, a review could interrupt the flow of work. A false cue could send the wrong tray to the wrong station. Neither quantity is automatically more important than the other. Agree on the priority before looking at the scores. Then a team can compare two designs using the same rule rather than change its priorities to match a favourite technology.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-11-rule-comparison.svg" width="480" height="330" loading="lazy" decoding="async" alt="A tray and a cardboard scrap both give a near reading. The second observation, whether the tray tab is present, distinguishes the two examples. An unknown tab gives no automatic cue and calls for manual review.">
  <figcaption>Equal distance is not equal evidence. The additional observation can help, but it introduces its own unknown and timing cases.</figcaption>
</figure>

## When a model might earn a place

There is a third way to obtain the information our distance sensor is missing. We can add a camera. Instead of one distance value, the camera supplies an image, which is a grid of pixels representing the light that reached it. An image can contain information about the shape of the tray, its markings and its position. But it can also contain shadows, background objects, reflections and someone's hand moving through the scene.

A camera does not automatically mean AI. If we can print a distinctive mark on the right trays, a standard computer vision program may be enough. OpenCV, for example, can detect square visual markers from a specified set of codes. A marker that cannot be read is still an unknown result. This technique works by designing a recognisable feature and detecting it, rather than learning the appearance of every tray from examples. If it satisfies the operator's need, we have no reason to replace it with a neural network.

If there are many permitted tray shapes and markings cannot be introduced, a learned image classifier may be useful. It accepts an image or part of an image and produces scores for categories it was trained to recognise. In a fixed scene with one object at the mark, classification might be sufficient. If several objects can appear at once and the program needs to identify where each one is, object detection is a different task. It can supply locations as well as categories. Start with the problem we intend to solve, because a more complex model often needs more data and more processing.

How does the learned approach work technically? First prepare examples of the input and the expected category. The training program adjusts the model's internal parameters, often called weights, so its output becomes better at predicting the supplied labels. Training can be done on a separate computer. On the workbench, the deployed model performs inference. That means it executes the learned calculation on a new image and returns a result. It does not have to learn again every time a tray moves to the mark.

The camera and model need an agreed input format. A small classifier may expect an image of a fixed width and height, with a particular number of colour channels and a specific scale for the pixel values. Preparing that input is called preprocessing. The program might crop the area around the mark and resize it, but if the crop removes the corner that distinguishes the trays, the model cannot recover that evidence. Use the same intended preprocessing when training, testing and running the device.

The result has another boundary. A high score for the correct-tray category is not a proof of correctness, and a score of ninety percent does not necessarily mean that ninety out of a hundred decisions like this will be correct. Model scores need independent evaluation. A rule in the application can choose to show a cue only above a chosen boundary, send low scores to a no-cue state and send uncertain or invalid inputs to review. A wrong object that receives a high score is still a false cue, even though the score is high. A threshold is a design choice about the use of the prediction, not a replacement for the sensor and training evidence.

One interesting architecture is to keep the distance sensor. It tells the device when something is at the mark and can help trigger the camera processing. The camera and classifier tell the application something about the kind of object. The application combines the observations, checks whether the result is usable, and decides what to show. If the camera cannot respond, the distance reading does not become proof that the object is the correct tray. The operator needs a clear indication that the classification has not been confirmed.

Where should this processing run? For a first experiment, a connected laptop with a camera is a sensible starting point. A Python program can use OpenCV to check a marker or a suitable local inference library to run a trained model. The microcontroller can continue reading the sensor and updating the local indicator. That lets us test the shape of the solution without assuming that our small electronics board can already process camera images.

Edge AI means that processing and inference happen close to the source, perhaps in the product itself or on a nearby computer, instead of sending every frame to a remote service. A microcontroller can run some sufficiently small models. LiteRT for Microcontrollers, for example, provides an inference runtime for supported small platforms. The entire application has to fit, not merely the model file. The firmware needs memory for image data, intermediate calculations and other tasks. Only supported model operations can run, and the particular board must support the camera and runtime.

A larger embedded computer can have more memory, more flexible camera libraries and sometimes an accelerator for inference. It may also use more power, need more space, generate more heat, and take longer to boot. It is worth avoiding an unnecessary board upgrade until we have measured the actual bottleneck. Quantization is one way to represent model values using fewer bits, which can reduce storage and memory needs and may improve speed on supported hardware. It can also change the result. Evaluate the converted model that will actually run on the product, rather than quote the accuracy of a different version tested on a laptop.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-11-edge-path.svg" width="480" height="530" loading="lazy" decoding="async" alt="Distance sensor and board establish whether an object is at the mark. A separate camera, image preprocessing and local classifier provide a category estimate. Application logic checks position, category, uncertainty and timing before giving a cue or asking for review.">
  <figcaption>The sensor and model contribute different observations. The application owns the final response; this is an architecture sketch, not a wiring diagram.</figcaption>
</figure>

How do we know whether a model is worth that extra effort? Collect examples from the physical setup where it is intended to work. Include different objects, lighting, camera positions and sessions. Keep a separate set of examples to adjust the decision rule, and reserve an independent test set for the final comparison. Several consecutive frames of the same tray are not several independent test trials. If frames from one recording are divided between training and testing, the model may have already seen nearly the same scene. A score from that test can overstate performance on a new tray.

In the final test, compare the distance rule, the physical tab rule and the model-based rule on the same independently labelled arrivals. Measure the entire interval from arrival at the mark to the visible cue. Preparing an image, waiting for a response and updating the output all take time in addition to inference. A model may recognise the tray correctly and still take too long to be useful. Record the working system's timing, not just the number reported by a model engine. The original six-card exercise teaches that distinction. The expanded example compares three designs with invented inputs and timings to test the decision logic, not to benchmark actual equipment.

Keep the camera pointed at the necessary work area, rather than collecting everything in the room. Decide which images, if any, need to be retained, and how to handle consent and access when real people might appear. Local inference can reduce the need to transmit raw images; it does not by itself prove that no information leaves the product. A device may have another network or telemetry function. Check the whole design. Use low-voltage equipment with compatible interfaces and keep moving parts, powered wiring and heat away from the person during physical testing. The paper and Python examples here need no hardware at all.

## A confident answer can describe the previous object

There is a failure that an accuracy score alone will not reveal. The camera sees a correct tray. While its image is being processed, the operator removes that tray and places a piece of cardboard at the same mark. The classifier finishes and reports a strong positive result. It may be completely right about the picture it received, but it is wrong to show the inspection cue now.

I would start with two questions. Which visit to the inspection point does this image belong to? And how old is the observation at the moment we use it? The first question is about identity. The second is about time. Neither question should be answered by asking the classifier to become more confident.

Once the guide establishes a fresh arrival, its control program can assign that visit a new number. Each request for image processing carries the current visit number, a frame number and the time the image was captured. Use sequential frame numbers from a single capture stream. The result comes back with a reference to that request. When a tray leaves, the current visit ends. When a new tray arrives, the number changes. If the distance reading becomes unknown, the system cannot assume the visit is still valid. After a restart, use a new session identity as well.

This gives us a useful engineering boundary. The camera worker produces an estimate. It does not decide which object the operator should inspect. The application receiving that estimate checks that the request still belongs to the current visit. This requires the guide to detect the change in occupancy reliably. If two objects can be exchanged without the presence sensor noticing, the visit number is not sufficient proof. The physical arrangement may need improvement, or the operator may have to identify the next tray explicitly.

Next look at the timeline. In an illustrative design, an arrival is recorded at time zero. The camera captures an image after forty milliseconds. The classifier returns its result at one hundred and eighty milliseconds. At that moment, the image is already one hundred and forty milliseconds old. We have not measured a camera here; those numbers are just a useful way to follow the calculation. The full response time includes waiting for the image, any queue, preprocessing, inference, and updating the display.

Use a clock intended to measure elapsed time rather than the calendar time on the screen. On a Python host, the [monotonic clock](https://docs.python.org/3.12/library/time.html#time.monotonic) is suitable for intervals on that host. Do not subtract timestamps from two different devices unless their time bases have been related and their uncertainty is understood. Also check what a camera timestamp represents. The moment a program receives a buffered frame may be later than the moment the image was exposed. An arrival time attached on receipt cannot prove the image was freshly captured.

A second image can sometimes finish processing before the first. If the newer image is negative, we must not let the older positive result turn the cue back on. Keep the last accepted frame number for the active visit, even after the display expires. A negative or unknown result from a newer valid frame changes the current indication. An outdated result cannot replace it.

Now consider what happens when the camera stops returning images. A correct cue may remain on the screen indefinitely if the code updates the display only when the model replies. The application should check the age of the last accepted observation even when no reply arrives. For our teaching guide, let a frame expire when it is two hundred and fifty milliseconds old. That is an assumed design limit, not a recommended physical setting. The visible status changes to review if no fresh result supports it. We still need a separate limit for the time from arrival to the first useful cue, which was three hundred milliseconds in the comparison exercise.

This is why queue size matters. A long first-in, first-out queue can process every image in order and still show an operator a result from the past. For an inspection cue, it may be better to keep one running request and replace the waiting image with the newest one. That reduces waiting but does not guarantee timely results. It deliberately drops observations, so it is unsuitable if every frame must be retained for a different task, such as an auditable inspection record. Measure the time from capture to display under actual workload before choosing a queue policy.

The principle I take away is that accuracy, relevance and freshness are separate properties. A model can identify the right shape in the wrong visit, or it can identify the right visit too late. Build the display around the evidence that is still useful now, not around the most recent message that happened to arrive. The cue describes the current observation; it is not a request to count the same visit again.


<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-11-frame-authority.svg" width="760" height="390" loading="lazy" decoding="async" alt="A frame captured during visit 7 cannot authorize a cue during visit 8. A newer negative frame expires at 465 milliseconds even without another result.">
  <figcaption>Prepared times: correlation rejects the result from the old visit; the display independently expires the current result.</figcaption>
</figure>

If you are building your first product, start with the visible behaviour on the desk. Can the operator distinguish the states? Can the simplest device observe what it needs? What happens when a sensor cannot give that observation? Then, and only then, compare a model with the simpler design. A camera can add information, and a model can interpret it, but neither can invent missing evidence. The most useful result may be discovering that a more carefully designed physical feature already solves the problem.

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

### Compare a local model with the same rule

The six-card exercise above compares two fixed rules. Here there are three candidates: distance only, distance and tab, and distance plus a visual classifier. We use ten new paper cases with an independent answer key. The classifier scores and timestamps are explicitly prepared values, not predictions from an actual model or measurements from a camera.

The visual rule uses fixed illustrative thresholds: a score of at least 0.80 is a candidate cue, a score at or below 0.20 means no cue, and the middle range or an invalid/missing score goes to review. The thresholds are assumed to have been selected before examining the test cards. The test does not train or calibrate the model. Every observation time is measured from the same hypothetical arrival point, and each design adds the same illustrative 20 milliseconds for updating its cue. For the comparison, a would-be late positive is counted as late; in a real product the application must suppress a stale cue independently.

Save as `compare_designs.py` and run `python3 compare_designs.py` with Python 3.10 or later. Before running it, predict the results for a wrong tray with a tab, a good tray in glare, and a wrong tray with a high visual score. Which rule fails, and why? Check the strict acceptance limits first: no false cues, at least four timely cues and at most two reviews. Then consider how a different trial requirement changes the choice without changing any observation.

~~~python
"""Compare decision rules using prepared observations, not model outputs."""
from dataclasses import dataclass, replace
from math import isfinite


@dataclass(frozen=True)
class Case:
    name: str
    correct: bool  # independent label, used ONLY by the scorer
    near: bool | None
    tab: bool | None
    distance_ms: int
    tab_ms: int
    score: float | None
    model_ms: int


CASES = [
    Case("right tray", True, True, True, 120, 150, .90, 200),
    Case("scrap", False, True, False, 120, 170, .10, 180),
    Case("hidden tab", True, True, None, 120, 210, .90, 240),
    Case("wrong tray with tab", False, True, True, 120, 150, .15, 210),
    Case("glare", True, True, True, 120, 160, .50, 180),
    Case("slow second signals", True, True, True, 120, 340, .92, 310),
    Case("mark clear", False, False, False, 120, 160, .99, 160),
    Case("unfamiliar wrong tray", False, True, False, 120, 160, .88, 220),
    Case("distance unknown", True, None, True, 120, 160, .99, 160),
    Case("camera unavailable", True, True, True, 120, 160, None, 180),
]
CUE_OVERHEAD_MS = 20  # illustrative fixed output time for every rule


def distance_rule(c):
    if c.near is None:
        return "REVIEW", None
    if not c.near:
        return "NO_CUE", None
    return "CUE", c.distance_ms + CUE_OVERHEAD_MS


def tab_rule(c):
    if c.near is not True:
        return distance_rule(c)
    if c.tab is None:
        return "REVIEW", None
    if not c.tab:
        return "NO_CUE", None
    return "CUE", max(c.distance_ms, c.tab_ms) + CUE_OVERHEAD_MS


def vision_rule(c, low=.20, high=.80):
    if not 0 <= low < high <= 1:
        raise ValueError("Invalid decision thresholds")
    if c.near is not True:
        return distance_rule(c)
    if c.score is None or not isfinite(c.score) or not 0 <= c.score <= 1:
        return "REVIEW", None
    if c.score >= high:
        return "CUE", max(c.distance_ms, c.model_ms) + CUE_OVERHEAD_MS
    if c.score <= low:
        return "NO_CUE", None
    return "REVIEW", None


def score(rule, cases=CASES, deadline_ms=300):
    result = dict(on_time=0, false=0, missed=0, late=0, review=0)
    for c in cases:
        decision, at = rule(c)
        if decision == "REVIEW":
            result["review"] += 1
        if c.correct:
            if decision != "CUE":
                result["missed"] += 1
            else:
                result["on_time" if at <= deadline_ms else "late"] += 1
        elif decision == "CUE":
            result["false"] += 1
    return result


def passes(result, max_false, minimum_timely, max_review):
    return (result["false"] <= max_false
            and result["on_time"] >= minimum_timely
            and result["review"] <= max_review)


if __name__ == "__main__":
    rules = (distance_rule, tab_rule, vision_rule)
    counts = [score(r) for r in rules]
    assert counts[0] == dict(on_time=5, false=3, missed=1, late=0, review=1)
    assert counts[1] == dict(on_time=3, false=1, missed=2, late=1, review=2)
    assert counts[2] == dict(on_time=2, false=1, missed=3, late=1, review=3)
    assert all(sum(d[k] for k in ("on_time", "missed", "late")) == 6
               for d in counts)
    assert not any(passes(d, 0, 4, 2) for d in counts)
    assert [passes(d, 1, 3, 2) for d in counts] == [False, True, False]
    assert distance_rule(CASES[0]) == distance_rule(CASES[1])
    assert tab_rule(CASES[2]) == ("REVIEW", None)
    assert tab_rule(CASES[3]) == ("CUE", 170)
    assert vision_rule(CASES[3]) == ("NO_CUE", None)
    assert vision_rule(CASES[4]) == ("REVIEW", None)
    assert vision_rule(CASES[5]) == ("CUE", 330)
    assert vision_rule(CASES[6]) == ("NO_CUE", None)
    assert vision_rule(CASES[7]) == ("CUE", 240)
    assert vision_rule(CASES[8]) == ("REVIEW", None)
    assert vision_rule(CASES[9]) == ("REVIEW", None)
    assert vision_rule(replace(CASES[0], score=float("nan"))) == ("REVIEW", None)
    assert vision_rule(replace(CASES[0], score=1.2)) == ("REVIEW", None)
    assert vision_rule(replace(CASES[0], score=.80)) == ("CUE", 220)
    assert vision_rule(replace(CASES[0], score=.20)) == ("NO_CUE", None)
    assert score(vision_rule, deadline_ms=400)["late"] == 0
    assert score(vision_rule, deadline_ms=400)["false"] == 1
    assert score(vision_rule, deadline_ms=400)["missed"] == 3
    # Flipping the independent answer key must not change the rule output.
    for rule in rules:
        assert all(rule(c) == rule(replace(c, correct=not c.correct))
                   for c in CASES)
    try:
        vision_rule(CASES[0], low=.9, high=.8)
    except ValueError:
        pass
    else:
        raise AssertionError("An invalid threshold interval was accepted")
    for rule, result in zip(rules, counts):
        print(rule.__name__, result)
    print("Three paper designs compared; strict acceptance limits: none passes.")
~~~

Expected paper results:

| Design | Timely correct cues | False cues | Missed correct cues | Late correct cues | Review requests |
|---|---:|---:|---:|---:|---:|
| Distance only | 5 | 3 | 1 | 0 | 1 |
| Distance and tab | 3 | 1 | 2 | 1 | 2 |
| Distance and illustrative model | 2 | 1 | 3 | 1 | 3 |

The table contains no measured performance. The ten labels include six correct arrivals. For each rule the timely, missed and late correct cues add up to six. A review overlaps a missed automatic cue when the tray is correct. The physical rule misses a hidden tab; the candidate classifier handles that case in the fixture but misses glare and a missing camera result. It also accepts a wrong tray whose prepared score is high. The strict limits reject all three. With illustrative acceptance of at most one false cue, three or more timely cues and at most two reviews, only the tab rule qualifies. Neither result establishes suitability for a real device.

Change the high threshold comparison from inclusive to exclusive; the score of exactly 0.80 should fail its assertion. Restore it, then omit the fixed output time and note the failure of the time assertions. Use the stricter limit again and explain why loosening the requirement does not make the program faster. Do not tune thresholds on a final holdout and then reuse that same holdout as independent evidence of success.

For a real first implementation, see [OpenCV marker detection](https://docs.opencv.org/4.13.0/d5/dae/tutorial_aruco_detection.html), [Edge Impulse image classification](https://docs.edgeimpulse.com/tutorials/end-to-end/image-classification), [its model testing workflow](https://docs.edgeimpulse.com/studio/projects/model-testing), and [LiteRT for Microcontrollers](https://developers.google.com/edge/litert/microcontrollers/overview). Choose a documented compatible board and camera, and measure actual end-to-end latency, memory, power and failure behavior before claiming a deployment is fit. No hardware, footage, trained model, quantization or production latency was tested here.

**Teach it back:** why might a mechanical tab outperform a small neural network for this job? Explain what information the camera adds and why the confidence score alone cannot drive the cue.

### Test who owns the current observation

Save this separate example as `frame_gate.py` and run `python3 frame_gate.py`. The times represent trusted request and capture metadata on one hypothetical host clock. The app owns a different visit number when it can confirm a new object, and a different session on restart. Nothing here captures images or operates a physical output. The frame sequence is assigned by the capture stream, not produced by the model. The example represents a passive cue, not a safety or motion controller.

Predict the display at 289 and 290 milliseconds. Then predict whether a positive frame from visit seven can change a negative display during visit eight. The first useful cue must arrive by 300 milliseconds inclusive; the last accepted observation expires at an age of 250 milliseconds. A positive cue that was timely can be refreshed by newer valid evidence for the same visit. The example never counts visits, and a changed cue must not create a second business event. If the real user must inspect after a deadline or the same visit remains in place, design that requirement explicitly.

~~~python
"""Prepared single-clock observations for a passive tabletop cue; no camera or motor."""
from dataclasses import dataclass, replace

MAX_AGE = 250  # expires at this age, milliseconds
FIRST_CUE_DEADLINE = 300  # latest acceptable first positive, inclusive


@dataclass(frozen=True)
class Visit:
    session: str
    number: int
    arrival_ms: int
    present: bool | None


@dataclass(frozen=True)
class Observation:
    session: str
    visit: int
    frame: int
    captured_ms: int | None
    correct: bool | None


@dataclass(frozen=True)
class Memory:
    last: Observation | None = None
    positive_seen: bool = False


def belongs(visit, observation):
    return (visit.present is True and observation.session == visit.session
            and observation.visit == visit.number)


def fresh(visit, observation, now):
    return (belongs(visit, observation)
            and type(observation.frame) is int and observation.frame >= 0
            and type(observation.captured_ms) is int
            and visit.arrival_ms <= observation.captured_ms <= now
            and now - observation.captured_ms < MAX_AGE
            and (observation.correct is None or type(observation.correct) is bool))


def accept(visit, memory, result, now):
    """The application receives trusted request metadata, not a model's timestamp."""
    # New visits use new memory. Do not transfer a previous frame watermark.
    if memory.last is not None and not belongs(visit, memory.last):
        memory = Memory()
    if not fresh(visit, result, now):
        return memory
    if memory.last is not None and result.frame <= memory.last.frame:
        return memory
    if result.correct is True and not memory.positive_seen:
        if now - visit.arrival_ms > FIRST_CUE_DEADLINE:
            # Retain the sequence, but do not issue a first inspection cue late.
            return Memory(replace(result, correct=None), False)
    return Memory(result, memory.positive_seen or result.correct is True)


def display(visit, memory, now):
    # Call from the display loop even when the worker has not replied.
    if visit.present is False:
        return "CLEAR"
    if memory.last is None or not fresh(visit, memory.last, now):
        return "REVIEW"
    if memory.last.correct is True:
        return "INSPECT"
    if memory.last.correct is False:
        return "WRONG_TRAY"
    return "REVIEW"


if __name__ == "__main__":
    a = Visit("run-1", 7, 0, True)
    first = Observation("run-1", 7, 1, 40, True)
    m = accept(a, Memory(), first, 180)
    assert display(a, m, 180) == "INSPECT"
    assert display(a, m, 289) == "INSPECT"
    assert display(a, m, 290) == "REVIEW"  # expiry without another reply
    assert display(a, m, 310) == "REVIEW"
    assert display(replace(a, present=False), m, 180) == "CLEAR"
    assert display(replace(a, present=None), m, 180) == "REVIEW"
    b = Visit("run-1", 8, 200, True)
    assert display(b, m, 230) == "REVIEW"
    assert accept(b, m, first, 230) == Memory()
    second = Observation("run-1", 8, 0, 215, False)
    n = accept(b, Memory(), second, 250)
    assert display(b, n, 250) == "WRONG_TRAY"
    assert accept(b, n, first, 260) == n
    c = replace(b, session="run-2")
    assert accept(c, n, second, 260) == Memory()
    assert display(c, n, 260) == "REVIEW"
    unknown = replace(second, frame=2, captured_ms=235, correct=None)
    newer = accept(b, n, unknown, 270)
    assert display(b, newer, 270) == "REVIEW"
    old_positive = replace(second, frame=1, captured_ms=220, correct=True)
    assert accept(b, newer, old_positive, 280) == newer
    assert accept(b, newer, old_positive, 490) == newer  # watermark survives expiry
    valid_positive = replace(second, frame=3, captured_ms=280, correct=True)
    p = accept(b, newer, valid_positive, 300)
    assert display(b, p, 300) == "INSPECT"
    fresh_negative = replace(valid_positive, frame=4, captured_ms=305, correct=False)
    q = accept(b, p, fresh_negative, 320)
    assert display(b, q, 320) == "WRONG_TRAY"
    assert accept(b, q, valid_positive, 330) == q
    assert accept(b, q, replace(fresh_negative, frame=5, captured_ms=None), 330) == q
    assert accept(b, q, replace(fresh_negative, frame=5, captured_ms=331), 330) == q
    assert accept(b, q, replace(fresh_negative, frame=5, captured_ms=199), 330) == q
    assert accept(b, Memory(), replace(fresh_negative, frame=True), 330) == Memory()
    assert accept(b, q, replace(fresh_negative, frame=5, correct=1), 330) == q
    assert accept(b, Memory(), replace(second, correct=True), 465) == Memory()
    near_deadline = replace(second, captured_ms=480, correct=True)
    assert display(b, accept(b, Memory(), near_deadline, 500), 500) == "INSPECT"
    late = accept(b, Memory(), near_deadline, 501)
    assert display(b, late, 501) == "REVIEW"
    assert not late.positive_seen and late.last.frame == near_deadline.frame
    # A timely positive may be refreshed after the first-cue deadline, but not indefinitely.
    updated = accept(b, p, replace(valid_positive, frame=4, captured_ms=510), 520)
    assert display(b, updated, 520) == "INSPECT"
    assert display(b, updated, 760) == "REVIEW"
    print("29 prepared frame and display checks passed.")
~~~

**Expected result:** 29 prepared checks pass. The old positive cannot replace a new visit or a newer frame; a valid negative or unknown result changes the display; the cue expires even without another callback. Change `< MAX_AGE` to `<= MAX_AGE` and observe the assertion at 290 milliseconds fail. Remove the visit check and the prior arrival can contaminate the current one. These checks exercise application logic, not measured model accuracy, clock synchronization, camera buffering, physical presence detection, or hardware performance.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-27">2026-12-27</time><span>Added a camera-result authority timeline and a passive display gate with visit identity, frame order and independent expiry. Executed prepared Python checks; no camera or hardware test.</span></li>
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the read-aloud foundations of local vision and Edge AI, added a conceptual path diagram and three-design comparison with explicit uncertainty and acceptance limits.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added an illustrated distance-versus-tab comparison and an offline exercise for false, missed, late and manual-review outcomes.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-11) · [Next: Build for the day it fails](/labs/from-electronics-to-product/#lesson-12)
