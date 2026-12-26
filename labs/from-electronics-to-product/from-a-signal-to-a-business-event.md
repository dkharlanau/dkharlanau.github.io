---
layout: default
title: "From a Signal to a Business Event"
description: "Turn a tabletop parking guide’s confirmed reading into a traceable event. Replay a duplicate and a late arrival without counting the wrong box."
permalink: "/labs/from-electronics-to-product/from-a-signal-to-a-business-event/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and primary source review, original event replay and confirmed-state transition plus SQLite close/reopen and rollback exercises executed, both diagrams inspected. No physical device, network, device storage or business system tested."
search_intent: "how to turn a sensor reading into an event and handle duplicate and late messages"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
primary_topic: "physical-product-engineering"
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/from-readings-to-states/
  - /labs/from-electronics-to-product/timing-without-freezing-the-device/
source_links:
  - title: "CloudEvents v1.0.2 specification"
    url: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  - title: "Arduino — State Change Detection"
    url: https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/
  - title: "SQLite — Transaction Control"
    url: https://www.sqlite.org/lang_transaction.html
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--from-a-signal-to-a-business-event.json"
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
# From a Signal to a Business Event

**From Electronics to Product · Module 04 · Lesson 10**

**Principle: record what the device observed; let the process decide what it means.** A distance sensor can tell us something about the position of a box. It cannot tell us that a shipment is complete. Connecting a device to a computer does not give it any more knowledge of the business. The value of the connection is that we can carry useful evidence from one place to another without losing its meaning along the way.

## The problem: one box can look like two arrivals

Bring back the [tabletop parking guide](/labs/from-electronics-to-product/from-readings-to-states/) from the earlier lessons. There is a line on the workbench, a sensor facing a cardboard box and a small electronics board inside the guide. The board receives measurements from the sensor. When it confirms that the box is close enough to the line, it lights an LED. The person moving the box has a clear visual cue.

Let's put that same device at a packing bench for a short trial. An operator wants to count how many times a box reaches the mark during a round of work. The board might read the distance ten times while one box stands still. If we send a message for every close reading and increase the number on a laptop each time, the display says ten boxes have arrived. The sensor has done its job. We have simply asked the wrong question of the data.

A reading, or sample, is a measurement taken at a particular moment. A state is what the program currently believes about a condition. An event is a record of a change or occurrence. These distinctions are quite useful. The distance may change from fifteen centimetres to ten; the device may then confirm the state present. A confirmed change from clear to present produces one arrival event. Every further measurement of the same stationary box helps us maintain the state but does not create another arrival. A confirmed move back to clear prepares the guide to recognise the next arrival.

The rule must also tell us what happens at startup. A box could already be at the mark before the guide is switched on. If the first series of valid readings confirms that the box is close, it is reasonable to show present. It is not sufficient evidence that the box arrived while the trial was running. For this counting design, wait until the device has actually established clear and then sees a new confirmed present state. In programming this is a form of edge detection. The new event belongs to a transition, not merely to a level of the input.

A missing sensor reading introduces another difficulty. The blank space is not evidence that the mark became clear. The box could have remained still while the sensor missed the echo. If the guide treats unknown as clear, the first good reading after the failure may produce an extra arrival. I would disarm the arrival counter when confidence is lost and require a fresh confirmed clear before counting again. That choice may miss a real arrival which occurred during the gap. The device should report that the count may be incomplete, rather than produce a precise-looking but unjustified total. In a trial, someone can inspect or reconcile the missed observations.

The board is still responsible for the local light. The arrival counter on the laptop has a different purpose. We can allow the light to work without a network because the local indication depends on local observations, not on receiving a confirmation from the laptop. Someone who only needs the visual cue should not have to build the connected feature at all.

## Give the observation a name that survives a retry

Follow one confirmed transition through the application. The microcontroller has seen the clear state followed by present. At that moment it creates a small record. It names the source of the event, gives the observation a unique identity within that source, and records when the observation happened. The record also includes the round which the operator assigned to the device before the trial began.

The source tells us which guide reported the occurrence. The event ID tells us which particular occurrence it reported. We may eventually have two guides, one for each bench. Both could use the event number seventeen. Those are two observations, provided we can tell which source created them. A receiver uses the source and event ID together to recognise a particular event instead of comparing just the number. That is also the identity principle of CloudEvents, a specification for exchanging event descriptions between systems. It does not tell the receiver which events should count as completed business work. That part remains in our application.

Now consider what happens when the laptop is busy. The board puts the record in a small waiting list and tries to deliver it. The laptop receives it and increases the count, but the acknowledgement does not get back to the board. An acknowledgement is a message confirming receipt or acceptance according to an agreed contract. From the board's perspective, we do not know whether the laptop processed the record or never saw it. From the laptop's perspective, the arrival has already been recorded.

The board can send the same record again. That is not another event; it is another attempt to deliver the first event. A receiver that remembers the accepted identity can return the existing result without increasing the count. This property is called idempotency. We do not need to stop a network from repeating a message to achieve it. We need the repeated operation to have the same effect as the first successful operation.

A tempting solution is to generate a new identifier each time we send a message. It feels tidy to give every network call a different reference. But we would then have changed the identity of the observation when nothing moved on the desk. If a new reference is helpful for troubleshooting a connection, give the delivery attempt its own number. Preserve the original event identity and content throughout those attempts.

We also need to think about the small program on the board. A counter that begins at one whenever the board powers on will eventually reuse IDs. One possible scheme combines an identity for the device, a unique boot session, and a sequence that increases for every new event within that session. The uniqueness of the session must be established, not assumed. A previously created event retains its original identity when the board restarts. If it needs to send that event again, it must recover the same record, not regenerate it under the new boot identity.

Why not compare the whole message instead of having an ID? Two separate boxes could reach the same mark during the same clock second. The measurements could be identical. Equal content is not enough to prove an equal occurrence. Conversely, when the receiver gets the same source and ID with changed content, we have an identity conflict. This is a situation to hold for inspection, not to count another arrival or quietly replace the original record.

There is a different kind of relationship that matters just as much: the active round. Let the operator finish round seven and start round eight. An event from the earlier round arrives after the change. Its ID is new to the laptop, so it is not a duplicate. The event still describes a genuine observation from round seven. Adding it to round eight would be incorrect. Retain the original record and classify it as belonging to another round. The policy for whether to reopen a closed count is a separate decision.

What if the guide does not have a reliable wall clock? There is a difference between when the board made an observation and when the laptop received it. Receiving an old event now does not make the observation recent. A relative clock and an increasing sequence can help determine the order of events within a known running session, but a new clock at startup cannot provide the missing wall-clock time. Record the time quality that the device actually has, keep the receiver's arrival time separate and do not invent a precise timestamp. The round identifier gives an important piece of context which the clock alone cannot supply.

At the start of a new round, the operator must also ensure the mark is clear before collecting another arrival. A box carried over from the old trial is still the same physical condition. The round change itself is not movement, so resetting a state variable to clear would create false evidence. If we let an operator start a round while the guide is occupied, the firmware should wait for that confirmed clear state. The device needs to associate each pending event with the round at the moment it occurred, not attach the receiver's current round when it finally sends the message.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-10-event-replay.svg" width="480" height="350" loading="lazy" decoding="async" alt="A sensor reading becomes a confirmed transition on the board. The receiver counts the first event in round seven, ignores a retry of the same event and holds a different round-seven event received during round eight.">
  <figcaption>The board reports the observation. The receiver checks its identity and the active round before changing the count.</figcaption>
</figure>

## Start with paper, not a message broker

Before choosing Wi-Fi, a messaging protocol or a database, make the problem visible on the workbench. Put the local light on one side and a small notebook on the other. Give a person the job of writing event slips when the board would have reported a confirmed transition. Another person carries the slips to the notebook. The person keeping the count writes down the slips that were processed. Interrupt this simple arrangement. Lose the receipt, deliver a slip twice, or carry a slip from the last round after a new one has started. It becomes fairly obvious why the event record needs to preserve its original identity and context.

On an Arduino-style board, the transition detection can run in the main firmware loop, where the program already maintains the measurement state. The notification code needs to be separate from the state rule. The device might initially print one record to Serial Monitor at every accepted transition. A program on the laptop can read those lines. With a connection over Wi-Fi, the receiver can instead accept a message over a network. Neither version changes the definition of an arrival. We can start by testing the record and receiver with Python without learning a new wireless stack or touching the wiring.

There is a useful way of keeping the local program simple. Let the sensor-reading code create a record once, and let the sending code keep track of what still needs delivery. A queue is a collection of items waiting to be processed. For a small device, limit how many pending records can be stored and decide what happens when the limit is reached. We cannot promise that every event survives an unlimited network outage with finite memory. If the queue fills, make the count incomplete or in need of review, rather than dropping records and claiming a complete trial. For a device with nonvolatile storage, consider how often writes occur and what survives loss of power; flash storage and its reliability are specific to the board and design.

The interesting part of a connected product is the other side of that queue. A receiver that remembers accepted event IDs in its ordinary memory can forget them when it restarts. We may see one on the display, close the program and send the same event again. If the new program has no record of what it accepted before, it may add one again.

For a small laptop application, a SQLite database is a sensible place to begin. It stores data in a file and is available through Python's standard library. Rather than maintaining an independently updated counter and a separate list of processed events, we can store one row for every accepted or held identity and its original decision. The current count is the number of rows with the accepted decision for that round. Now we have one source of truth. It is not necessary to synchronise two separate copies of the count.

If the count eventually needs to be maintained separately for speed, both the receipt record and that count must be changed together. A database transaction lets us define a set of changes that succeed together or are rolled back together. The acknowledgement should come after a successful commit, not after simply receiving the message. If the connection breaks after the commit, the sender can try again and the receiver can find the existing result. If the transaction failed before committing, the sender can try again without being told a change has already happened.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-10-durable-receipt.svg" width="480" height="510" loading="lazy" decoding="async" alt="The device delivers event e17 for round seven, and the laptop stores a unique receipt before reporting count one. After an acknowledgement is lost and the laptop restarts, a retry of e17 finds the original receipt and leaves the count at one.">
  <figcaption>Store the receipt before acknowledging; a restart must not turn another delivery into another confirmed arrival.</figcaption>
</figure>

This is why I like the small parking guide as an engineering example. It is a physical system, but the boundary between a sensor event and a business process is already visible. At a warehouse station, reaching a mark might start an inspection. Finishing it could require an operator to confirm the condition of the box. A shipment could require yet another check in the enterprise system. A sensor should report the observation it actually made, and the responsible process should decide what the observation permits. A repeated delivery of an arrival event must never turn into a repeated inventory movement simply because the connection is working.

Start the prototype with the board you already have, the local state rule and a notebook or a program on your computer. Test the happy path, a repeated delivery, an arrival from the wrong round, and a device restarting while the box remains at the mark. If reliable counting even through a receiver restart is important, introduce the stored receipt and repeat the exercise. The next step is to test the actual network and persistence choices. That is a different task from demonstrating the decision in Python.

The three words to carry into the next lesson are **reading, record, decision**. When an event is created, ask which observation it represents. When a message is repeated, ask which identity it carries. When the receiver changes something, ask which process is allowed to make that decision. Keeping those questions separate is a useful foundation for connecting a small electronic product to a much larger system.

## After listening: replay one arrival, one retry and one late event

Use paper slips, or save the Python example as <code>event_replay.py</code> and run <code>python3 event_replay.py</code> with Python 3.10 or later. No board or account is needed.

1. Mark **Round 7** active. Deliver a slip from **bench-1**, ID **e17**, round **7**, observed at **10:00**. It is the first arrival. Count **one**.
2. Deliver the same slip again while round 7 is active. Keep a note that the receiver saw it twice, but leave the count at **one**.
3. Make round **8** active. Deliver a delayed slip from bench-1, ID **e18**, round **7**, observed at **10:01**. Keep it for review. The count for round 8 is still **zero**.
4. Now deliver bench-1, ID **e19**, round **8**, observed at **10:03**. This one belongs to the current round. Count **one** for round 8.
5. For the extra check, change the contents of an old slip without changing its source and ID. An ID reused for different contents is a conflict, not a normal repeat.

~~~python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Arrival:
    source: str
    event_id: str
    observed_at: str
    round_id: str


seen = {}
counts = {}
arrivals = []


def receive(event, active_round):
    key = (event.source, event.event_id)
    if key in seen:
        decision = "REPEAT" if seen[key] == event else "HOLD_ID_CONFLICT"
    else:
        seen[key] = event
        if event.round_id != active_round:
            decision = "HOLD_OTHER_ROUND"
        else:
            counts[active_round] = counts.get(active_round, 0) + 1
            decision = "COUNT"
    arrivals.append((event, active_round, decision))
    return decision


first = Arrival("bench-1", "e17", "10:00", "7")
late = Arrival("bench-1", "e18", "10:01", "7")
new = Arrival("bench-1", "e19", "10:03", "8")

assert receive(first, "7") == "COUNT"
assert receive(first, "7") == "REPEAT"
assert counts == {"7": 1}
assert receive(late, "8") == "HOLD_OTHER_ROUND"
assert counts.get("8", 0) == 0
assert receive(new, "8") == "COUNT"
assert receive(replace(first, observed_at="10:04"), "8") == "HOLD_ID_CONFLICT"
assert receive(replace(new, source="bench-2"), "8") == "COUNT"
assert counts == {"7": 1, "8": 2}
assert len(arrivals) == 6
print("10 checks passed; round 7: 1, round 8: 2.")
~~~

The sixth delivery is an extra comparison: when a second guide is also assigned to round 8, it may use the same event ID as the first guide. The source distinguishes them. With paper, use the first five steps to check the basic explanation before trying two guides.

The example is inspired by [CloudEvents v1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md), which defines event identity using the producer’s source and ID together. The Python record is not a CloudEvents message. For example, its short clock labels are for the exercise, not timestamps for transport. This code takes the guide’s round assignment as input and does not implement a network, measure delay or resolve held events.

**Speak it through:** You get three reports: one arrival for the current round, the same event again, and a different event from the previous round. What counts, and what do you keep for later?

<details>
<summary>Check your explanation</summary>
<p>Count only the first event. Record the repeat without increasing the count. Hold the new observation from the other round and keep where it came from, when it was observed and which round it named. A hold is not a failed reading.</p>
</details>

**Remember: reading, record, decision.** Keep them separate before you connect the guide to another system.

### Check the transition and the saved receipt

The first example assumes the receiver remembers processed IDs while it runs. This next exercise separates two more checks: whether the state transition produces a new event, and whether the laptop still remembers the decision after closing and reopening a database file. It uses Python's built-in `sqlite3` module (tested with Python 3.12). Save it as `receipt_check.py` and run `python3 receipt_check.py`. The temporary database is removed automatically; no hardware, network or external service is needed.

- Start with the box present, then give the code a confirmed clear followed by confirmed present. Only the latter transition should create an event. Repeated present states, a missing observation, a new round with the box still present and a restart with the box still present should not count a new arrival.
- Close the receiver database after committing the first event but before handing an acknowledgement back to the device. Reopen the database and deliver the same event, even with another round active. The original count and its recorded decision should survive.
- Before a new event can commit, raise an exception. Reopen the database again. Only a subsequent successful retry should increase the count. A new identity belonging to another round stays held; a reused identity with changed contents is returned as a conflict.

In this example the source and boot-session IDs are assigned in advance. The timestamps are illustrative labels and the active round is supplied to a single receiver. In a deployed design, authenticate the source, validate the record before storage, bind the round to its actual configuration, retain a durable sender queue where required and record conflict/review evidence. The code does not implement those network, device-storage or operator workflows, including persistence of the incomplete-count flag after missing observations. Its count is a count of accepted receipts, not proof that every physical arrival was captured. It uses explicit transactions and calculates the count from stored decisions, rather than maintaining a separate counter.

~~~python
"""Offline device transition and file-backed receiver exercise."""
from dataclasses import dataclass, replace
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory


@dataclass(frozen=True)
class Arrival:
    source: str
    event_id: str
    observed_at: str
    round_id: str


class Gate:
    def __init__(self, source, session):
        self.source, self.session = source, session
        self.round_id, self.armed, self.number = None, False, 0

    def observe(self, state, round_id, time):
        # The argument is a confirmed state, not a raw distance.
        if state not in ("clear", "present", "unknown"):
            raise ValueError("Unrecognised state")
        if self.round_id != round_id:
            self.round_id, self.armed = round_id, False
        if state == "clear":
            self.armed = True
        elif state == "unknown":
            self.armed = False
        elif self.armed:  # confirmed present after a confirmed clear
            self.armed = False
            self.number += 1
            return Arrival(self.source, f"{self.session}:{self.number}",
                           time, round_id)
        return None


def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS receipts (
        source TEXT, event_id TEXT, observed_at TEXT, round_id TEXT,
        decision TEXT, PRIMARY KEY (source, event_id))""")
    return db


def receive(db, event, active_round, interrupt=False):
    # This is the single receiver. Serialize the read and insertion.
    with db:
        db.execute("BEGIN IMMEDIATE")
        old = db.execute(
            "SELECT observed_at, round_id, decision FROM receipts "
            "WHERE source=? AND event_id=?",
            (event.source, event.event_id)).fetchone()
        if old is not None:
            if old[:2] != (event.observed_at, event.round_id):
                return ("HOLD_ID_CONFLICT", old[2])
            return ("REPEAT", old[2])
        decision = ("COUNT" if event.round_id == active_round
                    else "HOLD_OTHER_ROUND")
        db.execute("INSERT INTO receipts VALUES (?, ?, ?, ?, ?)",
                   (event.source, event.event_id,
                    event.observed_at, event.round_id, decision))
        if interrupt:
            raise RuntimeError("Simulated interruption before commit")
    # Only acknowledge a new decision after the transaction commits.
    return ("NEW", decision)


def count(db, round_id):
    return db.execute(
        "SELECT COUNT(*) FROM receipts WHERE round_id=? AND decision='COUNT'",
        (round_id,)).fetchone()[0]


def checks():
    g = Gate("bench-1", "session-a")  # unique session assigned for this demo
    assert g.observe("present", "7", "10:00") is None
    assert g.observe("clear", "7", "10:00") is None
    first = g.observe("present", "7", "10:01")
    assert first == Arrival("bench-1", "session-a:1", "10:01", "7")
    assert g.observe("present", "7", "10:01") is None
    assert g.observe("unknown", "7", "10:02") is None
    assert g.observe("present", "7", "10:02") is None
    assert g.observe("clear", "7", "10:02") is None
    late = g.observe("present", "7", "10:02")
    assert late.event_id == "session-a:2"
    assert g.observe("present", "8", "10:03") is None
    assert g.observe("clear", "8", "10:03") is None
    current = g.observe("present", "8", "10:04")
    assert current.round_id == "8"
    assert current.event_id == "session-a:3"
    restarted = Gate("bench-1", "session-b")
    assert restarted.observe("present", "8", "10:05") is None
    assert restarted.observe("clear", "8", "10:05") is None
    next_event = restarted.observe("present", "8", "10:06")
    assert next_event.event_id == "session-b:1"
    # Events retain immutable contents as long as the original is retained.
    assert first.round_id == "7" and first.observed_at == "10:01"

    with TemporaryDirectory() as folder:
        path = Path(folder) / "trial.sqlite"
        db = connect(path)
        assert receive(db, first, "7") == ("NEW", "COUNT")
        assert count(db, "7") == 1
        db.close()  # pretend the acknowledgement never arrived
        db = connect(path)
        assert receive(db, first, "8") == ("REPEAT", "COUNT")
        assert count(db, "7") == 1 and count(db, "8") == 0
        assert receive(db, late, "8") == ("NEW", "HOLD_OTHER_ROUND")
        assert receive(db, late, "7") == ("REPEAT", "HOLD_OTHER_ROUND")
        assert count(db, "7") == 1 and count(db, "8") == 0
        assert receive(db, replace(first, observed_at="10:09"), "8") == (
            "HOLD_ID_CONFLICT", "COUNT")
        try:
            receive(db, current, "8", interrupt=True)
        except RuntimeError:
            pass
        else:
            raise AssertionError("Interruption was not raised")
        db.close()
        db = connect(path)
        assert count(db, "8") == 0
        assert db.execute("SELECT COUNT(*) FROM receipts").fetchone()[0] == 2
        assert receive(db, current, "8") == ("NEW", "COUNT")
        assert receive(db, next_event, "8") == ("NEW", "COUNT")
        assert receive(db, replace(current, source="bench-2"), "8") == (
            "NEW", "COUNT")
        assert count(db, "8") == 3
        assert count(db, "7") == 1
        db.close()
        db = connect(path)
        assert receive(db, next_event, "8") == ("REPEAT", "COUNT")
        assert count(db, "8") == 3
        db.close()
    print("33 decision and persistence checks passed.")


if __name__ == "__main__":
    checks()
~~~

The expected output is `33 decision and persistence checks passed.` The first event counts once for round seven; the held event never contributes to either count. With the deliberately interrupted transaction, round eight remains at zero until the retry succeeds. The final three accepted round-eight receipts include the second guide, which has a distinct source.

For a failure rehearsal, change the unknown state so that it arms the counter, as if no reading meant clear. The next present observation should fail an assertion. Restore that rule. Then insert a database commit immediately before the simulated interruption: the test that expects zero committed round-eight receipts after reopening should fail. These experiments test the decision and database boundaries, not actual power failure or board reliability.

For the original sources, read [Arduino's edge detection example](https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/), which detects a button transition, and [SQLite's transaction documentation](https://www.sqlite.org/lang_transaction.html) and the [Python sqlite3 connection context manager](https://docs.python.org/3/library/sqlite3.html#how-to-use-the-connection-context-manager). The real sensor state is already derived by the earlier lessons. A database file is not a guarantee against storage damage or lost pending events on the device.

**Teach it back:** the box is still at the mark when the board restarts, and the laptop has already committed an event from before that restart. What can be counted now? Explain how a fresh observation differs from a retry.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the read-aloud explanation of state transitions, event identity, round boundaries and durable receipts; verified the original replay and added an offline SQLite reopen and rollback exercise.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a parking-guide diagram and offline replay for the first arrival, retries, late events and ID conflicts.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-10) · [Next: Compare the rule before choosing AI](/labs/from-electronics-to-product/#lesson-11)
