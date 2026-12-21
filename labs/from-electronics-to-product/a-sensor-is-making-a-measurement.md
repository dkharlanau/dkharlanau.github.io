---
layout: default
title: "A Sensor Is Making a Measurement"
description: "Learn what an ultrasonic sensor measures, how to handle missing echoes, and how to test a distance reading before counting objects."
permalink: /labs/from-electronics-to-product/a-sensor-is-making-a-measurement/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-18
last_modified_at: 2026-12-21
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and Arduino reference review, with host-side distance and timeout checks. No physical board measurements claimed."
search_intent: "what an ultrasonic sensor measures and why no echo does not mean zero distance"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/industrial-ai/
  - /labs/industrial-ai/local-lab/
source_links:
  - title: "Arduino UNO R3 documentation"
    url: https://docs.arduino.cc/hardware/uno-rev3/
  - title: "Arduino pulseIn reference"
    url: https://docs.arduino.cc/language-reference/en/functions/advanced-io/pulseIn/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--a-sensor-is-making-a-measurement.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "When a button lies — Your first virtual factory station"
    url: "/labs/industrial-ai/local-lab/"
# ai-discovery-managed:end
---
# A Sensor Is Making a Measurement

**From Electronics to Product · Module 01 · Lesson 02**

**Treat a sensor reading as evidence, not as a decision.** Before you ask a device to count boxes or light a warning, work out what it measures and what it can miss.

Imagine a box moving along a short cardboard conveyor. You put an ultrasonic sensor next to the track. With the flat face square to the sensor, you may see a steady distance. Then you turn the same box a little. The number jumps, or it disappears. The box has not moved down the conveyor. What changed was the way it reflected sound. The problem is that the conveyor counter must tell a new box from the same box seen at a different angle.

An ultrasonic sensor sends a short burst of sound and listens for an echo. The time it measures covers the trip to the object and back, so we divide the travel distance by two. The sensor is not reading the word “box” and it is not detecting a completed delivery. It is giving the program a time that the program can turn into an estimate of distance.

This distinction matters most when there is no echo. Maybe nothing is in range. Maybe there is something there, but its surface sends the sound away from the receiver. The device cannot tell which story is true from the timeout alone. If you print “zero centimetres,” you have turned missing evidence into a very confident claim that something is touching the sensor. Print “no reading” instead. Keep that state separate all the way to the screen or indicator.

I would start by measuring a flat piece of cardboard at two known distances, then tilt it and see what changes. Work out how far the values move while the target is still. Do that before choosing the threshold for counting a box. And if the replies are unreliable in the position where the device will actually sit, change the mounting or compare another type of sensor before trying to fix it in software.

Here is the rule I would keep: **first the echo, then the distance, then the decision.** Each step adds meaning; none can supply a fact that the step before it never established.

## When to use each kind of sensor

A button can tell you that something pressed it. A light sensor can tell you how much light reached it. A distance sensor gives you another kind of evidence: how far away a reflecting surface seems to be. At a conveyor gate, a button might be enough if every box reliably presses it. If the box should not touch the device, try a distance reading and see whether the target gives a reliable echo in that position. There is no prize for choosing the more complicated sensor.

## After listening

Use a ruler, a flat cardboard target and an ultrasonic module whose supply and signal levels match the board. Check the exact module and board documentation before wiring; a 5 V output must not go directly into an input rated for 3.3 V. That electrical constraint matters even if the pins fit and the software compiles. Keep the board unplugged while changing wires. On Arduino-compatible hardware, the [Arduino pulseIn reference](https://docs.arduino.cc/language-reference/en/functions/advanced-io/pulseIn/) describes a bounded pulse read. Handle its zero return as a timeout, not as a valid distance.

Use the [Module 01 starter exercise](/labs/from-electronics-to-product/#module-electronics). Mark 20 cm and 40 cm, take five readings at each position, and report the spread rather than the best reading. Tilt the target in place, then remove it and clear the background. An angled target may still return an echo; record what happened rather than assuming it must fail. To check the no-reading branch even if a wall reflects sound, replay the values 1166, 0 and 2332 microseconds in the conversion step. At a working approximation of 343 metres per second, expect about 20 cm, no reading and about 40 cm. These numbers check the conversion, not the accuracy of your hardware.

To try the conversion without a board, save this as `echo.py` and run `python3 echo.py`. The constant uses centimetres per microsecond. The division by two accounts for the return trip.

```python
def distance_cm(echo_us):
    if echo_us == 0:
        return None
    return echo_us * 0.0343 / 2


for echo_us in (1166, 0, 2332):
    distance = distance_cm(echo_us)
    print("no reading" if distance is None else f"{distance:.1f} cm")
```

**Explain it aloud:** If the last reading was 20 cm and the next reading times out, what can you say for sure about the box? What would you try before using this signal as a counter?

### After listening: give an open button a known state
{: #give-an-open-button-a-known-state}

Give an input a defined state when the switch is open. An open switch breaks a connection. It does not, by itself, tell the pin to read low. If the pin has no other path to a known voltage, its reading can wander. Engineers call that a floating input.

For a first build, picture a start button on a small inspection station. We want the screen to say “released” when nobody is touching it. On an Arduino UNO R3, an internal pull-up resistor gives the input a weak connection to the board’s logic supply. The pin reads high while the switch is open. Pressing the switch connects the pin to ground, so it reads low. The code gives that low reading a useful name: pressed. High and low are electrical readings. Pressed and released are meanings we assign to them.

This is enough for a short wire and a button you are reading by hand. It is not yet an event counter. Mechanical contacts can bounce, which means they briefly open and close as they settle. If you later count presses, use the [virtual factory station](/labs/industrial-ai/local-lab/) to test the difference between a reading and a counted event.

1. With USB disconnected, connect one terminal of a normally open pushbutton to **D2** on an UNO R3 and the other switch terminal to **GND** on the same board. On four-pin buttons, check which legs are already joined; use terminals that connect only when pressed. Do not connect the button to the 5 V pin. [Arduino’s pull-up example](https://docs.arduino.cc/tutorials/generic/digital-input-pullup/) shows the wiring.
2. Connect USB, upload the sketch and open the serial monitor at 9,600 baud. Hold the button for a second, then release it. Expect repeated “released,” then “pressed,” then “released.” The pause makes the printout readable; it is not a debounce method.
3. With no board, trace the two switch states on paper. Then imagine that a wire fell out. Which message would you get, and which conclusion would still be unsafe?

```cpp
constexpr int buttonPin = 2;

bool buttonPressed(int pinLevel) {
  return pinLevel == LOW;
}

void setup() {
  Serial.begin(9600);
  pinMode(buttonPin, INPUT_PULLUP);
}

void loop() {
  const bool pressed = buttonPressed(digitalRead(buttonPin));
  Serial.println(pressed ? "pressed" : "released");
  delay(200);
}
```

With this wiring, a disconnected switch also reads as released. The sketch cannot tell those two situations apart. If a broken connection must stop a machine, do not use this teaching circuit as a safety interlock. **Remember: name what the input knows, not what you hope it means.** The states here are expected behaviour, not a report of a physical test.

[Back to Module 01](/labs/from-electronics-to-product/#module-electronics) · [Previous: What the Circuit Is Doing](/labs/from-electronics-to-product/what-the-circuit-is-doing/)

## Update log

- **2026-12-21:** Added a first button circuit to explain pull-ups, active-low readings and a disconnected wire.
- **2026-12-18:** Added the echo example, a no-reading rule and a board-free conversion exercise.
