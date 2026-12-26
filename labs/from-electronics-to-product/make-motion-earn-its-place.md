---
layout: default
title: "Make Motion Earn Its Place"
description: "Compare a fixed card with a moving pointer on a tabletop parking guide. Test whether motion adds useful information, and what the user sees if the pointer jams."
permalink: "/labs/from-electronics-to-product/make-motion-earn-its-place/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial review of actuator concepts against manufacturer documentation, diagram inspection and offline software-model checks. Paper exercise not physically performed; no hardware or participant result claimed."
search_intent: "how to decide whether a moving cue improves a product and test a jam with paper"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/shape-is-part-of-the-interface/
  - /labs/from-electronics-to-product/timing-without-freezing-the-device/
source_links:
  - title: "Timing Without Freezing the Device"
    url: https://dkharlanau.github.io/labs/from-electronics-to-product/timing-without-freezing-the-device/
  - title: "Arduino servo motors guide"
    url: https://docs.arduino.cc/learn/electronics/servo-motors/
  - title: "Oriental Motor stepper motor basics"
    url: https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-basics.html
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--make-motion-earn-its-place.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Shape Is Part of the Interface"
    url: "/labs/from-electronics-to-product/shape-is-part-of-the-interface/"
  - type: "related_topic"
    title: "Timing Without Freezing the Device"
    url: "/labs/from-electronics-to-product/timing-without-freezing-the-device/"
# ai-discovery-managed:end
---
# Make Motion Earn Its Place

**From Electronics to Product · Module 03 · Lesson 08**

**Principle: use movement to reveal a change that a static cue cannot show as clearly.** A mechanism should have a reason to move. It might show progress, direction, a changing relationship or something that a person could not easily notice in a number. But motion also introduces another question. If we ask a part to move and it does not move, what will the person believe? A good kinetic product makes both the purpose of the motion and the limits of its information clear.

Think about our tabletop parking guide. A distance sensor reports how close a cardboard box is to a marked position. The indicator displays a short message. When the box comes too close, the correct action in our exercise is to pause. We have already explored how to produce a reliable state from the readings, how to keep the software responsive and how to make the message clear. Now imagine replacing the simple indicator with a little pointer that turns toward a mark as the box approaches. We can see the distance closing without reading a changing number. That is an interesting idea. But before we choose a motor, let us ask whether the movement really helps.

## The problem: the guide says one thing and shows another

Suppose the box moves toward the stop mark on the desk. A fixed card says move slowly while there is room, and pause when the box reaches the stop mark. This gives us the actions we need at two points. A pointer moving across a scale can add something: we may see the remaining space changing between those points. If the person needs to judge how fast the gap is closing, the pointer may be useful. If the person only needs to know whether to pause, the static card or a label on a small display might already be sufficient.

There are actually two things we can vary in this experiment. One is the amount of information. A fixed card with only two states tells us less than a scale with several intervals. A fixed screen could also show a scale with several intervals, without physically moving anything. The other difference is how the information is presented: a moving object, a changing symbol, or a number on a screen. To decide whether physical motion adds value, compare alternatives that communicate the same information. Otherwise we may credit the motor with an improvement that really came from adding an intermediate value.

This is a tabletop teaching model with a paper box, not a parking aid for a real vehicle or any equipment that protects people. We will use an unpowered paper pointer and an offline example of its information logic. The numbers used below are illustrative, not measured motor response, distance accuracy or a safety limit. We will not connect or operate a motor in this exercise. The aim is to learn how to think about motion before deciding whether to use it.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-08-motion-comparison.svg" width="480" height="340" loading="lazy" decoding="async" alt="Three sketches compare a fixed PAUSE card, a pointer that reached PAUSE, and a jammed pointer still at MORE SPACE while the fixed instruction says to pause and check the bay.">
  <figcaption>The paper pointer can show progress between positions. If it sticks, it can show the wrong position. Keep the fallback independent of the moving part.</figcaption>
</figure>

## Motion does not have to begin with a motor

We can learn a surprising amount about a kinetic object without electricity. Imagine attaching a small paper arrow to a circle using a paper fastener that lets it turn. You can move the arrow by hand and see whether someone notices its direction. A second simple model has a paper tab that slides along a guide. It converts the same hand movement into a visible change along a straight path. Those two models do not need a controller, a sensor or a driver. They are ways to discover which physical language is most useful.

There are several ways in which mechanical parts can change a motion. A pivot constrains movement around an axis. A sliding guide keeps movement along a path. A lever transfers a force across a distance from its pivot. A linkage connects moving parts so the movement of one creates a defined movement in another. A cam has a shaped surface that creates a motion as it turns, and a gear transmits rotation and changes the relationship between speed and torque. These are concepts we can see and explore with harmless paper models. A mechanism can transform motion and change the force required, but it does not create energy.

Consider two ways to make a paper character nod. We can rotate its head directly around a pivot, or pull a paper tab attached to an arm below the face so that the arm rotates around that pivot. When the distance from the pivot changes, the amount of movement needed at the tab and the leverage change too. You may have a very small motion at one point and a larger visible motion at another. Where the pivot is placed can affect how the character moves even before we add a motor. This is why I would sketch or model the desired motion first. It is much easier to change a paper pivot location than to solve a poor mechanism by buying a stronger motor.

The same idea applies to a kinetic desk sculpture. If five lightweight shapes appear to bend in a coordinated way, the visible effect comes from the geometry of their connections and movement, not just the electronics inside the base. A graceful movement might depend on reducing friction, keeping parts aligned and choosing a shape that does not catch another part. A motor can add energy to the motion, but it cannot guarantee that a mechanism is smooth. It may instead make a jam worse. In this lesson, keep any moving study unpowered, made from loose paper, and stop at the geometry and what it communicates. Actual powered joints, loads and protection need a separate mechanical and electrical design review.

## What the motor actually does

When we decide that a product needs powered movement, the component that produces it is called an actuator. A motor is one example of an actuator. It converts electrical energy into mechanical rotation. To make that rotation useful, we need to understand what the output shaft does, which part is connected to it and how the movement reaches the thing the person can see.

A standard positional hobby servo is a convenient example. It normally contains a motor, gears, a position sensor and control electronics inside a small package. The control signal requests a shaft position. The internal controller compares its sensed position with that request and drives the motor accordingly. The gears trade speed for torque. Torque describes a turning effect about an axis, not an amount of electrical power. The external controller can often request an angle through a software library. But sending that request is not the same thing as measuring the external pointer's position. The servo may have its own position feedback, and still a loose arm or a slipping connection outside it may make the visible pointer wrong. A normal hobby servo command does not necessarily report an actual position back to the board.

A stepper motor provides another approach. It is designed to move in a series of increments in response to electrical control. A driver manages the current in its windings, and a controller requests steps. If an open-loop stepper system sends a hundred steps, the software knows what it requested. It does not automatically know that the shaft completed all those steps. A load, an obstruction or poor motion conditions can cause lost motion. An encoder may supply feedback about rotation, depending on where it is installed. A sensor placed on the motor shaft tells us about the shaft. A separate measurement of the pointer tells us whether the information-bearing part reached its intended location. This difference matters whenever the linkage can bend, slip or have play.

A simple continuous rotation motor is a third possibility. It can be useful where continuous rotational movement is the requirement, rather than a precise angle. To manage position, speed or direction in a specific application, we may need a driver, feedback and mechanical limits. It would be a mistake to choose any motor only by its size or its rated torque. Consider the precise load and movement, available power, heat, sound and how to observe the result. Arduino's servo guidance and the stepper motor manufacturer documentation linked below explain these foundations. They do not establish what motor is suitable for our particular sculpture. Actual power, protection and mechanical risks depend on the selected components and verified design.

## Separate the reading, the command and the result

Let us return to the paper pointer. We mark three possible locations along a scale: plenty of space, approaching the boundary, and pause. The distance sensor can provide an accepted reading, the controller can translate the reading into a target position, and the mechanism may or may not reach that position. These are three different facts. The system needs to keep them separate if the pointer is meant to communicate something about the current situation.

Imagine an order of events. At the beginning of our exercise, the box is far away. The pointer shows plenty of space. A new accepted reading tells us that the box has reached the pause boundary. The controller requests the pause position. A folded edge catches the paper pointer halfway along the scale. The request is correct, and the reading is correct, but the visible output is wrong. If the software reports that the pointer is at pause just because it sent the correct command, the log becomes misleading as well.

For an actual mechanism, the firmware can record a requested position and the time when it was requested. It can then compare that with an appropriate observation of the physical result. An end switch can indicate that a particular endpoint was reached when the switch state is observed, under the assumptions of the design. It does not tell us the position at every intermediate point. An encoder can measure angular or linear displacement, but the chosen reference and the sensor's relationship to the visible part matter. If we do not have feedback, say that the position is requested or estimated, rather than verified. The words matter because they tell the user or the engineer which evidence actually exists.

The physical observation also needs to correspond to the current request. Suppose the pointer was at pause earlier, and the application has saved that observation. Then we ask it to move away and back to pause again. An old observation at pause is not evidence that the new movement reached pause, even though the number is identical. We need a new observation made after the current request, with an appropriate reference to the current target or movement attempt. Similarly, if the mechanism was observed at a point but no longer provides evidence, we may no longer know that it remains there. Freshness and command identity are two separate conditions. In the [timing lesson](/labs/from-electronics-to-product/timing-without-freezing-the-device/) we used freshness for the distance input; here we apply it to the information-bearing output.

A real observation may have uncertainty, and a request may take time to complete. There is a useful distinction between a part that is moving toward its target and a part whose expected movement time has expired. While it is in transition we should not pretend that it has arrived. After the deadline, if no acceptable observation confirms the target, report that the result is not confirmed. That does not prove why it failed. The input could be missing, a sensor could be wrong, the part could be blocked or the command could have been lost. Once the expected motion has failed, we should not simply keep increasing force or sending repeated commands to a real mechanism. Any physical recovery policy needs an explicit assessment of the fault and the safety of the next action.

In this exercise we use a small tolerance around the requested position. Tolerance is the allowed difference between the target and the observed value for the purpose of this comparison. It is not the same as the resolution or accuracy of a position sensor. If a pointer is supposed to show one of three bands, it may not need to stop at exactly one angle. But the uncertainty must be small enough that the pointer cannot accidentally show the neighboring band while we describe it as correct. The paper exercise below assumes simple positions measured in arbitrary scale units, no actual timebase or physical movement, and an observation that has already been associated with the relevant request. The calculations cannot establish motor capability, electrical safety or physical position.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-08-command-observation.svg" width="960" height="520" loading="lazy" decoding="async" alt="An accepted pause reading requests mark 80, an observed pointer remains at mark 50, and a separate pause cue stays visible. A permanent instruction says to pause and check the bay if there is no current cue.">
  <figcaption>The paper example separates the reading, the desired movement and its observed result. The active cue is separate from the pointer; the permanent instruction remains readable if the cue disappears.</figcaption>
</figure>

## Keep essential information independent of motion

If the main reason we built the guide is to help someone decide what to do next, I would not make that decision depend on the physical pointer reaching its target. The current validated distance state should determine the action cue. The moving pointer can add information when its position is confirmed. If the distance evidence is missing, the status should say to check the bay. If the pointer fails, we may still have a usable distance observation and a separate status message, but we must not describe the pointer as current.

Here is a simple way to think about the relationship. The sensor reports a fact; the state rule works out the condition; the display presents the action; the mechanical part presents additional information when we can observe its result. The mechanism and the display do not independently invent the state. If the pointer is blocked halfway and the state is pause, a distinct active message can still say pause. If the active message itself disappears, the last pointer position is not permission to continue. For a harmless paper model we can put a permanent label next to it asking the person to pause and inspect the bay if there is no current cue. This is a proposed fallback for the desk exercise, not a protective control for a powered machine.

When comparing designs, we should also think about attention and time. A pointer that moves rapidly all day may become distracting even if it is accurate. A motion that happens only when the state changes could be more meaningful. A silent static display might work better for a desk notification that changes infrequently. If the desired effect is kinetic art, movement itself can be the artistic value, and that is a legitimate design goal. But if a movement also represents a measured state, we need to make that second meaning honest. A beautiful gesture should not become an accidental statement about the condition of the system.

## Learn with the smallest comparison

I would make the paper versions before selecting any new electronics. Put the same marks on two designs. One uses a fixed scale with labeled positions; the other uses a paper arrow that changes position. Try the same scenario, at the same distance, with the same labels. Ask whether the moving version makes a useful change easier to recognize. A person who does not know the design may be able to explain what they see; if not, that is evidence that we need to revise the cue. If we only try the model ourselves, we can identify ambiguity and mechanical geometry but cannot claim someone else understood it.

Next, hold the paper arrow at the old mark while the state changes. The correct expected behavior is not to pretend that the pointer arrived. Check the independent cue and the fallback wording. Cover the active cue separately to represent a lost display. Those are two different failures: the movement does not agree with the current state, and the person no longer has an active status to read. Keep both cases in the test record.

If the static design provides the same useful information, stop there unless the motion is intentionally part of the experience. If the paper pointer adds something worth keeping, we can take the geometry and feedback requirements to the next design stage. The useful lesson is not that every device should have a servo or a stepper motor. It is that every requested movement has a purpose and an observable result, and that those two things should remain separate in the architecture.

Remember three verbs: ask, observe, fall back. Ask the mechanism to do something for a reason. Observe what the visible part actually did, rather than assuming that the command became movement. And provide an appropriate next action if you no longer know what happened. That principle is useful long before we build the first powered prototype.

## After listening: compare a card and a tab

The constraint for this test is simple: the two versions must fit on the same patch of desk and be visible from the same spot. You need paper or spare cardboard, a pencil and a small box. Nothing is powered. Use a folded piece of paper to make a loose guide for the tab, or slide it by hand along a pencil line. Keep your hands clear of any real mechanisms; this test uses paper only.

1. **Set two marks.** Put the box at a start mark and then at a stop mark. Pick the point where you'd look at the tabletop guide. Write “MORE SPACE” and “PAUSE” in the same size for both designs.
2. **Try the fixed cue first.** Show “MORE SPACE” at the first mark and swap it for “PAUSE” at the second. Halfway through, what can't you tell from the card? If there is no missing information that affects your next move, the card may be enough.
3. **Try the tab.** Slide a paper arrow toward “PAUSE” as the box moves. Keep the labels and viewing point unchanged. Can you see the gap closing without leaning over the desk? Check whether your hand hides the arrow, or whether the tab needs space that the case does not have. If you hear rubbing or feel resistance, note where it happens rather than assuming it will disappear with a motor.
4. **Make it stop halfway.** Hold the tab while moving the box to the stop mark. On paper, write both the requested position and the observed position. Cover the active cue for a separate test to represent power loss. In both cases, check whether the permanent fallback is readable and tells you what to do.
5. **Decide what to keep.** Pick movement only if you can name what it communicates better and show what the person does when it fails. If the advantage is mainly that it looks more interesting, keep the simpler design.

**Worked example:** the card makes “PAUSE” clear, but you cannot see whether the gap is getting smaller. A scale with a moving pointer makes that change easy to follow. Then the pointer sticks in the middle as the box reaches the stop mark. If “PAUSE” is still visible on a separate cue, use it. If all current cues disappear, don't treat the pointer's last position as permission to move.

**Speak it through:** An engineer says the guide sent the right command, so the pointer must be right. Explain what you'd need to see to verify the position, and what the user should do if the device goes dark.

<details>
<summary>Check your explanation</summary>
<p>A command tells us where the pointer should go. Look at the real pointer, or get feedback about where it is. A switch at one end proves only that end position when it is observed. If current cues disappear, pause and check the bay rather than trusting where the pointer was last seen.</p>
</details>

**Remember: ask, observe, fall back.** Ask the part to move, observe what actually happened, and give the person a clear next step when you no longer know.

### Check the information path before adding a motor

Save the example as `motion_checks.py` and run `python3 motion_checks.py`. No hardware or packages are required. The three target marks, two-unit tolerance and deadlines are invented inputs for a paper-scale comparison, not measured geometry, real movement time or safe operating limits. One session and one illustrative monotonic clock identify each reading, command and observation. We require strictly later observation ticks to rule out evidence already captured before the request. In this exercise an observation taken after the deadline is not accepted as timely confirmation; an observation taken at the deadline can qualify. Confirmation also expires with the observation. The active action cue can remain valid independently of the pointer, but the static fallback says to check the bay if the cue disappears. The example does not inspect a real mechanism or implement movement control.

~~~python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Reading:
    session: str
    id: int
    captured: int
    state: str


@dataclass(frozen=True)
class Command:
    session: str
    id: int
    reading_id: int
    requested: int
    target: int


@dataclass(frozen=True)
class Observation:
    session: str
    command_id: int
    captured: int
    position: int


TARGET = {"more space": 20, "approaching": 50, "pause": 80}
READING_AGE = 20
POSITION_AGE = 6
DEADLINE = 8
TOLERANCE = 2


def assess(now, session, reading, command, observation, cue_available=True):
    # One clock and one session; times are illustrative integer ticks.
    accepted = (reading is not None and reading.session == session
                and 0 <= now - reading.captured <= READING_AGE
                and reading.state in TARGET)
    if not accepted:
        return "check bay", "unconfirmed"
    cue = reading.state if cue_available else "check bay"
    valid_command = (command is not None and command.session == session
                     and command.reading_id == reading.id
                     and reading.captured <= command.requested <= now
                     and command.target == TARGET[reading.state])
    if not valid_command or not cue_available:
        return cue, "unconfirmed"
    confirmed = (observation is not None and observation.session == session
                 and observation.command_id == command.id
                 and command.requested < observation.captured <= now
                 and observation.captured <= command.requested + DEADLINE
                 and 0 <= now - observation.captured <= POSITION_AGE
                 and abs(observation.position-command.target) <= TOLERANCE)
    if confirmed:
        return cue, "confirmed"
    if now < command.requested + DEADLINE:
        return cue, "in transition"
    return cue, "unconfirmed"


def run_checks(fn=assess):
    r = Reading("demo", 42, 10, "pause")
    c = Command("demo", 7, 42, 12, 80)
    o = Observation("demo", 7, 17, 80)
    cases = [
        ("confirmed", 17, r, c, o, True, ("pause", "confirmed")),
        ("accepted tolerance", 17, r, c, replace(o, position=82), True, ("pause", "confirmed")),
        ("outside tolerance", 20, r, c, replace(o, position=83), True, ("pause", "unconfirmed")),
        ("stuck halfway", 20, r, c, replace(o, position=50), True, ("pause", "unconfirmed")),
        ("still moving", 16, r, c, None, True, ("pause", "in transition")),
        ("missing at deadline", 20, r, c, None, True, ("pause", "unconfirmed")),
        ("old request ID", 20, r, c, replace(o, command_id=6), True, ("pause", "unconfirmed")),
        ("prior session", 20, r, c, replace(o, session="old"), True, ("pause", "unconfirmed")),
        ("before request but fresh", 16, r, c, replace(o, captured=11), True, ("pause", "in transition")),
        ("same tick as request", 17, r, c, replace(o, captured=12), True, ("pause", "in transition")),
        ("future position", 20, r, c, replace(o, captured=21), True, ("pause", "unconfirmed")),
        ("confirmed at deadline", 20, r, c, replace(o, captured=20), True, ("pause", "confirmed")),
        ("late capture", 21, r, c, replace(o, captured=21), True, ("pause", "unconfirmed")),
        ("freshness boundary", 23, r, c, o, True, ("pause", "confirmed")),
        ("expired feedback", 24, r, c, o, True, ("pause", "unconfirmed")),
        ("old reading", 31, r, c, o, True, ("check bay", "unconfirmed")),
        ("future reading", 9, r, c, o, True, ("check bay", "unconfirmed")),
        ("absent reading", 20, None, c, o, True, ("check bay", "unconfirmed")),
        ("old reading session", 20, replace(r, session="old"), c, o, True, ("check bay", "unconfirmed")),
        ("unknown state", 20, replace(r, state="unknown"), c, o, True, ("check bay", "unconfirmed")),
        ("no command", 20, r, None, o, True, ("pause", "unconfirmed")),
        ("wrong target", 20, r, replace(c, target=50), replace(o, position=50), True, ("pause", "unconfirmed")),
        ("wrong input ID", 20, r, replace(c, reading_id=41), o, True, ("pause", "unconfirmed")),
        ("command prior session", 20, r, replace(c, session="old"), o, True, ("pause", "unconfirmed")),
        ("command before input", 20, r, replace(c, requested=9), o, True, ("pause", "unconfirmed")),
        ("future command", 20, r, replace(c, requested=21), o, True, ("pause", "unconfirmed")),
        ("cue disappeared", 17, r, c, o, False, ("check bay", "unconfirmed")),
        ("independent more space", 17, replace(r, state="more space"), c, o, True, ("more space", "unconfirmed")),
        ("other current target", 17, replace(r, state="approaching"), replace(c, target=50), replace(o, position=50), True, ("approaching", "confirmed")),
    ]
    for name, now, reading, command, obs, available, want in cases:
        actual = fn(now, "demo", reading, command, obs, available)
        assert actual == want, (name, actual, want)
    return len(cases)


if __name__ == "__main__":
    print(f"{run_checks()} paper-model checks passed")
~~~

Expect 29 paper-model checks. Predict the result before running each: a pointer observed at mark 50, an old but matching mark 80, a missing observation at the deadline, and a lost cue. Eleven deliberately faulty versions of the function were rejected locally. Passing these checks establishes only the behavior of this comparison function. It does not establish mechanical suitability, electrical safety, running torque, motion accuracy, or how a person interprets the device.

For the underlying actuator concepts, read [Arduino's servo motor guide](https://docs.arduino.cc/learn/electronics/servo-motors/) and [Oriental Motor's stepper motor basics](https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-basics.html). The articles explain the technology; they do not validate this paper model or specify a motor for a physical prototype.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the spoken lesson with mechanism selection, actuator responsibilities, requested-versus-observed position, independent status and failure evidence. Added an annotated paper-scale sketch and 29 offline checks; 11 deliberate faults rejected. No powered prototype or participant result claimed.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a paper comparison for fixed and moving cues, with separate tests for a jam and loss of the active cue.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-08)
