---
layout: default
title: "From Readings to States"
description: "Turn noisy distance readings into clear, present and unknown states. Test the decision before connecting it to a light."
permalink: /labs/from-electronics-to-product/from-readings-to-states/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and Arduino reference review, with offline checks of the state transitions. No board run claimed."
search_intent: "how to turn noisy sensor readings into device states with hysteresis"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/industrial-ai/
  - /labs/from-electronics-to-product/when-a-reading-can-be-trusted/
source_links:
  - title: "Arduino Built-In Examples: State Change Detection"
    url: https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/
  - title: "Texas Instruments comparator with and without hysteresis"
    url: https://www.ti.com/tool/CIRCUIT060073
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--from-readings-to-states.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "When a Reading Can Be Trusted"
    url: "/labs/from-electronics-to-product/when-a-reading-can-be-trusted/"
# ai-discovery-managed:end
---
# From Readings to States

**From Electronics to Product · Module 02 · Lesson 04**

**Principle: a reading tells you what the sensor saw; a state tells the device how to respond.** A useful device remembers what its recent observations have established. It changes its behaviour when new evidence justifies a transition, not every time a number changes.

Imagine our tabletop parking guide again. The ultrasonic module measures the distance to a cardboard box near the back of a small bay. We want a red light when the box is close. We have already checked the measurement against a reference, and we have a reasonable idea of how the readings vary. Now suppose the box sits near a decision boundary. The readings are 11.9, 12.1, 12.0 and 11.8 centimetres. A program with one threshold at twelve turns the light on and off, although the box itself has hardly moved. The problem is no longer simply how to measure the distance. It is how to give the user a stable and meaningful indication.

The context matters: this is a low-voltage tabletop indicator for a person observing the box, not a machine control that protects people or equipment. We can accept a short confirmation delay, but we must be able to distinguish missing evidence from a confirmed observation. It is tempting to solve this with a longer average or a pause in the program. That can make the flickering less visible, but we may also hide a genuine movement or make the response too slow. Instead, start by describing the behaviour we want. What should the guide say if it has only just started? What happens when the box moves slowly towards the boundary? How should the light respond when the box moves away, or when the sensor fails to provide a reading? These are different questions from how to convert echo time into distance.

## What is a state?

A useful example from everyday life is a door that opens with an access card. A card reader can tell us that a card was presented. That observation is not identical to permission to enter. The control system may be locked, waiting for a response, unlocked for a short period, or reporting a fault. The current state helps determine what the next observation means. If the door is already open, another valid card might not need to open it again. If the reader cannot deliver a result, the system does not interpret that silence as permission. We are not building an access control system here, but this distinction helps us understand why a device needs more than a list of if statements that look at individual values.

In our desk guide the small, useful set of states is clear, present and unknown. Clear means the guide has accepted evidence for the farther side of its rule. Present means it has confirmed the near condition. Unknown means it has not established either condition after startup or a failure. The names belong to the teaching model, not a claim that a real parking space is safe or that a box is physically absent. A distance sensor does not know whether the detected surface is the object it was intended to see.

It also helps to distinguish the last confirmed state from the most recent observation. A box approaching the near boundary may produce one close reading. Our rule will require a second close reading before it changes to present. During that first observation, the last confirmed state may still be clear, but the device has evidence that something is changing. On a development console I would show both the confirmed state and the fact that confirmation is in progress. This is especially important if the output is later used by a human: a green indication should not suggest that the device has fresh evidence of a clear bay while it is actually checking the near condition.

A finite-state machine is a way of expressing this behaviour with a limited number of states and defined transitions between them. Finite simply means we can list the states rather than invent new meanings for every number. A transition describes a change from one state to another under a particular condition. The program stores the current state between passes through its loop. When an observation arrives, it consults that state and its transition rules. Then it can show the result, record a change or perform the relevant action. You do not need a special state-machine library for a guide with three states. An enum and a small function with clear conditions may be easier to inspect.

## Why two switching limits behave differently from one

Let us choose illustrative values for our tabletop exercise. At eleven centimetres or nearer, a reading contributes evidence that the box is close. At thirteen centimetres or farther, the reading establishes the clear state. The distance between the two limits is a region in which the previous confirmed state is retained. Now imagine the box approaches from fifteen centimetres. At fourteen the guide says clear. At twelve it still says clear. It needs to reach eleven and satisfy the confirmation requirement before the light says present. When the box moves out again, twelve no longer means the guide should switch off. We have already confirmed the near condition and we wait until thirteen to reset it.

This difference in the response depending on the history is called hysteresis. The separated switching limits give the state room to remain stable when readings move a little near one boundary. If the variation crosses both limits, the indication can still change, so hysteresis is not a guarantee against flicker. The distance between the limits is not a measured sensor error. It is part of the product's decision rule. In the previous lesson we used an assumed measurement interval to ask whether a single estimate justified a near or far classification. That decision band did not remember the previous classification. Here we deliberately remember it. We can use both ideas in one product, provided we keep their purposes separate.

There is a hardware analogy worth knowing. A comparator examines two voltages and changes its digital output according to their relationship. In an ordinary comparator with a single switching limit, a noisy input around that limit may make the output change repeatedly. A comparator with hysteresis has different thresholds for a rising and a falling input. Small movements between those switching points do not necessarily change the output. Texas Instruments illustrates this behaviour in its [comparator with and without hysteresis reference](https://www.ti.com/tool/CIRCUIT060073). A Schmitt-trigger input uses the same general idea. The exact voltage levels and circuit implementation depend on the component, so we are not specifying a comparator circuit in this lesson. Our Arduino will already have an estimate in centimetres, and we can express the memory in software where it is easy to inspect.

<figure>
<img src="/assets/img/from-electronics-to-product/lesson-04-hysteresis-states.svg" alt="Two observation histories share a reading of twelve centimetres. A clear state remains clear on the way towards the near limit, while a confirmed present state remains present until the far limit at thirteen centimetres. Startup or a missing reading means unknown." width="960" height="440" loading="lazy" decoding="async">
<figcaption>Hysteresis preserves the last confirmed state between two switching limits. The separate confirmation rule still needs two consecutive near observations.</figcaption>
</figure>

## Confirmation is another decision, not another threshold

Suppose a single close reading is caused by a brief unwanted reflection. Even with a wide hysteresis band, one reading at four centimetres might switch the guide to present and keep it there until a far reading arrives. We may want to require more evidence before changing state. For the model in this course, we require two consecutive readings at or below eleven centimetres to confirm that the box is close. A reading in the middle band breaks the sequence. A far reading clears it. A missing reading resets both the state and the count. We also use an asymmetric requirement: one valid far reading is enough to establish clear. That is a design choice for a non-safety desk indicator, not a general rule. A system with different consequences for false clear and false present would need different requirements and verification.

Here is a short trace that makes these rules easier to remember. The guide starts without knowledge about the box. It reads fifteen centimetres, so it establishes clear. It reads ten, then twelve. Ten started a confirmation, but twelve broke it. When the next ten arrives, it is the first close reading of a new sequence. Only after another ten does the guide become present. Twelve after that retains present. In the original exercise, if the next report says no echo, the guide returns to unknown. A following ten is not enough to turn the light back on. A thirteen establishes clear. Every part of the trace has a reason, and the rule can be tested without wiring any additional component.

How do we know that two observations are genuinely consecutive? This becomes important when the reader and the logic run in different parts of an application. On a simple Arduino sketch, two successful sensor acquisitions can provide two observations. In an ESP32 design that sends measurements over Wi-Fi, an application may read the same received value twice or see a message again after a retry. Reading the same saved variable twice is not equivalent to making two measurements. If the rule counts those reads as separate observations, it has confirmed something that it never actually observed twice.

A small sequence number helps us demonstrate the distinction. Let measurement number ten report 100 millimetres, then let the receiver see number ten again with the same value. The first report can start confirmation. The second is a repeated report from the same acquisition; it supplies no additional evidence. Measurement number eleven, containing another near value, can complete the confirmation. If a report arrives with an earlier number after we have processed eleven, the application should not let the delayed value change the state as if it described the latest observation.

What if number eleven arrives twice with different values? That is a conflict rather than a normal duplicate. The small exercise below treats this as a loss of confidence, resets the state to unknown and requires a new sequence of reliable observations. It remembers that the conflicting number has already been seen, even if the original content is sent again. And if number ten is followed directly by number twelve, a measurement report has apparently been missed under our assumed consecutive numbering scheme. There is no evidence that the missing report was also near, so we break the confirmation. We can process number twelve as new evidence after resetting the previous state. If number twelve is far, it establishes clear; if it is near, it starts a new confirmation.

The sequence logic here assumes one ordered measurement stream, numbered once per actual acquisition, within a single known session. A restart creates a new session and an unknown state. The sequence number is not a timestamp, it does not prove how recently a measurement happened, and it is not authentication of a source. A real networked system needs a way to establish the session, detect silence and prevent old data from appearing to be fresh. A program that never receives another message will not see a numbering gap. That is why the next lesson introduces the clock and a report age, rather than trying to solve all these questions by counting input values.

## One state can have several outputs

We have talked about a light because it makes the behaviour visible, but the fact that we have three possible states does not mean we need exactly three LEDs. The hardware is independent of the meaning. The basic practice uses one light that means close confirmed. Clear and unknown both leave it dark, so that light alone is inadequate for informing someone that the device detected a clear bay. With a display or Serial Monitor we can show clear, present, checking or unknown in words. Checking is not an extra business conclusion; it is a visible indication of the pending confirmation in this example.

This separation helps when the product grows. Suppose you replace the single LED with an RGB indicator, an e-ink display or a message on a computer. The state transition rules do not need to become a new set of rules for each output. The state machine deals with the observation and remembers its decision. The display layer maps the current result to colours or labels. If the physical output needs more time to change, that is a separate question about the device's timing and responsiveness. Keep the distinction between a confirmed condition and an indication that may be delayed, unavailable or unable to communicate all of the details. A lamp that is off might have no power; it is not a measurement.

A similar distinction appears even in a simple animated desk object. Imagine an application estimates a user's sitting position from a camera and decides to change a visual cue after several useful observations. The camera images are evidence, the position estimate is an interpretation, the confirmed application state is a decision and the movement or light is an output. If images are missing, the application should not assert that posture is good just because there is no bad estimate. Nor should a rule about a visual cue be presented as a health or safety diagnosis. The benefit of separating the layers is that you can reason about a failed input, test the state rule offline and change the presentation without pretending that one component knows everything.

For a first hardware version of our distance guide, I would keep the existing board and low-voltage circuit from this course. Make a simple state variable in the Arduino sketch, remember the pending count between passes and print the input value, state and count to Serial Monitor. Arduino's [State Change Detection example](https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/) illustrates this general technique with a pushbutton: it compares the current input with a previous value to recognise a change. A button transition and an ultrasonic classification are different measurements, but the idea of keeping previous information applies to both. Check your observations before adding the output. Do not drive a load directly from a pin without checking the component and board ratings. The paper exercise in this article requires no board, electrical connections or hardware operation.

## Test the transitions, not just the last light

If a test starts at fifteen centimetres and ends at ten, seeing the red light at the end seems reassuring. But it tells us little about what happened in between. Perhaps the light switched on after the first close reading instead of the second. Perhaps it stayed on after the sensor reported a missing echo. Perhaps the rule only works if the device starts far away, but incorrectly reports clear after startup in the middle band. A state machine is best tested with sequences of observations and a predicted state after each step. Draw the trace before running the code; otherwise the test may simply repeat the rule that the developer implemented.

Begin with boundaries: eleven exactly, twelve, thirteen exactly. Keep histories distinct so two tests can produce the same input with different valid states. Test startup, a pending near sequence interrupted by a middle-band reading, a reported missing echo just after a near confirmation, and reacquisition after that reset. Then test duplicate and conflicting sample identities and a numbering gap. These cases tell us whether an implementation respects its evidence rules, rather than merely producing a convincing final light. In the offline model below the measurements and identities are illustrative. We have not measured response times, sensor reliability or board performance. The exact thresholds need evidence from the intended setup before we could choose them for a real product.

When choosing a state machine, ask whether the history really matters. If an operator presses a simple button and we only need to print its current electrical level, a stateless read may be enough. If values hover around a boundary and the product needs to change behaviour only after a meaningful transition, the memory is valuable. If many states and conditions begin to interact, draw the transition rules together before adding more code. The drawing should tell the same story as the tests. You can then modify one rule and see which expected behaviours change, instead of guessing which combination of unrelated flags happens to represent the device's state.

Remember the sequence of responsibilities: **read, remember, respond.** A reading gives us an observation. The state machine remembers what has been established and determines when the new observation changes it. The output communicates the result, including limitations where that matters. In the following lesson we will deal with the missing part of this picture: what happens when the last observation becomes too old, even though no new input arrives.

## After listening

Try the rule with Python 3 before touching the board. Save the following as `parking_guide.py` and run `python3 parking_guide.py`. These inputs are for practicing the rule, not measurements collected from a sensor.

```python
"""Offline practice: turn distance events into a parking-light decision."""

class ParkingGuide:
    def __init__(self):
        self.state = "unknown"
        self.near_count = 0

    def step(self, cm):
        if cm is None:
            self.state, self.near_count = "unknown", 0
        elif cm >= 13:
            self.state, self.near_count = "clear", 0
        elif cm <= 11:
            self.near_count = min(2, self.near_count + 1)
            if self.near_count == 2:
                self.state = "present"
        else:
            self.near_count = 0
        return self.state, self.state == "present"


if __name__ == "__main__":
    guide = ParkingGuide()
    for cm in [15, 10, 12, 10, 10, 12, None, 10, 13]:
        state, led = guide.step(cm)
        print(f"{str(cm):>4}  {state:<7}  LED {'on' if led else 'off'}")
```

Look at the two rows for twelve centimetres. The first is clear with the LED off; the second is present with the LED on. The missing input makes the state unknown. The next ten centimetres is not enough to switch it back on. Now change the missing input to thirteen and run it again: that row should say clear, not unknown. The same dark light conceals different evidence; the printed state exposes it.

### Move the idea to the board

1. Keep the documented reference board and low-voltage USB setup from [Lesson 02](/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/). No new wiring is required for the Python exercise. If you port the logic, use only a known compatible board and sensor and keep the same documented pinout.
2. Store the state and near count between passes through the Arduino sketch's `loop()`. One pass reads the sensor. Map a timeout to “no reading,” not zero centimetres. Then update the state and near count using the same cases as the Python exercise.
3. For a first board check, print the distance or “no reading,” the state and the intended LED output in the Arduino IDE's Serial Monitor. Only after those lines match your expectations, drive the existing LED output from the state instead of directly from the distance. First try the nearer and farther cases. Then reboot near the boundary and observe whether the sketch starts unknown and waits for fresh evidence.
4. If the indication is too slow, repeat the test and compare one near reading with two. If it flickers, check whether the inputs are crossing both limits. A narrower band makes it more responsive, but it may also make the light change more often.

Arduino's [State Change Detection example](https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/) uses a button rather than a distance sensor. It shows the underlying technique: store a value between passes so you can tell what changed. This lesson's thresholds and handling of missing inputs are design choices for the parking guide, not Arduino defaults.

**Explain it aloud:** At twelve centimetres, the light is on during one test and off during another. Explain why both can be right. What would you print to tell a clear bay from a missing echo?

### Paper exercise: count acquisitions, not repeated reports
{: #count-acquisitions-not-reports}

Save this independent Python example as `ordered_guide.py` and run `python3 ordered_guide.py`. It uses integer millimetres and one known stream of consecutive sample numbers in one session. It accepts a valid range-checked estimate from the adapter or None for a missing observation. A duplicate does not count twice; a conflict resets evidence and cannot be resolved by another copy of the same number. An older report is ignored, and a numbering gap resets evidence before the new report is considered. The model checks input type and sign, not a particular sensor's operating range. Invalid arguments are programming errors in this teaching model, not an implementation of transport or sensor fault handling. The label distinguishes pending confirmation from the last confirmed state. A caller must not treat an ignored report as fresh evidence; a new session starts from unknown. No clock, transport, real device, or authentication is tested here.

~~~python
"""Illustrative ordered observations; no hardware or freshness clock."""
from dataclasses import dataclass
from enum import Enum

class State(Enum):
    UNKNOWN = "unknown"
    CLEAR = "clear"
    PRESENT = "present"

@dataclass(frozen=True)
class Result:
    state: State
    near_count: int
    label: str
    close_light: bool
    disposition: str

class Guide:
    def __init__(self):
        self.state = State.UNKNOWN
        self.near_count = 0
        self.last_seq = None
        self.last_mm = None
        self.conflicted = False

    def reset_evidence(self):
        self.state, self.near_count = State.UNKNOWN, 0

    def result(self, disposition):
        label = self.state.value
        if self.near_count == 1 and self.state != State.PRESENT:
            label = "checking"
        return Result(self.state, self.near_count, label,
                      self.state == State.PRESENT, disposition)

    def observe(self, seq, mm):
        if type(seq) is not int or seq < 0:
            raise ValueError("nonnegative integer sample identity required")
        if mm is not None and (type(mm) is not int or mm < 0):
            raise ValueError("integer millimetres or None required")

        disposition = "accepted"
        if self.last_seq is not None:
            if seq < self.last_seq:
                return self.result("older report ignored")
            if seq == self.last_seq:
                if self.conflicted or mm != self.last_mm:
                    self.conflicted = True
                    self.reset_evidence()
                    return self.result("conflicting identity")
                return self.result("duplicate ignored")
            if seq != self.last_seq + 1:
                self.reset_evidence()
                disposition = "accepted after gap"
        self.last_seq, self.last_mm = seq, mm
        self.conflicted = False

        if mm is None:
            self.reset_evidence()
        elif mm >= 130:
            self.state, self.near_count = State.CLEAR, 0
        elif mm <= 110:
            self.near_count = min(2, self.near_count + 1)
            if self.near_count == 2:
                self.state = State.PRESENT
        else:
            self.near_count = 0
        return self.result(disposition)

def checks():
    g = Guide()
    assert g.result("startup") == Result(State.UNKNOWN, 0, "unknown", False, "startup")
    assert g.observe(0, 120).state == State.UNKNOWN
    assert g.observe(1, 130).state == State.CLEAR
    a = g.observe(2, 110)
    assert a == Result(State.CLEAR, 1, "checking", False, "accepted")
    assert g.observe(2, 110).disposition == "duplicate ignored"
    assert g.near_count == 1 and g.state == State.CLEAR
    assert g.observe(3, 120).near_count == 0
    assert g.observe(4, 100).label == "checking"
    assert g.observe(5, 100) == Result(State.PRESENT, 2, "present", True, "accepted")
    assert g.observe(6, 120).state == State.PRESENT
    assert g.observe(7, 129).close_light
    assert g.observe(8, 130).state == State.CLEAR
    assert g.observe(9, 131).near_count == 0
    assert g.observe(10, 100).label == "checking"
    assert g.observe(11, 100).state == State.PRESENT
    assert g.observe(12, None).state == State.UNKNOWN
    assert not g.result("test").close_light
    assert g.observe(13, 100).label == "checking"
    assert g.observe(14, 100).state == State.PRESENT
    assert g.observe(13, 140).disposition == "older report ignored"
    assert g.state == State.PRESENT
    assert g.observe(14, 130).disposition == "conflicting identity"
    assert g.state == State.UNKNOWN and g.near_count == 0
    assert g.observe(14, 100).disposition == "conflicting identity"
    assert g.observe(15, 100).label == "checking"
    assert g.observe(17, 100) == Result(State.UNKNOWN, 1, "checking", False, "accepted after gap")
    assert g.observe(18, 100).state == State.PRESENT
    assert g.observe(20, 120).state == State.UNKNOWN
    assert g.observe(22, 130).state == State.CLEAR
    assert g.observe(23, 111).near_count == 0
    assert g.observe(24, 110).near_count == 1
    assert g.observe(25, None).near_count == 0
    assert g.observe(26, 110).state == State.UNKNOWN
    assert Guide().observe(0, 120).state == State.UNKNOWN
    assert Guide().observe(0, 100).state == State.UNKNOWN
    for seq, mm in [(True,100), (-1,100), (1.5,100), (0,-1), (0, True), (0, 11.2)]:
        try:
            Guide().observe(seq, mm)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid observation accepted")
    print("41 illustrative transition checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected output: `41 illustrative transition checks passed`. Try sending the same identity twice with the same distance, then sending two different identities with the same distance. Next send a conflicting value under an already processed identity. Explain why only the second sequence establishes presence and why the third resets the decision. The following lesson adds age and responsiveness; this example cannot detect a stream that has stopped without a subsequent report.

[Back to Module 02](/labs/from-electronics-to-product/#module-behaviour) · [Previous: When a Reading Can Be Trusted](/labs/from-electronics-to-product/when-a-reading-can-be-trusted/)

## Update log

- **2026-12-26:** Expanded the spoken lesson with state machines, hysteresis, independent confirmation, a diagram and an offline sequence-identity model with 41 checks. Original practice retained; no board run or network timing claimed.

- **2026-12-19:** Added the entry and exit rules, offline practice and a path to try the same logic on the reference board. Verified host-side behavior; no board run claimed.
