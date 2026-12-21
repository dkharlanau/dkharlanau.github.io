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
last_modified_at: 2026-12-21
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

**Principle: wait for a deadline, not inside a pause.** If the light needs to stay on for half a second, remember when it came on and check the clock again on the next pass. Your program can keep checking the input in the meantime.

Take the parking guide from the last lesson. The box is close, and the LED starts to pulse. Someone pulls the box away just after the light turns on. If the sketch is halfway through a long `delay()`, it won't reach the next sensor check until that pause ends. That's the problem: the light has its own rhythm, but the device still needs to notice that the box has gone. In this context, a tabletop guide with one LED, the output should follow evidence about the box, not the other way around.

I would give each part of the program one question. Is a new reading ready? Has it been too long since the last report? Is it time to change the light? Nothing about the second or third question requires waiting. If the light is not due to change, leave it alone and return to the start of the loop. If the box is now clear, turn the light off without waiting for the end of a pulse. The timing belongs to the output; it doesn't get to delay the decision.

There are two kinds of missing input. A sensor can report that it tried and got no echo. In that case the guide changes to unknown as soon as it sees the report. Or the measurement code can stop sending reports. Then there is no new message to read, not even a failure. Compare the current time with the time of the last report. If the input is overdue, stop displaying the old decision. A dark light still doesn't show whether the bay is clear or the report is missing; that difference belongs in the status you show when you test the device.

Here's an example with easy numbers. Start with the light on at zero. At 100 milliseconds, a fresh report still says the box is present. At 200, the box is gone. The light turns off then, even though its planned first pulse would have lasted 500 milliseconds. In a different run, there is no report after zero. The guide moves to unknown at 350 milliseconds in this exercise. Those are practice settings, not hardware guarantees. Choose a real expiry period only after you know how often a reading should arrive and how much delay you can live with.

An Arduino sketch normally runs its main loop in sequence. Taking out the LED delay does not make every other operation instant. For example, the ultrasonic reading from Lesson 02 can still wait for a pulse. That puts a limit on the response time: if your sketch spends most of the gap waiting for an echo, it can't check the clock in the middle. Start with a bounded wait and measure the longest gap between checks. The important constraint is the longest gap you can tolerate, not just the typical one. If that is not fast enough, change how the input is collected rather than hoping that a shorter LED pulse will fix it.

**Remember: read, check the age, then draw the light.** A missed report is evidence of a gap, not evidence of an empty bay. Timing should help the guide report that difference promptly.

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

## Update log

- **2026-12-21:** Added a timing exercise about short signals, arrival time and late input checks. Tested the Python replay only.

- **2026-12-19:** Added a timed replay, separate tests for missed and silent input, and board-check steps. Verified the offline logic; no board run claimed.
