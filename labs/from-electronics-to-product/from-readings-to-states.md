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
last_modified_at: 2026-12-19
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

**Principle: a reading tells you what the sensor saw; a state tells the device how to respond.** If the signal moves around your threshold, don't make the light start its decision from scratch on every measurement. Give the program a small memory of what it has already confirmed.

Take the cardboard parking guide from the previous lesson. Its job is to light an LED when the box is close to the back of the bay. Here is the problem: with one distance threshold, a tiny change near the line can make the light switch on and off while the box stays still. That makes the light difficult to act on. The context matters: this is a tabletop position guide, not a safety device. A little delay is acceptable; a false claim that the sensor sees a clear bay is not.

Start with the three things the guide can honestly say. It can say **clear** when it has evidence the box is far enough away. It can say **present** when it has confirmed the box is close. At startup, and when it gets no echo, it says **unknown**. For this example, the LED only means “close confirmed.” Both clear and unknown leave it dark. That's fine for looking at the code, but the light alone cannot tell the user why it's off. Keep the actual state visible in your test output.

Now decide how much evidence changes the state. Use two consecutive readings at or below eleven centimetres to turn the light on, and a reading at or above thirteen to clear it. Between the two limits, keep the current state and break any run of near readings. The gap between the entry and exit thresholds is called **hysteresis**. It gives the light room to stay steady. Requiring two near readings is a separate choice. It helps reject a single unusual reading but can make the light slower to respond.

Imagine the sensor says twelve centimetres twice during one test. On the way in, it says twelve before you've confirmed that the box is close, so the light stays off. On the way out, it says twelve after you've confirmed the box is close, so the light stays on until thirteen. The number didn't change. The evidence you had before it arrived did. If you've ever drawn a process where the same message means a different thing after an approval, this is the same idea at the scale of a small device.

What if the sensor misses a reading just after the light turns on? In this guide, it turns the LED off, switches to unknown and drops the near count. It takes two fresh near readings to confirm presence again. A missed echo and a stream that stops entirely are different failures. If the program never gets another input, this little rule never sees a missing reading. The next lesson deals with time; for now, don't credit this rule with spotting a silent sensor.

**Remember: read, remember, respond.** Read once, remember what the inputs have confirmed, and respond from that state. If you can't explain what a dark light means, check what the program remembers before adding more electronics.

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

[Back to Module 02](/labs/from-electronics-to-product/#module-behaviour) · [Previous: When a Reading Can Be Trusted](/labs/from-electronics-to-product/when-a-reading-can-be-trusted/)

## Update log

- **2026-12-19:** Added the entry and exit rules, offline practice and a path to try the same logic on the reference board. Verified host-side behavior; no board run claimed.
