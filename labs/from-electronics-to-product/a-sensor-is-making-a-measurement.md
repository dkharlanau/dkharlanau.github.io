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
last_modified_at: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and Arduino reference review, with host-side distance and timeout checks; added TMP102 datasheet and 29 prepared register checks plus exhaustive 12-bit code round trips. Reviewed NXP and TI pull-up sizing guidance and checked a nominal two-bound arithmetic fixture. No physical board measurements claimed."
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
  - title: "Texas Instruments TMP102 datasheet"
    url: https://www.ti.com/lit/ds/symlink/tmp102.pdf
  - title: "NXP I2C bus specification, UM10204"
    url: https://www.nxp.com/docs/en/user-guide/UM10204.pdf
  - title: "TI I2C Bus Pull-Up Resistor Calculation, revision A"
    url: https://www.ti.com/lit/an/slva689a/slva689a.pdf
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

In the previous lesson we followed the current through a simple circuit. Now the same little board has to notice something around it. You are building a cardboard parking bay on a desk, and you would like the light to tell you when a model car is close to the back wall. You could buy an ultrasonic module, connect it to an Arduino and find a short program that prints the distance. But when the display suddenly says zero, what does that mean? Is the car touching the sensor, has it left the bay, or did the receiver fail to hear an echo? The program runs, yet we still do not know what happened. That is the problem this lesson addresses.

## From the physical world to a number

Think of a sensor as a translator with a very limited vocabulary. A thermometer responds to temperature, a light-sensitive resistor responds to illumination and an ultrasonic receiver responds to sound. None of them knows the purpose of the product. The translator has to convert the physical effect into an electrical signal that a circuit can interpret. Sometimes we do part of that work with two inexpensive components. Sometimes a module contains amplification, a processor and a communication interface of its own. The distinction matters when you are deciding which wire goes to the board and which calculation belongs in your code.

A good first example is a light-dependent resistor, often called an LDR or photoresistor. As the amount of light changes, its resistance changes. If you connect one leg to the positive supply and the other straight to an analog input, you have not created a useful voltage measurement. An Arduino input draws very little current in normal operation. With almost no current through the resistor, there is almost no voltage drop across it. We need a second resistor to form a voltage divider, with a connection back to ground. The analog input reads the junction between them, so the voltage depends on their relative resistances.

Our reference circuit uses a nominal five-volt supply, an LDR at the top and a ten-kilohm fixed resistor at the bottom. If the two resistances happen to be ten kilohms each, the junction is halfway between supply and ground: about two and a half volts. If the LDR drops to two kilohms under brighter light, more of the supply voltage appears across the fixed resistor, and the junction rises to about four point two volts. If the LDR rises to forty kilohms in a darker room, the junction falls to one volt. These are calculations for an ideal divider, not measured values from a particular photoresistor. The arrangement is important. Swap the positions of the resistors and the voltage changes in the opposite direction.

This is where the analog-to-digital converter, or ADC, comes into the picture. The Arduino UNO R3 has a ten-bit ADC. It can express a measurement as one of 1,024 possible integer codes, from zero to 1,023. Think of a scale with discrete marks rather than an endless number of positions. With a nominal five-volt reference the step size is roughly five millivolts. An input at about the middle of the reference range should produce a number near 512. But the number 512 is not a measurement of light in lux. It is a voltage code, and the voltage is related to the LDR through the divider. To claim a number in lux, we would need a suitable conversion model and evidence about the physical sensor, including its response to different light sources.

There is one detail about that number which is easy to miss. The converter compares the input voltage with a reference voltage. Take the divider with two equal resistances. If the example supply changes from five volts to four point eight volts, the junction changes from two point five to two point four volts. If the converter's reference follows that very same supply, both measurements are still halfway up its scale. The ideal code remains five hundred and twelve. The voltage changed, but the ratio did not.

Now hold the reference at five volts while the divider's supply falls to four point eight. The junction is again two point four volts, but this time the converter reports a smaller number. Nothing happened to the light. The change came from the way we measured the divider. This is the idea behind a ratiometric measurement: a resistive sensor and its reference can share a proportional relationship so that a common supply variation cancels in the ratio.

An independent voltage-output sensor presents a different problem. If it keeps producing two point five volts as the reference falls, its code rises. So the right approach depends on what the sensor delivers. A fixed conversion from codes into volts using five volts will be wrong if the actual reference is different. Stable codes do not prove a stable supply or an accurate physical measurement.

In real equipment the supply at the sensor and the reference at the converter need not track perfectly. Wiring losses, different ground potentials, noise, converter errors and sensor response can affect the result. The example is just a calculation; do not change a board's reference wiring or supply to demonstrate it. The important habit is to know what both sides of the ratio represent before interpreting the number.

A different board might have a three-point-three-volt input limit and a different ADC range or reference. Even two boards with the same Arduino programming interface do not necessarily tolerate the same signal voltage. So the pin name A0 is not a sufficient connection specification. Check the board and the sensor together. The official [Arduino UNO R3 analog input tutorial](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput) explains the voltage divider and ADC; follow the electrical limits of your actual hardware, not a generic sketch from another device.

## When to use each kind of sensor

Compare three small sensors side by side. The first is a button. Its circuit gives us a digital input, a high or a low voltage interpreted as a logical state. We need to define what happens when the switch is open; an input with no defined connection can float. In a common pull-up arrangement, the open switch reads high and the pressed switch connects the input to ground, so it reads low. High does not always mean yes. The wiring determines which electrical level represents the meaning you want. We will use that exact example in the practical section below.

The second sensor is the photoresistor divider. Its output can vary across a range, so we read the ADC rather than ask only whether the pin is high or low. The third is an ultrasonic module with a trigger and an echo interface. It uses digital signals, but the interesting information is not simply whether its echo pin is high. It is how long the pulse lasts. A stopwatch running between two electrical transitions is a good mental picture. That is a time measurement expressed in microseconds, even though the wire only has two logical states.

This is a useful distinction when you walk into an electronics store. The word digital on a package does not tell you that the product delivers a fully interpreted business fact. You may get a single level, a pulse, a sequence of bytes, a frame of pixels or a number in specified units. You choose your input interface by finding out which of those the device actually provides. A simple button may be the best answer when the model car is supposed to touch an end stop. A light beam can notice an object interrupting a known path. Distance sensing is attractive when you need a non-contact estimate of position, but the mounting and the target become part of the design.

## How a sensor sends a number

A more interesting connection appears when the sensor does the conversion for us. Think about adding a small temperature sensor to the parking station. We might want to know whether the air temperature has changed, because that can affect our distance estimate. Instead of putting an analog voltage on a pin, the temperature sensor can deliver a number as a series of bits.

Let's follow that conversation. A common interface is I2C, pronounced I squared C. It uses two signal wires: a clock, called SCL, and a data line, called SDA. The clock provides a rhythm so that the receiving circuit knows when a bit is being transferred. The data line carries the address, requests and replies. There is also a power connection and a shared ground in an ordinary sensor circuit. Two signal wires do not mean that the entire sensor needs only two wires.

There is a useful reason why these lines have pull-up resistors. The connected circuits can pull a line low, then release it so that a resistor brings it back up to the bus voltage. Several devices can share that arrangement without each having to drive the line high. The resistors belong to the electrical design of the bus. A sensor breakout may already contain them; blindly adding another pair changes the effective resistance. The signal voltage must be acceptable to each connected device.

Here is a connection problem worth understanding before we add a second sensor. Think of a bus line as a small capacitor spread along the wires, the circuit boards and the connected pins. When a device releases the line, the pull-up resistor charges that capacitance. The voltage does not jump instantly. It rises along a curve. The larger the resistance or the capacitance, the longer the rise takes.

Now imagine two modules with a pull-up resistor on each data line. If both resistors go to the same compatible bus supply, they act in parallel. Two resistors of four point seven kilohms become an effective resistance of two point three five kilohms. The line can rise faster, but the device pulling it low now has to sink more current. This is Ohm's law appearing in a digital conversation. A stronger pull-up is not always better.

We can see the trade-off on paper. Assume a single three-point-three-volt bus, one hundred picofarads of capacitance per line, and devices with an appropriate low-level output rating. Under these assumptions, one four-point-seven-kilohm pull-up gives a calculated rise time of about four hundred nanoseconds. Two in parallel give about two hundred. The first exceeds the three-hundred-nanosecond upper rise-time limit of Fast-mode I2C. The second fits that limit, but a large number of parallel pull-ups can exceed the current a device is specified to sink.

If the clock is slower, the rise-time requirement may be less demanding. That is one option to investigate, not a cure for an incompatible signal voltage or an overloaded output. Before adding a module, check the actual pull-up rail, installed resistors, allowed pin voltages and the weakest output on the bus. A reliable digital connection still begins with an analog circuit.

How does the controller select one sensor if several share those wires? It sends a device address. A temperature sensor such as the Texas Instruments TMP102 can respond at one of several addresses depending on its address pin. Within that sensor there are also registers, small locations where values and settings are stored. A device address selects the sensor. A register number selects information inside it. They are like two parts of a postal address: the building and the room.

The controller first selects the temperature register, then requests its two bytes. We must check that the request was acknowledged and that both bytes arrived. In the normal twelve-bit operating mode of this example, the useful bits describe a signed number. Each count represents one sixteenth of a degree Celsius. If the number is four hundred, the answer is twenty-five degrees. A negative count is possible too; the datasheet tells us how to interpret it. The programming library handles basic communication, but we still need to know the register format.

This is why a temperature of zero and the absence of a reply are quite different. Two valid zero bytes may describe zero degrees Celsius. An incomplete reply describes no accepted temperature. Neither a successful address scan nor an acknowledgment proves that the physical reading is accurate or fresh. The sensor may be returning its last completed measurement. The software has to understand the configured conversion interval and when a new observation becomes available.

When choosing an interface, compare that arrangement with SPI, where a clock and a chip-select signal are commonly used to address an individual device, with separate data directions in the usual four-signal arrangement. UART uses agreed serial timing without a shared clock wire, commonly with a transmit and a receive line. These interfaces solve different connection problems. None defines how a specific sensor represents a temperature or distance.

That distinction matters when you are building a device which has a display, a sensor and a microcontroller. Start with the device documentation, then choose the appropriate interface and software library. Give the rest of your application a measurement record with a known unit and a separate missing-reading state. That way the logic does not need to know whether the temperature came from an analog pin or two bytes on a bus.


## Read the limits before you buy the part

A useful way to choose a component is to treat its datasheet as a contract with conditions. It tells us what we can expect from the particular device, provided that we operate it within the stated conditions. The name of the sensor is not that contract. A product listing may say it works with Arduino, but an Arduino UNO and an ESP32 can have different power and signal voltages. We need a little more information before connecting anything.

Stay with the temperature sensor from the previous section. The TMP102 is a small integrated circuit that measures temperature and sends a digital number. A shop may sell a module with the TMP102 mounted on a small board. Those are two different things. The bare chip has its own electrical limits; the module may add a regulator, resistors or a circuit that translates signal voltages. The module's schematic and documentation tell us whether those extra circuits are really present. A photo and the words "Arduino compatible" do not establish the connection requirements.

Open the manufacturer's datasheet for the exact part. There are two sections I look at before the application examples. The first lists the recommended operating conditions. These are the conditions within which the part is designed to perform its specified job. The second lists absolute maximum ratings. They describe electrical and environmental stress limits, not a set of values we should aim to reach. Being below an absolute maximum does not mean the device is guaranteed to work properly.

For the bare TMP102, the manufacturer's revision I datasheet gives a recommended supply range of one point four to three point six volts. The absolute maximum supply rating is four volts. Now try three supply examples on paper. Three point three volts is inside the recommended range. Three point seven volts is below the absolute maximum but outside the recommended range. Five volts exceeds even that stress limit. The middle example is important. It shows why checking only whether we are below the larger number is not enough.

There is a second question. What does three point three volts mean on the power supply label? A real regulator has tolerances and the voltage can change with load and temperature. In our example, assume the complete voltage range is within five percent of three point three volts, including the variations we have specified. The lowest value is about three point one four volts; the highest is about three point four seven volts. This illustrative range is still inside the sensor's recommended supply limits. A nominal three point five five volts with the same tolerance is different. Its upper end is about three point seven three volts. Although the value printed on the label is below three point six, the proposed supply range is not.

Those calculations are not a recommendation to connect either source. We have only checked the supply-voltage requirement, under our stated assumptions. Transients, polarity, available current and other conditions also matter. In particular, I squared C has its own signal rules. Look at the chip's input thresholds, its allowed pin voltages, the actual pull-up voltage and the controller's limits. Supplying the chip with the right voltage does not make every connected signal suitable. Do not assume a bare sensor, a module, and a five-volt controller can be wired together directly.

The next table worth reading is the electrical characteristics. It usually distinguishes minimum, typical and maximum values under specific test conditions. Typical describes a representative result, rather than a bound on all parts. Minimum and maximum values apply only with their stated conditions and notes. For the TMP102, read the temperature-error row for minus twenty-five to eighty-five degrees Celsius. Revision I gives a typical error of plus or minus half a degree. The maximum error under those conditions is plus or minus two degrees. We cannot replace the maximum with the more attractive typical figure just because the display has several decimal places.

This is a good bridge to the next lesson. Even when we decode a value such as twenty-five degrees correctly, the sensor does not necessarily know the exact air temperature beside our object. It senses its own temperature and can be influenced by its mounting, nearby electronics and the time needed for thermal equilibrium. If the business decision depends on a difference of half a degree, we need to ask whether those measurement limits are sufficient before choosing this part.

I keep four short questions on a component note: What exact part and package is it? What power and signals may reach it? What does it promise under those conditions? What must we verify in the actual assembly? With those answers on paper, we can decide whether the sensor fits our product or needs a different interface. The remaining unknowns become questions for the supplier or for a later bench test. The datasheet is an input to engineering judgment, not a certificate of compatibility.


<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-02-supply-window.svg" width="960" height="455" loading="lazy" decoding="async" alt="Bare TMP102 recommended supply window 1.4 to 3.6 V, absolute maximum supply 4 V. Example 3.3 V plus or minus five percent fits only the voltage window; 3.55 V plus or minus five percent exceeds the operating maximum. Five volts exceeds the absolute maximum.">
  <figcaption>Compare the entire proposed supply interval, not just the number on the label. Data: TMP102 datasheet, revision I, sections 5.1 and 5.3. No wiring or compatibility claim.</figcaption>
</figure>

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

For a developer used to integration architecture, this is surprisingly familiar. A source does not return the business meaning of a record simply because a request completed. An interface contract defines units, status, allowable values and what a missing response means. A distance module is a physical source system. A dashboard may receive a raw integer with no indication of whether it represents time, voltage or centimetres. That is the same interface problem as an ambiguous field in an enterprise integration.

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

### Paper exercise: distinguish voltage from a ratio

Keep the two resistors equal and calculate the junction voltage. Then compare the code with different assumed references. The figure shows the fraction of the conversion range, not an absolute voltage scale. The example uses an ideal ten-bit converter and positive resistance values in the same units. No actual supply is changed.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-02-reference-ratio.svg" width="560" height="750" loading="lazy" decoding="async" alt="Four ideal analog conversions compare an input voltage with its reference. Equal 2.5 over 5 and 2.4 over 4.8 give code 512. With 2.4 over a fixed 5 volt reference the code is 491; with independent 2.5 over 4.8 the code is 533.">
  <figcaption>The same divider ratio yields the same ideal code when its supply and reference track together. An independent voltage output behaves differently.</figcaption>
</figure>

Save as `reference_ratio.py` and run `python3 reference_ratio.py`. The arithmetic uses exact fractions rather than measured converter values.

~~~python
"""Ideal voltage-divider and ADC arithmetic; no physical measurements."""
from fractions import Fraction as F
from itertools import product

def divider(supply, top, bottom):
    supply, top, bottom = map(F, (supply, top, bottom))
    if supply <= 0 or top <= 0 or bottom <= 0:
        raise ValueError("positive ideal divider values required")
    return supply * bottom / (top + bottom)

def code(voltage, reference, bits=10):
    voltage, reference = map(F, (voltage, reference))
    if (type(bits) is not int or not 1 <= bits <= 16
            or reference <= 0 or not 0 <= voltage <= reference):
        raise ValueError("outside this ideal model")
    # An endpoint at full scale receives the largest available code.
    return min((1 << bits) - 1, int(voltage / reference * (1 << bits)))

def checks():
    # Independently calculated examples, not observed hardware readings.
    cases = [
        ("5", "5", "10", "10", F("2.5"), 512),
        ("4.8", "4.8", "10", "10", F("2.4"), 512),
        ("4.8", "5", "10", "10", F("2.4"), 491),
        ("5", "4.8", "10", "10", F("2.5"), 533),
        ("5", "5", "2", "10", F(25,6), 853),
        ("5", "5", "40", "10", F(1), 204),
        ("5", "5", "10", "40", F(4), 819),
    ]
    for supply, ref, top, bottom, voltage, expected in cases:
        actual = divider(supply, top, bottom)
        assert actual == voltage
        assert code(actual, ref) == expected
    for u, ref, bits, expected in [
        ("2.5", "5", 10, 512),
        ("2.5", "4.8", 10, 533),  # independent output
        ("0", "5", 10, 0),
        ("5", "5", 10, 1023),
        ("4.9999", "5", 10, 1023),
        ("2.5", "5", 8, 128),
        ("2.4", "5", 10, 491),
    ]:
        assert code(u, ref, bits) == expected
    failures = [
        lambda: divider("0", "10", "10"),
        lambda: divider("5", "0", "10"),
        lambda: divider("5", "10", "-1"),
        lambda: code("5", "3.3"),
        lambda: code("-0.1", "5"),
        lambda: code("0", "0"),
        lambda: code("2.5", "5", True),
        lambda: code("2.5", "5", 0),
    ]
    for action in failures:
        try:
            action()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid paper input was accepted")
    count = 0
    for supply, (top, bottom, expected) in product(
        ("4.5", "4.8", "5", "5.2"),
        (("10", "10", 512), ("2", "10", 853), ("40", "10", 204))
    ):
        assert code(divider(supply, top, bottom), supply) == expected
        count += 1
    print(f"{len(cases)} divider, 7 ADC, {len(failures)} invalid and {count} shared-reference checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected: `7 divider, 7 ADC, 8 invalid and 12 shared-reference checks passed`. Both equal-resistor cases give 512 when the supply and reference track. With a fixed 5 V reference the 4.8 V divider case gives 491, and an independent 2.5 V output against a 4.8 V reference gives 533. Inputs outside the declared range are rejected by this paper model; this is not an assertion about an actual ADC's overload behavior or electrical safety. The 4.5–5.2 V values in the loop are mathematical examples, not suggested board operating voltages. The model assumes a shared zero reference, ideal ratio and settled readings. It does not simulate converter offset, nonlinearity, source impedance, wiring noise or sensor response.

For the UNO R3 reference context, see the [Arduino analog input tutorial](https://docs.arduino.cc/tutorials/uno-rev3/AnalogInput) and [analogReference reference](https://docs.arduino.cc/language-reference/en/functions/analog-io/analogReference). Changes to AREF configuration and external reference connections require exact board documentation and electrical verification; this exercise does not instruct you to connect or change either. Texas Instruments' [ratiometric remote sensor application note](https://www.ti.com/lit/an/sboa628/sboa628.pdf) explains proportional sensor outputs and mismatched reference and supply voltages in a more general measurement system.

### Paper exercise: decode a digital temperature measurement
{: #decode-a-digital-temperature-measurement}

![Conceptual I2C request to TMP102 address 0x48, temperature register 0x00, a complete two-byte reply decoded as 25 degrees Celsius, and the contrast between valid zero and missing reply.](/assets/img/from-electronics-to-product/lesson-02-register-read.svg)

The [TMP102 datasheet](https://www.ti.com/lit/ds/symlink/tmp102.pdf) specifies the individual device address, register pointer, normal and extended temperature formats, byte order and allowed voltages. For the normal-mode example, assume the address-select pin is connected to ground (7-bit device address `0x48`), the register pointer selects `0x00`, and the configuration was independently checked to be in normal 12-bit mode. The first byte carries the more significant bits. The lower four bits of the second byte should be zero in this mode. Extended mode uses a different bit layout.

With Arduino's Wire library, the usual register read sequence on supported boards is to begin transmission to the 7-bit address, queue the register number, call [`endTransmission(false)`](https://docs.arduino.cc/language-reference/en/functions/communication/wire/endTransmission/) and check its status. Then [request two bytes](https://docs.arduino.cc/language-reference/en/functions/communication/wire/requestFrom/) and check the returned length before reading them. The repeated-start sequence avoids releasing the bus between pointer selection and the read. Do not assume every peripheral accepts the same sequence; consult its datasheet. The code below tests only the decoding policy for prepared reports. It does not make a physical connection, verify device identity or configuration, observe ACK/NACK, measure temperature accuracy, or guarantee freshness.

The bare TMP102 supply rating is 1.4–3.6 V. A specific breakout may have its own regulator, pull-ups or level shifting; confirm the actual schematic and signal levels before connecting a board. In particular, do not connect its supply to 5 V or assume a 5 V bus is appropriate for a given breakout. The diagram illustrates the transaction, not a board-specific pinout. For this exercise you need no electronics at all.

Save as `temperature_decode.py` and run with Python 3.10 or newer. Notice that `decoded` identifies a decoded value only; a separate check would establish whether that value is recent enough and suitable for the intended decision.

~~~python
"""Prepared TMP102 normal-mode bytes; no bus traffic or hardware."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Result:
    status: str
    celsius: float | None


def decode(address, register, normal_mode, pointer_status, payload):
    if type(address) is not int or address != 0x48:
        return Result("wrong target", None)
    if type(register) is not int or register != 0x00:
        return Result("wrong register", None)
    if normal_mode is not True:
        return Result("mode not established", None)
    if type(pointer_status) is not int or pointer_status != 0:
        return Result("pointer failed", None)
    if not isinstance(payload, (tuple, list)) or len(payload) != 2:
        return Result("wrong reply length", None)
    if any(type(b) is not int or not 0 <= b <= 255 for b in payload):
        return Result("invalid byte", None)
    high, low = payload
    if low & 0x0F:
        return Result("unexpected mode or format", None)
    count = ((high << 8) | low) >> 4
    if count & 0x800:
        count -= 4096
    return Result("decoded", count / 16)


def checks():
    def read(payload, **other):
        kwargs = dict(address=0x48, register=0, normal_mode=True,
                      pointer_status=0, payload=payload)
        kwargs.update(other)
        return decode(**kwargs)

    cases = [
        ((0x19, 0x00), {}, Result("decoded", 25)),
        ((0x00, 0x00), {}, Result("decoded", 0)),
        ((0x00, 0x10), {}, Result("decoded", 0.0625)),
        ((0xFF, 0xF0), {}, Result("decoded", -0.0625)),
        ((0xE7, 0x00), {}, Result("decoded", -25)),
        ((0xFC, 0x00), {}, Result("decoded", -4)),
        ((0x7F, 0xF0), {}, Result("decoded", 127.9375)),
        ((0x80, 0x00), {}, Result("decoded", -128)),
        ((0x32, 0x00), {}, Result("decoded", 50)),
        ((0x64, 0x00), {}, Result("decoded", 100)),
        ((0x19, 1), {}, Result("unexpected mode or format", None)),
        ((0x19, 8), {}, Result("unexpected mode or format", None)),
        ([], {}, Result("wrong reply length", None)),
        ([0x19], {}, Result("wrong reply length", None)),
        ([0x19, 0, 0], {}, Result("wrong reply length", None)),
        (None, {}, Result("wrong reply length", None)),
        ([256, 0], {}, Result("invalid byte", None)),
        ([-1, 0], {}, Result("invalid byte", None)),
        ([True, 0], {}, Result("invalid byte", None)),
        ([25.0, 0], {}, Result("invalid byte", None)),
        ([0x19, 0], {"address": 0x49}, Result("wrong target", None)),
        ([0x19, 0], {"address": 0x90}, Result("wrong target", None)),
        ([0x19, 0], {"register": 1}, Result("wrong register", None)),
        ([0x19, 0], {"register": False}, Result("wrong register", None)),
        ([0x19, 0], {"normal_mode": False}, Result("mode not established", None)),
        ([0x19, 0], {"normal_mode": None}, Result("mode not established", None)),
        ([0x19, 0], {"pointer_status": 2}, Result("pointer failed", None)),
        ([0x19, 0], {"pointer_status": False}, Result("pointer failed", None)),
        ([0x19, 0], {"pointer_status": 4}, Result("pointer failed", None)),
    ]
    for payload, other, want in cases:
        actual = read(payload, **other)
        assert actual == want, (payload, other, actual, want)
    # Exhaustively verify the algebra for all possible signed 12-bit codes.
    # These are representable values, not the device's operating temperature range.
    for count in range(-2048, 2048):
        raw = (count & 0xFFF) << 4
        assert read((raw >> 8, raw & 255)) == Result("decoded", count / 16)
    print(f"{len(cases)} fixture checks and 4096 code round trips passed")


if __name__ == "__main__":
    checks()
~~~

Expected: `29 fixture checks and 4096 code round trips passed`. The latter are all representable signed 12-bit integer codes, not temperatures tested on the sensor or its full physical operating range. The example values 25°C, 50°C, 100°C and −25°C match the manufacturer's encoding; no real sensor readings were taken. Thirteen deliberately incorrect implementations failed the local checks.

**Explain it aloud:** Why can a sensor return two zero bytes and still be working? Why might a successful read contain a previous temperature? Which part of the code needs to change if the device uses a different signed format?


### Paper exercise: compare the supply window with the datasheet

Use sections 5.1, 5.3 and 5.5 of the [TMP102 datasheet (revision I)](https://www.ti.com/lit/ds/symlink/tmp102.pdf). Note the supply rating, the recommended operating range and the stated conditions for typical and maximum error. The case inputs are assumed steady-state voltage intervals; no electrical hardware is required. This is only a comparison of the known supply range with that one part's limits. It cannot approve a module, signals, wiring, transient behavior, thermal setup or a real sensor.

Save the following as `voltage_window.py` and run Python 3. Decimal values are supplied as strings so the example can distinguish an exact bound from a value just outside it.

~~~python
from decimal import Decimal, InvalidOperation

MIN_V = Decimal("1.4")
MAX_V = Decimal("3.6")
ABS_MAX = Decimal("4.0")

def supply_check(nominal, tolerance_percent):
    """Only a documented steady supply interval for bare TMP102, Rev I."""
    if nominal is None or tolerance_percent is None:
        return "unknown interval"
    if type(nominal) is not str or type(tolerance_percent) is not str:
        return "invalid interval"
    try:
        v, t = Decimal(nominal), Decimal(tolerance_percent)
    except InvalidOperation:
        return "invalid interval"
    if not v.is_finite() or not t.is_finite() or v < 0 or not 0 <= t <= 100:
        return "invalid interval"
    low = v * (1 - t / 100)
    high = v * (1 + t / 100)
    if high > ABS_MAX:
        return "exceeds stress ceiling"
    if low < MIN_V or high > MAX_V:
        return "outside operating window"
    if low == MIN_V or high == MAX_V:
        return "within window; no margin at a boundary"
    return "supply window only; other checks remain"

CASES = (
    ("3.3", "5", "supply window only; other checks remain"),
    ("3.55", "5", "outside operating window"),
    ("3.7", "0", "outside operating window"),
    ("5", "0", "exceeds stress ceiling"),
    ("3.6", "0", "within window; no margin at a boundary"),
    ("1.4", "0", "within window; no margin at a boundary"),
    ("1.5", "10", "outside operating window"),
    ("4", "0", "outside operating window"),
    ("4.0001", "0", "exceeds stress ceiling"),
    ("3.5", "20", "exceeds stress ceiling"),
    ("3.0", "20", "within window; no margin at a boundary"),
    ("3.0", "20.01", "outside operating window"),
    ("2.0", "30", "within window; no margin at a boundary"),
    ("2.0", "30.01", "outside operating window"),
    ("1.399", "0", "outside operating window"),
    ("0", "0", "outside operating window"),
    (None, "5", "unknown interval"),
    ("3.3", None, "unknown interval"),
    ("3.3", "-1", "invalid interval"),
    ("-1", "0", "invalid interval"),
    ("3.3", "101", "invalid interval"),
    ("NaN", "0", "invalid interval"),
    ("3.3", "Infinity", "invalid interval"),
    ("oops", "5", "invalid interval"),
    (True, "5", "invalid interval"),
    (3.3, "5", "invalid interval"),
)
if __name__ == "__main__":
    for nominal, tolerance, expected in CASES:
        actual = supply_check(nominal, tolerance)
        assert actual == expected, (nominal, tolerance, expected, actual)
    print(f"{len(CASES)} supply-interval checks passed; not a compatibility test.")
~~~

Expect 26 supply-interval checks. Eleven deliberately incorrect implementations were rejected locally. The upper bound is not the nominal voltage, and the four-volt absolute maximum is never treated as an operating target. Missing evidence produces an unknown result. A range that fits produces a qualified answer, not a connection instruction.

### Paper exercise: one bus, several pull-up resistors
{: #check-i2c-pullup-bounds}

Compare just two electrical requirements on one SDA or SCL line: the maximum rise time after release and the low-level sink-current condition. The [NXP I2C specification, section 7.1](https://www.nxp.com/docs/en/user-guide/UM10204.pdf) and [Texas Instruments pull-up calculation, revision A](https://www.ti.com/lit/an/slva689a/slva689a.pdf) derive the bounds.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-02-pullup-bounds.svg" width="560" height="650" loading="lazy" decoding="async" alt="Two resistors from the same rail to one shared signal form parallel pull-ups. The signal capacitance charges when an open-drain output releases it. With 3.3 V, 100 pF and nominal 4.7 kΩ pull-ups, one gives 398 ns, two give 199 ns, and six give 66 ns but demand 3.70 mA at the assumed low output limit.">
  <figcaption>A weaker pull-up slows the rise; a stronger one increases the low-state load. Calculated examples for a single line, not a wiring diagram or measured bus.</figcaption>
</figure>

Multiply the effective pull-up resistance (ohms) by the total capacitance on that signal (farads) and then by 0.8473. This gives the ideal rise time (seconds) between 30% and 70% of the supply. For the low-state load, divide the difference between the supply and the allowed low voltage by the effective resistance. Assume 3.3 V, a device guaranteed to sink 3 mA at a low level no greater than 0.4 V, and the Fast-mode maximum rise time of 300 ns. At 100 pF these assumptions give an approximate resistance interval of 967 Ω to 3,540 Ω for whole-ohm values. Standard-mode uses a maximum rise time of 1,000 ns.

The following calculator checks only the upper rise-time and low-level load constraints, using nominal values and an equivalent capacitance. It does not choose a resistor for a particular module or declare electrical compatibility. The selected mode, pin thresholds, minimum edge times, fall time, leakage, tolerance, actual rail and capacitance, power-off behaviour and every connected device still matter. Real boards may have pull-ups to different rails or contain a level translator; this model does not cover those circuits. Never join different power rails through extra resistors as an attempt at level shifting.

Copy the block into `pullup_bounds.py` and run it with Python 3.10 or later. No board, sensor, simulator or package is needed.

~~~python
from fractions import Fraction

def screen(resistors_ohm, capacitance_pf, limit_ns):
    # One passive bus line; same known rail, nominal values only.
    if not resistors_ohm or capacitance_pf is None:
        return "unknown", None, None
    if (any(type(r) is not int or r <= 0 for r in resistors_ohm)
            or type(capacitance_pf) is not int or capacitance_pf <= 0
            or limit_ns not in (300, 1000)):
        return "invalid", None, None
    resistance = 1 / sum(Fraction(1, r) for r in resistors_ohm)
    rise_ns = Fraction(8473, 10000) * resistance * capacitance_pf / 1000
    load_ma = Fraction(2900, 1) / resistance
    issues = []
    if rise_ns > limit_ns:
        issues.append("slow rise")
    if load_ma > 3:
        issues.append("low-state load")
    return ", ".join(issues) or "two bounds fit", rise_ns, load_ma

cases = [
    ([4700], 100, 300, "slow rise"),
    ([4700], 100, 1000, "two bounds fit"),
    ([4700, 4700], 100, 300, "two bounds fit"),
    ([4700, 4700], 200, 300, "slow rise"),
    ([4700]*6, 100, 300, "low-state load"),
    ([4700]*6, 500, 300, "slow rise, low-state load"),
    ([1000], 100, 300, "two bounds fit"),
    ([900], 100, 300, "low-state load"),
    ([3540], 100, 300, "two bounds fit"),
    ([3541], 100, 300, "slow rise"),
    ([], 100, 300, "unknown"),
    ([4700], None, 300, "unknown"),
    ([0], 100, 300, "invalid"),
    ([4700], 0, 300, "invalid"),
    ([4700], 100, 500, "invalid"),
]
for resistors, capacitance, limit, expected in cases:
    result, rise, load = screen(resistors, capacitance, limit)
    assert result == expected, (resistors, capacitance, limit, result)
    if rise is not None:
        print(f"{result}: {float(rise):.2f} ns, {float(load):.2f} mA")
print(f"{len(cases)} two-bound checks passed")
~~~

The same resistor network can fit at 100 pF but fail the rise-time check at 200 pF. Six parallel resistors fail the low-level condition even though the edge is faster. Use the high end of resistance and capacitance tolerances for the slow-rise calculation; use the low end of resistance and high end of the supply interval for the sink-load check, with the weakest device's verified low-output rating. The calculator assumes fixed nominal rail and output rating. If the documented bounds overlap only narrowly, choose a different bus design rather than trusting the rounded estimate. Reduce unnecessary wiring or bus load, consider a supported slower mode, or investigate segmentation with a documented buffer if justified. A measurement of the actual line is the next evidence needed, not a successful software address scan.

## Update log

- **2026-12-30:** Explained how parallel I2C pull-ups affect both edge timing and low-state current. Added a conceptual diagram and a two-bound paper calculation; no hardware or bus measurements.

- **2026-12-29:** Explained how a divider and its conversion reference can track together, with a visual comparison and 34 offline arithmetic cases. No board, sensor or supply changes tested.

- **2026-12-27:** Added a datasheet reading decision, supply tolerance diagram and 26 offline interval checks. Distinguishes typical versus maximum error, bare chip versus module, and operating range versus stress limit; no hardware tested.

- **2026-12-26:** Added a spoken explanation of I2C device and register addressing, bus pull-ups, signed digital measurements, and the difference between a valid zero and an absent reply. Added a local register decoding exercise and diagram; 29 prepared checks and 4,096 code round trips passed, with 13 faulty variants rejected. No bus, board or sensor test.

- **2026-12-26:** Expanded the spoken lesson with analog, digital, pulse and bus interfaces, a voltage-divider and ADC model, the ultrasonic measurement diagram, and 31 offline checks. No physical measurements or board test claimed.

- **2026-12-21:** Added a first button circuit to explain pull-ups, active-low readings and a disconnected wire.
- **2026-12-18:** Added the echo example, a no-reading rule and a board-free conversion exercise.
