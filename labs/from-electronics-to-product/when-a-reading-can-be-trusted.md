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
last_modified_at: 2026-12-21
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

**Principle: check a fixed reference before trusting a change.** Before you pick a line that divides “near” from “far,” keep the target still long enough to see how much the number moves on its own.

Take a small parking guide on your desk as an example. A red light should appear when a cardboard box comes too close to the back of the bay. You measure ten centimetres with a ruler, mark the spot with tape, and park the box there. The sensor returns 9.8, then 10.1, then 9.9 centimetres. The LED is flickering every second. Nothing is wrong with the bulb, and the box hasn't changed position. The numbers keep crossing the line you put at ten. The problem is that the same position can trigger two different signals. If that light tells someone whether to keep moving, they need an answer that stays useful while the box is still.

You could average the readings. That can help when a single reading jumps, but it doesn't answer a more basic question: what should the light do when the box sits right on the boundary? If the device must give a clear answer there, first check whether the sensor and the way you've mounted it can support that promise. For a practice indicator, I'd use a third state, “check position,” in a small band around the boundary. At either side, the light can give a clear signal. Inside the band, it stops pretending it can pick a side.

A fixed reference is useful when you can repeat the measurement in the same context: same target, distance and angle. If you change two of those at once, you won't know which change explains the new number. Here's how I would choose a starting band. Tape down the sensor and mark a reference position with a ruler, measured from the front face of the sensor. Take five readings of the same flat target without moving anything. Record every reading, not the nicest one. Check the smallest and largest, then compare the middle reading with the ruler. The spread tells you how well the readings repeat under these conditions. The difference from the ruler tells you about a possible offset. You need both checks: five readings clustered near twelve centimetres are not good evidence that a box set at ten has moved.

Now change one thing. Move the box clearly nearer, then clearly farther, and see whether the indicator can tell the difference. Finally, return the box to the original tape mark after a few minutes. If the group of readings has shifted despite the same position, inspect the mount and the measuring setup before blaming the box. A repeat check can reveal a change over time, but it can't tell you the cause by itself.

**Remember: still, move, return.** Keep it still to see the wobble. Move it to see a real change. Return it to check whether your reference still gives the same answer.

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

[Back to Module 01](/labs/from-electronics-to-product/#module-electronics) · [Previous: A Sensor Is Making a Measurement](/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/)

## Update log

- **2026-12-21:** Added a replay comparing average and median filters on a bad sample, a lasting move and a missing reading. No hardware measurements.
- **2026-12-19:** Added the fixed-reference exercise, a diagram and a Python test of the decision band. No hardware readings were collected.
