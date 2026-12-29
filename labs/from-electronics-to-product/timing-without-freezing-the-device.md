---
layout: default
title: "Timing Without Freezing the Device"
description: "Keep a parking guide responsive while its light pulses. Test elapsed-time checks and distinguish a missed reading from a silent input."
permalink: /labs/from-electronics-to-product/timing-without-freezing-the-device/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-21
last_modified_at: 2026-12-29
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and Arduino reference review, with offline timestamp replay checks. No board run claimed."
search_intent: "how to use elapsed time to blink an Arduino LED without ignoring sensor input"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/industrial-ai/
  - /labs/from-electronics-to-product/from-readings-to-states/
source_links:
  - title: "Arduino Built-In Examples: Blink Without Delay"
    url: https://docs.arduino.cc/built-in-examples/digital/BlinkWithoutDelay/
  - title: "Arduino Language Reference: pulseIn()"
    url: https://docs.arduino.cc/language-reference/en/functions/advanced-io/pulseIn/
  - title: "Arduino Language Reference: millis()"
    url: https://docs.arduino.cc/language-reference/en/functions/time/millis/
  - title: "Arduino Language Reference: attachInterrupt()"
    url: https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--timing-without-freezing-the-device.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "From Readings to States"
    url: "/labs/from-electronics-to-product/from-readings-to-states/"
# ai-discovery-managed:end
---
# Timing Without Freezing the Device

**From Electronics to Product · Module 02 · Lesson 05**

**Principle: wait for a deadline, not inside a pause.** The fact that a light needs to stay on for half a second does not mean the whole device should wait for half a second. Remember when the light came on, return to the work that needs attention, and look at the clock again when the program comes back. That simple change in thinking is one of the most useful steps from writing a first Arduino experiment to designing a device that responds to the world around it.

Imagine our tabletop parking guide. We have a cardboard box, a low-voltage distance sensor, a controller board and a light. In the previous lesson we worked out how the sensor readings become a confirmed state: near, clear or unknown. Suppose the box is near and the guide starts to pulse its light. Just after the light comes on, someone removes the box. We want the light to stop because the reason for showing it has gone away. The difficulty is that the program might still be waiting for the first half-second of its animation to finish. We have built a device whose output prevents it from listening to its input.

The context is deliberately small: a learning device on a table, not a safety control or a real vehicle parking system. We can choose our own example intervals and compare the behaviour without claiming any measured hardware response. The same design question appears in more serious equipment, but the required reaction time, protection and independent failure controls in those products have to be established separately.

## What happens when we write a pause?

The Arduino board has a microcontroller, which is a small computer that executes instructions and can read or change its input and output pins. The typical Arduino sketch has two functions. The setup function prepares the connections and variables once. The loop function is called repeatedly. A digital output can set a light on, and the program can continue with the next instruction. The light does not need the program to stand beside it while it is on. The output hardware maintains the pin state until something changes it or the hardware stops operating.

A first blinking sketch might set the output high, wait five hundred milliseconds, set it low, and wait another five hundred milliseconds. This is a useful way to learn because the sequence matches what we see. But the wait is part of the program, not part of the light. While the calling execution path is inside the delay function, it cannot move on to our next instruction to read the sensor. Some hardware features and interrupt routines can continue independently; a delay does not literally stop every part of the chip. The problem is the work that we have placed in the same sequential loop.

Think about this in terms of an ordinary kitchen timer. If you put something in the oven, you do not need to stand there without moving for the next ten minutes. You can clear the table and check the timer occasionally. Of course, if you leave the kitchen for an hour, the timer will not help you react promptly. You need to return often enough. The equivalent in our Arduino program is a clock check and a loop that never spends too long on unrelated work.

## Separate the tasks and give each one a clock

Let us give the guide three responsibilities. The input part obtains a measurement and passes it through the state rule. The freshness part checks whether the latest report is still useful. The output part decides whether the light should be on right now. It is tempting to describe the three as separate threads, but we do not need them to be threads. They can simply be three short functions inside one loop. Each function does what is possible at the current time, saves any information it needs for the next visit, and returns.

Suppose the box is detected at time zero. The light is on, and its planned on interval is five hundred milliseconds. At one hundred milliseconds we have another valid near report. The light should stay on; the new report confirms the condition but does not begin another animation. At two hundred milliseconds the input says that the box is clear. The desired output is now off, even though the original animation would have continued for three hundred more milliseconds. The state decision takes priority over the timing of the pulse. It should not have to ask the animation for permission to stop.

Now take a different run. The box was detected at zero, but after that the measurement code stops providing reports. The state has not received a far reading, and it has not received a reported failure either. It has only received silence. In the example, we decide that after three hundred and fifty milliseconds without current evidence, the guide must no longer display the last confirmed state. At precisely that elapsed time, on the first loop pass that observes it, the guide goes to unknown. That is different from clear. A light that is off may mean either; the development console should retain the distinction. We will deal with a better human cue in the next lesson.

The value of three hundred and fifty milliseconds is an exercise assumption. It is not the answer for every distance sensor. If a sensor normally needs half a second between meaningful acquisitions, that expiry period may be too short. If a process needs to react within a hundred milliseconds, it may be too long. To choose an expiry value, first ask how frequently the input can supply real observations, what variation in timing is expected, and how long the product can use a previous result. Then test the decision with delays near the proposed limit. There are two questions here: how old can a result be, and how quickly can the program notice that it is too old? The first timing constraint is to keep normal gaps between useful reports shorter than the expiry interval. Add the longest gap between expiry checks to that interval. The total must fit the maximum time we can accept a stale indication. If both conditions cannot be met, the design needs a faster or more reliable measurement path, not a more optimistic timeout.

## Read the clock as an elapsed duration

Arduino provides a function called millis. It gives a count of milliseconds since the current program began running on the board. We can save the count at the time something happens, read it again later, and subtract the saved value. If the difference reaches the interval we chose, we know that the interval has passed. We are not asking whether the clock shows a particular calendar time. We are measuring the age of an event within this run.

There is one important detail. A clock counter in a small computer has a fixed number of bits. The usual Arduino millisecond count is an unsigned 32-bit value, which eventually reaches its largest number and returns to zero after about forty-nine and a half days. Imagine a much smaller counter for a moment, one that goes from zero to ninety-nine and then starts again. If it showed ninety-five when the light came on and now shows three, eight ticks have passed. We crossed zero, but time did not go backwards. Comparing the two absolute clock labels would give the wrong answer.

When the count wraps, unsigned subtraction with the correct counter width gives the elapsed count modulo that width, provided the interval being measured is less than one full turn. In practice, for this teaching model we stay far inside that range, reject ambiguous old or future timestamps and reset the state when the program restarts. With a 32-bit millisecond counter, a half-second interval is tiny compared with a full turn. However, a program that stops observing the timer for more than an entire counter cycle cannot recover that lost time from two clock values alone. For such a requirement we would need a longer timebase or an independent way to recognize the interruption.

The usual Arduino pattern is to store the previous time in a suitable unsigned variable, read the current time and compare the unsigned difference with the chosen interval. Avoid changing the type to a small signed integer because the example happens to use small numbers. Arduino's Blink Without Delay example demonstrates this technique. The language reference for millis explains its return type and wraparound. If you use a different platform or a microsecond counter, check its resolution and width. A system that uses microseconds may wrap much sooner than one that counts milliseconds.

## Keep freshness and animation phase independent

There is another subtle trap when we connect this approach to the readings from Lesson 04. Imagine a report was captured at time zero, but it is delivered to the application at time three hundred. The fact that the application received a message just now does not make the observation new. It still describes what the sensor saw three hundred milliseconds ago. In a direct single-board sketch, capture and processing may happen almost together. A device that sends results over Wi-Fi or runs inference in another process can introduce a much longer gap.

For the local exercise below, a report has an acquisition number, a capture timestamp and an already decided state. We assume the timestamp belongs to this same clock and the report stream has a known session. A duplicate cannot refresh the age of the observation. An older report is ignored, and a contradictory copy of the same report makes the result unknown. A report that is already too old when it arrives is not shown as fresh. After a restart the receiver must establish a new session and begin with unknown rather than compare the previous session's clock labels with the new clock. On separate devices, we would need an agreed method of measuring age or transferring timestamps; copying millis values between unrelated devices does not synchronize their clocks.

An animation also has its own time reference. With periodic fresh near reports, the pulse should continue its rhythm rather than restart with each reading. Suppose it was on for five hundred milliseconds, then off for five hundred. If a late loop wakes after several intended transitions, how do we catch up? For an indicator, I would normally calculate the current phase of the animation and set the light once. I would not send several rapid flashes that were missed during the delay. The past flashes would not mean anything to the person observing the guide today. This is a useful pattern for visual updates, but it must not be applied blindly to accounting events or machine commands that need to be processed individually.

There are two ways to choose when something repeats. One is to wait an interval after the last actual update. This is simple and might fit a task that does not care about its original rhythm. A second way is to advance the scheduled phase by the elapsed number of intervals, skipping missed display changes. That preserves the intended rhythm better when the loop runs late. It also avoids holding a single initial timestamp forever and letting the phase change incorrectly after a full counter cycle. Both approaches depend on the clock being checked often enough. Neither one can cause the light to change while our program is blocked.

## What if the sensor takes too long?

Removing a delay does not make the rest of the loop nonblocking. A function called pulseIn, for example, can wait for an input transition and measure how long the pulse stays at a particular level. In our ultrasonic measurement, a pulse represents the time of the echo. The function has a timeout and can return zero when it does not receive the complete pulse according to its timing limits. It is easy to use for a first tabletop experiment, but calling it can keep the main loop occupied while the function waits. Its default timeout is much longer than the intervals in our exercise.

This is a separate timeout from the report age. The pulse timeout controls the attempt to collect one measurement. The freshness deadline controls how long the last useful observation may inform the output. If the measurement attempt returns with no echo, we report unknown. If the reader stops producing reports, our freshness check should notice the silence. But if the same sequential loop is still waiting inside pulseIn, that check cannot run until control returns. We must select a bounded measurement wait from the sensor documentation, then include that wait and other work such as printing messages in the timing test. A clock check is only as responsive as the code that reaches it.

Picture a program that normally reads an input every twenty milliseconds. A small tab passes through an optical sensor and produces a pulse that is high for eight milliseconds. If the pulse starts at eighteen and ends at twenty-six, the reading at twenty sees it. But if the same pulse starts at twenty-two and ends at thirty, the checks at twenty and forty both miss it. The sensor did produce a signal; the program simply did not sample it at the right moment. This is why we should compare the shortest useful signal with the longest actual gap between reads, rather than look only at the average rate.

We can reduce the work in the loop, sample more frequently, or use hardware that records a transition when it occurs. On an Arduino board, a supported input interrupt can request a short function when a pin changes. That handler is not a second full application. It should capture the fact that an edge occurred, or update a small counter or timestamp as supported by the board, then return. The ordinary loop can interpret the result, update the light and print the message. A single flag may merge two events into one, so when each pulse matters we need a counting or buffering strategy with an explicit limit. For a more demanding measurement, a suitable timer capture peripheral may be a better option than software polling.

We should also be careful with the shared information between the handler and the main loop. On some microcontrollers, reading a multi-byte counter may take more than one instruction. An interrupt between those instructions can lead to an inconsistent value. Use the appropriate atomic read or synchronization mechanism for the particular board, and keep the interrupt routine short. A variable marked volatile is a useful way to tell the compiler that the value may change unexpectedly in simple embedded code, but it is not a guarantee of an atomic update or thread safety. Arduino's attachInterrupt documentation describes supported pins and restrictions; the details of timing peripherals and synchronization depend on the board and its software framework.

## Decide how much of the input history you need

We can now see why an interrupt is useful, but we still need to decide what to keep when it runs. Consider two separate tabs passing through the optical sensor while the ordinary loop is busy. Each produces one clean rising edge. A handler sets a flag to true when it sees an edge. The first tab sets the flag, and the second sets the same flag again. When the loop returns, it knows that something happened, but it cannot tell whether there was one tab or two. A flag is rather like the light on a doorbell. It tells you that someone rang, not how many times they pressed the button.

If the only question is whether anything happened, that may be all we need. If we need to count captured edges, a counter keeps more information. But a counter cannot tell us how far apart those edges were. For that, we need a small collection of observations, each with its own timestamp. A queue is a way to keep those observations in the order they were recorded until the main program can use them. We should choose which of these three structures answers our question, rather than assume that the most complex one is best.

Give the queue room for two entries in our paper model. The handler records the first two edges at twelve and eighteen milliseconds. A third arrives at twenty-four, before the main loop has taken either entry. There is nowhere to put it. We can still read the first two timestamps, but they are no longer a complete history. If the next observation fits after we empty the queue, the missing one has not returned. Mark the record as incomplete until we can establish a new reliable starting point. A larger buffer can absorb a longer burst of events, but no finite buffer can absorb an unlimited stream if we process it more slowly than it arrives.

The figures in this example describe edges that have already been captured. They say nothing about whether a physical pulse was missed before the handler ran, or whether several electrical edges came from one bouncing contact. On an actual board, use a documented capture method and a safe way to exchange data with the loop. A platform with FreeRTOS, for example, has a queue operation intended for interrupt handlers that reports when the queue has no free space. The exact platform and its timing limits still need to be checked. The small distinction I want to remember is this: a flag remembers whether, a counter remembers how many, and a queue can remember when. Each has limits.

## Decide what the product needs before adding complexity

For our tabletop guide I would begin with a normal loop, explicit elapsed-time checks, a short bounded input wait and a clear log of the accepted report age and desired output. We can learn a great deal from that. Use the existing low-voltage circuit and board documentation; the software exercise does not require any new wiring or physical hardware. If the measured loop gaps on the eventual device are too long for the required response, first locate which operation is blocking. Changing the processor or adding a new task is not necessarily the simplest fix. Reduce or redesign the blocking operation, and then test the timing again.

Engineers often describe those checks as a latency budget. The time between an event and our response includes waiting to acquire the input, working out what it means, waiting until the output code can run, and the time the hardware needs to change. The state machine itself may require two independent acquisitions to confirm a near condition. A requirement to respond instantly cannot be met simply by removing delay if it ignores that confirmation step. The budget gives us a place to express each cost and decide which one can be reduced. When the product has consequences beyond our harmless desk experiment, an ordinary cooperative loop may be insufficient and independent protective measures may be required.

Let us finish by following an example through the complete design. The sensor captures a fresh near reading, the state rule decides that the near condition is confirmed, and the light begins to pulse. We keep the acquisition time, the current state and the animation phase separately. A clear report arrives during the on phase: the light is turned off as soon as the loop can act on it. If instead the sensor goes quiet, the freshness deadline eventually changes the state to unknown. If a late loop misses a planned flash, it displays the phase that belongs to the current time rather than replaying the flash. If the input pulse itself is shorter than the read gap, we look at the input collection method instead of blaming the animation.

Remember the three clocks of a responsive device: the age of the evidence, the deadline for the decision and the rhythm of the output. They may use the same millisecond counter, but they answer different questions. Before connecting a new motor, screen or light, ask which of those questions the new component changes. If you can explain that, you can design behaviour that is easier to understand, test and maintain.


<figure>
<img src="/assets/img/from-electronics-to-product/lesson-05-timing.svg" alt="A clear report at 200 milliseconds cancels a planned 500 millisecond pulse. Silence makes the state unknown at the 350 millisecond deadline. Two short pulses illustrate how read times can miss a signal." width="960" height="600" loading="lazy" decoding="async">
<figcaption>Keep the output timeline subordinate to the current state. The arrival phase of a short input pulse determines whether a regular polling loop sees it.</figcaption>
</figure>

## After listening

Use Python 3. Save this block as `timed_guide.py` and run `python3 timed_guide.py`. It takes timestamps and state reports, not sensor voltages or distances. In a full sketch the state reports would come from the rule in [Lesson 04](/labs/from-electronics-to-product/from-readings-to-states/). The printed LED value is a prediction of the logic, not a board reading.

```python
class TimedGuide:
    def __init__(self):
        self.state = "unknown"
        self.last_report = None
        self.pulse_start = None

    def tick(self, ms, report=None):
        if self.last_report is None or ms - self.last_report >= 350:
            self.state = "unknown"
        if report is not None:
            self.last_report = ms
            if report == "present" and self.state != "present":
                self.pulse_start = ms
            self.state = report
        led = self.state == "present" and (ms - self.pulse_start) % 1000 < 500
        return self.state, led


if __name__ == "__main__":
    for name, trace in [
        ("box moves", [(0, "present"), (100, "present"), (200, "clear")]),
        ("reports stop", [(0, "present"), (349, None), (350, None)]),
        ("no echo reported", [(0, "present"), (80, "unknown")]),
        ("steady reports", [(0, "present"), (250, "present"),
                            (499, "present"), (500, None)]),
    ]:
        guide = TimedGuide()
        for ms, report in trace:
            state, led = guide.tick(ms, report)
            print(f"{name:16} {ms:4} ms: {state:7} LED {'on' if led else 'off'}")
```

The light goes out at 200 milliseconds when the box moves, and the silent trace goes to unknown at 350. A reported no-echo changes the state at 80, without waiting for expiry. In the steady trace, fresh reports don't keep restarting the pulse. At 500 the light is off while the state stays present. Try inserting `(351, "present")` after the silent trace: that report begins a new pulse. In this sandbox, reports are already decided by the previous lesson's state rule; a real sensor must earn “present” again after a timeout.

### Try it on the existing board

- Keep the documented board and low-voltage wiring from [Lesson 02](/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/). No wiring change is needed for this exercise. First run Arduino's [Blink Without Delay](https://docs.arduino.cc/built-in-examples/digital/BlinkWithoutDelay/) with the built-in LED to see how a clock check replaces a pause.
- For the guide, keep the last report time and pulse start between passes through `loop()`. Using Arduino's `millis()`, compare elapsed time as an unsigned subtraction from the saved timestamp, rather than comparing two absolute clock values. Update the indicator after the input and expiry checks. A sample that times out should be reported as unknown. If reports stop and the freshness check expires, reset the previous lesson's near-reading count as well.
- Arduino's [`pulseIn()` reference](https://docs.arduino.cc/language-reference/en/functions/advanced-io/pulseIn/) explains the timeout and its zero return. A pulse timeout and a report-expiry threshold are different settings. Use the sensor's documented range and measurement interval, not the exercise numbers as universal defaults. Compare the time of movement with the next report and LED change in the Serial Monitor. If the board is stuck in a read, the expiry check in that same loop cannot run until the read returns. For a stricter timing requirement you'd need a different input method and a new test.

**Explain it aloud:** The LED just came on and the box moved away. What makes the light go out immediately in the exercise, and why might the physical board still take longer?

[Back to Module 02](/labs/from-electronics-to-product/#module-behaviour) · [Previous: From Readings to States](/labs/from-electronics-to-product/from-readings-to-states/)


### Replay a wrapped clock and late evidence

Save the next block as `deadline_guide.py` and run `python3 deadline_guide.py`. No new parts, Arduino libraries, external services or hardware are used. This is a same-clock, single-session replay with illustrative timestamps and already-decided states, not a sensor decoder. Each report number belongs to one acquisition; timestamps represent capture rather than receipt. The state classifier from Lesson 04 must reset its confirmation count when useful evidence expires and earn a new present state before submitting it. The receiver must establish a new session after restart; timestamps and deadlines cannot span an unobserved full counter cycle. The replay assumes current reports cannot be delayed by half a counter cycle or more. It is not an authenticated message or network clock protocol.

Before running, predict each result at 349 and 350 milliseconds, after 32-bit wraparound, and after the same report arrives twice. The added pure phase helper compares the calculated phase at late checks; with the example's 350 millisecond freshness deadline a long interruption would expire the state first.

~~~python
from dataclasses import dataclass

MASK = (1 << 32) - 1
EXPIRY = 350
HALF_PERIOD = 500


def elapsed(now, then):
    return (now - then) & MASK


def advance_phase(now, at, on):
    steps = elapsed(now, at) // HALF_PERIOD
    return (at + steps * HALF_PERIOD) & MASK, on ^ bool(steps % 2)


@dataclass(frozen=True)
class Report:
    number: int
    captured_ms: int
    state: str


class Guide:
    """Same-clock, single-session replay. No real timer, sensor or output."""
    def __init__(self):
        self.last = None
        self.state = "unknown"
        self.phase_at = None
        self.on_phase = False

    def tick(self, now, report=None):
        now &= MASK
        if self.last is None or elapsed(now, self.last.captured_ms) >= EXPIRY:
            self.state = "unknown"
        if report is not None:
            if self.last is None or report.number > self.last.number:
                self.last = report
                prior = self.state
                fresh = elapsed(now, report.captured_ms) < EXPIRY
                self.state = report.state if fresh and report.state in (
                    "clear", "present"
                ) else "unknown"
                if self.state == "present" and prior != "present":
                    self.phase_at = now
                    self.on_phase = True
            elif report.number == self.last.number and report != self.last:
                self.state = "unknown"
            # Duplicate or older report never refreshes the capture timestamp.
        if self.state != "present":
            self.phase_at = None
            self.on_phase = False
        else:
            self.phase_at, self.on_phase = advance_phase(
                now, self.phase_at, self.on_phase
            )
        return self.state, self.on_phase


def report(number, captured, state="present"):
    return Report(number, captured & MASK, state)


def trace(guide, entries):
    for now, r, state, led in entries:
        assert guide.tick(now, r) == (state, led), (now, r, state, led)


if __name__ == "__main__":
    trace(Guide(), [
        (0, None, "unknown", False),
        (0, report(1, 0), "present", True),
        (100, report(2, 100), "present", True),
        (200, report(3, 200, "clear"), "clear", False),
    ])
    trace(Guide(), [
        (0, report(1, 0), "present", True),
        (349, report(1, 0), "present", True),
        (350, report(1, 0), "unknown", False),
        (351, report(2, 351), "present", True),
        (352, report(1, 0, "clear"), "present", True),
        (353, report(2, 351, "clear"), "unknown", False),
        (354, report(2, 351), "unknown", False),
        (355, report(3, 355), "present", True),
        (400, report(4, 400, "unknown"), "unknown", False),
    ])
    trace(Guide(), [
        (300, report(1, 0), "present", True),
        (349, None, "present", True),
        (350, None, "unknown", False),
        (400, report(2, 30), "unknown", False),
        (405, report(3, 406), "unknown", False),
        (420, report(4, 415, "clear"), "clear", False),
    ])
    trace(Guide(), [
        (0, report(1, 0), "present", True),
        (250, report(2, 250), "present", True),
        (499, report(3, 499), "present", True),
        (500, None, "present", False),
        (760, report(4, 760), "present", False),
        (1000, report(5, 1000), "present", True),
        (1100, report(6, 1100, "clear"), "clear", False),
    ])
    # Roll across zero with the same sensor session and pulse phase.
    start = MASK - 99
    trace(Guide(), [
        (start, report(1, start), "present", True),
        (start + 200, report(2, start + 200), "present", True),
        (start + 499, report(3, start + 499), "present", True),
        (start + 500, None, "present", False),
        (start + 848, None, "present", False),
        (start + 849, None, "unknown", False),
    ])
    assert elapsed(3, MASK - 4) == 8
    # The phase algorithm skips missed intervals, rather than playing them.
    # A late tick in this model has fresh evidence only if it arrives before
    # expiry of the previous report. Isolate phase arithmetic for longer
    # missed intervals in a separate check, not a claim about timely input.
    at = MASK - 200
    late = (at + 1700) & MASK
    phase_at, on = advance_phase(late, at, True)
    assert phase_at == (at + 1500) & MASK
    assert elapsed(late, phase_at) == 200
    assert not on
    assert advance_phase((at + 1250) & MASK, at, True) == ((at + 1000) & MASK, True)
    # Stable output after long runtime: repeatedly update bounded phase.
    g = Guide()
    g.tick(0, report(1, 0))
    # No report or phase is left unobserved for a whole 32-bit cycle.
    for t in range(250, 6001, 250):
        assert g.tick(t, report(t // 250 + 1, t)) == (
            "present", (t // HALF_PERIOD) % 2 == 0
        )
    # Startup/new session never uses any old state.
    assert Guide().tick(100) == ("unknown", False)
    print("62 illustrative timing checks passed; no board or real clock tested.")
~~~

The expected result is 62 offline checks. The comparison against incorrect variants changes eleven individual decisions (including a late expiry threshold, absolute time arithmetic, accepting an older report and restarting the light with every report). These are checks of example logic, not measured latency, sensor performance or verified physical output. Observe the original two exercises below and above separately; the shorter original example assumes simple monotonically increasing timestamps and a report that has already been decided.

### A short Arduino clock pattern

This fragment illustrates the idiom, not a complete sketch or an additional wiring plan. On a typical Arduino board with a 32-bit millisecond count, keep the saved timestamp in the same unsigned width as the clock. Read the current time and compare the unsigned difference to a short interval. Choose the actual sensor and freshness intervals separately, and make the decision only on accepted observations.

~~~cpp
#include <stdint.h>
// At an accepted measurement, save the acquisition timestamp.
uint32_t capturedAt = 0;
bool haveMeasurement = false;

bool measurementExpired(uint32_t now) {
    return !haveMeasurement ||
           uint32_t(now - capturedAt) >= uint32_t(350);
}
// In loop(), read uint32_t(millis()), process evidence,
// apply expiry, then update the output. Do not wait inside this test.
~~~

On a future physical check using the existing documented wiring, log the largest time gap between visits to the input and output code under representative load. Compare each recorded gap to the shortest useful pulse and the response requirement, including time for the measurement itself and the state confirmation. This fragment was reviewed as a clock pattern only; no firmware compilation or board measurement is claimed. See Arduino's [millis reference](https://docs.arduino.cc/language-reference/en/functions/time/millis/) and [attachInterrupt reference](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/) for the clock and the board-specific input interrupt restrictions.

**Teach-back:** Which timer can cancel a light pulse, which timer controls when it should change, and why can both be late even if the LED code has no delay?


## A responsive loop can still miss a pulse
{: #check-the-gap-between-reads}

**Principle: compare the shortest useful signal with the longest gap between reads.** Taking a long delay out of the loop makes the device more responsive. It does not mean the program sees every change at the input.

Imagine a small tab passing through an optical sensor on a tabletop tester. The signal goes high while the tab blocks the beam. The program reads the pin at zero, twenty and forty milliseconds. A tab that blocks the beam from eighteen to twenty-six milliseconds is visible at the twenty-millisecond check. Move the same tab through a little later, from twenty-two to thirty, and the program sees a low signal at both checks. The tab passed in both cases. The only difference was when it arrived.

That gives me two checks to make before choosing a design. First, how briefly can a real tab block the beam? Then, how long can my code go without reading the pin? I would measure the gap while the program is busy, not just while the input loop is running on an empty bench. A read due at sixty milliseconds might happen at sixty-three. An input that was high from forty-one to sixty-two would be gone by then, despite lasting longer than the usual twenty-millisecond gap.

If the signal stays high long enough with some margin, reading the pin in the main loop may be enough. If each brief pulse matters, consider a supported input interrupt, which lets a short handler note the edge without waiting for the next pass through the loop. This moves the work; it does not remove all limits. The pin and board must support it, and a changing signal can still be noise. Let the handler note the edge and leave display updates and printouts to the main loop. See Arduino's [interrupt reference](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/) for supported pins and handler limits.

### After listening: put the reads on a timeline

On paper, place a mark at each check and draw the time when the input is high. Predict which marks touch the high interval. Then save this code as `short_pulse.py` and run `python3 short_pulse.py`. The exercise assumes ideal point-in-time reads and a signal that is low again at the end of the interval. The schedules are practice inputs, not board measurements.

```python
def noticed(checks_ms, start, end):
    return any(start <= check < end for check in checks_ms)


regular = [0, 20, 40, 60, 80, 100]
one_late_check = [0, 20, 40, 63, 80, 100]

assert noticed(regular, 18, 26)
assert not noticed(regular, 22, 30)  # same width, later arrival
assert noticed(regular, 41, 62)
assert not noticed(one_late_check, 41, 62)
assert not noticed([0, 20], 12, 20)  # already low at 20
assert all(noticed(regular, start, start + 21) for start in range(20))
assert max(b - a for a, b in zip(one_late_check, one_late_check[1:])) == 23
print("A regular loop can miss the short pulse; a late check can miss both widths.")
```

Change the late check back to sixty milliseconds. The test that expects a miss should fail. Then explain why a missed beam signal does not prove that no tab passed. On a physical bench you would measure the shortest valid pulse and the read gaps under load, then repeat with different arrival times. This example checks detection of a single clean pulse. It does not check bounce, repeated pulses, or what hardware can capture.

### Keep captured events without hiding overflow

The next replay begins after the capture layer: every `capture` operation represents one already accepted edge at the stated millisecond. It uses a finite FIFO queue (first in, first out), drops a new entry if full, and makes the exact total unavailable when any entry was lost. The sticky overflow flag tells us that at least one entry was lost, not how many. A separate trusted loss counter could support a count, but it would not recover missing timestamps. Emptying the queue does not clear the incomplete-history flag. The check compares exact captured sequences, not just the last number, against independently grouped input histories. A real board needs a documented synchronization mechanism, counter limits and a way to establish a new counting baseline. See the [Arduino interrupt reference](https://docs.arduino.cc/language-reference/en/functions/external-interrupts/attachInterrupt/) and [FreeRTOS queue-from-interrupt reference](https://www.freertos.org/Documentation/02-Kernel/04-API-references/06-Queues/04-xQueueSendFromISR) for platform-specific constraints.

Save this optional computer-only replay as `event_buffer.py` and run `python3 event_buffer.py`. It does not run a timer, sensor, interrupt routine or real-time operating system.

~~~python
from collections import deque
from itertools import product


def replay(steps, capacity):
    """Ideal captured events and explicit drains; no board or ISR."""
    pending = deque()
    drained = []
    overflow = False
    for operation, event in steps:
        if operation == "capture":
            if len(pending) < capacity:
                pending.append(event)
            else:
                overflow = True
        elif operation == "drain":
            drained.extend(pending)
            pending.clear()
        else:
            raise ValueError(operation)
    # Exact delivered count is not an exact capture count after overflow.
    count = None if overflow else len(drained) + len(pending)
    return tuple(drained), tuple(pending), overflow, count


def capture(value):
    return ("capture", value)


DRAIN = ("drain", None)
a, b, c = capture(12), capture(18), capture(24)
assert replay([], 2) == ((), (), False, 0)
assert replay([a, b, DRAIN], 2) == ((12, 18), (), False, 2)
assert replay([a, DRAIN, b, DRAIN], 1) == ((12, 18), (), False, 2)
assert replay([a, b, c, DRAIN], 2) == ((12, 18), (), True, None)
assert replay([a, b, c, DRAIN, capture(30), DRAIN], 2) == (
    (12, 18, 30), (), True, None
)
assert replay([a, b], 2) == ((), (12, 18), False, 2)
assert replay([a, b, c, capture(30)], 2) == ((), (12, 18), True, None)
assert replay([a, DRAIN, DRAIN], 2) == ((12,), (), False, 1)


def exhaustive():
    checked = 0
    for capacity in (1, 2, 3):
        for pattern in product(("capture", "drain"), repeat=6):
            steps = [(op, i if op == "capture" else None)
                     for i, op in enumerate(pattern)]
            # Independent oracle: split the input at each drain.
            chunks = [[]]
            for op, value in steps:
                if op == "drain":
                    chunks.append([])
                else:
                    chunks[-1].append(value)
            expected_drained = tuple(
                v for chunk in chunks[:-1] for v in chunk[:capacity])
            expected_pending = tuple(chunks[-1][:capacity])
            expected_overflow = any(len(chunk) > capacity for chunk in chunks)
            expected_count = (None if expected_overflow else
                              sum(map(len, chunks)))
            assert replay(steps, capacity) == (
                expected_drained, expected_pending,
                expected_overflow, expected_count
            )
            checked += 1
    return checked


assert exhaustive() == 192
print("8 named traces and 192 deterministic buffer schedules passed.")
~~~

**Expected result:** Two entries fit into the two-place buffer and retain their timestamps. A third entry before the drain makes the exact count unavailable, even if subsequent captures succeed. Draining between captures avoids that particular overflow. The exhaustive replay uses six operations and three capacities, testing 192 possible schedules with a separate grouping calculation. It cannot establish how many physical tabs passed.

## Update log

- **2026-12-29:** Explained flags, counters and finite event queues using captured edges; added eight named traces and 192 offline schedules covering retained order, overflow and loss persistence. No hardware run claimed.

- **2026-12-26:** Expanded the spoken explanation of cooperative timing, deadline precedence, stale report handling, counter wraparound and interrupt trade-offs. Added a timing diagram and 62 offline checks; 11 deliberately faulty variants rejected. No board or hardware measurements claimed.

- **2026-12-21:** Added a timing exercise about short signals, arrival time and late input checks. Tested the Python replay only.

- **2026-12-19:** Added a timed replay, separate tests for missed and silent input, and board-check steps. Verified the offline logic; no board run claimed.
