---
layout: default
title: "From a Signal to a Business Event"
description: "Turn a tabletop parking guide’s confirmed reading into a traceable event. Replay a duplicate and a late arrival without counting the wrong box."
permalink: "/labs/from-electronics-to-product/from-a-signal-to-a-business-event/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review, offline event replay checked in Python and diagram inspected. No physical device, network or business system tested."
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

**Principle: record what the device observed; let the process decide what it means.** A sensor can give you useful evidence, but only the receiving process knows whether the observation belongs to the job it is doing now.

## The problem: one box can look like two arrivals

Bring back the [tabletop parking guide](/labs/from-electronics-to-product/from-readings-to-states/) from the earlier lessons. You slide a cardboard box up to a line. The guide sees two valid readings in a row and turns its light on. For the person moving the box, the light means “you have reached the mark.” It does not tell the guide who owns the box, what is inside it or whether the operator has finished a larger job.

Now give the guide one extra job. At a packing bench, an operator runs a short trial and wants to count *confirmed arrivals at the mark* for that round. The guide should report the move from clear to present once, not send another arrival every time the sensor samples the same box. After the box leaves and the guide confirms that the mark is clear again, a new arrival can be a new event. If the reading is unknown, the guide cannot confirm an arrival. The count is for the trial, not inventory or proof of shipment.

There are three pieces now. The **sensor** produces a distance reading. The **board** runs the rule that decides when a change in readings is stable enough to report. The **receiver**, which could start as a program on your laptop, takes that report and decides whether to count it. The light can still work locally when the receiver is offline. That matters because pressing the box to the mark should not depend on getting an answer from a computer across the room.

## Give the observation a name that survives a retry

An event is a small record that says something happened. Here it can say: the guide at bench one confirmed an arrival at ten o'clock during round seven. Give the event a **source**, which identifies the guide, and an **ID**, which identifies this particular observation from that source. Also record when it happened and which round was active when it happened. The round is context supplied by the operator at the start of the trial. The board must attach it before queuing the event; adding the current round at delivery would put old arrivals in the wrong count.

Imagine that the laptop receives the event and counts one box, but the acknowledgement is lost. An acknowledgement is simply the receiver saying it got the message. The sender can deliver the same event again. The repeat is another delivery, not a second arrival. If you give the event a fresh ID every time you send it, the receiver loses the easiest way to tell those apart. Keep the original ID and contents on a retry; make a fresh ID only for a fresh observation.

Now change one detail. The operator has started round eight when an event from round seven turns up. It has a different ID and the receiver has not seen it before. What should the receiver do? It should keep the event for review, not add it to round eight. This is not a duplicate: it is a real, late observation about the other round. Setting the wall clock correctly helps someone understand what happened. It still does not replace the round ID, especially if the guide has a poor clock or the network delivers several events out of order.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-10-event-replay.svg" width="480" height="350" loading="lazy" decoding="async" alt="A sensor reading becomes a confirmed transition on the board. The receiver counts the first event in round seven, ignores a retry of the same event and holds a different round-seven event received during round eight.">
  <figcaption>The board reports the observation. The receiver checks its identity and the active round before changing the count.</figcaption>
</figure>

## Start with paper, not a message broker

If the project only needs to show a local light, stop there. A useful device does not have to be connected. To test the count, write a few events on slips of paper. Let one person act as the guide, one move the slips and one keep the count. The person moving slips can lose an acknowledgement, deliver one twice or wait until the next round. You can learn about the design before choosing a network or buying another board.

If a network is useful later, decide where the event and the receipt survive a restart. A receiver that remembers IDs only in memory may count a retry again after a power loss. A sender that forgets a pending event may lose a genuine arrival. A design that needs a reliable count would store both the processing record and the count together, so a restart cannot leave one updated without the other. This is the boundary of the practice exercise: it checks decisions while the receiver keeps its memory. To test recovery later, restart after counting but before acknowledging, resend the original event, and check that the count stays the same.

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

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a parking-guide diagram and offline replay for the first arrival, retries, late events and ID conflicts.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-10) · [Next: Compare the rule before choosing AI](/labs/from-electronics-to-product/#lesson-11)
