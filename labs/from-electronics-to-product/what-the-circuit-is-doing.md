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
last_modified_at: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review of UNO R3 pins, breadboard connections, the 5 V LED path, voltage drop, capacitive reserve and illustrative steady-state meter loading; manufacturer instrument documentation reviewed. No physical board validation or measured current claimed."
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
  - title: "OpenStax: Resistors in Series and Parallel"
    url: https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel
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

Start with a small product: a light that tells someone whether a box is in the right place at a workbench. Eventually, we could add a distance sensor, a small computer and some logic. But today we want to understand the light itself. The problem is that a dark LED does not tell us whether the current has no path, the program did not switch the pin, or the component is connected incorrectly. If we cannot explain why one light turns on, adding a clever sensor will not help us diagnose why the product stays dark.

## What is moving through the wire?

Imagine a bicycle chain. When you turn the pedals, the chain moves around a loop and carries energy from your legs to the back wheel. The chain does not disappear into the wheel. It keeps returning so that the system can continue to work. In a simple electrical circuit, charge flows in a complete path and energy is transferred to the components.

The analogy is not exact. A wire contains mobile electrons even before you connect a power source, and there is no mechanical chain running around the whole circuit. But the analogy helps with one important distinction: the things that move and the energy they transfer are not the same thing.

Electric charge is a physical property of matter. We measure an amount of charge in coulombs. One coulomb is a large collection of elementary charges. You do not need to count individual electrons on a workbench. You need to know how much charge passes through a point over a period of time.

That is what electric current describes. If one coulomb of charge passes through a point every second, the current is one ampere. If one thousandth of that charge passes every second, the current is one milliampere. A small indicator light might operate at only a few or a few tens of milliamperes, depending on the part and the circuit.

Why does the light need a return connection? Consider a simple battery, one wire and one light. Connect the wire from the battery's positive terminal to one lead of the light, leaving the other lead disconnected. There is no closed conducting path. There might be a tiny brief change of charge when we make the connection, but there is no sustained current through the light. The battery cannot keep delivering energy through an open circuit.

When we complete the path to the other battery terminal, current can flow. The power source maintains the electrical conditions that drive it. For ordinary circuit drawings, we use conventional current direction, from the positive side of the source through the load toward the return. Electrons in a metal wire drift in the opposite direction. This convention does not change the circuit calculations.

## Where do the five volts go?

You might see a pin marked five volts on a board. Does that mean five units of electricity flow out of it? No. Voltage is not an amount of moving charge. It is a difference in electric potential between two points. One volt corresponds to one joule of energy per coulomb of charge.

Take a source with a positive terminal at five volts relative to its negative terminal. For each coulomb that moves through an ideal external circuit from the positive terminal to the negative terminal, five joules of electrical energy can be transferred. This tells us about energy per amount of charge. It does not tell us how much charge flows in one second.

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

## What changes when you add another path?

We have used one loop so far. Two components in series, such as our LED and its resistor, have one current path between them. Now put two ordinary resistors in a loop on paper. One is one thousand ohms and the other is two thousand ohms. The source is an ideal five volts. The resistances add, giving three thousand ohms. The same current, about one point seven milliamperes, flows through both. The smaller resistor has about one point seven volts across it, and the larger has about three point three. Those two differences add up to the five volts we started with. The resistors have not consumed the current. They have transferred electrical energy while charge continued to move through them.

Now redraw the same resistors so that each one connects between the same positive and return nodes. This is a parallel connection. The full five volts is across each resistor, not divided between them. One thousand ohms draws five milliamperes. Two thousand ohms draws two and a half milliamperes. At the point where the two paths meet, seven and a half milliamperes comes from the source. The two paths then return their currents to the same source.

These are two useful rules to remember. In a single loop, the changes in voltage balance. At a junction, the currents entering balance the currents leaving in our steady-state circuit. They are often called Kirchhoff's rules. The first example gives one current and two voltage drops. The second gives one voltage difference and two branch currents. A circuit with more than one part does not automatically belong to either arrangement. Trace the actual nodes first.

Think about two lights on the front of the inspection station. If their circuits run independently between the same supply nodes, each bare LED needs its own appropriate current-limiting path. A red LED and a blue LED can have quite different forward voltages. A single resistor shared by two directly parallel bare LEDs does not make their individual currents predictable. Even two parts of the same colour are not perfectly identical. Giving each light its own resistor makes the calculation independent for this simple arrangement. If one branch becomes open, the other can continue to work, provided the suitable source maintains its voltage. That would not happen with a single series loop containing both lights.

This also explains why a source marked one ampere does not force one ampere into every light. Its current rating describes the load it is designed to support under specified conditions. The current actually drawn depends on the load and the source's behaviour. A wrong voltage, short circuit or excessive current demand can still cause damage. Never use a supply's rated current as a substitute for a current-limiting component.

When a microcontroller drives a light, the output itself supplies or sinks the current. Its limits are not just the current for one pin. The exact chip and board can have limits for groups of pins, total current and the voltage obtained under load. Even if several individual estimates are below the per-pin rating, the group or board limit might be exceeded. Calculate the simultaneous loads on each shared path. Don't combine output pins in an attempt to get more current. The next question for a larger product is whether the outputs should control an appropriate separate driver instead of providing all the energy themselves. That decision starts with the actual specifications, not the number of holes that remain on the breadboard.

We can use the same reasoning with the future inspection station. A display, a radio and a sensor may all take energy from one suitable rail. Their maximum demands may occur together. There are also limits for the source, connector, return and board. Work out which currents really share that path, add the simultaneous demand, and compare it with the most restrictive rating. If the parts use different voltages or converters, calculate the power at the appropriate side rather than simply adding unrelated currents. This is how a simple idea about a junction becomes a useful way to plan the energy supply for a whole product.

## Why a circuit sometimes needs a little reserve

A resistor and a capacitor do fundamentally different jobs. The resistor opposes the flow of current and dissipates energy, mainly as heat. A capacitor can temporarily store electrical energy. I like to think of it as a small reserve next to the place where energy is needed, rather than a second power supply.

Picture two metal plates separated by a very thin insulating material. Connect one plate to the positive side of a low-voltage source and the other to the negative side. The source moves charge through the two outside connections. One plate loses electrons while the other gains them. The insulation prevents ordinary conduction straight through the gap. An electric field develops between the plates and stores energy. The charged capacitor has a voltage across its terminals.

The amount of charge separated on the plates depends on the voltage and the capacitance. Capacitance is the ability to store separated charge for a given voltage. It is measured in farads. The capacitors we find on small electronic boards are normally much smaller, so we often see microfarads or nanofarads instead. One microfarad is one millionth of a farad.

If a charged capacitor remains connected across a steady supply, it does not keep drawing the same charging current forever. In an ideal capacitor there is no continuous current once its voltage stops changing. A real component can leak a small amount. If the supply is removed and we give the capacitor a path through a suitable load, the capacitor can transfer some of its stored energy to that load. Its voltage falls as it discharges.

Here is the connection to our earlier explanation of current. Current is charge transferred per second. If the capacitor transfers charge to a load, then it supplies current during that interval. It does not store a quantity of current inside itself. It stores energy in its electric field, with charge separated across its plates. This may sound like a small difference in language, but it helps us understand why a capacitor cannot keep supplying a circuit forever.

Consider a small inspection station. Its controller and a light run from a suitable regulated power supply. Most of the time the station needs a modest current. At one moment, a second load starts and the demand rises quickly. The wires and the power supply cannot always respond to a rapid change immediately. The voltage at the board may fall briefly. If the board voltage falls below the level it needs, the controller can reset or behave incorrectly. We might see the program restart and initially think we have a software bug.

A capacitor connected across the supply rails, close to the load, already has approximately the same voltage as the supply. When the load needs more current than the upstream source is providing at that instant, some current can come from the capacitor. The capacitor does not sense the failure or make a decision about it. Its electrical connection and the changing voltage determine how charge flows. As charge leaves its plates, the voltage falls. When the source recovers, it can replenish the reserve.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-01-capacitor-reserve.svg" width="480" height="414" loading="lazy" decoding="async" alt="Conceptual supply, load and capacitor share two rails. During a brief 20 milliampere deficit, the capacitor supplies charge as its voltage falls; in a long shortage it cannot replace the supply.">
  <figcaption>Capacitance is a local reserve, not an unlimited power source. Illustration only; no board pinout or physical build plan.</figcaption>
</figure>

This is only a short-term solution. A current shortfall of twenty milliamperes lasting five milliseconds removes a small amount of charge. A larger capacitance can provide it with a smaller drop in voltage than a smaller capacitance. Now let the same shortfall continue ten times as long. The capacitor has to transfer ten times as much charge, and the voltage drops much further. It cannot compensate for a supply which is too weak to support the product continuously.

Real capacitors also have resistance and inductance inside their structure and connections. They may lose effective capacitance under operating conditions. A ceramic capacitor close to a chip can help with very short changes; a larger component may be useful over a longer interval. That is why electronics designers often speak of decoupling or local supply buffering. It is not a rule to add the largest capacitor we can find. The board and regulator documentation must guide the choice, along with actual current demand and allowed voltage range.

For a beginner, the key distinction is between a sustained shortage and a short disturbance. A suitable power supply must support the expected continuous load, and its behaviour during changes must also be adequate. A local reserve can help with a brief gap, but it cannot repair a poor connector, an undersized supply, or an actuator connected directly to a logic output. For our later motion lesson, do not assume a motor can draw its power from a microcontroller signal pin. A motor or its driver needs a correctly rated power path. The signal tells it what to do; the power path gives it energy to do it.

There is one important safety point. A charged capacitor can retain a voltage even after the source is disconnected. Some types are polarised and have a required positive and negative orientation. The voltage rating matters. We will calculate a simple example on paper instead of charging an unknown capacitor or deliberately creating a voltage drop on a real board. The purpose is to learn what a designer needs to know before selecting components.

## How the breadboard becomes a circuit

Think of a breadboard as a small city with roads hidden below its surface. The holes are entrances to the roads. On a common breadboard, holes A5, B5, C5, D5 and E5 share one metal connection. They form what we call a node. Any wires inserted there are electrically connected through that strip. The row numbered six is another road, and the five holes on the other side of the centre gap form another node.

What happens if we put the two leads of a resistor in B5 and C5? They both enter the same road. The metal strip provides a very low resistance path between them. The resistor is effectively bypassed. If we then attach an LED and expect that resistor to protect it, we have made a dangerous wiring error.

Now choose three separate nodes on paper. The first is row five on the A to E side. Put a jumper from D8 into A5 and one resistor lead into B5. The second resistor lead goes into B8. The anode of the LED goes into C8. Its cathode goes into C9, on the third node. Put a jumper from E9 to the board's ground.

Follow the path with your finger. Conventional current leaves D8 through the jumper. The first metal strip carries it to the resistor's first lead. The resistor connects row five to row eight through its resistance. The second strip connects the resistor to the LED. The LED connects row eight to row nine in the correct direction. The third strip carries current to the ground jumper. We do not need a separate jumper between B5 and A5 because the metal strip already connects them.

The Arduino provides the controlled signal and the breadboard provides the wiring structure. The program does not know which hole we used. It sets D8 high or low. The physical wiring determines whether the signal reaches the light. So before changing a program, we should be able to explain the entire electrical path.

## Learn to check one thing at a time

If the light is dark, I would first disconnect the USB cable before moving anything. Confirm that we are using the intended board, the intended pin, the right resistance and the correct LED direction. Look for three separate nodes. Never deliberately create a shortcut to test what happens. It is much safer to identify a mistake on paper or with a continuity check on an unpowered breadboard.

A multimeter in continuity mode can help us see which holes are joined on an unpowered board. In DC voltage mode it can measure potential differences while a properly assembled low-voltage circuit operates. For a stable high output, measuring the voltage across the known resistor lets us estimate the current without breaking the circuit. The probe positions and meter mode matter. Do not put a meter in current mode across a power output and ground: that may create a very low resistance path.

A voltage measurement has another detail that deserves attention. When we touch two points with a meter in voltage mode, the meter becomes part of the circuit. It is a new path between those points. A voltmeter is designed to have a high input resistance, so very little current flows through it. But very little is not the same as none.

Think of two equal resistors in series across an ideal five-volt source. The junction sits halfway between the two supply terminals, at two and a half volts relative to the return. This arrangement is called a voltage divider. Now connect a voltmeter between that junction and the return. The meter provides a second path alongside the lower resistor. We have changed the lower part of the divider from one resistor to two resistances in parallel.

If each original resistor is ten kilohms and the meter has an input resistance of ten megohms, the extra path is very weak compared with the original path. The voltage at the junction falls by only about one millivolt. Change both original resistors to one megohm each and the junction would still be halfway up the supply without a meter. Yet with that same meter attached, the reading is about two point three eight volts. That difference does not mean that either resistor failed or that the instrument is broken. The instrument is reading the voltage of the circuit it has just changed.

Engineers call that effect measurement loading. The useful comparison is between the resistance looking back into the signal source and the input resistance of the instrument receiving it. A larger input resistance changes a steady resistive signal less. In the next lesson, when we turn a light sensor into a voltage and send it to an analog input, we will meet the same question again. An ADC also has timing and input-circuit requirements, so the simple meter model is not sufficient to choose a sensor connection. Check the actual device and selected measurement range, then ask whether the act of observing the signal could change the result.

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

### Paper exercise: follow the current at a junction
{: #paper-branch-current}

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-01-series-parallel.svg" width="920" height="540" alt="Two ideal 5 V resistor circuits. In series the two resistors share 1.67 mA and their voltage drops add to 5 V. In parallel each resistor has 5 V across it and the two branch currents total 7.5 mA." loading="lazy" decoding="async">
  <figcaption>Series and parallel are different connections between nodes. Values are calculated for an ideal source and ordinary resistors, not measured from an Arduino.</figcaption>
</figure>

Run the following with Python 3.10 or newer. Save it as `branch_currents.py` and use `python3 branch_currents.py`. Start with the two resistor routes in the drawing. Predict the voltage differences, currents and how an open branch changes the total. The code uses millivolts, ohms and exact fractional milliamperes; millivolts times milliamperes gives microwatts. It models only ideal DC resistor paths and a separate fixed-forward-drop illustration with one resistance per LED. Real LED current and voltage are coupled; this example does not predict actual LEDs or source regulation. The budget limits are prepared classroom figures for one rail and time window. No board or hardware needs to be connected. A current budget alone cannot validate a circuit, and none of these examples is a pin allocation or real supply recommendation.

~~~python
"""Paper-only series/parallel estimates. No GPIO, source or hardware validation."""
from dataclasses import dataclass, replace
from fractions import Fraction as F

def positive_int(value):
    if type(value) is not int or value <= 0:
        raise ValueError("positive integer required")
    return value

def series(voltage_mv, resistors_ohm):
    positive_int(voltage_mv)
    if not resistors_ohm:
        raise ValueError("no modeled path")
    total_ohm = sum(positive_int(r) for r in resistors_ohm)
    current_ma = F(voltage_mv, total_ohm)
    return current_ma, tuple(current_ma * r for r in resistors_ohm)

@dataclass(frozen=True)
class Branch:
    name: str
    resistance_ohm: int
    forward_mv: int = 0  # zero is an ordinary resistor, not a bare LED
    closed: bool = True

def parallel(voltage_mv, branches):
    positive_int(voltage_mv)
    if not branches or len({b.name for b in branches}) != len(branches):
        raise ValueError("one identity per branch")
    currents = {}
    for b in branches:
        positive_int(b.resistance_ohm)
        if type(b.forward_mv) is not int or not 0 <= b.forward_mv < voltage_mv:
            raise ValueError("fixed-drop model outside assumptions")
        if type(b.closed) is not bool:
            raise ValueError("explicit path state required")
        currents[b.name] = (F(voltage_mv - b.forward_mv, b.resistance_ohm)
                            if b.closed else F(0))
    return currents, sum(currents.values(), F(0))

def budget(demand_ma, assumed_limits_ma):
    # Same rail, same time window; all limits are prepared teaching inputs.
    if not assumed_limits_ma or demand_ma < 0:
        raise ValueError("nonnegative demand and stated limits required")
    limit = min(positive_int(x) for x in assumed_limits_ma)
    return ("within assumed demand limit" if demand_ma <= limit else "review demand")

current, drops = series(5000, (1000, 2000))
assert current == F(5, 3)
assert drops == (F(5000, 3), F(10000, 3))
assert sum(drops) == 5000
assert series(5000, (2000, 1000))[0] == current
assert series(5000, (2000, 1000))[1] == drops[::-1]
one, two = Branch("one", 1000), Branch("two", 2000)
currents, total = parallel(5000, (one, two))
assert currents == {"one": F(5), "two": F(5, 2)}
assert total == F(15, 2)
assert total > current
assert total * 5000 == sum(i * 5000 for i in currents.values())  # microwatts
assert parallel(5000, (two, one)) == (currents, total)
assert parallel(5000, (replace(one, closed=False), two)) == ({"one":0,"two":F(5,2)},F(5,2))
assert parallel(5000, (replace(one, closed=False), replace(two, closed=False)))[1] == 0
# Illustrative fixed-drop LED branches: not part specifications or a GPIO design.
red, blue = Branch("red",1000,2000), Branch("blue",1000,3000)
assert parallel(5000,(red,blue)) == ({"red":3,"blue":2},5)
assert parallel(5000,(replace(red,closed=False),blue))[1] == 2
assert parallel(5000,(replace(red,resistance_ohm=2000),blue)) == ({"red":F(3,2),"blue":2},F(7,2))
assert budget(total,(10,8,12)) == "within assumed demand limit"
assert budget(total,(100,7,100)) == "review demand"
assert budget(total,(7,100,100)) == "review demand"
assert budget(8,(10,8,12)) == "within assumed demand limit"
# At the smaller voltage corner the ideal resistor draw falls, not rises.
assert parallel(4000,(one,two))[1] == 6

def rejects(fn):
    try:
        fn()
    except ValueError:
        return True
    return False

assert rejects(lambda: series(5000,()))
assert rejects(lambda: series(5000,(0,1000)))
assert rejects(lambda: series(5000,(-1000,2000)))
assert rejects(lambda: series(True,(1000,2000)))
assert rejects(lambda: parallel(5000,(one,one)))
assert rejects(lambda: parallel(5000,()))
assert rejects(lambda: parallel(5000,(replace(red,resistance_ohm=0),)))
assert rejects(lambda: parallel(5000,(replace(red,forward_mv=5000),)))
assert rejects(lambda: parallel(5000,(replace(red,forward_mv=-1),)))
assert rejects(lambda: parallel(5000,(replace(red,forward_mv=True),)))
assert rejects(lambda: parallel(5000,(replace(red,closed=1),)))
assert rejects(lambda: parallel(0,(one,two)))
assert rejects(lambda: budget(total,()))
assert rejects(lambda: budget(-1,(10,8)))
assert rejects(lambda: budget(total,(10,False)))
print("35 paper branch-current checks passed")
~~~

Expected: 35 paper branch-current checks passed. For the two ordinary resistors, the series current is five thirds of a milliampere. The parallel currents are five and two and a half milliamperes. If the first parallel branch opens, only the second branch current remains in the ideal model. The separate LED branch example uses illustrative two and three volt drops, not component data. Its branch currents differ even though both total branch voltages are the same. Twelve deliberately faulty variants were rejected locally. Reconstruct the calculation directly with Ohm's law and [the series and parallel reference](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel) before comparing with the code.

**Explain it aloud:** Why does the source deliver more current in the parallel drawing? Does adding a second branch divide its supply voltage? Why should two bare LEDs in parallel not depend on one shared current-limiting resistor?

### Paper exercise: how long can the reserve help?

Use Python 3.10 or newer. Save the following as `reserve_budget.py` and run `python3 reserve_budget.py`. This is a calculation, not a test of an Arduino, a particular motor or an actual regulator. We assume a load needs 150 mA while an upstream source supplies 130 mA for a short interval. The initial local voltage is 4.9 V, and the illustrative minimum is 4.7 V. These numbers are prepared example conditions, not recommended values for any real board.

The additional 20 mA must come from the capacitor under the simplified model. Multiply the current in amperes by the interval in seconds to get charge in coulombs. Divide by capacitance in farads to get the change in voltage. The exercise also includes an assumed equivalent series resistance (ESR), which adds an immediate voltage loss during the deficit step. It excludes inductance, leakage, charging dynamics, changes in supply response, real regulator stability, and changes in load current as voltage falls.

~~~python
"""Paper-only constant deficit approximation. No board or hardware is operated."""
from math import isfinite, isclose

def estimate(load_ma, source_ma, duration_ms, capacitance_uf, esr_ohm,
             start_v, min_v):
    values = (load_ma, source_ma, duration_ms, capacitance_uf,
              esr_ohm, start_v, min_v)
    if not all(type(v) in (int, float) and isfinite(v) for v in values):
        raise ValueError("finite numeric inputs required")
    if (min(load_ma, source_ma, duration_ms, esr_ohm) < 0
            or capacitance_uf <= 0 or start_v <= 0 or min_v <= 0
            or start_v < min_v):
        raise ValueError("invalid assumptions")
    # The upstream current is assumed constant over this interval.
    deficit_a = max(0, load_ma - source_ma) / 1000
    duration_s = duration_ms / 1000
    capacitance_f = capacitance_uf / 1_000_000
    charge_c = deficit_a * duration_s
    cap_drop = charge_c / capacitance_f
    # Idealised series resistance for that deficit step; excludes inductance.
    esr_drop = deficit_a * esr_ohm if duration_s > 0 else 0
    voltage = start_v - cap_drop - esr_drop
    if voltage <= 0:
        return "model no longer applicable", charge_c, None
    return ("within assumed margin" if voltage >= min_v else "margin exceeded",
            charge_c, voltage)

def verify():
    checks = 0
    def eq(actual, expected):
        nonlocal checks
        assert actual == expected, (actual, expected)
        checks += 1
    def near(actual, expected):
        eq(isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-12), True)

    # All current/voltage values describe the prepared case, not UNO ratings.
    r = estimate(150, 130, 5, 470, .1, 4.9, 4.7)
    eq(r[0], "margin exceeded")
    near(r[1], .0001)
    near(r[2], 4.9 - .0001/.000470 - .002)
    larger = estimate(150, 130, 5, 1000, .1, 4.9, 4.7)
    eq(larger[0], "within assumed margin")
    near(larger[2], 4.798)
    long = estimate(150, 130, 50, 1000, .1, 4.9, 4.7)
    eq(long[0], "margin exceeded")
    near(long[1], .001)
    near(long[2], 3.898)
    eq(estimate(150, 150, 5, 470, .1, 4.9, 4.7),
       ("within assumed margin", 0, 4.9))
    eq(estimate(80, 130, 5, 470, .1, 4.9, 4.7),
       ("within assumed margin", 0, 4.9))
    eq(estimate(150, 130, 0, 470, .1, 4.9, 4.7),
       ("within assumed margin", 0, 4.9))
    eq(estimate(150, 130, 1000, 470, .1, 4.9, 4.7)[0],
       "model no longer applicable")
    eq(estimate(150, 130, 5, 1000, 6, 4.9, 4.7)[0],
       "margin exceeded")  # assumed greater equivalent resistance
    near(estimate(150, 130, 5, 1000, 0, 4.9, 4.7)[2], 4.8)
    eq(estimate(150, 130, 5, 1000, .1, 4.9, 4.85)[0],
       "margin exceeded")
    # Reject malformed or out-of-range examples. Never silently fix units.
    bad = [
        (-1,130,5,470,.1,4.9,4.7),
        (150,-1,5,470,.1,4.9,4.7),
        (150,130,-5,470,.1,4.9,4.7),
        (150,130,5,0,.1,4.9,4.7),
        (150,130,5,-470,.1,4.9,4.7),
        (150,130,5,470,-.1,4.9,4.7),
        (150,130,5,470,.1,4.5,4.7),
        (150,130,5,470,.1,4.9,0),
        (150,130,5,470,.1,float("nan"),4.7),
        (True,130,5,470,.1,4.9,4.7),
        (150,130,"5",470,.1,4.9,4.7),
    ]
    for args in bad:
        try:
            estimate(*args)
        except ValueError:
            checks += 1
        else:
            raise AssertionError(args)
    print(f"{checks} paper-only capacitor checks passed.")

if __name__ == "__main__":
    verify()
~~~

**Expected result:** 26 checks pass. The illustrative 470 µF reserve with the assumed 0.1 Ω ESR transfers 0.0001 coulombs over a five-millisecond deficit; the estimated local voltage is about 4.685 V, below the assumed 4.7 V minimum. With 1,000 µF and the same assumptions it is about 4.798 V, within the model's margin. Extend the deficit to fifty milliseconds and the latter estimate falls to about 3.898 V. These are not component selections; in a real circuit the response could be different. If the idealised calculation reaches zero volts, the model is no longer applicable and returns no voltage estimate.

**Challenge:** first predict what changes if the supply meets the load demand. Next double the deficit duration, not the capacitance. Ask whether a larger reserve would fix a load that draws too much all the time. Finally, remove the conversion from microfarads to farads or mistakenly use the full load current instead of the deficit; the numerical checks should catch those mistakes.

**Technical boundary.** The assumptions are simple enough to see the physics, not enough to select a real capacitor. Check actual capacitance and tolerance, voltage rating, polarity, temperature, effective capacitance at bias, ESR, inrush and the regulator's permitted output capacitance. A charged capacitor can remain energised after disconnecting power. Do not wire, charge or discharge an unfamiliar component for this exercise. [OpenStax's capacitance and dielectric explanation](https://openstax.org/books/physics/pages/18-5-capacitors-and-dielectrics) and [energy equation](https://openstax.org/books/university-physics-volume-2/pages/8-3-energy-stored-in-a-capacitor) explain the field and charge model. [Analog Devices' decoupling tutorial MT-101](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf) explains why real capacitor structures and placement matter. [Arduino's servo motor guidance](https://docs.arduino.cc/learn/electronics/servo-motors/) explains why motor power needs its own appropriate supply considerations. No hardware validation is claimed.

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

### Paper exercise: the meter is another branch
{: #paper-meter-loading}

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-01-meter-loading.svg" width="340" height="422" loading="lazy" decoding="async" alt="Two equal divider resistors connect a 5 V ideal source and return. A voltmeter's 10 megohm input resistance is parallel to the lower resistor. Two 10 kilohm resistors change from 2.500 V to 2.499 V when measured; two 1 megohm resistors change from 2.500 V to 2.381 V."/>
  <figcaption>The same voltage source and equal-resistor ratio can give different readings because the meter adds a parallel path. Nominal steady-state calculation, not a wiring plan or bench measurement.</figcaption>
</figure>

The [OpenStax measuring-instrument explanation](https://openstax.org/books/university-physics-volume-2/pages/10-4-electrical-measuring-instruments) and [Keysight's digital-multimeter explanation](https://www.keysight.com/blogs/en/tech/educ/2023/digital-multimeter) describe the high-resistance input used for voltage measurement. The actual resistance can depend on the instrument, function and range. Ten megohms here is an assumed teaching value, not a specification for every meter. For example, [Fluke's 8842A manual](https://assets.fluke.com/manuals/8842a___imeng0300.pdf#page=94) gives different input resistances for different ranges.

On paper, represent the meter in DC voltage mode by a finite input resistance. The unmeasured divider has an ideal junction voltage of supply times lower resistance divided by the sum of the two resistances. Connecting the meter places the meter resistance in parallel with the lower resistor. Use that smaller equivalent lower resistance in the divider calculation. An independent way to check the result is to treat the divider as an ideal source at its unmeasured voltage with an effective source resistance equal to the original resistors in parallel. The meter and that source resistance form a second divider.

Save as `meter_loading.py` and run `python3 meter_loading.py`. All values are exact rational calculations using a stated ideal source and steady, resistive loads; no meter, board, source or cables are needed.

~~~python
from fractions import Fraction as F

def parallel(a, b):
    return a*b/(a+b)

def compare(supply_v, top_ohm, bottom_ohm, meter_ohm):
    v, a, b, m = map(F, (supply_v, top_ohm, bottom_ohm, meter_ohm))
    if min(v, a, b, m) <= 0:
        raise ValueError("positive ideal values required")
    unloaded = v*b/(a+b)
    effective = parallel(b, m)
    loaded = v*effective/(a+effective)
    source_r = parallel(a, b)
    relative_drop = (unloaded-loaded)/unloaded
    return unloaded, loaded, source_r, relative_drop

cases = [
    (10000, 10000, 10_000_000, F(5000, 2001)),
    (1_000_000, 1_000_000, 10_000_000, F(50, 21)),
    (1_000_000, 1_000_000, 1_000_000, F(5, 3)),
]
for a, b, m, expected in cases:
    open_v, measured, source_r, error = compare(5, a, b, m)
    assert open_v == F(5, 2)
    assert measured == expected
    assert measured == open_v*F(m)/(source_r+F(m))
    assert error == source_r/(source_r+F(m))
    print(f"{a:g}, {b:g} ohms; meter {m:g}: {float(measured):.3f} V")

assert compare(5, 10000, 10000, 10_000_000)[3] < F(1, 1000)
assert compare(5, 1_000_000, 1_000_000, 10_000_000)[3] > F(1, 100)
assert compare(5, 2000, 1000, 10_000_000)[0] == F(5, 3)
print("15 paper-only meter checks passed")
~~~

The same ideal 2.500 V junction gives about 2.499 V, 2.381 V and 1.667 V in these three cases. Relative loading error is about 0.050%, 4.762% and 33.333%, respectively. The second meter setting is not an instruction to switch a real instrument to low impedance. Its resistance is merely a comparison input. For this ideal model, if the permitted relative change is one percent, meter resistance must be at least 99 times the effective source resistance. This is a useful design check, but not a total measurement accuracy claim: instrument uncertainty, leakage, component tolerance, voltage rating, transient behaviour and ADC settling have not been included.

Keep this exercise on paper. Never deliberately load an unknown circuit, change a powered connection, or use an instrument beyond its documented ratings. When using an actual meter, follow its instructions for the correct function, terminals and range. The earlier safe low-voltage LED exercise uses a known setup; this calculation does not change that setup.


## What this proves

A blinking LED shows that the sketch, the pin and the light can work together. It tells you nothing yet about whether there is a part at the inspection station. Next time an indicator goes dark, ask which link you've actually checked. That question is just as useful when a green status in an integration monitor hasn't reached the business process.

**Remember:** **Pin → resistor → LED → ground.** Trace the path before changing the code.

**Check yourself.** If the resistor moves to the ground side of the LED and stays in the same path, does the current still pass through it? Yes. If the path to ground is broken, can changing the delay make the LED light? No.

This is a bench exercise for a low-voltage USB-powered board. The figures above are expected values, not reported hardware measurements. For the next topic, return to [what a sensor can measure](/labs/from-electronics-to-product/#lesson-02).

## Update log

- **2026-12-30:** Explained the meter as a parallel resistance, with a diagram, exact paper comparison and independent effective-source check. No new physical connections or measurements.

- **2026-12-28:** Explained series and parallel connections, branch currents, current ratings, and independent LED current-limiting paths. Added an ideal-circuit diagram and 35 paper-only checks.

- **2026-12-26:** Added a spoken explanation of charge storage, temporary supply buffering, and why a capacitor cannot fix a sustained shortage. Added a schematic and 26 paper-only checks; retained the existing breadboard, LED and voltage-drop exercises.

- **2026-12-25:** Expanded the spoken foundations of charge, voltage, current, resistance, energy and power. Added a three-node cutaway and 30 paper calculation and connection checks, with eleven faulty variants rejected. Original diagrams, bench exercise and voltage-drop diagnosis retained. No hardware measured or operated.

- **2026-12-21:** Added a voltage-drop diagnosis with a paper exercise comparing a cable loss with a source that drops under load.

- **2026-12-18:** Added a pin tour, a breadboard diagram and a power-off connection check before the first build.
