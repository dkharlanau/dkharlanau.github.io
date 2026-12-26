---
layout: default
title: "When a Reading Can Be Trusted"
description: "Learn how to compare sensor readings with a ruler, spot a shifted result, and test a decision band before relying on a threshold."
permalink: /labs/from-electronics-to-product/when-a-reading-can-be-trusted/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-21
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and NIST reference review, with host-side checks of the illustrated decision rule. No physical measurements claimed."
search_intent: "how to check sensor repeatability and set a distance threshold"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/industrial-ai/
  - /labs/from-electronics-to-product/a-sensor-is-making-a-measurement/
source_links:
  - title: "NIST Engineering Statistics Handbook: What is a check standard?"
    url: https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm
  - title: "NIST Engineering Statistics Handbook: Issues in calibration"
    url: https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc31.htm
  - title: "Arduino smoothing example"
    url: https://docs.arduino.cc/built-in-examples/analog/Smoothing/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--when-a-reading-can-be-trusted.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "A Sensor Is Making a Measurement"
    url: "/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/"
# ai-discovery-managed:end
---
# When a Reading Can Be Trusted

**From Electronics to Product · Module 01 · Lesson 03**

**Principle: check a fixed reference before trusting a change.** A sensor can produce a steady stream of numbers without telling the truth about the physical world. Before we use a reading to make a decision, we need to know how it behaves when nothing changes, how it responds when something really changes, and whether it still measures the same thing when we return to a known position.

In the previous lesson we converted an ultrasonic echo time into centimetres. We had a result with a unit, we knew what a missing pulse meant, and we could explain the calculation. But there is another difficulty. Imagine a small parking guide on your desk with a cardboard car and a red light that should appear when the car gets too close to the back wall. You measure ten centimetres with a ruler and put the car on a tape mark. The sensor reports 9.8, then 10.1, then 9.9 centimetres. When the program compares each number with ten, the light flickers. You could change the program to show fewer decimal places. You could buy a more expensive sensor. You could average the numbers. Before doing any of these things, ask what caused the difference and how much it matters.

## The difference between a ruler and a reading

Suppose two friends measure the length of the same piece of cardboard. The first friend obtains measurements close to ten centimetres, but they vary a little each time. The second obtains almost exactly eleven centimetres every time. Which friend measures better? The answer depends on which property you are asking about. The second friend's readings are more consistent. The first friend's readings agree better with the reference length. If we choose the second method simply because the results look stable, we may select the method that is farther from the correct value.

Engineers use the word repeatability for the ability to obtain close results when repeating a measurement under the same conditions. Precision is a related idea, referring to the agreement between repeated measurements under stated conditions. Accuracy is about agreement with the quantity being measured, normally assessed against a suitable reference. A systematic difference from a reference is evidence of possible bias. The actual true value may be unknown, so we need to be careful not to treat a cheap ruler or a single measurement as absolute truth. This is why the measurement setup is part of the problem, not just the electronics.

There is another word worth understanding: resolution. Suppose the display can show 10.13 centimetres rather than 10.1. We have more visible digits. Have we improved the sensor's accuracy? No. A tiny display step, a fine ADC code or a high timer resolution tells us how finely we can represent a value, not whether that value agrees with reality. We learned in the previous lesson that the conversion from echo duration to distance depends on the speed of sound and where the reflection comes from. Extra decimal places do not remove those effects. I would rather show a tenth of a centimetre with an honest description of its limits than two decimals that imply an accuracy we have not established.

Now look at some illustrative readings. The same flat target at the ten-centimetre reference gives five results: 9.8, 10.1, 9.9, ten and 10.2. The smallest is 9.8, the largest 10.2, and the middle value after sorting is ten. The spread, the distance between the smallest and largest result, is 0.4 centimetres. Later, we bring the target back to the same mark. This time the readings are 10.8, 10.9 and 10.8, with one missing echo. The middle of the valid readings is 10.8. The spread is now only 0.1 centimetres. The second set is grouped more tightly, but the observed offset from the reference has grown to 0.8 centimetres. And we lost a reading. Those are three different observations that deserve separate places in the record.

The point is not that a small spread is bad. It is that spread alone cannot tell you whether the sensor is measuring the right quantity. A stable but shifted result is particularly dangerous to trust because it looks so convincing. The original diagram in this lesson shows the two groups on one scale. Notice that the narrower group lies farther from the ruler mark. If we kept only the spread in our log, we would never see that problem.

## Make a small reference station

The simplest measurement instrument for this course begins with a piece of cardboard, a flat target, a ruler and a few marks on a desk. Fix the sensor so it cannot rotate or move as you bring the target closer. Start the ruler from the same physical reference face each time. A sensor enclosure can have some depth between its front edge and the sensing surface. If you take one reference from the enclosure and another from the receiver, you have changed the definition of distance without changing the sensor. Mark the chosen reference point and use it consistently.

A check standard in a professional measurement process is a sufficiently stable reference that is measured repeatedly to expose changes in that process. The [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm) explains this approach. A cardboard target and a ruler can serve as a teaching reference for the same idea, but do not make a calibrated measurement station from them. For our learning device the test is enough to expose obvious problems, such as a loose mount, an unstable reflection or a large systematic difference.

Start with the target at a known position, then keep all parts still. Record the readings in order, including missing ones. This is important because sorted numbers show spread, but their order can reveal a gradual shift. Move the target to a clearly nearer mark, then to a farther mark, and repeat the observations. Finally, return to the first mark. Suppose the first group at twenty centimetres agrees with the ruler, the group at forty centimetres also agrees, but after moving the target back to twenty you get twenty-two. Before changing a number in the program, check whether the sensor was bumped, the target rotated or the reference face changed. A new value at the old mark tells us the measurement process has changed or the setup does not reproduce the same position. It does not establish the cause.

This is an enjoyable way to debug a product because it reduces the number of possible explanations. Change one thing at a time. If you change the angle, the distance, the enclosure and the program in one session, even a better result cannot tell you which change made the difference. Write down the board and sensor type, mounting, distance mark, raw value and converted estimate. A Serial Monitor or Serial Plotter is enough for a first Arduino build. If you need to compare runs later, save the readings with their timestamps and the setup identity in a CSV file. A spreadsheet can plot the raw samples by time and mark the reference line. You do not need to start with a machine learning tool just to learn whether a sensor stays close to a ruler mark.

## Calibration is not a cosmetic correction

There is a tempting response to a shifted measurement. Subtract the observed offset in code and move on. Sometimes a correction is a reasonable part of a calibration procedure. But first ask whether the offset is constant over the intended range and over the conditions in which you use the product. If the ruler says ten centimetres and the measurement says eleven, subtracting one makes that point look good. Suppose the ruler says thirty centimetres and the measurement says thirty-three. After the same correction, the estimate remains thirty-two. You have improved one point and left a substantial error elsewhere. In this case a proportional effect, a nonlinear response or a difference in the setup may be involved. You need more evidence to decide.

Compare two or more reference positions across the part of the range the product actually uses. If the differences at ten and thirty centimetres both amount to one centimetre, a constant offset is a plausible candidate, not an established rule for every position. Apply the proposed correction to a separate reference position which did not determine it, and check the result. Return to a known mark later rather than relying forever on the original result. Keep the original values and the version of the correction so the effect can be traced. The [NIST introduction to calibration](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc31.htm) relates instrument response to reference standards. Our workshop exercise borrows that discipline but cannot claim a formal calibration or establish measurement uncertainty.

The difference between correction and calibration also prepares us for more complex sensing. Consider a camera-based desk device that estimates the angle between two body landmarks. It might show a very steady angle as you sit near it, but that angle can depend on where the camera is mounted, which landmarks are visible and how the image is projected. Recording a neutral reference position is useful. It is not proof of clinical accuracy or of a person's health. A change in camera position can make the old reference unsuitable. The lesson is the same as with a ruler: keep the definition of the observation and its reference together.

## When a number is close to a decision boundary

We need a practical way to use measurements that are imperfect. Return to the cardboard parking guide. Let ten centimetres be the line between near and far in a simple non-safety teaching exercise. An estimate of 9.8 points to the near side, but it is only two millimetres below the line. If the measurement can differ from the target position by half a centimetre under the conditions being considered, we cannot confidently place the actual position on either side of that line.

For a paper exercise, assume a symmetric error allowance of half a centimetre. This is a chosen teaching value, not a measured bound for an ultrasonic module. Picture an interval five millimetres on either side of each estimate. For an estimate of 8.8 centimetres, the interval is 8.3 to 9.3. Every point in that interval lies below ten. At 10.1 centimetres the interval runs from 9.6 to 10.6 and crosses the line. At 11.2 centimetres the interval runs from 10.7 to 11.7, all beyond the line. If we agree that any interval touching the limit should require a check, the three outcomes are near, check position, and far. A missing reading is a fourth outcome, no reading. We are not hiding disagreement by converting unknown into clear.

<figure>
<img src="/assets/img/from-electronics-to-product/lesson-03-decision-intervals.svg" alt="Three illustrative half-centimetre intervals around estimates of 8.8, 10.1 and 11.2 centimetres relative to the 10 centimetre decision boundary. The middle interval crosses the boundary and needs a check." width="960" height="440" loading="lazy" decoding="async">
<figcaption>Use the whole illustrative interval, not just the displayed point. These are assumed error allowances, not sensor specifications.</figcaption>
</figure>

With that symmetric allowance, the rule becomes easy to implement: readings less than 9.5 count as near, readings greater than 10.5 as far, and everything between them, including both endpoints, needs a check. You can think of the interval as the reason for the band. The two explanations are equivalent for this particular assumption. This band is not hysteresis. It does not remember an earlier decision or choose a different transition according to the direction of movement. That distinction belongs in the next lesson. Here we are asking whether one estimate provides enough evidence to decide at all.

Where does a real error allowance come from? It cannot come just from the smallest and largest of five readings. Some errors may never appear in that short sequence. Materials, temperature, mounting, target angle and the selected range can influence the result. A manufacturer may specify performance for particular conditions. A series of reference tests may provide evidence about the complete device. The consequences of a wrong decision also matter. If an acceptable allowance would make a tabletop indicator indecisive all the time, improve the mounting, use a different sensor or narrow the task. Never transfer the example band into machinery protection or a safety interlock.

## Smooth the signal without hiding the event

Now we can look at filtering, a technique that changes a series of readings to make it easier to use. Imagine that we get eighteen centimetres twice and then suddenly four centimetres. You know from the reference setup that the target stayed still. The program does not. An average of the three readings is about 13.3, which crosses a demonstration warning line at fourteen. A median is the middle value after sorting. The ordered values are four, eighteen and eighteen, so the median is eighteen. For an isolated unusual sample, the median may be more suitable than a mean. An average is helpful when the small variations around the value are the main concern. Neither algorithm knows whether a particular change was a mistake.

Try the second sequence: eighteen, eighteen, twelve, twelve, twelve. A three-sample median may stay at eighteen after the first twelve arrives, then move to twelve after the second. A filter can therefore remove a genuine short event or delay a lasting one. At a sample interval of one hundred milliseconds, waiting for a second new sample introduces another hundred milliseconds after the first new sample arrives. The physical movement may happen between samples, so this is not the complete system response time. The Arduino [smoothing example](https://docs.arduino.cc/built-in-examples/analog/Smoothing/) illustrates how to maintain a running window; a moving average still changes the shape and timing of a changing signal.

Ask yourself two questions before choosing a filter. Can it reject the particular disturbance we want to remove? Can it still reveal a real change early enough for the particular product? Use both cases in a replay with known expected results. Interrupted data deserves attention as well. If an echo is missing, the next five values must not magically fill the gap with the old reading. In our original exercise, the window is cleared on a missing sample and waits for three new valid observations. That is a deliberately simple policy; another device might preserve recent data with an explicit age and quality indication. The policy needs to be visible to the next layer, rather than silently presenting an old filtered result as a new one.

## Decide what the evidence actually supports

Here is how I would organise a small implementation. At the input boundary keep the original reading, unit, timestamp and the result of the hardware acquisition. A measurement check can expose whether the reference setup has changed or whether the reading is outside the supported range. The conversion and optional filter work on that evidence. The decision layer then receives a value, its quality information and the conditions under which it is useful. If a scheduled reference check fails, the product should not continue issuing normal near or far messages just because its current readings look calm. For a tabletop indicator it can report that a check is needed. This does not mean the device knows why the check failed.

The separate practice in this lesson models this idea with millimetres, which avoids confusing a value at the boundary with decimal rounding. It deliberately has two reference positions and checks every group for enough valid samples, a reasonable spread and agreement with the reference. If either reference fails, the new measurement is not classified as near or far. The chosen sample counts and tolerances are demonstration requirements only. The example expects reference observations supplied for the current check; it does not schedule a new check or detect expired observations by itself. What matters is the sequence of decisions: establish conditions, check the source, interpret the estimate, and then act on what it supports. A statistically validated measurement process would need much more evidence than the few values used here.

Remember three words: **still, move, return.** Still lets you see the variation of the measurement without intentionally changing the target. Move tests whether the measurement responds to the change you care about. Return compares the measurement with the reference again. Once you can explain why a tightly grouped set of readings can be wrong, why adding precision to a display is not the same as improving accuracy and why a smoother signal can hide a short event, you are ready to move from measurements to states. The next lesson will show how to use the history of confirmed observations rather than ask the indicator to decide from scratch at every sample.

## After listening

Use the same low-voltage setup as [Lesson 02](/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/), with a ruler, tape and a flat card. If the sensor lists a minimum range that excludes ten centimetres, pick another boundary and shift the test distances. Keep the sensor fixed and square to the card. Take five readings at the reference, five closer, five farther, and five at the reference again. Record missing measurements separately. Don't copy connection details between boards with different signal voltages.

**Without hardware:** The numbers below are practice inputs, not readings from a bench. Try a simple rule that calls everything below ten “near,” then repeat using this trial band: below 9.5 is near; above 10.5 is far; 9.5 to 10.5 inclusive means check position.

- Same target near the boundary: 9.8, 10.1, 9.9, 10.0, 10.2. Expect the simple rule to switch sides. All five inputs should land in the trial band.
- Move nearer: 8.5, 8.7, 8.6. All three should say near. Move farther: 11.6, 11.4, 11.5. All three should say far.
- Return to the same ruler mark later: 10.8, 10.9, 10.8. The spread is small, but the readings shift enough to say far. Stop and recheck alignment and the reference rather than trusting the verdict.

<figure>
<img src="/assets/img/from-electronics-to-product/lesson-03-ruler-reference.svg" alt="At the same 10 cm ruler mark, the first readings span 9.8 to 10.2 cm. The return readings cluster between 10.8 and 10.9 cm, farther from the ruler mark." width="384" height="184" loading="lazy" decoding="async">
<figcaption>Practice readings at the same position. The shorter bar repeats better but sits farther from the ruler mark.</figcaption>
</figure>

If the band makes the device unhelpfully indecisive, that is evidence to improve the mount, change the sensor or narrow the task. Five samples do not measure the worst error, establish safety or calibrate the hardware. Check the spread at the planned boundary as well as at the easy positions; a band chosen at one distance is not a promise about the rest of the range. NIST's [check-standard guide](https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm) explains how a repeated stable reference can expose changes in a measurement process.

### Try the decision rule in Python

Copy this into `decision_band.py` and run `python3 decision_band.py`. It uses only the Python standard library. A missing reading is represented by `None`, not zero. The code does not read a sensor; it lets you check what your decision would do before you connect it to an LED.

```python
from statistics import median


def decision(reading):
    if reading is None:
        return "no reading"
    if reading < 9.5:
        return "near"
    if reading > 10.5:
        return "far"
    return "check position"


def reference_summary(readings, ruler_cm):
    usable = [reading for reading in readings if reading is not None]
    missing = len(readings) - len(usable)
    if not usable:
        return None, None, missing
    spread = max(usable) - min(usable)
    offset = median(usable) - ruler_cm
    return round(spread, 2), round(offset, 2), missing


if __name__ == "__main__":
    still = [9.8, 10.1, 9.9, 10.0, 10.2]
    returned = [10.8, 10.9, 10.8, None]
    for label, samples in [("still", still), ("returned", returned)]:
        spread, offset, missing = reference_summary(samples, 10.0)
        print(f"{label}: spread={spread}, offset={offset}, missing={missing}")
        print(", ".join(decision(sample) for sample in samples))
```

At the first mark, the spread is 0.4 centimetres and the middle reading matches the ruler. At the same mark later, the spread is smaller, just 0.1 centimetres, but the middle reading is 0.8 centimetres above the ruler. The device now says “far” three times and “no reading” once. **A smaller spread can go with a worse answer.** Ask which conclusion would change if the ruler mark itself were wrong: you'd still know how closely the sensor repeats, but you'd lose your basis for estimating the offset.

**Explain it aloud:** Two sets of readings came from the same ruler mark. One is tightly grouped but always reads high. Which set repeats better, which agrees better with the ruler, and what would you check before trusting the light?

### Test the filter on a mistake and a real move
{: #test-the-filter-on-a-real-move}

**Principle: test a filter for what it hides, not just for how steady it looks.** A smoother number is useful only if it still changes in time for the device to do its job.

Imagine the cardboard box stays at eighteen centimetres. The sensor reports eighteen twice and then reports four for one sample. On the bench, you know the box did not move. The program only sees three numbers. If you take their average, you get about thirteen centimetres. For a trial warning line at fourteen, you've made a false warning. If you sort the same three numbers and take the middle one, you still get eighteen. The middle value is called the median, and it is useful when one unusual sample can be far off.

Now move the box from eighteen to twelve. After the first new reading, the middle value is still eighteen. It falls to twelve only after a second new reading arrives. At one sample every hundred milliseconds, that's another hundred milliseconds after the first low sample. The time from the actual move can be longer because the move may happen between samples. If the box really crosses the line for just one sample, this filter can hide the entire crossing. It cannot tell a brief real event from a bad reading just by looking at the number.

For this desktop guide I'd try the median if one bad reading dominates and the box stays put long enough. A running average is another option for small jumps; the [Arduino smoothing example](https://docs.arduino.cc/built-in-examples/analog/Smoothing/) shows how to maintain a window of readings. Compare both with the raw values, and make the choice using two tests: can you reject the spike, and how late can you afford to see a real move? Let [Lesson 04](/labs/from-electronics-to-product/from-readings-to-states/) decide how the device responds once you have a usable reading. A filter does not decide what the light should promise.

Save the replay below as `filter_replay.py` and run `python3 filter_replay.py`. Both filters wait for three valid samples. A missing sample clears the window so an old result cannot masquerade as a new one.

```python
from collections import deque
from statistics import mean, median

def replay(samples, combine):
    window, output = deque(maxlen=3), []
    for cm in samples:
        if cm is None:
            window.clear()
        else:
            window.append(cm)
        output.append(combine(window) if len(window) == 3 else None)
    return output

spike = [18, 18, 4, 18, 18]
move = [18, 18, 12, 12, 12]
interrupted = [18, 18, 18, None, 12, 12, 12]
assert replay(spike, mean)[2] < 14
assert replay(spike, median)[2:] == [18, 18, 18]
assert replay(move, median) == [None, None, 18, 12, 12]
assert replay(move, mean)[2:] == [16, 14, 12]
assert replay(interrupted, median)[3:] == [None, None, None, 12]
print("One bad sample: average warns, median does not.")
print("A lasting move: median reaches 12 on the second low sample.")
```

**Try the awkward case:** Let the box really be close for just one sample. The sequence now looks exactly like the spike case. If that short crossing matters, don't ship this rule unchanged. Test a sensing method that can resolve the event, or keep a separate path for short crossings. Log the time, raw reading, filtered value and state when you eventually try it on a board. These fixture checks do not measure the delay or reliability of a real sensor.

### Paper exercise: check the reference before classifying an interval
{: #paper-reference-gate}

Run this separate Python example with no board. The two reference positions are 100 and 300 mm. The illustrative check requires at least three valid samples, no more than one missing sample, a spread of at most four millimetres and an absolute median offset of at most five millimetres at each reference. These are chosen test rules, not certified tolerances or a statistical estimate of sensor error. Inputs must be nonnegative integer millimetres or None. The input groups represent observations supplied for the current check; timing and age control remain outside this model. If the gate fails, classification is withheld even for a reading far from the limit. A successful gate does not prove a real sensor is safe or accurate.

~~~python
"""Illustrative reference and decision checks, not sensor calibration."""
from statistics import median
from dataclasses import dataclass

@dataclass(frozen=True)
class Summary:
    valid: int
    missing: int
    spread_mm: int | None
    offset_mm: float | None

def summary(samples, reference_mm):
    if type(reference_mm) is not int or reference_mm <= 0:
        raise ValueError("expected positive integer reference in mm")
    if any(s is not None and (type(s) is not int or s < 0) for s in samples):
        raise ValueError("expected nonnegative integer mm or None")
    valid = [s for s in samples if s is not None]
    if not valid:
        return Summary(0, len(samples), None, None)
    return Summary(len(valid), len(samples)-len(valid),
                   max(valid)-min(valid), median(valid)-reference_mm)

def reference_ok(samples, reference_mm):
    s = summary(samples, reference_mm)
    return (s.valid >= 3 and s.missing <= 1
            and s.spread_mm <= 4 and abs(s.offset_mm) <= 5)

def assess(estimate_mm, observations, allowance_mm=5, limit_mm=100):
    if type(limit_mm) is not int or limit_mm <= 0:
        raise ValueError("positive integer limit required")
    if type(allowance_mm) is not int or allowance_mm < 0:
        raise ValueError("nonnegative integer allowance required")
    if estimate_mm is not None and (type(estimate_mm) is not int or estimate_mm < 0):
        raise ValueError("expected nonnegative integer mm or None")
    if set(observations) != {100, 300}:
        return "reference check required"
    if not all(reference_ok(samples, ref) for ref, samples in observations.items()):
        return "reference check required"
    if estimate_mm is None:
        return "no reading"
    low, high = estimate_mm - allowance_mm, estimate_mm + allowance_mm
    if high < limit_mm:
        return "near"
    if low > limit_mm:
        return "far"
    return "check position"

def checks():
    still = [98, 101, 99, 100, 102]
    returned = [108, 109, 108, None]
    good = {100: still, 300: [299, 300, 301]}
    assert summary(still, 100) == Summary(5, 0, 4, 0)
    assert summary(returned, 100) == Summary(3, 1, 1, 8)
    assert summary([None, None], 100) == Summary(0, 2, None, None)
    assert summary([100, 101], 100).offset_mm == 0.5
    assert reference_ok(still, 100)
    assert not reference_ok(returned, 100)
    assert not reference_ok([100, 101], 100)
    assert not reference_ok([None, None, 100, 100, 100], 100)
    assert not reference_ok([97, 100, 103], 100)
    assert reference_ok([105, 105, 105], 100)
    assert reference_ok([95, 95, 95], 100)
    assert not reference_ok([94, 94, 94], 100)
    assert assess(88, good) == "near"
    assert assess(101, good) == "check position"
    assert assess(112, good) == "far"
    assert assess(95, good) == "check position"
    assert assess(105, good) == "check position"
    assert assess(94, good) == "near"
    assert assess(106, good) == "far"
    assert assess(None, good) == "no reading"
    assert assess(88, {100: returned, 300: good[300]}) == "reference check required"
    assert assess(112, {100: still, 300: [310, 310, 310]}) == "reference check required"
    assert assess(None, {100: still}) == "reference check required"
    assert assess(88, {**good, 200: [200, 200, 200]}) == "reference check required"
    assert assess(100, good, allowance_mm=0) == "check position"
    assert assess(94, good, allowance_mm=6) == "check position"
    assert assess(112, good, limit_mm=120) == "near"
    for bad in (
        lambda: summary([float("nan")], 100),
        lambda: summary([True], 100),
        lambda: summary([99], 0),
        lambda: assess(-1, good),
        lambda: assess(3.5, good),
        lambda: assess(100, good, allowance_mm=-1),
        lambda: assess(100, good, limit_mm=0),
    ):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("34 illustrative checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected output: `34 illustrative checks passed`. Ask why the second reference can block classification even when the first agrees, and why an interval touching the decision boundary requires a check. The model uses exact integer boundaries; it does not establish the true physical error of an ultrasonic module.

[Back to Module 01](/labs/from-electronics-to-product/#module-electronics) · [Previous: A Sensor Is Making a Measurement](/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/)

## Update log

- **2026-12-26:** Expanded the spoken lesson on repeatability, reference checks, offset, resolution, decision intervals and filter delay. Added an interval diagram and a 34-check offline reference model. Original exercises retained; no hardware measurements or formal calibration.

- **2026-12-21:** Added a replay comparing average and median filters on a bad sample, a lasting move and a missing reading. No hardware measurements.
- **2026-12-19:** Added the fixed-reference exercise, a diagram and a Python test of the decision band. No hardware readings were collected.
