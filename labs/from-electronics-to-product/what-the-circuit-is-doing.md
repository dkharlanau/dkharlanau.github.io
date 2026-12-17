---
layout: default
title: "What the Circuit Is Doing"
description: "Build a one-LED circuit with an Arduino UNO R3, learn what the resistor does, and trace the current before adding a sensor."
permalink: /labs/from-electronics-to-product/what-the-circuit-is-doing/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-17
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review of the 5 V UNO R3 circuit and host-side timing check. No physical board validation or measured current claimed."
search_intent: "how to build and understand a current-limited external Arduino LED circuit"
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
  - title: "Arduino UNO R3 — Blink"
    url: https://docs.arduino.cc/tutorials/uno-rev3/Blink/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--what-the-circuit-is-doing.json"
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
# What the Circuit Is Doing

**From Electronics to Product · Module 01 · Lesson 01**

Give current a complete path and a limit. For a simple LED, that means a path from an output pin through a resistor and the LED, back to ground. Before you switch it on, you should be able to point to the whole path. That habit will save you more time than memorising a diagram.

## Why the resistor is there

Think of the LED at a small inspection station. Eventually you might want it to turn on when a part is in place. Before adding that sensor, you want to know whether the light itself works. Otherwise, when nothing happens, you won't know whether the sensor missed the part or the output was wired wrong. Start with the output you can control directly.

**Voltage** is the difference between two points that can drive current. **Current** is the flow around the loop. **Resistance** limits that flow. **Power** tells you how quickly a part uses electrical energy; in the resistor, that energy mainly becomes heat. The LED has a direction: current passes from its anode to its cathode when it lights. The resistor can go on either side of the LED as long as the current must pass through both. You can't protect the LED by putting a resistor in a separate path.

On a 5 V UNO R3, a red LED that drops about 2 V leaves roughly 3 V across the resistor when the output is on. With 220 Ω, that suggests about 14 mA. That's an estimate, not a measured reading. A 330 Ω resistor would bring the estimate to about 9 mA. The board and LED documentation matter when you change parts. [Arduino's UNO R3 Blink guide](https://docs.arduino.cc/tutorials/uno-rev3/Blink/) explains the same current calculation for a red LED.

![Circuit path: Arduino pin D8 goes through a 220-ohm resistor to the red LED anode. The LED cathode returns to Arduino GND.](/assets/img/from-electronics-to-product/lesson-01-led-circuit.svg)

## Build and test one output

**Bench context and constraints.** The problem here is isolating a dark external LED before you introduce a sensor. This exercise assumes a USB-powered 5 V UNO R3 and an ordinary red LED in series with a resistor. If you use another board, check its logic voltage and output-current limit first.

**You'll need:** a 5 V Arduino UNO R3 or a documented compatible board, a USB data cable, a breadboard, jumper wires, one ordinary red LED, a 220 Ω or 330 Ω resistor, and Arduino IDE. A multimeter is optional. If your board uses 3.3 V logic, read its documentation before copying the example.

1. Disconnect USB before wiring. Connect **D8 → resistor → LED anode**. The longer LED lead is usually the anode if the leads haven't been cut. Check the part if you're unsure. Put the LED legs in separate connected rows.
2. Connect the **LED cathode → Arduino GND**. Check that the resistor is in the only path from D8 to the LED. Don't wire an LED directly from an output pin to ground without its resistor.
3. Connect USB. Choose the correct board and port in Arduino IDE. Paste and upload this sketch. Watch the external LED, not the LED on the board.

```cpp
constexpr int ledPin = 8;

void setup() {
  pinMode(ledPin, OUTPUT);
}

void loop() {
  digitalWrite(ledPin, HIGH);
  delay(500);
  digitalWrite(ledPin, LOW);
  delay(500);
}
```

Expect half a second on and half a second off: one full blink cycle per second. Now predict the result if you change both delays to 1,000 milliseconds. Upload the change and check your prediction. The second version takes **two seconds per full cycle**.

If the LED stays dark, check the board and upload first. Then unplug USB before changing any wires. Trace D8 to the resistor, the resistor to the anode, and the cathode to ground. A lead one row off can break the loop even if the sketch uploaded correctly. If you have a multimeter, you can measure the voltage **across the resistor** in DC voltage mode with the output steadily on, then estimate current from voltage divided by resistance. Don't put the meter across the pin and ground in current mode.

## What this proves

A blinking LED shows that the sketch, the pin and the light can work together. It tells you nothing yet about whether there is a part at the inspection station. Next time an indicator goes dark, ask which link you've actually checked. That question is just as useful when a green status in an integration monitor hasn't reached the business process.

**Remember:** **Pin → resistor → LED → ground.** Trace the path before changing the code.

**Check yourself.** If the resistor moves to the ground side of the LED and stays in the same path, does the current still pass through it? Yes. If the path to ground is broken, can changing the delay make the LED light? No.

This is a bench exercise for a low-voltage USB-powered board. The figures above are expected values, not reported hardware measurements. For the next topic, return to [what a sensor can measure](/labs/from-electronics-to-product/#lesson-02).
