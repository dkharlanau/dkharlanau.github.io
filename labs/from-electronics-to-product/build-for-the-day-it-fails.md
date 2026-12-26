---
layout: default
title: "Build for the Day It Fails"
description: "Rehearse a power cut, a lost acknowledgement and a changed sensor on a tabletop guide. Learn what to check before cues and counting resume."
permalink: "/labs/from-electronics-to-product/build-for-the-day-it-fails/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-26
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and primary source review, original paper recovery checks and a temporary SQLite ledger replay, rollback and reopen exercise executed in Python; existing diagram inspected. No physical power cut, firmware, sensor, storage durability or network test."
search_intent: "how to design a beginner connected device for power loss restart and repair"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
primary_topic: "physical-product-engineering"
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/from-a-signal-to-a-business-event/
  - /labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/
source_links:
  - title: "NIST IR 8259A: IoT Device Cybersecurity Capability Core Baseline"
    url: https://csrc.nist.gov/pubs/ir/8259/a/final
  - title: "Espressif: Arduino ESP32 Preferences library"
    url: https://docs.espressif.com/projects/arduino-esp32/en/latest/api/preferences.html
  - title: "CloudEvents v1.0.2 specification"
    url: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  - title: "SQLite: Atomic Commit"
    url: https://www.sqlite.org/atomiccommit.html
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--build-for-the-day-it-fails.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From a Signal to a Business Event"
    url: "/labs/from-electronics-to-product/from-a-signal-to-a-business-event/"
  - type: "related_topic"
    title: "Compare the Rule Before Choosing AI"
    url: "/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/"
# ai-discovery-managed:end
---
# Build for the Day It Fails

**From Electronics to Product · Module 04 · Lesson 12**

**Principle: after a restart, resume only what you can verify.** The power light on a board tells us that it has power again. It does not tell us where a moving object stopped, what happened while the program was off, or whether a message reached another computer. Those are separate questions. A product that answers them separately can recover without silently changing the meaning of its work.

## The problem: a tray is still at the mark when power returns

Return to the [tabletop sorting guide](/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/) from the previous lesson. A small electronic board reads a sensor, checks that the correct tray reached a marked position and gives an operator a light cue. A computer receives an arrival event and records it in a running total. Nothing in this example moves the tray by itself. It is a low-voltage learning guide, and a person remains responsible for moving the objects.

There are six trays on the receiver's list. An operator brings a seventh tray to the mark. The guide confirms the observation and sends an event. The receiver saves it, so the total becomes seven. Just before the reply comes back, the guide loses power. The receiver has done its job, but the board has not learned that fact. When the board starts again, the seventh tray is still in front of the sensor.

What should happen next? If we simply run the same program from the beginning, it might start with a variable saying that the mark was empty. The sensor now reports an occupied mark. From the program's point of view, that looks like a new arrival. If it sends another event with a different identity, the receiver could count eight trays. The components are doing what the software tells them to do, and yet the result no longer represents the physical work.

The interesting part is that a good distance measurement does not repair this error. We could install a more accurate sensor, use a better camera or replace the board with a faster one. None of those changes would tell the board whether the receiver already saved the seventh arrival. Better observation helps with the current physical state. Recovery needs evidence about the past as well.

A useful first design decision is to show a checking state when the guide starts. The normal cue should not immediately return because the program has loaded. A neutral light, accompanied by a clear explanation on the receiver's screen, can tell the operator that the guide is checking its input and its event record. An unlit indicator by itself is ambiguous. It could mean that the mark is empty, that power is missing or that the output is unavailable. The interface must not ask the operator to guess between those meanings.

## What a board loses and what it can remember

A microcontroller is a small computer. It executes firmware, the program that controls the device. During execution, it keeps changing values in memory: the last sensor reading, the current state and the time when an object first appeared. Much of this working memory is RAM. Values in ordinary RAM do not survive the loss of power. Even when some memory can survive particular sleep or reset modes, that is not a reason to assume it survives every interruption.

The program itself is normally stored in non-volatile memory, which retains its contents without power. This explains why an Arduino-compatible board can run the same sketch when it is connected again. The fact that the program survived does not mean every variable inside the program survived. Loading the original program is like opening a blank copy of a work sheet. We still need a trustworthy record of the work that was already completed.

Suppose we use an ESP32 board. It has non-volatile storage that the Arduino programming environment can access through the [Preferences library](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/preferences.html). For a small device, that can be a useful place to store a pending event or an operating setting. It is not a reason to write every sensor sample into flash memory. Frequent writes bring different limits from those of RAM, and several independent saved values do not automatically become one recoverable record. Read the exact platform's documentation before choosing a storage format and test what happens if saving is interrupted.

I would separate the stored information into configuration and work in progress. Configuration answers questions about the device itself: which sensor is installed, where the reference position is and which settings should be used. Work in progress answers a different question: is there an arrival that we have recorded locally but have not yet confirmed with the receiver? Both need a known format and a way to detect missing or invalid values. A failed read of the pending record must not quietly turn into a fresh, empty list.

Consider the seventh tray again. Before sending its event, the sender needs a durable record containing its identity and relevant context, such as the device and the counting round. Durable means that the record is intended to remain available across restarts. Only after the write succeeds should the guide try to deliver the event. If saving fails, the guide should report that uncertainty instead of inventing a clean result. A local record is not a receipt from the other system.

## One arrival can produce several messages

Imagine an ordinary paper receipt at a collection point. The collector keeps a copy with a reference number. If the other person asks for the copy again, we do not sell the same item a second time. We provide the same receipt. It is the identity of the transaction, rather than the number of times a piece of paper travelled, that allows us to recognise a repeated delivery.

Events need the same distinction. In the [CloudEvents specification](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md), the source and event ID together identify an event. Repeating that event with its original identity allows a receiver to recognise the duplicate. The sender must not reset a simple counter at every boot and accidentally reuse identities for different arrivals. A practical system needs an identity strategy that remains valid over its life, including when a board is replaced.

At the receiver, I want to store the identity and the business effect together. In our example, one recorded arrival is one row in a ledger. A ledger is a record of what has been accepted. If we derive the total by counting those rows for a particular round, a repeated delivery can find the existing row and leave the total unchanged. This property is called idempotency. Submitting the same operation again does not produce another business effect.

There is an important detail here. Two messages can have the same event identity but disagree about the round or about the content of the event. That is not an ordinary retry in this guide. It suggests a damaged record, a programming error or a reused identity. Rather than silently accepting the newer information, the receiver can report a conflict and protect the existing record. We cannot know which arrival really happened merely by choosing the most recent message.

A small computer can use a database such as SQLite for this ledger. A database transaction groups changes into a unit that becomes committed together or is rolled back. If we instead saved an arrival ID in one file and increased a separate counter in another, a failure between those two writes could leave the files disagreeing. The [SQLite atomic commit documentation](https://www.sqlite.org/atomiccommit.html) explains how its transactions provide atomicity under stated storage assumptions. A test that closes and opens a database is useful, but it cannot prove that arbitrary hardware and storage will survive every loss of power.

The reply from the receiver should mean that the expected record is committed, not that a message merely reached a network connection. For the seventh tray, the guide can then remove the pending record only after confirming that the reply refers to the same event and round. If that reply is lost, keeping the event is the right outcome. Sending it again later may be inconvenient, but it does not need to increase the total again.

## Recover the physical state and the business state separately

There are now two lines of recovery. On one line we need a fresh, valid sensor reading from the current run of the program. On the other we need the stored outcome of the interrupted event. The guide should see a clear mark before it arms for another arrival. If the mark is occupied after restart, someone has to review that tray and restore the clear position. A fresh observation that something is present does not establish when it arrived.

For the business line, ask the receiver whether the original event exists in its record. If it does, and the content matches, close the pending item without counting another arrival. If it does not, and the original event is still available, resend that same event for the original round. The receiver must still be able to handle a repeated delivery, because an unanswered older request could arrive later. If the receiver is unreachable or the local record is no longer readable, hold the count for review.

The original recovery exercise distinguishes the two decisions. A local sensor can be ready to observe the next transition even when the previous count needs review. That does not give permission to begin another counted round. With a guide that can hold only one pending record, I would not accept a new counted arrival until the old one has been settled. Otherwise we could overwrite the only record that lets us recover it. A more advanced product might store several pending events in a bounded queue, but it would need an explicit rule for a full queue and a way to preserve the original round of each event.

When a person looks at the screen, that distinction should be visible. A message such as “Mark clear, checking previous arrival” is more helpful than a single green light that implies all work can continue. After both checks are finished, a freshly clear mark and a settled event record can support the next counted arrival. If the network is still down, the status must stay honest. There is no instruction to move a mechanism in this lesson, and this logic is not a safety control for motion.

What if the board loses power before it creates the event? We may not have a recoverable record of that arrival at all. A retry cannot restore information that was never saved. We need another trustworthy observation, perhaps a manual count or a separate upstream record. The right question is not how to make the software claim success. It is whether the operation can be reconciled with the physical evidence available to the people doing the work.

## Make a part replaceable without hiding what changed

Failure also comes from the physical product. Consider the distance sensor mounted inside the cardboard guide. Someone replaces it with a spare part of the same type. The connector fits and the program runs, but the new sensor sits slightly farther back. A value that used to indicate the mark may now describe a different physical position. Recovering the old settings is not enough if the relationship between the sensor and the enclosure has changed.

This is why I would design the mount before gluing the case shut. A fixed reference face and an accessible opening help put a replacement in the same position. A short service note records the part type, its installed position, the settings and the expected readings at two known references. Choose a connector that is appropriate for the exact board and part, label it, and disconnect power before touching the wiring. For the course bench, retain the existing low-voltage USB setup and do not change electrical connections for this exercise.

After replacing the sensor, check the empty mark and then a tray at a known position. Use the reference observations rather than assuming that the replacement matches the original one. Test any other reference required by the decision, including the tab in our sorting example. If either essential check fails, the product remains out of service while we investigate the alignment, the connection or the settings. Changing one variable at a time makes the cause easier to find. Once the checks pass, remove the test tray and confirm a fresh clear baseline before the next real arrival.

For a larger connected product, [NIST's IoT device capability baseline](https://csrc.nist.gov/pubs/ir/8259/a/final) gives us questions about identification, configuration, software updates and security state awareness. It helps define who should be allowed to change the configuration and what information a service technician needs. We would still need to validate the actual product against its requirements. A note on a workbench and an offline exercise do not certify the device.

I find this a useful point at which to reconsider what we mean by a finished prototype. It is easy to demonstrate a successful arrival with a clean start. A more revealing demonstration begins with an unresolved arrival, or with a physically changed reference. Can we explain which evidence survived and what each part of the system needs before it continues? That is a design question before it becomes a test question. For this guide, remember three things: check the sensor, clear the mark, reconcile the count. The total and the physical state should agree because we have evidence for both, not because the device appears to be working again.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-12-recovery.svg" width="480" height="344" loading="lazy" decoding="async" alt="After restart, verify a fresh clear reading before arming the guide, reconcile the original event before changing the count, and check empty and known positions after replacing the sensor.">
  <figcaption>Restore the cue, count and physical reference separately. None of those checks can stand in for the others.</figcaption>
</figure>

## After listening: rehearse a power cut on paper

Use three slips for **guide state**, **pending arrival**, and **receiver record**. A fourth slip says **power cut**. No batteries, board or network are required. Move the cut slip to a different point in each run, rather than changing everything at once:

1. **Before a new arrival, mark empty.** The restart must leave the cue in checking mode until a fresh clear observation arms the guide. Nothing should increase the count.
2. **After the receiver counted, just before the acknowledgement.** Leave the receiver's record intact. Show the tray still in place. Keep the count; the guide waits for a fresh clear mark. It must not issue a new arrival for this tray.
3. **After the event was recorded on the guide, before the receiver counted.** If the receiver can confirm the event is absent and the original event is available, resend it with its existing identity. If the receiver is unreachable, hold. An unreachable receiver is not evidence of an empty record.
4. **After a sensor swap.** Move the reference mark in the paper model. A failed empty-mark or known-tray check should block rearming until alignment and the reference checks pass again.

For a small program version, save the example as <code>recover_guide.py</code> and run <code>python3 recover_guide.py</code>. The inputs describe what the operator and trusted records can already establish. The program gives two decisions; it does not itself read a sensor, replay a message or persist a count. This boundary matters: if the guide loses its recovery record, enter unknown rather than claiming the pending list is empty.

~~~python
def recover(mark, sensor_check, pending, original_saved, receipt):
    # mark: a fresh "clear", "occupied", or "unknown" observation
    # pending: "none", "known", or "unknown" from the recovery record
    # receipt: "applied", "not_applied", or "unknown" for the same event
    if not sensor_check:
        cue = "CHECK_SENSOR"
    elif mark != "clear":
        cue = "WAIT_FOR_CLEAR"
    else:
        cue = "ARM_NEXT_ARRIVAL"

    if pending == "none":
        count = "NO_COUNT_CHANGE"
    elif pending != "known" or receipt == "unknown":
        count = "HOLD_FOR_REVIEW"
    elif receipt == "applied":
        count = "KEEP_EXISTING_COUNT"
    elif receipt == "not_applied" and original_saved:
        count = "REPLAY_ORIGINAL"
    else:
        count = "HOLD_FOR_REVIEW"
    return cue, count


assert recover("clear", True, "none", False, "unknown") == (
    "ARM_NEXT_ARRIVAL", "NO_COUNT_CHANGE")
assert recover("occupied", True, "known", True, "applied") == (
    "WAIT_FOR_CLEAR", "KEEP_EXISTING_COUNT")
assert recover("clear", True, "known", True, "not_applied") == (
    "ARM_NEXT_ARRIVAL", "REPLAY_ORIGINAL")
assert recover("clear", True, "known", True, "unknown") == (
    "ARM_NEXT_ARRIVAL", "HOLD_FOR_REVIEW")
assert recover("clear", False, "none", False, "unknown") == (
    "CHECK_SENSOR", "NO_COUNT_CHANGE")
assert recover("clear", True, "unknown", False, "unknown")[1] == "HOLD_FOR_REVIEW"
assert recover("clear", True, "known", False, "not_applied")[1] == "HOLD_FOR_REVIEW"
assert recover("unknown", True, "none", False, "unknown")[0] == "WAIT_FOR_CLEAR"
print("8 recovery checks passed.")
~~~

**Expected result:** a clear mark can arm the local guide while the receiver's count still needs review. That does not allow the operator to silently start another counted round: resolve the held item before relying on the total. For a failure rehearsal, change the code so an unknown sensor observation can arm the guide. The last assertion should fail. If you later run the physical checks, record separately what the lights showed, whether the reference moved and which record survived. The printed result above is not a power-cycle test.

### Keep the original event when a receipt is lost

The paper exercise checks recovery decisions. To see why an event identity matters in a real storage operation, save the following as <code>receipt_ledger.py</code> and run <code>python3 receipt_ledger.py</code>. It uses only the Python standard library and creates a temporary SQLite database with prepared events. It starts with an empty ledger, rather than reconstructing the seven-tray narrative. The receiver commits one row per source and event ID; an identical replay returns the same receipt. A different round or tray under the same identity reports a conflict. The database is closed and reopened, and a deliberately raised exception before commit exercises transaction rollback.

The last function is an additional admission rule for a guide that can store only one pending arrival. It does not replace the original two-decision recovery model. The cue can be ready independently, but another counted arrival must wait for a known, settled pending record. The example does not implement sender-side non-volatile storage, real transport, authentication, sensor measurement or an actual electrical power interruption.

~~~python
from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory


def initialize(db):
    # Provision a NEW learning ledger deliberately.
    # Do not call this to repair an unexpectedly missing production file.
    db.execute("""
        CREATE TABLE arrivals (
          source TEXT NOT NULL, event_id TEXT NOT NULL,
          round_id TEXT NOT NULL, tray TEXT NOT NULL,
          PRIMARY KEY (source, event_id)
        )
    """)
    db.commit()


def receive(db, event, abort_before_commit=False):
    source, event_id, round_id, tray = event
    with db:
        db.execute("BEGIN IMMEDIATE")
        existing = db.execute(
            "SELECT round_id, tray FROM arrivals "
            "WHERE source=? AND event_id=?", (source, event_id)
        ).fetchone()
        if existing is not None:
            if existing != (round_id, tray):
                return ("conflict", None)
            return ("committed", event)
        db.execute("INSERT INTO arrivals VALUES (?, ?, ?, ?)", event)
        if abort_before_commit:
            raise RuntimeError("prepared interruption")
    # The context manager committed before this return.
    return ("committed", event)


def total(db, round_id):
    return db.execute(
        "SELECT COUNT(*) FROM arrivals WHERE round_id=?", (round_id,)
    ).fetchone()[0]


def confirmed(pending, reply):
    return pending is not None and reply == ("committed", pending)


def permit_counted_arrival(mark, sensor_ok, pending_status):
    # pending_status must come from validated recovery evidence.
    return mark == "clear" and sensor_ok is True and pending_status == "none"


with TemporaryDirectory() as directory:
    path = Path(directory) / "guide.db"
    first = ("guide-a", "arrival-7", "morning", "blue-tray")
    second = ("guide-a", "arrival-8", "morning", "green-tray")
    other_round = ("guide-a", "arrival-9", "afternoon", "blue-tray")
    other_source = ("guide-b", "arrival-7", "morning", "blue-tray")

    with closing(sqlite3.connect(path)) as db:
        initialize(db)
        assert total(db, "morning") == 0
        assert receive(db, first) == ("committed", first)
        assert total(db, "morning") == 1
        # Drop the reply; the receiver closes and is opened again.

    with closing(sqlite3.connect(path)) as db:
        assert total(db, "morning") == 1
        replay = receive(db, first)
        assert confirmed(first, replay)
        assert total(db, "morning") == 1
        changed_round = ("guide-a", "arrival-7", "afternoon", "blue-tray")
        changed_tray = ("guide-a", "arrival-7", "morning", "red-tray")
        assert receive(db, changed_round) == ("conflict", None)
        assert receive(db, changed_tray) == ("conflict", None)
        assert total(db, "afternoon") == 0
        assert total(db, "morning") == 1
        try:
            receive(db, second, abort_before_commit=True)
        except RuntimeError:
            pass
        else:
            raise AssertionError("expected interruption")
        assert total(db, "morning") == 1

    with closing(sqlite3.connect(path)) as db:
        assert total(db, "morning") == 1
        assert confirmed(second, receive(db, second))
        assert total(db, "morning") == 2
        assert confirmed(other_round, receive(db, other_round))
        assert total(db, "afternoon") == 1
        assert total(db, "morning") == 2
        assert confirmed(other_source, receive(db, other_source))
        assert total(db, "morning") == 3
        assert not confirmed(first, ("committed", second))
        assert not confirmed(first, ("conflict", None))
        assert not confirmed(first, None)
        assert not confirmed(None, ("committed", None))

    assert permit_counted_arrival("clear", True, "none")
    assert not permit_counted_arrival("clear", True, "known")
    assert not permit_counted_arrival("clear", True, "unknown")
    assert not permit_counted_arrival("occupied", True, "none")
    assert not permit_counted_arrival("unknown", True, "none")
    assert not permit_counted_arrival("clear", False, "none")

print("Ledger, restart and admission checks passed.")
~~~

**Expected result:** the first event still contributes one row after its receipt is dropped and the database is reopened. The rollback does not change the stored total. A new event increments its own round, and a second device with the same local event ID remains distinct. Try changing the duplicate branch so that it accepts a changed round as committed; the conflict assertion should fail. Try allowing a clear mark to admit another arrival when the previous event is unknown; an admission assertion should fail. These are software checks against prepared inputs, not safety or storage endurance tests.

**Speak it through:** The device restarts and sees a tray at the mark. The receiver says it already counted the original arrival. Which part can you close, and what must still happen before the next tray?

<details>
<summary>Check your explanation</summary>
<p>Close the pending count without increasing it. Review the tray at the mark and obtain a fresh clear reading before arming the guide. If a sensor was moved or replaced, verify the empty and known-position references first.</p>
</details>

**Remember: check the sensor, clear the mark, reconcile the count.**

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the written recovery lesson with volatile and durable memory, event identity, committed receipts, a SQLite replay and rollback exercise, and a separate admission rule for unresolved work.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a paper failure rehearsal, recovery diagram and eight offline checks for restart, uncertain receipts and replaced sensors.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-12) · [Continue to the capstone](/labs/from-electronics-to-product/#capstone)
