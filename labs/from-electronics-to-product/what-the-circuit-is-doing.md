---
layout: default
title: "What the Circuit Is Doing"
description: "Read the hidden connections on a breadboard, then build and check a one-LED circuit with an Arduino UNO R3."
permalink: /labs/from-electronics-to-product/what-the-circuit-is-doing/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-21
last_modified_at: 2026-12-25
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review of UNO R3 pins, the breadboard connections the 5 V LED path, and paper checks on voltage drop under load. No physical board validation or measured current claimed."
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
  - title: "Adafruit: Breadboards for Beginners"
    url: https://learn.adafruit.com/breadboards-for-beginners/breadboards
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

An electrical circuit needs a complete path for charge to move and components that control how much current can flow. Once you understand these two ideas, a breadboard stops looking like a collection of mysterious holes. You can look at the board, work out which pieces belong together, and predict what should happen before you switch anything on.

I would start with a very small product. Imagine a light that tells someone whether a box is in the right place at a workbench. Eventually, we could add a distance sensor, a small computer and some logic. But today we want to understand the light itself. The problem is that a dark LED does not tell us whether the current has no path, the program did not switch the pin, or the component is connected incorrectly. If we cannot explain why one light turns on, adding a clever sensor will not help us diagnose why the product stays dark.

## What is moving through the wire?

Imagine a bicycle chain. When you turn the pedals, the chain moves around a loop and carries energy from your legs to the back wheel. The chain does not disappear into the wheel. It keeps returning so that the system can continue to work. In a simple electrical circuit, charge flows in a complete path and energy is transferred to the components.

The analogy is not exact. A wire contains mobile electrons even before you connect a power source, and there is no mechanical chain running around the whole circuit. But the analogy helps with one important distinction: the things that move and the energy they transfer are not the same thing.

Electric charge is a physical property of matter. We measure an amount of charge in coulombs. One coulomb is a large collection of elementary charges. You do not need to count individual electrons on a workbench. You need to know how much charge passes through a point over a period of time.

That is what electric current describes. If one coulomb of charge passes through a point every second, the current is one ampere. If one thousandth of that charge passes every second, the current is one milliampere. A small indicator light might operate at only a few or a few tens of milliamperes, depending on the part and the circuit.

Why does the light need a return connection? Consider a simple battery, one wire and one light. Connect the wire from the battery's positive terminal to one lead of the light, leaving the other lead disconnected. There is no closed conducting path. There might be a tiny brief change of charge when we make the connection, but there is no sustained current through the light. The battery cannot keep delivering energy through an open circuit.

When we complete the path to the other battery terminal, current can flow. The power source maintains the electrical conditions that drive it. For ordinary circuit drawings, we use conventional current direction, from the positive side of the source through the load toward the return. Electrons in a metal wire drift in the opposite direction. This convention does not change the circuit calculations.

## Where do the five volts go?

You might see a pin marked five volts on a board. Does that mean five units of electricity flow out of it? No. Voltage is not an amount of moving charge. It is a difference in electric potential between two points. One volt corresponds to one joule of energy per coulomb of charge.

Imagine a simple source with a positive terminal at five volts relative to its negative terminal. For each coulomb that moves through an ideal external circuit from the positive terminal to the negative terminal, five joules of electrical energy can be transferred. This tells us about energy per amount of charge. It does not tell us how much charge flows in one second.

That second quantity, the current, depends on what we connect. If the path is open, there can still be five volts between the source terminals. There is practically no sustained current along the incomplete path. If we connect a component with very little resistance across those terminals, we may create a short circuit and excessive current. The same voltage source can therefore be part of two very different situations.

The letters GND on the Arduino mean ground. In our USB-powered example, this is a reference and return connection for the circuit. A voltage measurement from a pin to GND tells us the difference between those points. Ground does not swallow electricity, and zero volts does not mean there can never be current in a ground wire. That wire is part of the return path, and a poor return connection can cause its own voltage loss.

A useful habit is to ask "between which two points?" every time you hear a voltage value. If someone tells you the LED has five volts, that could mean the positive leg is at five volts relative to ground, or that the difference across the LED itself is five volts. Those are not the same measurement.

## What does the resistor actually do?

An LED is a light-emitting diode. A diode is a component that conducts much more readily in one direction than the other. In an ordinary indicator circuit, we arrange the LED so current enters its anode and leaves its cathode. When it operates at an appropriate current, part of the electrical energy becomes light and part becomes heat.

Here is the part that can be confusing. An LED is not an ordinary resistor. The current through it changes sharply with voltage over part of its operating range. A small increase in the applied voltage may produce a large increase in current. If we connect an ordinary bare LED directly to a five-volt output, we cannot assume the LED will safely choose the current for itself. It or the output pin can be damaged.

A series resistor gives the circuit a more predictable relationship between voltage and current. Series means that the same current must pass through the resistor and the LED. There is only one path for the current in this simple loop. The resistor does not remove a portion of the charge so less arrives at the LED. The current is the same through both components when the circuit is in a steady state. Instead, adding resistance reduces the amount of charge that flows per second around the entire loop.

Let's use an example. The Arduino output is ideally five volts when it is high. Assume a red LED has a forward voltage of approximately two volts at the operating current. That leaves about three volts across the resistor. A resistor of two hundred and twenty ohms gives an estimated current of thirteen point six milliamperes. We calculate that by dividing three volts by the resistance. This is Ohm's law as applied to the resistor.

If we use a three hundred and thirty ohm resistor, the estimate becomes about nine point one milliamperes. If we use a one thousand ohm resistor, the estimate is about three milliamperes. In the same simplified model, all three circuits have the same supply voltage and the same assumed LED voltage. The difference is the rate of flow of charge. The light may become dimmer with a lower current. How bright it looks depends on the actual LED and viewing conditions.

In a real circuit the LED's forward voltage changes with current, component variation and temperature. The Arduino output may also be below its nominal voltage under load. So the calculation is a starting estimate. Check the ratings of both the LED and the particular board. The official UNO R3 pinout specifies a current limit per input/output pin of twenty milliamperes; it is not a target for every circuit. Other boards can have different voltage and current limits. Choose a comfortable operating margin inside all relevant component ratings.

## Energy has a rate

We have defined voltage as energy per charge and current as charge per second. Multiply those two quantities and the charge units cancel. We get energy per second, which we call power. The unit is the watt. If one joule is transferred every second, the power is one watt.

In our estimate with a two hundred and twenty ohm resistor, the resistor has about three volts across it and a current of thirteen point six milliamperes through it. Multiply those values and we get approximately forty-one milliwatts of power dissipated by the resistor. The LED receives about twenty-seven milliwatts of electrical power. The source supplies about sixty-eight milliwatts to the simplified external circuit. Add the two component powers and you have the source power.

The resistor mainly converts its share of electrical energy to heat. For an ordinary quarter-watt resistor in this example, the calculated forty-one milliwatts are below its nominal rating. We still need the correct component and suitable operating conditions. A different circuit might dissipate much more power even when the resistor has the same appearance.

This distinction matters again when we choose a power supply for a product. Imagine adding three indicators that draw the same current independently, in parallel, from a suitable supply. The supply has to provide the sum of their currents, as well as the electronics that control them. Separate branches can share a voltage but draw different currents. A motor, display or radio may draw more under certain conditions than when it is idle. A digital output pin is a signal source with limited current capability, not a general-purpose source for powering several motors.

## How the breadboard becomes a circuit

Think of a breadboard as a small city with roads hidden below its surface. The holes are entrances to the roads. On a common breadboard, holes A5, B5, C5, D5 and E5 share one metal connection. They form what we call a node. Any wires inserted there are electrically connected through that strip. The row numbered six is another road, and the five holes on the other side of the centre gap form another node.

What happens if we put the two leads of a resistor in B5 and C5? They both enter the same road. The metal strip provides a very low resistance path between them. The resistor is effectively bypassed. If we then attach an LED and expect that resistor to protect it, we have made a dangerous wiring error.

Now imagine choosing three separate nodes. The first is row five on the A to E side. Put a jumper from D8 into A5 and one resistor lead into B5. The second resistor lead goes into B8. The anode of the LED goes into C8. Its cathode goes into C9, on the third node. Put a jumper from E9 to the board's ground.

Follow the path with your finger. Conventional current leaves D8 through the jumper. The first metal strip carries it to the resistor's first lead. The resistor connects row five to row eight through its resistance. The second strip connects the resistor to the LED. The LED connects row eight to row nine in the correct direction. The third strip carries current to the ground jumper. We do not need a separate jumper between B5 and A5 because the metal strip already connects them.

The Arduino provides the controlled signal and the breadboard provides the wiring structure. The program does not know which hole we used. It sets D8 high or low. The physical wiring determines whether the signal reaches the light. So before changing a program, we should be able to explain the entire electrical path.

## Learn to check one thing at a time

If the light is dark, I would first disconnect the USB cable before moving anything. Confirm that we are using the intended board, the intended pin, the right resistance and the correct LED direction. Look for three separate nodes. Never deliberately create a shortcut to test what happens. It is much safer to identify a mistake on paper or with a continuity check on an unpowered breadboard.

A multimeter in continuity mode can help us see which holes are joined on an unpowered board. In DC voltage mode it can measure potential differences while a properly assembled low-voltage circuit operates. For a stable high output, measuring the voltage across the known resistor lets us estimate the current without breaking the circuit. The probe positions and meter mode matter. Do not put a meter in current mode across a power output and ground: that may create a very low resistance path.

When we later connect a sensor, the same habit will be useful. The sensor may work, but its output may not be connected to the expected input. The software may work, but the supply may drop when a load switches on. There might be a loose wire on the ground side. These are different faults, and each needs a different test.

If you remember only three questions from this lesson, use path, difference and limit. Where can charge flow and return? What voltage difference exists across the component? What limits the current? When you can answer those questions on a real breadboard, you have learned something more valuable than copying a circuit from a photograph.

## After listening: follow the three nodes on paper

![Three-node breadboard cutaway: D8 jumper to A5, resistor B5 to B8, LED C8 anode to C9 cathode, E9 to GND. Colored strips connect holes within each row; illustrative on-state voltages at the nodes are 5, 2 and 0 volts respectively.](/assets/img/from-electronics-to-product/lesson-01-three-nodes.svg)

This is a simplified cutaway schematic, not a photo or a physical fit template. A–E are one side of the centre gap, rows 6–7 are omitted, and the LED and resistor drawing is not to scale. Start at D8 and trace the coloured path, then identify the three strips and each component leg. The supply is assumed to be 5 V and the red LED's forward drop roughly 2 V; those are example values rather than observed measurements.

The following paper-only check uses a common breadboard topology and the simplified fixed-forward-voltage calculation. It accepts only the described one-loop topology, with no other wires or rail connections. It does not inspect an actual breadboard, protect a live circuit, or simulate an LED's nonlinear response. For the calculation, the illustrative assumptions are a 5.25 V maximum source, a 1.8 V minimum forward drop and a 5 percent resistor tolerance; these are modeled bounds, not guaranteed component specifications. The current limit must be the more restrictive of the actual output and LED limits, and the resistor power limit must include any necessary derating. Use a higher resistance when the part and board specifications are uncertain, and do not connect unidentified components.

Save as `paper_circuit.py` and run `python3 paper_circuit.py`. This is a calculation and connection-map exercise; no Arduino, USB connection, sensor, model or external account is needed.

~~~python
from dataclasses import dataclass, replace
import math

def node(hole):
    """Common A-E/F-J breadboard rows, not power rails."""
    col, row = hole[0], int(hole[1:])
    if col not in "ABCDEFGHIJ" or not 1 <= row <= 60:
        raise ValueError("not a modeled hole")
    return ("left" if col in "ABCDE" else "right", row)

@dataclass(frozen=True)
class Circuit:
    input_hole: str
    resistor_in: str
    resistor_out: str
    anode: str
    cathode: str
    return_hole: str

def trace(c):
    # Model only the exact single-loop exercise, with no additional wires.
    n1, n2, n3 = map(node, (c.input_hole, c.resistor_out, c.cathode))
    if len({n1, n2, n3}) != 3:
        return "review: nodes joined"
    if node(c.resistor_in) != n1:
        return "review: source path open"
    if node(c.anode) != n2:
        return "review: LED input not connected or reversed"
    if node(c.return_hole) != n3:
        return "review: return path open"
    return "paper path matches"

def estimate(supply, led, resistance):
    # Fixed forward-drop approximation, not a real LED I-V curve.
    if not all(math.isfinite(v) for v in (supply, led, resistance)):
        raise ValueError("finite values required")
    if supply <= 0 or led <= 0 or resistance <= 0 or supply <= led:
        raise ValueError("approximation not applicable")
    i = (supply - led) / resistance
    return i, i * (supply - led), i * led, i * supply

def screen(r, tolerance, v_max, vf_min, current_limit, resistor_limit):
    # Inputs must come from the actual component ratings and supply limits.
    # The 20 mA and 0.25 W example limits are illustrative screening inputs.
    if not 0 <= tolerance < 1:
        raise ValueError("invalid tolerance")
    current, heat, _, _ = estimate(v_max, vf_min, r * (1-tolerance))
    if current > current_limit or heat > resistor_limit:
        return "review", current, heat
    return "within assumed limits", current, heat

ok = Circuit("A5", "B5", "B8", "C8", "C9", "E9")
checks = [
    node("A5") == node("E5"), node("E5") != node("F5"),
    node("A5") != node("A6"), node("F5") == node("J5"),
    node("D8") == node("E8"),
    trace(ok) == "paper path matches",
    trace(replace(ok, input_hole="D5")) == "paper path matches",
    trace(replace(ok, resistor_in="C5")) == "paper path matches",
    trace(replace(ok, resistor_out="C5")) == "review: nodes joined",
    trace(replace(ok, resistor_in="B6")) == "review: source path open",
    trace(replace(ok, anode="F8")) == "review: LED input not connected or reversed",
    trace(replace(ok, anode="C9", cathode="C8")) == "review: nodes joined",
    trace(replace(ok, return_hole="E10")) == "review: return path open",
    trace(replace(ok, cathode="E8")) == "review: nodes joined",
]
i, heat, led, power = estimate(5, 2, 220)
checks += [
    math.isclose(i * 1000, 13.63636363636, rel_tol=1e-9),
    math.isclose(heat * 1000, 40.909090909, rel_tol=1e-9),
    math.isclose(led * 1000, 27.272727273, rel_tol=1e-9),
    math.isclose(heat + led, power),
    estimate(5, 2, 330)[0] < i,
    math.isclose(estimate(5, 2, 1000)[0], .003),
    screen(220, .05, 5.25, 1.8, .020, .25)[0] == "within assumed limits",
    screen(330, .05, 5.25, 1.8, .020, .25)[0] == "within assumed limits",
    screen(100, .05, 5.25, 1.8, .020, .25)[0] == "review",
    screen(220, .05, 5.25, 1.8, .020, .04)[0] == "review",
    screen(220, .05, 5.25, 1.8, .010, .25)[0] == "review",
]
for args in ((5,2,0),(2,2,220),(5,0,220),(5,2,-1),(5,2,float("nan"))):
    try:
        estimate(*args)
    except ValueError:
        checks.append(True)
    else:
        checks.append(False)
assert all(checks), [i for i, c in enumerate(checks) if not c]
print(f"{len(checks)} paper circuit checks passed")
~~~

Expected: `30 paper circuit checks passed`. Compare the nominal 220, 330 and 1,000 ohm results. Then predict why the same resistor on B5 and C5 is bypassed, why F8 is separate from C8, and why a missing ground path does not become fixed by changing the sketch. At the assumed maximum supply, minimum forward drop and minimum resistance, the estimated current and resistor heat are checked against the selected example limits. The result "within assumed limits" is not electrical certification or a claim that a real component is safe. Eleven deliberately faulty variants of the calculation or node audit were rejected. Consult the [UNO R3 pinout](https://docs.arduino.cc/static/c57a658e0f7afad334f6f73e82dfd83d/A000066-full-pinout.pdf), [Arduino Blink guide](https://docs.arduino.cc/tutorials/uno-rev3/Blink/) and [NIST definitions of electric current and voltage](https://www.nist.gov/pml/owm/si-units-electric-current) for the underlying board and unit definitions.

## Original bench walkthrough

Give current a complete path and a limit. For a simple LED, that means a path from an output pin through a resistor and the LED, back to ground. Before you switch it on, you should be able to point to the whole path. That habit will save you more time than memorising a diagram.

After this lesson, you can tell which holes on a breadboard are already joined, wire one LED, and check whether the wiring or the sketch is the better place to look when it stays dark.

## Read the breadboard before you wire it

A breadboard already contains some of the wires you need. They are the hidden metal strips under the holes. Your first job is to find out which holes share a strip. Then the circuit drawing tells you which parts should meet on that strip.

The Arduino and the breadboard do different jobs. On the [UNO R3 pinout](https://docs.arduino.cc/hardware/uno-rev3/), find **D8** on the header marked DIGITAL. That is the pin your program switches on and off. Find **GND** on the POWER header: it is the return point for this circuit. While you are there, locate **5V** on the same header and **A0** on the ANALOG IN header. You do not need either of them today. The breadboard holds wires and components together; it neither makes power nor runs your program. If your board is not marked UNO R3, use its own pinout rather than guessing from where the holes sit.

On the [common breadboard layout](https://learn.adafruit.com/breadboards-for-beginners/breadboards) shown here, holes A through E in row 5 are connected. F through J in row 5 form a different group. The slot in the middle separates the two. Row 6 is separate again. So two wires can look close together and still have no connection, while two wires several holes apart can share one. This is why we check the row number and the side of the slot, not just the distance between holes.

![Breadboard sketch: row 5 shares one metal strip on each side of the middle gap, but the two sides are not connected. Row 6 is separate.](/assets/img/from-electronics-to-product/lesson-01-breadboard-rows.svg)

**Try it before plugging in USB.** Point to A5 and E5. Predict whether there is a connection. Now compare E5 with F5, and A5 with A6. On this board, the answers are yes, no and no. If you have a multimeter, use its continuity mode on the unpowered breadboard to check your predictions. If your breadboard has long power rails, do not assume they run end to end: some are split. You can ignore them for the one-LED circuit.

When you build the circuit below, put the resistor's two ends in separate connected groups. If both ends share a strip, the strip bypasses the resistor. You can check the three meeting points on paper before touching a wire. Use an empty part of the breadboard and choose three separate rows on the A–E side. In row 5, the D8 jumper meets one end of the resistor. In row 8, the other end meets the long leg of the LED. In row 9, the short leg meets the jumper back to GND. The row numbers are only an example; the three separate groups are what matter.

**A way to remember it:** the drawing tells you what must meet; the breadboard tells you where it can meet.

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

## Find where the voltage goes

**Principle: check the voltage at the part while it is doing the job.** A reading at the source tells you what is available there. It does not tell you what reaches the part at the other end of a wire.

Imagine the indicator at your inspection station works on the short bench leads, then becomes dim after you move it to the front of the box. The program still asks for the same light. What changed? The longer path includes another connector. A poor connection can act like an extra resistor. As current flows, some of the available voltage is lost across it. When very little current flows, even a poor connection can look fine on a voltage check.

I would separate two questions. Does the source voltage fall when the indicator turns on? Or does the source stay steady while the voltage at the indicator falls? To answer the second question, compare the voltage across the supply terminals with the voltage across the complete indicator circuit, including its resistor. If there is a difference, check each path separately. The positive lead takes current to the indicator. The return lead brings it back. Both can lose voltage. Ground on a drawing is a reference point, not a promise that every connection to it is perfect.

This test gives you somewhere to look, not a verdict about one connector. If most of the drop is along the positive path, work along that path before changing the code. If the voltage is low at the source as well, check the source and its load rather than blaming the cable alone. And if the indicator sees the right voltage but is still dark, return to the LED's direction and the complete current path.

**Remember: source, load, then the path between them.**

### After listening: read four voltages on paper

No powered circuit or meter is required. The numbers below are prepared examples for a separate low-voltage indicator, not measured Arduino pin voltages. Imagine a multimeter in DC voltage mode, with the circuit in a steady on state. [Fluke's voltage-drop guide](https://media.fluke.com/d2ea9167-56d8-4bc4-b4cb-b1060066c4e0_original%20file.pdf#page=4) shows the same method of measuring across each path. Its automotive limits do not apply to this exercise.

1. At the source, red probe on source positive and black on source negative: **5.02 V**. At the indicator, red on its input and black on its return: **4.58 V**. How much is lost between them?
2. On the positive path, red on source positive and black on indicator input: **0.41 V**. On the return path, red on indicator return and black on source negative: **0.03 V**. Which path would you inspect first? Do the two readings explain the difference?
3. Now change the readings: source **4.60 V**, indicator **4.58 V**, and **0.01 V** on each lead. The source was **5.02 V** with the indicator off. Would you still start with the positive lead?

<details>
<summary>Check your reasoning</summary>
<p>The first set shows a loss of 0.44 V between source and indicator. The two path readings add up to that difference. The positive path accounts for most of it, so start there, but don't name a specific failed part without checking it. In the second set, the two leads account for just 0.02 V and the source itself falls by 0.42 V when the indicator turns on. Investigate the supply and load first. The figures alone don't tell you whether the source is faulty or the load is drawing more than expected.</p>
</details>

## What this proves

A blinking LED shows that the sketch, the pin and the light can work together. It tells you nothing yet about whether there is a part at the inspection station. Next time an indicator goes dark, ask which link you've actually checked. That question is just as useful when a green status in an integration monitor hasn't reached the business process.

**Remember:** **Pin → resistor → LED → ground.** Trace the path before changing the code.

**Check yourself.** If the resistor moves to the ground side of the LED and stays in the same path, does the current still pass through it? Yes. If the path to ground is broken, can changing the delay make the LED light? No.

This is a bench exercise for a low-voltage USB-powered board. The figures above are expected values, not reported hardware measurements. For the next topic, return to [what a sensor can measure](/labs/from-electronics-to-product/#lesson-02).

## Update log

- **2026-12-25:** Expanded the spoken foundations of charge, voltage, current, resistance, energy and power. Added a three-node cutaway and 30 paper calculation and connection checks, with eleven faulty variants rejected. Original diagrams, bench exercise and voltage-drop diagnosis retained. No hardware measured or operated.

- **2026-12-21:** Added a voltage-drop diagnosis with a paper exercise comparing a cable loss with a source that drops under load.

- **2026-12-18:** Added a pin tour, a breadboard diagram and a power-off connection check before the first build.
