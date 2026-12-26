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
last_modified_at: 2026-12-26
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
  - title: "Arduino UNO R3 analog input tutorial"
    url: https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput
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

**Principle: a sensor measures a physical quantity, not the business event you want to detect.** The first job of an engineer is to establish what the hardware actually observes, then preserve the limits of that observation as the information travels through the software.

In the previous lesson we followed the current through a simple circuit. Now imagine that the same little board has to notice something around it. You are building a cardboard parking bay on a desk, and you would like the light to tell you when a model car is close to the back wall. You could buy an ultrasonic module, connect it to an Arduino and find a short program that prints the distance. But when the display suddenly says zero, what does that mean? Is the car touching the sensor, has it left the bay, or did the receiver fail to hear an echo? The program runs, yet we still do not know what happened. That is the problem this lesson addresses.

## From the physical world to a number

Think of a sensor as a translator with a very limited vocabulary. A thermometer responds to temperature, a light-sensitive resistor responds to illumination and an ultrasonic receiver responds to sound. None of them knows the purpose of the product. The translator has to convert the physical effect into an electrical signal that a circuit can interpret. Sometimes we do part of that work with two inexpensive components. Sometimes a module contains amplification, a processor and a communication interface of its own. The distinction matters when you are deciding which wire goes to the board and which calculation belongs in your code.

A good first example is a light-dependent resistor, often called an LDR or photoresistor. As the amount of light changes, its resistance changes. If you connect one leg to the positive supply and the other straight to an analog input, you have not created a useful voltage measurement. An Arduino input draws very little current in normal operation. With almost no current through the resistor, there is almost no voltage drop across it. We need a second resistor to form a voltage divider, with a connection back to ground. The analog input reads the junction between them, so the voltage depends on their relative resistances.

Suppose our reference circuit uses a nominal five-volt supply, an LDR at the top and a ten-kilohm fixed resistor at the bottom. If the two resistances happen to be ten kilohms each, the junction is halfway between supply and ground: about two and a half volts. If the LDR drops to two kilohms under brighter light, more of the supply voltage appears across the fixed resistor, and the junction rises to about four point two volts. If the LDR rises to forty kilohms in a darker room, the junction falls to one volt. These are calculations for an ideal divider, not measured values from a particular photoresistor. The arrangement is important. Swap the positions of the resistors and the voltage changes in the opposite direction.

This is where the analog-to-digital converter, or ADC, comes into the picture. The Arduino UNO R3 has a ten-bit ADC. It can express a measurement as one of 1,024 possible integer codes, from zero to 1,023. Think of a scale with discrete marks rather than an endless number of positions. With a nominal five-volt reference the step size is roughly five millivolts. An input at about the middle of the reference range should produce a number near 512. But the number 512 is not a measurement of light in lux. It is a voltage code, and the voltage is related to the LDR through the divider. To claim a number in lux, we would need a suitable conversion model and evidence about the physical sensor, including its response to different light sources.

A different board might have a three-point-three-volt input limit and a different ADC range or reference. Even two boards with the same Arduino programming interface do not necessarily tolerate the same signal voltage. So the pin name A0 is not a sufficient connection specification. Check the board and the sensor together. The official [Arduino UNO R3 analog input tutorial](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput) explains the voltage divider and ADC; follow the electrical limits of your actual hardware, not a generic sketch from another device.

## When to use each kind of sensor

Let us put three small sensors side by side. The first is a button. Its circuit gives us a digital input, a high or a low voltage interpreted as a logical state. We need to define what happens when the switch is open; an input with no defined connection can float. In a common pull-up arrangement, the open switch reads high and the pressed switch connects the input to ground, so it reads low. High does not always mean yes. The wiring determines which electrical level represents the meaning you want. We will use that exact example in the practical section below.

The second sensor is the photoresistor divider. Its output can vary across a range, so we read the ADC rather than ask only whether the pin is high or low. The third is an ultrasonic module with a trigger and an echo interface. It uses digital signals, but the interesting information is not simply whether its echo pin is high. It is how long the pulse lasts. Imagine a stopwatch running between two electrical transitions. That is a time measurement expressed in microseconds, even though the wire only has two logical states.

Many newer sensors communicate through interfaces such as I2C or SPI. An environmental sensor might contain its own ADC, compensation logic and digital registers. The controller reads bytes using the protocol defined by the manufacturer. A library can make that operation look like a call to read temperature, but it is still a request and a response, and the response can fail. A bus with multiple sensors needs the correct signal levels, wiring, addressing or chip selection, and timing. Read the selected module's documentation before choosing the library. The abstraction makes code easier to read; it does not remove the electrical interface.

This is a useful distinction when you walk into an electronics store. The word digital on a package does not tell you that the product delivers a fully interpreted business fact. You may get a single level, a pulse, a sequence of bytes, a frame of pixels or a number in specified units. You choose your input interface by finding out which of those the device actually provides. A simple button may be the best answer when the model car is supposed to touch an end stop. A light beam can notice an object interrupting a known path. Distance sensing is attractive when you need a non-contact estimate of position, but the mounting and the target become part of the design.

## Follow the echo

Return to our model parking bay. On a typical trigger-and-echo ultrasonic module, the controller requests a measurement. The module emits a short burst of high-frequency sound. Sound travels through air, reaches a surface and may reflect back. The module's receiver detects a suitable return and represents a time interval on its echo output. The exact trigger, output voltage, range and timing requirements depend on the module. We will reason about the usual round-trip model, not assume that every distance sensor works like this.

At approximately twenty degrees Celsius, a convenient working value for the speed of sound in air is 343 metres per second. A model car twenty centimetres away gives a theoretical path of forty centimetres: twenty there and twenty back. In microcontroller units, that takes about 1,166 microseconds. A target forty centimetres away gives around 2,332 microseconds. The numbers on the pulse change because the sound has further to travel. Notice that the controller does not compute the distance by looking at the strength of the signal. It uses the time and the assumed speed, then divides the journey by two.

The equation is worth remembering in words, because it tells you why the conversion works. Speed multiplied by time gives the total travel distance. Divide by two to obtain the estimated one-way distance. To use centimetres and microseconds, 343 metres per second becomes 0.0343 centimetres per microsecond. Multiply the pulse width by that value and divide by two. An easy mistake is to forget the division, or to mix milliseconds and microseconds. The result can look convincing on a display even when it is twice or a thousand times too large.

<figure>
<img src="/assets/img/from-electronics-to-product/lesson-02-measurement-path.svg" alt="An ultrasonic module faces a target twenty centimetres away. Sound travels twenty centimetres out and twenty back; a pulse width of about 1166 microseconds gives a distance estimate of twenty centimetres. No complete pulse is a separate missing-reading state." width="960" height="480" loading="lazy" decoding="async">
<figcaption>One physical measurement, two journeys, and two possible software outcomes. The values are calculated examples.</figcaption>
</figure>

Now ask what happens when we turn the car sideways. Sound may reflect away from the receiver. A cloth-covered surface may respond differently from hard cardboard. Another object or the back wall may produce a return. Close to the sensor there can be a region where it cannot distinguish an echo from its own transmission. At a large distance the return may be too weak. The speed of sound also changes with the conditions in the room. A single echo time is therefore an estimate for a detected reflection, not proof that the nearest object or even the car itself was measured. This helps explain why a new sensor mounted in a product may behave differently from the same sensor on an empty desk.

If a complete pulse does not arrive in the time allowed, the Arduino function pulseIn can return zero. Read that value as missing information, not the distance zero. It makes no promise about whether the bay is empty or occupied. The device can only report that this attempt did not produce a usable pulse. A timeout should leave the reading without a distance value and preserve the reason as far as the driver knows it. A missing value is not a different way to write zero. Zero is a number and missing is a statement about the evidence. That distinction should survive conversion, logging and any message you send to another application.

## Design the software around the observation

How do we make this understandable in code? I would separate three responsibilities even in a small Arduino sketch. The hardware adapter takes the measurement and returns the raw observation or a failure reason. A converter checks the meaning and units of that observation and produces an estimate. The product logic decides what the estimate is allowed to change. If you print the values to Serial Monitor initially, show both the raw timing and the converted distance. When a timeout occurs, show a short explanation rather than a plausible number. This is much easier to diagnose than a light which mysteriously turns red.

The distinction between a missing reading and a number outside a specified operating range is also worth keeping. Imagine our teaching model only accepts distances between five and one hundred centimetres. Those are illustrative software limits, not a specification of a particular module. A complete pulse can imply an estimate outside that interval. It is not the same event as failing to get a pulse. The program should record the evidence it received, mark the estimate unsuitable for this purpose, and avoid presenting it as a valid distance. Choose the actual limits from the selected sensor's documentation and the geometry of the product. Do not use the illustrative limits as safety settings.

There is a second timing question. The function waits for a pulse and has a timeout. Waiting for much longer than the task needs can leave your other code unable to respond promptly. If you choose a very short timeout, you may reject echoes that could have answered a legitimate question. Choose a bound with the manufacturer’s timing requirements and your maximum distance in mind. For example, a purely calculated round trip for one hundred centimetres takes about 5.8 milliseconds under our assumptions. That is not a recommended timeout for a real module: the trigger, receiver behaviour and subsequent measurement interval also need to be considered. We will deal with scheduling and responsiveness later in the course. For now, keep the duration of a pulse separate from the time allowed to obtain one.

For a developer used to integration architecture, this is surprisingly familiar. A source does not return the business meaning of a record simply because a request completed. An interface contract defines units, status, allowable values and what a missing response means. A distance module is a physical source system. A program that hands a raw integer to a dashboard without telling it whether the integer represents time, voltage or centimetres has the same kind of interface problem as an enterprise integration with an ambiguous field.

Here is an example of what an honest record can contain: the sensor identity, the measurement attempt, the unit of the raw value, its outcome, the estimate when available and the assumptions used for conversion. You don't need an enterprise message broker to do this on a desk. A serial log with these fields is enough to begin. Later, if you send readings from an ESP32 to a local application over Wi-Fi, the receiving program will know whether it has received a reading or simply a report that the attempt failed. This also helps when you replace the module. You can keep the product logic and change the interface adapter, provided the new source can support the same measurement contract.

## Choosing the simplest useful measurement

Before buying more sensors, describe the question in ordinary language. Is an end stop pressed? How bright is the room? How far away is a reflecting surface? Has a person moved forward in a video frame? The last question illustrates the difference between measurement and interpretation again. A camera produces an image, not a posture diagnosis. Image processing or an edge model can estimate landmarks from pixels, and another step may compare those landmarks with a reference. If the person is out of frame, that is not evidence that their posture is good. The same vocabulary of observations, conversions and missing evidence applies beyond the ultrasonic module. A camera is useful when the task needs information that a simple sensor cannot provide. It is not automatically a better choice for a parking bay.

Start with a reference whose meaning you understand. A ruler gives you an independently established distance from the face of the ultrasonic module to a flat target. A multimeter can show the divider voltage that you expect the ADC to encode. Serial Monitor shows what the controller thinks it has observed. A logic analyser can show the digital transitions and their timing if a pulse measurement seems surprising. The instruments answer different questions: a multimeter is appropriate for a steady voltage; a digital timing tool can expose edges you cannot inspect by eye. Follow the input limits and ground connection requirements of each instrument. These are ways to isolate a layer of the problem, not proof that we have tested this particular hardware here.

The next lesson will show how to compare repeated measurements with a fixed reference and how to decide whether a reading is reliable enough for a threshold. Resist the temptation to begin there. An average of numbers with the wrong units is still wrong, and a filter cannot recover evidence that the receiver never obtained. First understand the physical signal, the interface, and the calculation. Then you can talk about repeatability and decisions with a much stronger foundation.

Here is the mental model I would take away: **what happened, what arrived, what follows.** The physical effect happens in the world. An electrical observation arrives at the controller. A conversion and a decision follow only if that observation supports them. If you can explain these three stages using a button, a photoresistor and an echo, you already have a way to approach an unfamiliar sensor. The hardware might change, but this way of asking questions stays useful.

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

### Paper exercise: preserve what the sensor knows
{: #paper-measurement-contract}

Run this independent Python example without a board. The distances and ADC codes are calculated with stated assumptions; none was measured on hardware. Its five-to-one-hundred-centimetre range is a teaching example, not a module specification. The ideal ADC model illustrates quantization without reference, circuit, or converter errors. The checks cover units, missing evidence, range boundaries, voltage-divider orientation and invalid input.

~~~python
"""Illustrative calculations, not physical measurements or a hardware driver."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Reading:
    status: str
    echo_us: int | None
    cm: float | None

def convert_echo(echo_us, speed=343.0, minimum=5.0, maximum=100.0):
    if type(echo_us) is not int or echo_us < 0:
        raise ValueError("expected non-negative integer microseconds")
    if not all(isfinite(x) for x in (speed, minimum, maximum)) or speed <= 0 or not 0 <= minimum <= maximum:
        raise ValueError("invalid conversion assumptions")
    if echo_us == 0:
        return Reading("no reading", 0, None)
    cm = echo_us * speed / 20000
    if not minimum <= cm <= maximum:
        return Reading("outside teaching range", echo_us, None)
    return Reading("estimate", echo_us, cm)

def divider_voltage(top_ohms, bottom_ohms, supply):
    if not all(isfinite(x) for x in (top_ohms, bottom_ohms, supply)) or min(top_ohms, bottom_ohms, supply) <= 0:
        raise ValueError("positive finite values required")
    return supply * bottom_ohms / (top_ohms + bottom_ohms)

def ideal_adc(voltage, reference=5.0, bits=10):
    if type(bits) is not int or not 1 <= bits <= 16 or not all(isfinite(x) for x in (voltage, reference)) or reference <= 0 or not 0 <= voltage <= reference:
        raise ValueError("outside ideal ADC model")
    return min((1 << bits) - 1, int(voltage / reference * (1 << bits)))

def checks():
    import math
    assert convert_echo(0) == Reading("no reading", 0, None)
    assert convert_echo(1166).status == "estimate"
    assert math.isclose(convert_echo(1166).cm, 20, abs_tol=0.01)
    assert math.isclose(convert_echo(2332).cm, 40, abs_tol=0.01)
    assert convert_echo(100).status == "outside teaching range"
    assert convert_echo(100).cm is None
    assert convert_echo(6000).status == "outside teaching range"
    assert convert_echo(6000).echo_us == 6000
    assert convert_echo(291).status == "outside teaching range"
    assert convert_echo(292).status == "estimate"
    assert convert_echo(5830).status == "estimate"
    assert convert_echo(5831).status == "outside teaching range"
    assert convert_echo(1166, speed=330).cm < convert_echo(1166).cm
    assert divider_voltage(10000, 10000, 5) == 2.5
    assert math.isclose(divider_voltage(2000, 10000, 5), 4.1666666667)
    assert divider_voltage(40000, 10000, 5) == 1
    assert math.isclose(divider_voltage(10000, 2000, 5), 0.8333333333)
    assert ideal_adc(0) == 0
    assert ideal_adc(2.5) == 512
    assert ideal_adc(5) == 1023
    assert ideal_adc(2.5, bits=12) == 2048
    assert ideal_adc(1.65, reference=3.3) == 512
    for call in (
        lambda: convert_echo(-1), lambda: convert_echo(1.2),
        lambda: convert_echo(True), lambda: convert_echo(1, speed=float("nan")),
        lambda: convert_echo(1, minimum=100, maximum=5),
        lambda: divider_voltage(0, 10000, 5),
        lambda: ideal_adc(5, reference=3.3), lambda: ideal_adc(float("nan")),
        lambda: ideal_adc(2.5, bits=0),
    ):
        try:
            call()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("31 illustrative checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected output: `31 illustrative checks passed`. Explain why the rejected echo keeps its original time but carries no accepted distance; then reverse the divider and explain why the voltage changes direction. Consult the actual sensor and board datasheets before choosing connections, range or timing.

## Update log

- **2026-12-26:** Expanded the spoken lesson with analog, digital, pulse and bus interfaces, a voltage-divider and ADC model, the ultrasonic measurement diagram, and 31 offline checks. No physical measurements or board test claimed.

- **2026-12-21:** Added a first button circuit to explain pull-ups, active-low readings and a disconnected wire.
- **2026-12-18:** Added the echo example, a no-reading rule and a board-free conversion exercise.
