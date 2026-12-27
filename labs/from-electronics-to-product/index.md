---
layout: default
content_model: landing_page
course_tiles: true
title: "From Electronics to Product"
description: "A course for architects, analysts and consultants: learn electronics, firmware, industrial design and connected product engineering through practical exercises."
permalink: /labs/from-electronics-to-product/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
last_modified_at: 2026-12-27
review_method: "Editorial review of the course sequence, starter exercises and linked technical references. No hardware construction or test results are claimed."
search_intent: "How to turn an Arduino or ESP32 electronics prototype into a useful physical product"
hide_global_cta: true
career_impact: mapped
career_skills:
  - ai-evaluation
  - delivery-lifecycle
  - delivery-testing
tags:
  - electronics
  - embedded-systems
  - industrial-design
  - edge-ai
  - product-engineering
related:
  - /labs/
  - /labs/industrial-ai/
  - /labs/ai-ready/evals-reliability/
source_links:
  - title: "Arduino — Built-in Examples"
    url: https://docs.arduino.cc/built-in-examples/
  - title: "Espressif — Schematic Checklist"
    url: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html
  - title: "CloudEvents v1.0.2"
    url: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  - title: "NIST IoT Device Cybersecurity Capability Core Baseline"
    url: https://csrc.nist.gov/pubs/ir/8259/a/final
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product.json"
semantic_links:
  - type: "related_topic"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "related_topic"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "related_topic"
    title: "AI Ready — Evals and Reliability"
    url: "/labs/ai-ready/evals-reliability/"
# ai-discovery-managed:end
---
# From Electronics to Product

**Four modules · 12 written lessons · Four starter exercises · One capstone**

I work in SAP and enterprise systems, where I spend a lot of time asking what a status actually proves. Take the same question to a workbench. A sensor reports that something passed in front of it. Did a part really move through the station? Did it pass twice? What should the system do if it can't tell? A small circuit makes those questions hard to ignore.

This is a course for solution architects, systems and business analysts, SAP consultants and developers who want to build something physical and understand the engineering behind it. It follows a decision I care about in process automation: when is there enough evidence to act, and where should the system stop and ask? You'll start with a circuit, give it behaviour, design how a person uses it, then decide how it fits into a wider process.

**Start with what you have.** The first exercises can be planned or tried on paper. An Arduino-compatible starter board, a breadboard, an LED with a suitable resistor and a basic sensor are enough for early bench work. A multimeter helps you check your assumptions. CAD comes later; a printer, an ESP32, an AI account and an SAP system aren't prerequisites.

**[Open the prototype review agent →](/labs/from-electronics-to-product/agent/)** Compare Arduino, ESP32 and Raspberry Pi boards, check power and pin conflicts, and take a test plan to ChatGPT or Codex.

<section class="product-course-programmes" aria-labelledby="product-course-programmes-heading">
  <h2 id="product-course-programmes-heading">Course modules</h2>
  <ul class="home-programmes__list" role="list">
    <li>
      <a href="#module-electronics" data-open-same-tab="true" class="product-course-programmes__tile">
        <img src="/assets/img/from-electronics-to-product/circuit-signal.svg" alt="A circuit sketch with a resistor, a light and a sampled waveform." width="400" height="160" loading="lazy" decoding="async">
        <span class="product-course-programmes__number">Module 01</span>
        <strong>Circuits and signals <span aria-hidden="true">→</span></strong>
        <span class="product-course-programmes__description">Measure a circuit, then find out what its sensor can actually tell you.</span>
      </a>
    </li>
    <li>
      <a href="#module-behaviour" data-open-same-tab="true" class="product-course-programmes__tile">
        <img src="/assets/img/from-electronics-to-product/firmware-interaction.svg" alt="Timing sketch showing raw edges settling into a state, then driving a light cue." width="400" height="160" loading="lazy" decoding="async">
        <span class="product-course-programmes__number">Module 02</span>
        <strong>Firmware and interaction <span aria-hidden="true">→</span></strong>
        <span class="product-course-programmes__description">Turn noisy readings into states and test whether the cue is clear.</span>
      </a>
    </li>
    <li>
      <a href="#module-physical-design" data-open-same-tab="true" class="product-course-programmes__tile">
        <img src="/assets/img/from-electronics-to-product/physical-design.svg" alt="Exploded drawing of a shell, a single pivot and a slide-out electronics tray." width="400" height="160" loading="lazy" decoding="async">
        <span class="product-course-programmes__number">Module 03</span>
        <strong>Form, motion and repair <span aria-hidden="true">→</span></strong>
        <span class="product-course-programmes__description">Use cardboard and a small fit test before committing to an enclosure.</span>
      </a>
    </li>
    <li>
      <a href="#module-product-operations" data-open-same-tab="true" class="product-course-programmes__tile">
        <img src="/assets/img/from-electronics-to-product/connected-product.svg" alt="A device event and its duplicate are traced into one checked business record." width="400" height="160" loading="lazy" decoding="async">
        <span class="product-course-programmes__number">Module 04</span>
        <strong>Connected products and evidence <span aria-hidden="true">→</span></strong>
        <span class="product-course-programmes__description">Replay events, compare rules with AI, and plan for faults and repair.</span>
      </a>
    </li>
  </ul>
</section>

[Go to the capstone →](#capstone)

Start with [the first written lesson](/labs/from-electronics-to-product/what-the-circuit-is-doing/). The module lists link to the available lessons and show the topics that follow, and each module includes a starter exercise.

<section class="course-module" aria-labelledby="module-electronics" markdown="1">

## Module 01 · Circuits and signals
{: #module-electronics}

**Principle:** A reading means something only when you know how it was taken.

Build one input and one output you can explain and measure.

<ol class="research-route-list research-route-list--directory" role="list">
  <li><a href="/labs/from-electronics-to-product/what-the-circuit-is-doing/" data-open-same-tab="true"><strong>Lesson 01. What the circuit is doing</strong><small>What keeps an LED circuit predictable?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/" data-open-same-tab="true"><strong>Lesson 02. A sensor is making a measurement</strong><small>What can the sensor actually see?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/when-a-reading-can-be-trusted/" data-open-same-tab="true"><strong>Lesson 03. When a reading can be trusted</strong><small>When is a number good enough to use?</small></a></li>
</ol>

### Lesson 01. What the circuit is doing
{: #lesson-01}

Find the Arduino pins and the breadboard’s hidden connections, then trace and test a one-LED circuit. [Open the diagrams and practice sketch](/labs/from-electronics-to-product/what-the-circuit-is-doing/).

### Lesson 02. A sensor is making a measurement
{: #lesson-02}

Compare a button, a light sensor and a distance sensor. Learn what each can observe, what it can't tell you, and how range, material and placement change the reading. [Read Lesson 02 and try the echo exercise](/labs/from-electronics-to-product/a-sensor-is-making-a-measurement/).

### Lesson 03. When a reading can be trusted
{: #lesson-03}

Separate useful change from noise, missing readings and slow drift. Start with repeat readings at a known position before you choose a threshold. [Read Lesson 03 and test a decision band](/labs/from-electronics-to-product/when-a-reading-can-be-trusted/).

**Try it:** Put a flat target in two marked positions in front of a distance sensor. Take five readings at each, then angle the target and repeat. Keep missing readings separate from measured distances. Without hardware, use the same protocol to write the test sheet first.

**Read alongside:** [Arduino built-in examples](https://docs.arduino.cc/built-in-examples/) for basic input, output and timing. [Espressif’s schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html) illustrates why the exact ESP32 board and power connections matter.

[Continue to Module 02 →](#module-behaviour)

</section>

<section class="course-module" aria-labelledby="module-behaviour" markdown="1">

## Module 02 · Firmware and interaction
{: #module-behaviour}

**Principle:** Design the behaviour before you connect another device.

Turn a stream of readings into a small set of states and an output someone can understand.

<ol class="research-route-list research-route-list--directory" role="list">
  <li><a href="/labs/from-electronics-to-product/from-readings-to-states/" data-open-same-tab="true"><strong>Lesson 04. From readings to states</strong><small>When should the device change state?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/timing-without-freezing-the-device/" data-open-same-tab="true"><strong>Lesson 05. Timing without freezing the device</strong><small>Can the input still respond while the light pulses?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/a-cue-someone-can-understand/" data-open-same-tab="true"><strong>Lesson 06. A cue someone can understand</strong><small>Will the cue make sense without instructions?</small></a></li>
</ol>

### Lesson 04. From readings to states
{: #lesson-04}

Build a clear, present and unknown decision rule. Use separate entry and exit limits, then trace what happens after a missed reading or restart. [Read Lesson 04](/labs/from-electronics-to-product/from-readings-to-states/).

### Lesson 05. Timing without freezing the device
{: #lesson-05}

Use elapsed time to keep the light responsive. Replay a moving box, a missed echo and a sensor that stops reporting. [Read Lesson 05](/labs/from-electronics-to-product/timing-without-freezing-the-device/). Then [predict which short signals a loop misses](/labs/from-electronics-to-product/timing-without-freezing-the-device/#check-the-gap-between-reads).

### Lesson 06. A cue someone can understand
{: #lesson-06}

Make the parking guide's next action clear, even when the light is dark or the reading is missing. [Read Lesson 06](/labs/from-electronics-to-product/a-cue-someone-can-understand/).

**Try it:** Work through this sequence aloud: clear, present, present, unknown, present. Use a practice rule that asks for two consecutive valid present readings. The second reading alone doesn't turn the cue on; the third does. On unknown, switch off and reset. The last reading alone should not switch it back on.

**Read alongside:** [Arduino’s Blink Without Delay](https://docs.arduino.cc/built-in-examples/digital/BlinkWithoutDelay/) shows how to keep checking inputs while an output runs.

[Continue to Module 03 →](#module-physical-design)

</section>

<section class="course-module" aria-labelledby="module-physical-design" markdown="1">

## Module 03 · Form, motion and repair
{: #module-physical-design}

**Principle:** Test fit and use before committing to shape.

Make a cheap mock-up, compare one moving option with a static version, and leave room for assembly and repair.

<ol class="research-route-list research-route-list--directory" role="list">
  <li><a href="/labs/from-electronics-to-product/shape-is-part-of-the-interface/" data-open-same-tab="true"><strong>Lesson 07. Shape is part of the interface</strong><small>Can someone reach the controls and see the signal?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/make-motion-earn-its-place/" data-open-same-tab="true"><strong>Lesson 08. Make motion earn its place</strong><small>Does motion tell the user anything a light can't?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/from-cardboard-to-cad/" data-open-same-tab="true"><strong>Lesson 09. From cardboard to CAD</strong><small>Will the real parts fit and come out again?</small></a></li>
</ol>

### Lesson 07. Shape is part of the interface
{: #lesson-07}

Compare two paper cases from the same viewing positions. Check visibility, reach, cable clearance and board removal. Then [compare two surface finishes without changing the case](/labs/from-electronics-to-product/shape-is-part-of-the-interface/#after-listening-test-the-finish-separately). [Read Lesson 07](/labs/from-electronics-to-product/shape-is-part-of-the-interface/).

### Lesson 08. Make motion earn its place
{: #lesson-08}

Compare a fixed card with a paper pointer moved by hand. Check what it adds and what someone sees if it jams or the active cue disappears. [Read Lesson 08](/labs/from-electronics-to-product/make-motion-earn-its-place/).

### Lesson 09. From cardboard to CAD
{: #lesson-09}

Measure from three references. Build a paper fit coupon to check the connector and tray path before modelling the whole case. [Read Lesson 09](/labs/from-electronics-to-product/from-cardboard-to-cad/).

**Try it:** Make two paper or cardboard fronts with the same opening at different heights. From your normal seat, compare what you can see. Then try to remove both panels without moving the device. Record which version you would keep and what measurement would change your choice.

**Read alongside:** [Prusa’s modelling guidance](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) explains why matching dimensions in CAD do not guarantee a good physical fit.

[Continue to Module 04 →](#module-product-operations)

</section>

<section class="course-module" aria-labelledby="module-product-operations" markdown="1">

## Module 04 · Connected products and evidence
{: #module-product-operations}

**Principle:** A device observation and a business decision need different proof.

Follow a device event into a process while keeping the prototype useful, testable and serviceable.

<ol class="research-route-list research-route-list--directory" role="list">
  <li><a href="/labs/from-electronics-to-product/from-a-signal-to-a-business-event/" data-open-same-tab="true"><strong>Lesson 10. From a signal to a business event</strong><small>What happens when a message is late or repeated?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/" data-open-same-tab="true"><strong>Lesson 11. Compare the rule before choosing AI</strong><small>Can a model do better than a simple rule?</small></a></li>
  <li><a href="/labs/from-electronics-to-product/build-for-the-day-it-fails/" data-open-same-tab="true"><strong>Lesson 12. Build for the day it fails</strong><small>Can someone recover the device after a failure?</small></a></li>
</ol>

### Lesson 10. From a signal to a business event
{: #lesson-10}

Give the observation a source, identifier and time. Keep it separate from the process decision it may support. Replay a duplicate and a late event before connecting to a business system. [Read Lesson 10](/labs/from-electronics-to-product/from-a-signal-to-a-business-event/).

### Lesson 11. Compare the rule before choosing AI
{: #lesson-11}

Start with a rule you can explain. Try local vision or a model only if it can improve a defined task. Compare missed detections, false cues and delays on examples you didn't use to tune it. [Read Lesson 11](/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/).

### Lesson 12. Build for the day it fails
{: #lesson-12}

Write acceptance checks for restart, disconnect, repeated events and a changed part. Decide what works offline, who can update the device, and what it costs to assemble, diagnose and repair. [Read Lesson 12](/labs/from-electronics-to-product/build-for-the-day-it-fails/).

**Try it:** Use three paper slips for an observed event, a repeat with the same source and ID, and a late event with a different ID. Keep a record of all three arrivals. Mark the repeat without applying the action twice, and hold the late event if you can't confirm which process step it belongs to.

**Read alongside:** [CloudEvents v1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) gives a common way to identify events. [NIST’s IoT capability baseline](https://csrc.nist.gov/pubs/ir/8259/a/final) is a starting point for device identity, configuration and updates.

[Continue to the capstone →](#capstone)

</section>

## Capstone: choose one job for a small device
{: #capstone}

**Principle: Prove the job, not just the signal.** A light can come on at exactly the right time and still fail to help if the person using the device cannot see it. This project asks you to test the device, the cue and the task separately, then change the part that failed.

### Make a sorting station on paper first

Picture someone sliding small boxes along a cardboard guide. Stop one box at a marked inspection point. The job of the guide is to tell the operator when the box is in place and ready to inspect. It does not tell them that the inspection has passed. Start with a sheet of paper, a pencil and two folded cards: one for the box and one for the cue. A sensor, motor, network and CAD program can all wait.

Draw the box path and two marks, **empty** and **inspection**. Mark where the sensor would sit and where the operator would normally stand. At the empty mark, check that the guide is clear. At the inspection mark, check the box against the line on the paper. Use those observations as your expected results before deciding what the device should report. On paper, hand the person playing the device a card marked **clear**, **present** or **unknown**. Later, at the bench, you can get those states from a sensor after [checking it at known positions](/labs/from-electronics-to-product/when-a-reading-can-be-trusted/). In both versions, a reading from the device is not the answer key.

Start with a local cue. When an armed station first confirms a box at the mark, show **Inspect here**. Holding the box there does not start a second inspection. When the reading is missing, remove the inspection cue and show **Check position**. After a missing reading or a restart, wait for a new confirmed clear state before allowing the next arrival. If a box is still in the guide, the operator checks it; the device does not decide that a second box arrived. Use words or a visible shape alongside color so the next action is clear without relying on the light alone. [Lesson 06](/labs/from-electronics-to-product/a-cue-someone-can-understand/) explains why a dark light is not enough to communicate what happened.

### Rehearse the job and one failure

Run the cards in the following order. Each line gives the expected result, not a measured outcome. Use a new piece of paper for what actually happens.

1. **Clear, then present.** Check the empty mark, then move the box to the inspection mark. The station should offer one inspection. From the operator position, point to the cue and say what to do next. Do not look at the card the device received.
2. **Still present.** Leave the same box in place and show a second present card. The original cue may remain, but the operator should not get a second inspection to perform.
3. **Unknown.** Leave the box at the mark and show the unknown card. The expected action is to check the position, not to inspect based on the last good reading. Keep the box still and rehearse a restart: a present card by itself must not start a fresh inspection.
4. **Clear again, then a new arrival.** Remove the box, confirm clear, then bring a box to the mark. The cue should offer the next inspection now. For the reasoning behind this order, see [Lesson 12 on restarting and recovering](/labs/from-electronics-to-product/build-for-the-day-it-fails/).
5. **Hide the cue.** Repeat the first case with a scrap of cardboard blocking the operator's view. The device's state can be correct while the person still misses the instruction. Move the cue into view, or change the opening in the guide, then repeat from the same position. This is the kind of fit decision tested in [Lesson 07](/labs/from-electronics-to-product/shape-is-part-of-the-interface/).

Record each attempt on one line: **case and setup → expected device state and operator action → what you observed → pass, fix or not tested**. For example: *Cue behind front panel; box at inspection mark → present; operator should see and say “Inspect here” → observed: ___ → decision: ___*. Use the same line twice to compare before and after moving the cue. A solo rehearsal shows you whether your rules are clear enough to follow. To learn whether the cue makes sense to someone else, show it to a person who hasn't read the instructions and record what they say before you explain it.

### Decide where the product stops

If the operator only needs a local cue, keep the first version offline. A connected count becomes useful if another person needs to know how many inspections actually finished. For that job, use a separate confirmation from the operator: a box reaching the mark can start an inspection but cannot finish it. Rehearse with paper slips. One confirmation with a new source and ID should increase the recorded count once. Replay the same slip; the count must stay the same. If you never receive a confirmation, the arrival is not a completed inspection. [Lesson 10](/labs/from-electronics-to-product/from-a-signal-to-a-business-event/) shows how to track repeated messages without counting twice.

Close with one change you would make and the check you would rerun after it. Keep your evidence labels honest: a paper rehearsal tests the rules and layout; a bench test checks the actual sensor and cue; a message replay checks what the receiver does with prepared events. None stands in for the next. For the bench version, stay with an isolated low-voltage setup and your exact board and component guides. Keep the guide hand-operated and clear of pinch points. No motor or external supply is needed for this project.

### Build the first working decision model

Before connecting a sensor, build the behaviour on your computer. The small program below has two independent parts. The station receives a fresh observation and decides which cue to show. The receiver keeps a record of inspections a person has confirmed. A box can reach the mark without being inspected. A person can inspect it without finding it acceptable. Those are three different facts, and they need different names.

<figure>
  <img src="/assets/img/from-electronics-to-product/inspection-station.svg" width="480" height="365" loading="lazy" decoding="async" alt="A cardboard guide moves a box by hand to an inspection mark. A prepared position card leads to the visible Inspect here cue. A separate operator confirmation carries an inspection ID and pass or fail outcome to the receiver.">
  <figcaption>The physical guide, the station's cue and the receiver's record answer different questions. Build the paper guide before adding electronics.</figcaption>
</figure>

Download [the inspection station exercise](/assets/examples/electronics-capstone/inspection_station.py), save it as `inspection_station.py` and run it with Python 3.10 or later (only the standard library is used):

~~~bash
python3 inspection_station.py
~~~

Start by reading the four cue states in the program. They describe what the operator should do, not what the hardware looks like. A fresh clear observation arms the station. The first present observation gives the offered inspection a new identity. The second present observation keeps that identity. After the operator confirms the active inspection, the cue changes to **Move box away**. Removing the box and confirming a fresh clear mark allows a new offer. If the observation becomes unknown, the old offer is no longer usable. The program will not recover it from a present reading alone.

Why put an identity on an inspection? A button on a screen could be pressed twice, and a delayed confirmation for an earlier box could reach the station after the next box is in place. The confirmation must refer to the offer that the station is actually displaying. In the bench version, the confirmation handler would also need a fresh validated observation; an expired observation should be treated as unknown. This exercise supplies checked observations in a known order rather than implementing sensor sampling or elapsed-time checks.

The receiver uses a pair of values to recognise an inspection: the source device and its inspection ID. This follows the identity principle in the [CloudEvents specification](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md), but the small Python record is not a CloudEvents message. A repeated, unchanged confirmation is a duplicate. A second confirmation under the same identity with a different outcome or round is a conflict. The round tells us where to count the result, not whether the result is a new event.

Read the output after running the checks. In the prepared morning sequence there are three confirmed completed inspections and two passing results. One box failed inspection, but the inspection still happened. In a separate afternoon round, a second source sends a confirmation using the same local ID; it is distinct because it came from a different source. The number is deliberately small so you can trace every change from an observation to an offer, then to a confirmation and finally to the receiver. The code does not measure real quality or claim that a person actually inspected a box.

Try three changes one at a time, and restore each change before trying the next:

1. Make the station start armed rather than checking. Can a box already at the mark generate a fresh inspection after restart?
2. Remove the comparison between the offered ID and the confirming ID. Can a delayed button press confirm the wrong box?
3. Make the number of passes equal the number of completed inspections. What happens when one box fails its inspection?

The original run checks 44 assertions and four explicit rejection cases. These changes should be rejected by the checks. A successful software test still leaves the earlier physical question open: can a person standing at the guide see the cue and understand it? Keep a separate line in your result sheet for that test. Do not write that the light works merely because the program returned the right text.

The restart case creates a new in-memory station while keeping the receiver and a prepared confirmation in memory. It assumes unique run IDs and trusted local inputs. It does not prove that a real device can save and recover its pending event, that its clock and measurements remain current, or that another computer receives or commits a message over a network. Use the durable-record exercise in [Lesson 12](/labs/from-electronics-to-product/build-for-the-day-it-fails/) when you are ready to design those responsibilities. Do not add a motor or a powered mechanism to this capstone just to demonstrate the state machine.

### Decide what to build next from the evidence

[Review the station with the prototype agent](/labs/from-electronics-to-product/agent/). Try the wireless counter, then switch the job to a local cue. Which pin conflict changes, and which measurement still needs a reference?

If the paper path works but a person misses the cue, change the enclosure or the cue before adding more electronics. If an actual sensor later cannot distinguish the two marked positions reliably, check the placement and measurements from lessons two and three. If the measurement is reliable but it repeatedly starts an inspection for the same box, change the state logic. If a completed inspection disappears or counts twice on another screen, investigate the confirmation and receipt boundary rather than replacing the sensor.

A small product becomes easier to develop when each failure has an owner and a repeatable check. Describe the smallest observed failure, the single change you made, and what you would test again. Then decide whether a network connection or a model would add something the operator actually needs. The course began with a circuit. It ends with a design decision that can be explained and checked without purchasing another component.

*Capstone update, 19 December 2026: added a paper rehearsal, recovery checks and a result sheet. The outcomes above are expected; no hardware test is reported.*

*Capstone update, 26 December 2026: added a hand-operated station sketch and a local Python decision model; executed 44 assertions and four rejection cases for state, confirmation, replay and round totals. No hardware, participant, firmware or network test was performed.*


## Continue with another course

<ol class="research-route-list research-route-list--directory" role="list">
  <li><a href="/labs/industrial-ai/" data-open-same-tab="true"><strong>From Sensor to Enterprise</strong><small>Follow observations through production orders, event replay and SAP integration.</small></a></li>
  <li><a href="/labs/ai-ready/video-lessons/" data-open-same-tab="true"><strong>AI Engineering</strong><small>Decide when a rule is enough and how to test an AI assistant when it isn't.</small></a></li>
  <li><a href="/ddd/" data-open-same-tab="true"><strong>Decision Design</strong><small>Compare alternatives and record what evidence would change the design decision.</small></a></li>
</ol>
