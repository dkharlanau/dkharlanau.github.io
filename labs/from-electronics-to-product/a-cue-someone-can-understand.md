---
layout: default
title: "A Cue Someone Can Understand"
description: "Design a parking guide cue that distinguishes a clear bay, a nearby box and a missing reading without relying on color."
permalink: /labs/from-electronics-to-product/a-cue-someone-can-understand/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial review of indicator states and a repeatable offline comparison. No physical test or participant result claimed."
search_intent: "design clear status indicators without relying on color"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/from-readings-to-states/
  - /labs/from-electronics-to-product/timing-without-freezing-the-device/
source_links:
  - title: "W3C: Understanding Use of Color"
    url: https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html
  - title: "W3C: Understanding Contrast (Minimum)"
    url: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  - title: "E Ink Technology: Benefits"
    url: https://www.eink.com/tech/detail/Benefits
  - title: "Arduino: Using the Serial Monitor tool"
    url: https://docs.arduino.cc/software/ide-v2/tutorials/ide-v2-serial-monitor
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--a-cue-someone-can-understand.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From Readings to States"
    url: "/labs/from-electronics-to-product/from-readings-to-states/"
  - type: "related_topic"
    title: "Timing Without Freezing the Device"
    url: "/labs/from-electronics-to-product/timing-without-freezing-the-device/"
# ai-discovery-managed:end
---
# A Cue Someone Can Understand

**From Electronics to Product · Module 02 · Lesson 06**

**Principle: give different cues when you need people to do different things.** A product has not finished its job when the software has calculated the right answer. The person using it has to recognize what the answer means and know what to do next. An LED that turns off correctly can still leave someone with the wrong impression. We should design the message in the person's world before we choose the electronics that will display it.

## The problem: one dark light, three possible meanings

Consider the tabletop parking guide we have been building. A sensor measures distance to a cardboard box, the microcontroller checks whether the readings are reliable, and a small state rule decides whether the box is near, clear or unknown. In the previous lesson we gave the light a pulse that stops when the state changes or the measurement expires. The light is working as intended. Now imagine somebody who was not watching when the pulse started. They look at the guide during the dark half of the pulse and conclude that the bay is clear. Nothing is technically broken, but the person has missed the message.

This is a learning device for a tabletop box, not a warning system for a real vehicle, a machine or a person. We can afford to experiment with the way information is presented, because a misunderstanding in the model does not control dangerous movement. In a real safety application, status indications, independent safeguards and their failure modes need a different level of engineering. The principle is still valuable: the indication must not make a claim that the product cannot support.

## Start with the action, then choose the cue

If I were designing this guide, I would first put away the display catalogue. Take three pieces of paper and write down the action that fits each condition. When the box is close, we want the person to pause. When the guide has a current clear reading, we want them to move the cardboard box. When we have no usable result, we want them to inspect the bay themselves. These are three different actions. If we cannot distinguish them with three pieces of paper, we are unlikely to solve the problem by buying a brighter LED.

Think of a message you might see on a train platform. It could show a train number, a departure time and a gate. But if a train is cancelled, the passenger needs more than a crossed-out time. They need to know that the plan has changed and what they can do next. A useful message may say the train is cancelled and point to an alternative. The state is something the system knows. The action is something the person can understand. They are related, but they are not the same thing.

For our guide we can make the distinction with two short lines. “Box near” describes the accepted state. “Pause” is the action. “Bay clear” describes the current result of the state rule, and “Move the box” is the action for this particular tabletop exercise. “No reading” explains that the result cannot be established, while “Check the bay” gives a useful next step. Those words are not universal commands. We have chosen them for the task we are trying to support. A clear state from a different product might require the opposite action or no action at all.

There is a fourth situation worth discussing: the guide may be in the middle of checking whether a new near condition is real. The last confirmed state might still be clear. In Lesson 04 we needed two separate valid near observations before changing the state. During that short interval, we should not give a confident clear instruction just because the previous state was clear. I would show “Checking” with a cautious action such as “Check the bay,” or “Wait for the result” if waiting makes sense for the task. The exact timing of this pending state comes from the decision rule. We have not changed the sensor or the threshold; we have changed what the user should infer from incomplete evidence.

## What color can do, and what it cannot do

Color is one of the fastest ways to create a visual distinction. Red, amber and green are familiar from traffic lights and status panels. They may be useful in our product too, but a particular color is not a language by itself. People learn what a color means in a particular context. Some people cannot distinguish certain colors well, and lighting or a screen can alter the way those colors appear. An indicator that relies on color alone asks the person to solve a problem the product should have solved.

Imagine three small squares in red, green and amber. If you remove the colors from the drawing, you might see three similar grey squares. If the squares instead contain different shapes and the words pause, move and check, the differences remain. We can still choose a pleasing color palette, but the message no longer disappears when someone cannot recognize the hue. The Web Content Accessibility Guidelines explain this principle for websites. We are borrowing a useful design method for a physical prototype, not claiming the prototype satisfies a web accessibility standard.

Contrast is a related but different idea. It is the visible difference between an object and its background. A pale yellow label on a white surface can be hard to read even if a person recognizes yellow perfectly. Dark text on a light background generally makes the words easier to distinguish. The web guidelines describe measurable luminance contrast for text; a physical label also depends on material, illumination, reflections, viewing distance and the display itself. A contrast check on a computer image is useful when choosing a design, but it does not measure how the real product looks in daylight. We will examine the physical enclosure and viewing angle in the next lesson.

A shape can help reinforce meaning. For instance, a pause icon has two upright marks, while a question mark suggests that something needs checking. But icons also depend on familiarity. A custom abstract pattern that looks attractive to the designer may mean nothing to a new user. I would choose words first and let the shape support them. A short label may be enough in a desk device where the person has access to the thing it describes. The more unfamiliar the task or the greater the consequences of misunderstanding, the more important it becomes to check what the person actually interprets rather than assume that the icon is obvious.

## Choose the output technology according to the job

We already have an LED, which is a light-emitting diode. A simple LED output tells us whether the diode is illuminated, but it is not very expressive. An RGB LED combines red, green and blue light sources. It can create different colors, and by changing the intensity of those channels, it can support an animation or a softer light. The controller still needs an appropriate electrical connection, a current limit or driver, and a supply that matches the part. More colors do not automatically mean more useful information.

A small display can communicate more detail. An OLED display makes light at its pixels and can create clear symbols and text. A liquid crystal display controls the light passing through or reflected by its liquid crystal layer; many modules include a backlight. An electronic paper display reflects light and can retain an image without continuous power. That is an attractive property for a desk product that needs to show a message for a long time without glowing all day. Each technology has different power, refresh, visibility and interface requirements, so the exact module documentation matters more than the name on the box.

Before choosing any of them, I would write down how frequently the message needs to change, whether it has to be readable when the room is bright or dark, and what it should look like when the device loses power. For a small reminder that changes only every few minutes, electronic paper may be a reasonable candidate. For a quickly changing measurement, a more responsive display may be better. A light can attract attention without showing everything, and a small text display can explain what attracted our attention. Sometimes a printed label beside an existing LED is enough. We are not obliged to buy a screen just because we can.

Let us connect that choice with a device like a kinetic desk sculpture that changes its appearance in response to an application. The movement or light could attract the person's attention. A message could explain whether the application has a new observation, is still collecting evidence, or has not received anything recently. A brief light is different from a detailed message, and neither one establishes a medical or safety judgment about the person. If we want the sculpture to be pleasant rather than distracting, we should ask whether the information is useful at that moment, not how many signals we can produce. This is why a simple display design can be a better engineering choice than a busy sequence of colors and effects.

## A cue also needs current evidence

There is an important difference between the state inside the controller and the state visible on a display. Imagine we have chosen a small screen for our tabletop guide, and the application sends “Bay clear” to it. A few seconds later the sensor becomes unavailable. The controller may correctly know that the previous reading is too old. But if the screen is disconnected from the controller or its update code stops, it can still be showing the old message. The screen now has a clear label with the wrong meaning.

Electronic paper makes this problem particularly easy to understand. According to E Ink's description of bistability, the image can remain visible even after power is removed. That is excellent when the image is a book page or a static notice. It creates a separate design constraint when the image describes a condition that can change. You cannot assume that the display will become blank when the power goes away. Nor can software promise to replace the image with a warning after the display and its controller have lost power.

For a live status screen whose rendering application is still running, I would make that application check the age of the last accepted observation independently of new messages. When the deadline passes, the screen shows that the result cannot be confirmed. A message saying the connection is still running is helpful, but a heartbeat from the controller does not mean that the sensor has made a new measurement. The original capture time must remain part of the message, or the system must establish an equivalent freshness contract. The screen must not keep extending the life of the same observation every time it receives a duplicate.

A passive or persistent screen needs a different message. Rather than leave the instruction “Move the box” visible indefinitely, it can show “Last observation: bay clear” together with the observation time and a permanent instruction to check the bay before acting. A timestamp only helps if the viewer has a trustworthy way to interpret it. A small number of milliseconds since boot is useful for developers, but it is not a meaningful time of day for somebody walking past the device. On a real persistent indicator, choose a readable time with a known clock basis, and if a reliable time is unavailable, say that the age cannot be confirmed. The important distinction is whether the screen claims to show a current decision or records a past observation. Use a persistent historical message only when that is appropriate for the product.

What about placing a separate powered light next to an electronic paper display? A light can indicate that the controller is active while the paper display still shows useful historical information. But a light that is on is not by itself proof that a sensor is working, or that the visible display was just updated. A light that is off may be a signal of lost power, a broken LED or a deliberate change. We have to agree what the light establishes, and we should never make it the only evidence for a claim that has serious consequences. For the simple guide, the fallback is to inspect the box directly rather than infer the state from a frozen image.


<figure>
<img src="/assets/img/from-electronics-to-product/lesson-06-live-versus-history.svg" width="960" height="520" loading="lazy" decoding="async" alt="A live screen changes a clear cue to no reading when the observation expires. A persistent electronic paper screen can keep its last observation after power loss; both historical messages explicitly ask the viewer to check the bay.">
<figcaption>Current instructions require current evidence and a running renderer. A persistent historical label must make its limitations visible even if the image never changes.</figcaption>
</figure>

## Keep the message logic separate from the screen driver

This leads to a useful technical pattern. Put the measurement, state and message logic in different parts of the program. The state rule accepts an observation and returns a confirmed condition or uncertainty. A cue function turns that condition and its freshness into a message and a proposed action. A display adapter draws the message on the selected hardware. The adapter deals with fonts, screen coordinates and the module's communication protocol. It does not independently decide that a missing measurement means clear.

A common way to connect a small display to a microcontroller is through a supported communication interface, such as I2C or SPI. The exact module determines the pins, voltage, addressing, power and software library. I would first check the message mapping by printing it in Arduino's Serial Monitor, which is a tool on the computer for viewing messages from the connected board. It lets you inspect the text without adding another display or changing your existing wiring. When the message mapping is established, a compatible display can replace the printout. Reuse the same state and freshness rules. There is no reason for the display driver to know the sensor's distance thresholds.

If the status is sent to a separate application, include the accepted observation identity, the original capture time or a defined age reference, the condition and whether confirmation is still pending. The receiver can then render its own unknown indication when the data expires, if the receiver remains healthy. In the exercise we assume one known clock and session; two different devices need an actual agreement about time and session identity. Checking that the message has the right format is not proof of origin, nor does it verify that the physical screen drew the requested pixels. Those are additional boundaries that matter if the product is expected to operate independently.

## Test understanding, not just rendering

Now imagine that we have made the three paper cards and want to find out which one works better. It is easy to show the intended design to a colleague, explain all the labels, and ask whether they like it. The answer may tell us whether the presentation looks attractive, but it does not tell us whether the person could understand the cue without help.

Instead, pick the situation and the expected action before showing the card. Ask “What would you do next?” rather than “Does this mean pause?” In one version, show the dark LED at a single instant. In another, show the label for the same condition. Keep the words, viewing time and actual task constant across comparable cases, apart from the feature we are comparing. If somebody answers incorrectly, record the answer; do not immediately teach them the expected response and then count their second answer as an independent success. With multiple people, vary the order of the two designs so the first design does not teach everyone how to read the second. With only yourself, you can explore ambiguity and check the logic, but you cannot claim to have measured other people's understanding.

Look for the most important error, not just the total number of correct answers. In this tabletop case, mistaking “No reading” for “Bay clear” means someone acts on information the guide does not have. Mistaking “Bay clear” for “Check the bay” might cost a little extra attention. Both are design failures, but they have different consequences. In a real product, those consequences should inform what results are acceptable before the test begins. A small paper study is a way to discover problems, not a certification or a promise of how every person will behave.

We can make good progress before connecting a new part. Write the actions, check whether the visual distinctions survive without color, replay old and missing observations, and try the paper messages under realistic conditions. If the device is merely trying to attract attention, an LED may be all we need. If the person needs to make a decision, give them a message that describes what is known and what to do. If the message can become old, make the distinction between current information and history explicit. The three questions I keep in mind are simple: What does the person see, what does it mean, and what should they do?

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-06-cue-cards.svg" width="480" height="300" loading="lazy" decoding="async" alt="Three cue cards: a close box means pause; a fresh clear reading means move the box; no usable reading means check the bay yourself.">
  <figcaption>Read the state and the action together. None of these cards needs color to tell you what to do.</figcaption>
</figure>

## After listening: compare two cues on the same cases

You need paper and a pen. No new board, screen or parts are required. Make three cards with the labels above. For the light-only version, use two paper marks: a filled circle for lit and an empty circle for dark.

1. Pick three cases: the box is near during the dark part of the pulse; the bay is clear with a fresh reading; the report has expired. In the light-only version, all three have a dark circle.
2. If someone is available, show one case at a time for one second and ask, “What would you do next?” Don't explain the legend before the first attempt. Write down what they say. Then repeat with the labeled cards in a different order. If you're working alone, do the same comparison on paper and treat it as a design check, not feedback from another person.
3. Run a negative case. Show “BAY CLEAR” and then reveal that it is an old message. The expected action changes to “CHECK THE BAY.” If your design still looks confidently clear, revise how it shows freshness before you adjust its colors.
4. Recheck with a black-and-white photo or a grayscale drawing. Look for a clear action in each card without its color. If words are hard to read at the normal viewing distance, fix placement and size before adding detail.

**Expected design comparison:** one dark frame is compatible with all three cases. The three labeled cards give different actions. This does not predict how quickly a person will read them or prove the words will work in bright light. The observation above is the next check for that.

### Prototype the cue without changing the wiring

Feed the state from Lesson 04 and the freshness decision from Lesson 05 into a separate cue function. To try it on your computer, save this as `cue.py` and run `python3 cue.py`. The function takes a state and a flag that says whether the current report can still be used. The flag is a practice input here; the real firmware would compare against its last report time.

~~~python
def cue(state, fresh):
    if not fresh or state not in ("clear", "present"):
        return "NO READING", "CHECK THE BAY"
    if state == "present":
        return "BOX NEAR", "PAUSE"
    return "BAY CLEAR", "MOVE THE BOX"


assert cue("present", True) == ("BOX NEAR", "PAUSE")
assert cue("clear", True) == ("BAY CLEAR", "MOVE THE BOX")
assert cue("unknown", True) == ("NO READING", "CHECK THE BAY")
assert cue("clear", False) == ("NO READING", "CHECK THE BAY")
assert cue("present", False) == ("NO READING", "CHECK THE BAY")
assert cue("unexpected", True) == ("NO READING", "CHECK THE BAY")
assert len({cue(s, True)[1] for s in ("present", "clear", "unknown")}) == 3

print("7 cue checks passed")
~~~

On the existing board, you could keep the LED as an attention cue and print the two words or phrases in the Serial Monitor first. Print when the text changes, not for every loop pass. That is enough to check the state-to-message mapping without adding a display. A separate interface would still need its own way to stop showing stale information if the connection drops.


### Check the message at the receiver, not only at the sensor

Save the following block as `cue_view.py` and run `python3 cue_view.py`. It contains a pure decision function for a running live renderer and a separate function for a persistent historical label. The numbers are illustrative, as in Lesson 05. No electrical connections, display, network or participant are used. The input has already been admitted by the state and freshness layer; this exercise does not implement transport ordering, authentication, real clock synchronization or display drivers. It assumes one known session and a shared monotonic time reference. The historical time string is supplied separately from a trusted, readable clock source in a real design; an empty string explicitly leaves the age unconfirmed. The example does not authenticate that string or prove that a historical record is correct.

~~~python
from dataclasses import dataclass

MAX_AGE_MS = 350  # tabletop example, not a hardware requirement


@dataclass(frozen=True)
class Observation:
    session: str
    captured_ms: int
    state: str
    pending: bool = False
    display_time: str = ""  # supplied readable time, not computed from millis


@dataclass(frozen=True)
class Cue:
    heading: str
    action: str
    symbol: str


UNKNOWN = Cue("NO READING", "CHECK THE BAY", "?")
CHECKING = Cue("CHECKING", "CHECK THE BAY", "?")
NEAR = Cue("BOX NEAR", "PAUSE", "II")
CLEAR = Cue("BAY CLEAR", "MOVE THE BOX", "→")


def live_cue(now_ms, observation, session, link_ok):
    """A running renderer, single established session and monotonic clock."""
    if not link_ok or observation is None or observation.session != session:
        return UNKNOWN
    age = now_ms - observation.captured_ms
    if not 0 <= age < MAX_AGE_MS:
        return UNKNOWN
    if observation.state not in ("clear", "present"):
        return UNKNOWN
    if observation.pending:
        return CHECKING
    return NEAR if observation.state == "present" else CLEAR


def history_cue(observation):
    """A persistent message is history even when the screen just updated."""
    if observation is None or observation.pending or observation.state not in (
        "clear", "present"
    ):
        return Cue("NO CONFIRMED OBSERVATION", "CHECK THE BAY", "?")
    label = "BOX NEAR" if observation.state == "present" else "BAY CLEAR"
    time_label = observation.display_time or "AGE NOT CONFIRMED"
    return Cue(f"LAST: {label}; {time_label}", "CHECK THE BAY", "◷")


def colorless(cue):
    # This is an information comparison, not a visual perception test.
    return (cue.heading, cue.action, cue.symbol)


def obs(state, captured=0, pending=False, session="A", time=""):
    return Observation(session, captured, state, pending, time)


def expect(now, o, expected, *, link=True, session="A"):
    assert live_cue(now, o, session, link) == expected


if __name__ == "__main__":
    expect(0, None, UNKNOWN)
    expect(0, obs("clear"), CLEAR)
    expect(0, obs("present"), NEAR)
    expect(0, obs("unknown"), UNKNOWN)
    expect(0, obs("unexpected"), UNKNOWN)
    expect(0, obs("clear", pending=True), CHECKING)
    expect(0, obs("present", pending=True), CHECKING)
    expect(0, obs("unknown", pending=True), UNKNOWN)
    expect(0, obs("clear", captured=1), UNKNOWN)
    expect(0, obs("clear", session="B"), UNKNOWN)
    expect(0, obs("clear"), UNKNOWN, link=False)
    expect(0, obs("present"), UNKNOWN, link=False)
    expect(349, obs("clear"), CLEAR)
    expect(350, obs("clear"), UNKNOWN)
    expect(351, obs("present"), UNKNOWN)
    expect(350, obs("clear", captured=350), CLEAR)
    expect(350, obs("clear", captured=1), CLEAR)
    # A running view expires even without a callback or new status.
    same = obs("clear")
    expect(100, same, CLEAR)
    expect(350, same, UNKNOWN)
    expect(500, same, UNKNOWN)
    # A healthy connection alone cannot extend an old observation.
    expect(500, same, UNKNOWN, link=True)
    expect(500, obs("present", captured=499), NEAR)
    expect(501, obs("present", captured=499), UNKNOWN, link=False)
    expect(502, obs("present", captured=499), UNKNOWN, session="B")
    assert len({colorless(x) for x in (NEAR, CLEAR, UNKNOWN)}) == 3
    assert len({x.action for x in (NEAR, CLEAR, UNKNOWN)}) == 3
    assert CHECKING.action == UNKNOWN.action
    assert CHECKING.heading != UNKNOWN.heading
    # Every historical label tells the reader to inspect, not to move.
    cases = [None, obs("clear"), obs("present"), obs("unknown"),
             obs("clear", pending=True), obs("present", pending=True),
             obs("unexpected"), obs("clear", time="12:05")]
    for case in cases:
        cue = history_cue(case)
        assert cue.action == "CHECK THE BAY"
        assert "LAST:" in cue.heading or "NO CONFIRMED" in cue.heading
    assert "12:05" in history_cue(cases[-1]).heading
    assert "AGE NOT CONFIRMED" in history_cue(obs("clear")).heading
    assert "BAY CLEAR" in history_cue(obs("clear")).heading
    assert "BOX NEAR" in history_cue(obs("present")).heading
    assert "NO CONFIRMED" in history_cue(obs("clear", pending=True)).heading
    print("49 illustrative cue checks passed; no display or participant tested.")
~~~

Expect 49 offline checks to pass. Compare fresh clear at 349 milliseconds with the same observation at 350, a healthy connection carrying an old observation, a pending near confirmation, and a renderer that belongs to a previous session. A persistent message never gives the live move instruction. The checks establish the intended mapping and timeout logic only. They cannot tell whether the screen or controller is running, its actual pixels are correct, the person can distinguish the icon, or the electronics are safe for a different use.

### Plan an observation without inventing results

Keep a blank record for each attempt: design version, actual scenario, viewing time, response in the person's own words, intended action, any help given, and whether the response mistook uncertain evidence for a clear state. Do not put predicted answers in an observed-results column. Include the dark part of the pulse, a pending observation, a disconnected view and a historical message retained on paper after simulated power loss. Use unpowered paper props only for this comparison; if you want to compare brightness or actual display behavior later, check the exact hardware documentation and test that separately.

For a first board prototype, see Arduino's [Serial Monitor guide](https://docs.arduino.cc/software/ide-v2/tutorials/ide-v2-serial-monitor). For the display choice, see [E Ink's description of bistability](https://www.eink.com/tech/detail/Benefits). The [W3C explanation of contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) applies to web content; use it as design guidance for the paper comparison, not evidence that a physical device meets a standard.


**Speak it through:** Someone sees an unlit LED and says the bay is clear. What else could be happening? How would you change the interface before you order another part?

<details>
<summary>Check your explanation</summary>
<p>A dark frame could be a gap in a pulse, a clear reading, missing input or loss of power. Keep the light for attention, and show the action with a current status. If the status cannot be confirmed, ask the person to check the bay.</p>
</details>

**Remember: attention is not an instruction.** A cue is useful when someone can tell what to do next.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the spoken lesson with action-based cues, redundant visual signals, live versus historical displays and a receiver-side expiry exercise. Added a visual and 49 offline checks; 12 faulty variants rejected. No physical or participant results claimed.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a one-glance comparison, grayscale cue cards and an offline test for stale and uncertain readings.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-06)
