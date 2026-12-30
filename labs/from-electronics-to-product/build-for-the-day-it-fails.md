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
last_modified_at: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and primary source review, original paper recovery checks and temporary SQLite receiver and sender journal replay, rollback and reopen exercises executed in Python; diagrams inspected. Added application-record format, checksum and generation checks using prepared bytes and documented CRC32 behavior. No physical power cut, firmware, sensor, storage durability or network test."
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
  - title: "Espressif: ESP-IDF Non-Volatile Storage library"
    url: https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/storage/nvs_flash.html
  - title: "CloudEvents v1.0.2 specification"
    url: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  - title: "SQLite: Atomic Commit"
    url: https://www.sqlite.org/atomiccommit.html
  - title: "Python: zlib.crc32 checksum"
    url: https://docs.python.org/3/library/zlib.html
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

An ESP32 board has non-volatile storage that the Arduino programming environment can access through the [Preferences library](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/preferences.html). For a small device, that can be a useful place to store a pending event or an operating setting. It is not a reason to write every sensor sample into flash memory. Frequent writes bring different limits from those of RAM, and several independent saved values do not automatically become one recoverable record. Read the exact platform's documentation before choosing a storage format and test what happens if saving is interrupted.

Two kinds of stored information matter here: configuration and work in progress. Configuration answers questions about the device itself: which sensor is installed, where the reference position is and which settings should be used. Work in progress answers a different question: is there an arrival that we have recorded locally but have not yet confirmed with the receiver? Both need a known format and a way to detect missing or invalid values. A failed read of the pending record must not quietly turn into a fresh, empty list.

Consider the seventh tray again. Before sending its event, the sender needs a durable record containing its identity and relevant context, such as the device and the counting round. Durable means that the record is intended to remain available across restarts. Only after the write succeeds should the guide try to deliver the event. If saving fails, the guide should report that uncertainty instead of inventing a clean result. A local record is not a receipt from the other system.

## One arrival can produce several messages

An ordinary paper receipt at a collection point works on a similar principle. The collector keeps a copy with a reference number. If the other person asks for the copy again, we do not sell the same item a second time. We provide the same receipt. It is the identity of the transaction, rather than the number of times a piece of paper travelled, that allows us to recognise a repeated delivery.

Events need the same distinction. In the [CloudEvents specification](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md), the source and event ID together identify an event. Repeating that event with its original identity allows a receiver to recognise the duplicate. The sender must not reset a simple counter at every boot and accidentally reuse identities for different arrivals. A practical system needs an identity strategy that remains valid over its life, including when a board is replaced.

At the receiver, I want to store the identity and the business effect together. In our example, one recorded arrival is one row in a ledger. A ledger is a record of what has been accepted. If we derive the total by counting those rows for a particular round, a repeated delivery can find the existing row and leave the total unchanged. This property is called idempotency. Submitting the same operation again does not produce another business effect.

There is an important detail here. Two messages can have the same event identity but disagree about the round or about the content of the event. That is not an ordinary retry in this guide. It suggests a damaged record, a programming error or a reused identity. Rather than silently accepting the newer information, the receiver can report a conflict and protect the existing record. We cannot know which arrival really happened merely by choosing the most recent message.

A small computer can use a database such as SQLite for this ledger. A database transaction groups changes into a unit that becomes committed together or is rolled back. If we instead saved an arrival ID in one file and increased a separate counter in another, a failure between those two writes could leave the files disagreeing. The [SQLite atomic commit documentation](https://www.sqlite.org/atomiccommit.html) explains how its transactions provide atomicity under stated storage assumptions. A test that closes and opens a database is useful, but it cannot prove that arbitrary hardware and storage will survive every loss of power.

The reply from the receiver should mean that the expected record is committed, not that a message merely reached a network connection. For the seventh tray, the guide can then remove the pending record only after confirming that the reply refers to the same event and round. If that reply is lost, keeping the event is the right outcome. Sending it again later may be inconvenient, but it does not need to increase the total again.

## Recover the physical state and the business state separately

There are now two lines of recovery. On one line we need a fresh, valid sensor reading from the current run of the program. On the other we need the stored outcome of the interrupted event. The guide should see a clear mark before it arms for another arrival. If the mark is occupied after restart, someone has to review that tray and restore the clear position. A fresh observation that something is present does not establish when it arrived.

For the business line, ask the receiver whether the original event exists in its record. If it does, and the content matches, close the pending item without counting another arrival. If it does not, and the original event is still available, resend that same event for the original round. The receiver must still be able to handle a repeated delivery, because an unanswered older request could arrive later. If the receiver is unreachable or the local record is no longer readable, hold the count for review.

The original recovery exercise distinguishes the two decisions. A local sensor can be ready to observe the next transition even when the previous count needs review. That does not give permission to begin another counted round. With a guide that can hold only one pending record, wait for the old one to be settled before accepting another counted arrival. Otherwise we could overwrite the only record that lets us recover it. A more advanced product might store several pending events in a bounded queue, but it would need an explicit rule for a full queue and a way to preserve the original round of each event.

When a person looks at the screen, that distinction should be visible. A message such as “Mark clear, checking previous arrival” is more helpful than a single green light that implies all work can continue. After both checks are finished, a freshly clear mark and a settled event record can support the next counted arrival. If the network is still down, the status must stay honest. There is no instruction to move a mechanism in this lesson, and this logic is not a safety control for motion.

What if the board loses power before it creates the event? We may not have a recoverable record of that arrival at all. A retry cannot restore information that was never saved. We need another trustworthy observation, perhaps a manual count or a separate upstream record. The right question is not how to make the software claim success. It is whether the operation can be reconciled with the physical evidence available to the people doing the work.

## Save the event before sending it

There is still a weakness in our seventh-tray example. We have a good rule for comparing a reply with a pending event, but where does that pending event come from after a restart? If we save a counter in one place, the tray description in another, and a flag somewhere else, a power interruption could leave us with a mixture of old and new information.

Think of a numbered ticket pad at a service desk. The next ticket number and the copy of the ticket we have just issued belong to the same operation. We want either both changes to take effect, or neither. If we issue ticket seven, we need to remember ticket seven and reserve number eight for the next customer. If we send a ticket before making that record, we may have already started work elsewhere without a way to recognise it later.

A small device can use a journal for this purpose. A journal is a record that lets us reconstruct work in progress. In our guide, it holds the installed device's identity, the next available event number and either one pending arrival or an explicitly empty pending slot. The slot is empty only after a known initialization or a completed recovery operation. A file that is missing, unreadable or has the wrong format is quite a different situation.

Here is the operation in words. First, confirm that the physical arrival is eligible under the earlier sensor rules. Then allocate its number and save the full event in the same durable update. Only if that update succeeds do we allow the sender to transmit it. The network is outside that storage operation. A failure after saving but before sending therefore leaves the full event available for delivery. A failure after delivery but before removing the pending item leaves the same event available for retry.

When the receiver returns a committed receipt, check that it refers to exactly the saved device, arrival, round and tray. Then clear the slot in another durable update. If we lose power during that update, recovery must either find the still-pending record or a valid cleared slot. We must not construct a cleared slot from a failed read. On the return journey, an old receipt must never remove a different, newer arrival.

A successful journal test cannot answer what happened at the mark while the board was off. If a save was interrupted, the old empty record may be correct as a storage result and still say nothing about the tray in front of the sensor. Use the fresh-clear rule and reconcile the physical work before resuming.

The simple journal also tells us when to stop. If the one pending slot is occupied, another eligible tray cannot overtake it. For faster operation, we could introduce a queue or store the journal on a computer. Those choices change the resource limits and failure modes. For the first guide, one well-defined slot makes it easier to explain exactly what survives a restart.

On a computer, a single SQLite transaction provides a convenient way to rehearse the combined state change. On an ESP32, a compact versioned record in non-volatile storage is worth considering first. The [ESP-IDF NVS documentation](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/storage/nvs_flash.html) describes recovery from interruptions, including the possibility of losing a value being written. The Arduino ESP32 Preferences interface exposes storage operations and their return values. Check the relevant storage format, write result, read result and expected data length before accepting the record. Do not assume that several separate keys are a transaction, or that a power failure outside the specified operating conditions is harmless.

There is a small but important distinction between saving a record and understanding it when the board starts again. New firmware may expect a different format from the one that older firmware saved. A storage error might also leave us with a sequence of bytes that no longer represents the record we wrote. A reading that returns some bytes is not by itself a successful recovery.

Think of a maintenance note in a workshop. At the top, we write which machine and counting round the note belongs to. We also write which version of the form we used. A new version may have a separate box for the pending ticket. If someone reads the old form using the new format, a missing box must not be interpreted as an empty box. The note may describe unfinished work. We need either a known way to translate the old form or a decision to hold it for review.

In firmware we can give a record a small, explicitly defined structure. It can contain a format version, the device identity, the counting round, a record generation and the fields that describe the pending event. The format version explains how to read the fields. The generation tells us which revision of the journal we have, while the event number identifies a particular arrival. Those numbers have different jobs. Clearing a pending event changes the journal's generation but keeps the identity of the next arrival.

A checksum helps with a different problem. Before saving the bytes, the program calculates a short value from them. Later it calculates the value again and compares it with the stored one. A cyclic redundancy check, often called a CRC, is a common way to detect many accidental changes to the bytes. If the values differ, we should not trust the record. A matching checksum is not a guarantee against all possible changes, and it does not prove who wrote the record. It is particularly important not to confuse a checksum with authentication.

Now look at two copies of our maintenance note. The older copy was made just before the seventh arrival. It is readable, and its checksum is correct. That does not establish that it is the newest committed note. If the current record is damaged, choosing the older one merely because it passes a checksum can make us repeat work. To establish whether a record is current we need the storage mechanism's recovery guarantees and appropriate reconciliation evidence. If the latest committed generation cannot be established, do not quietly reset the counter or choose an old clear state.

This is why I would give a recovered record three separate checks. Does it have the expected format and business identity? Does it pass the integrity checks? Is it the revision we can rely on? The exact order of decoding the bytes depends on the format; the three questions still need answers. After those checks, we still have to reconcile any pending arrival with the receiver and verify what the sensor currently sees. An intact journal is evidence about stored work, not proof that another tray is ready to count.

There is one more practical decision. When replacing the board, preserve its old pending work until the receiver has resolved it. Deliberately commission a new source identity, or restore the previous journal with an appropriate migration procedure. A replacement that starts at event number one with the old source identity can collide with a previous event. A new identity changes the event namespace; it does not reconstruct an arrival that happened while the old device was unavailable.

The memory aid is short: save, send, settle. Save the entire event and the next number as one change. Send only after saving. Settle only the exact committed event. The receiver still protects its own ledger, and the physical guide still checks the mark. We can now describe where the evidence lives before deciding how to build the product.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-12-sender-journal.svg" width="900" height="470" loading="lazy" decoding="async" alt="The guide stores the next ID and pending arrival together, sends that event until a matching committed receipt arrives, then clears the pending slot. A missing or corrupt journal requires review.">
  <figcaption>Sender-side evidence: save before delivery, keep the exact identity across retries, and settle only the matching event.</figcaption>
</figure>

## Make a part replaceable without hiding what changed

Failure also comes from the physical product. Consider the distance sensor mounted inside the cardboard guide. Someone replaces it with a spare part of the same type. The connector fits and the program runs, but the new sensor sits slightly farther back. A value that used to indicate the mark may now describe a different physical position. Recovering the old settings is not enough if the relationship between the sensor and the enclosure has changed.

Design the mount before gluing the case shut. A fixed reference face and an accessible opening help put a replacement in the same position. A short service note records the part type, its installed position, the settings and the expected readings at two known references. Choose a connector that is appropriate for the exact board and part, label it, and disconnect power before touching the wiring. For the course bench, retain the existing low-voltage USB setup and do not change electrical connections for this exercise.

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

### Rehearse the sender's saved state

The receiver ledger above cannot prevent a sender from accidentally giving a new identity to the same interrupted work. Here is a separate, single-slot sender exercise. Save it as <code>sender_journal.py</code> and run <code>python3 sender_journal.py</code>. It uses a temporary SQLite database as a laptop model of a durable journal, opens an existing file without creating it, and allocates an identity in the same transaction as the pending event. The interruption is an exception before commit, not an electrical power cut.

The prepared inputs represent a newly eligible arrival and a trustworthy, already-validated receiver reply. The practice deliberately does not implement the sensor, boot admission, sender transport, reply authentication or ESP32 storage. A returned event may be sent only after the journal update succeeds; a storage failure must block delivery and trigger review. The two previous exercises remain separate.

~~~python
from contextlib import closing
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory


def provision(path, source):
    # Only explicit commissioning may create a fresh journal.
    with path.open("xb"):
        pass
    with closing(sqlite3.connect(path)) as db:
        db.execute("CREATE TABLE journal (id INTEGER PRIMARY KEY, "
                   "source TEXT, next_id INTEGER, pending TEXT)")
        db.execute("INSERT INTO journal VALUES (1, ?, 1, NULL)",
                   (source,))
        db.commit()


def open_existing(path):
    # Opening an absent file for recovery must not create it.
    return sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)


def load(db, expected_source):
    rows = db.execute("SELECT * FROM journal").fetchall()
    if len(rows) != 1:
        raise ValueError("unknown journal")
    row_id, source, next_id, encoded = rows[0]
    if row_id != 1 or source != expected_source or type(next_id) is not int or next_id < 1:
        raise ValueError("unknown identity")
    event = None if encoded is None else json.loads(encoded)
    if encoded is not None:
        if (not isinstance(event, list) or len(event) != 4
                or event[0] != source or type(event[1]) is not int
                or event[1] != next_id - 1 or event[1] < 1
                or any(not isinstance(x, str) or not x for x in event[2:])):
            raise ValueError("unknown pending event")
    return next_id, tuple(event) if event is not None else None


def prepare(db, source, round_id, tray, interrupt=False):
    # Call only for a separately verified newly eligible arrival.
    if not all(isinstance(x, str) and x for x in (round_id, tray)):
        raise ValueError("invalid payload")
    with db:
        db.execute("BEGIN IMMEDIATE")
        number, pending = load(db, source)
        if pending is not None:
            raise ValueError("pending event still open")
        event = (source, number, round_id, tray)
        db.execute("UPDATE journal SET next_id=?, pending=? WHERE id=1",
                   (number + 1, json.dumps(event)))
        if interrupt:
            raise RuntimeError("prepared interruption")
    # Return for delivery only after the transaction committed.
    return event


def settle(db, source, reply, interrupt=False):
    with db:
        db.execute("BEGIN IMMEDIATE")
        _, pending = load(db, source)
        if pending is None or reply != ("committed", pending):
            return False
        db.execute("UPDATE journal SET pending=NULL WHERE id=1")
        if interrupt:
            raise RuntimeError("prepared interruption")
    return True


def rejected(fn, *args):
    try:
        fn(*args)
    except (ValueError, sqlite3.DatabaseError, RuntimeError):
        return True
    return False


with TemporaryDirectory() as directory:
    path = Path(directory) / "sender.db"
    source = "guide-a-installed-1"
    one = (source, 1, "morning", "blue-tray")
    two = (source, 2, "morning", "green-tray")
    assert rejected(open_existing, path)
    assert not path.exists()
    provision(path, source)
    try:
        provision(path, source)
    except FileExistsError:
        pass
    else:
        raise AssertionError("must not overwrite journal")

    with closing(open_existing(path)) as db:
        assert load(db, source) == (1, None)
        assert rejected(prepare, db, source, "morning", "blue-tray", True)
        assert load(db, source) == (1, None)
        # The next call represents a verified eligible arrival, not boot.
        assert prepare(db, source, "morning", "blue-tray") == one

    with closing(open_existing(path)) as db:
        assert load(db, source) == (2, one)
        assert rejected(prepare, db, source, "morning", "green-tray")
        assert rejected(load, db, "another-installation")
        assert not settle(db, source, ("committed", two))
        assert not settle(db, source, ("committed", (source, 1, "evening", "blue-tray")))
        assert not settle(db, source, ("received", one))
        assert not settle(db, source, None)
        assert load(db, source) == (2, one)
        assert rejected(settle, db, source, ("committed", one), True)

    with closing(open_existing(path)) as db:
        assert load(db, source) == (2, one)
        assert settle(db, source, ("committed", one))
        assert load(db, source) == (2, None)

    with closing(open_existing(path)) as db:
        assert load(db, source) == (2, None)
        assert prepare(db, source, "morning", "green-tray") == two
        assert not settle(db, source, ("committed", one))
        assert load(db, source) == (3, two)
        assert settle(db, source, ("committed", two))
        assert not settle(db, source, ("committed", two))
        assert load(db, source) == (3, None)
        # Missing or malformed evidence is never treated as cleared.
        db.execute("UPDATE journal SET pending='null'")
        db.commit()
        assert rejected(load, db, source)
        assert rejected(prepare, db, source, "morning", "red-tray")
        db.execute("UPDATE journal SET pending=?",
                   (json.dumps([source, 88, "morning", "green-tray"]),))
        db.commit()
        assert rejected(load, db, source)
        db.execute("DELETE FROM journal")
        db.commit()
        assert rejected(load, db, source)

    replaced = Path(directory) / "replacement.db"
    provision(replaced, "guide-a-installed-2")
    with closing(open_existing(replaced)) as db:
        assert prepare(db, "guide-a-installed-2", "morning", "yellow-tray") == (
            "guide-a-installed-2", 1, "morning", "yellow-tray")
        assert rejected(load, db, source)

print("Sender journal, interrupted transactions and receipt binding checks passed.")
~~~

**Expected result:** interrupted transactions leave the old coherent record, a reopened journal retains the original pending event and next identity, and an unmatched reply cannot clear it. Change the recovery open mode to allow creation, or make an old receipt clear the newest pending record. The prepared assertions must reject those faulty alternatives. This is not a claim about flash endurance, hardware power loss, or a safe electrical design.

### Paper exercise: distinguish valid bytes from a current record
{: #check-recovered-record}

A firmware storage library and an application's record format have different responsibilities. The [ESP-IDF NVS documentation](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/storage/nvs_flash.html) describes recovery and limitations for that library; the following fixed-width teaching format is **not** the ESP32 storage layout. It only illustrates an application-level admission check on bytes already read from storage. The format is deliberately small: version, numeric device and round, journal generation, pending-state flag, event number, next available number and a tray code. Zero is reserved for fields that must be empty. The checksum is added after the encoded record. We use [Python's `zlib.crc32`](https://docs.python.org/3/library/zlib.html) for detecting accidental changes, not to authenticate the record.

In this prepared comparison, the expected device, round and latest committed generation come from already verified evidence independent of the candidate bytes. That final input is intentionally not available in one case. A real device may not have an independent, exact generation reference, especially after an interrupted local write; a number in the candidate itself cannot supply one. Recover using the documented storage protocol and reconcile when evidence is incomplete. No board, flash write, network, electrical interruption or physical measurement is involved.

Save as `record_admission.py` and run `python3 record_admission.py`. The result only admits or rejects a record for further recovery reasoning; it does not create a new event, authorize an action or arm the guide.

~~~python
from struct import Struct
from zlib import crc32

BODY = Struct(">BIIIBIII")  # version, device, round, generation, flag, event, next, tray
CRC = Struct(">I")


def encode(*fields):
    body = BODY.pack(*fields)
    return body + CRC.pack(crc32(body))


def admit(raw, device, round_id, expected_generation):
    if raw is None:
        return "missing record"
    if len(raw) != BODY.size + CRC.size:
        return "wrong length"
    body, check = raw[:-CRC.size], raw[-CRC.size:]
    if crc32(body) != CRC.unpack(check)[0]:
        return "checksum mismatch"
    version, saved_device, saved_round, gen, pending, event, next_id, tray = BODY.unpack(body)
    if version != 1:
        return "unsupported format"
    if (saved_device, saved_round) != (device, round_id):
        return "wrong identity"
    # Fixed example invariants, not a general device journal specification.
    if gen == 0 or next_id == 0 or pending not in (0, 1):
        return "invalid state"
    if pending == 0 and (event != 0 or tray != 0):
        return "invalid state"
    if pending == 1 and (event == 0 or tray == 0 or event + 1 != next_id):
        return "invalid state"
    if expected_generation is None:
        return "generation unconfirmed"
    if gen != expected_generation:
        return "generation mismatch"
    return "admitted pending" if pending else "admitted empty"


pending = encode(1, 41, 3, 8, 1, 7, 8, 21)
older = encode(1, 41, 3, 7, 0, 0, 7, 0)
cleared = encode(1, 41, 3, 9, 0, 0, 8, 0)
changed = bytes([pending[0] ^ 1]) + pending[1:]
cases = [
    (pending, 41, 3, 8, "admitted pending"),
    (cleared, 41, 3, 9, "admitted empty"),
    (older, 41, 3, 8, "generation mismatch"),
    (pending, 41, 3, None, "generation unconfirmed"),
    (None, 41, 3, 8, "missing record"),
    (pending[:-1], 41, 3, 8, "wrong length"),
    (changed, 41, 3, 8, "checksum mismatch"),
    (encode(2, 41, 3, 8, 1, 7, 8, 21), 41, 3, 8, "unsupported format"),
    (pending, 42, 3, 8, "wrong identity"),
    (pending, 41, 4, 8, "wrong identity"),
    (encode(1, 41, 3, 8, 0, 7, 8, 0), 41, 3, 8, "invalid state"),
    (encode(1, 41, 3, 8, 1, 7, 9, 21), 41, 3, 8, "invalid state"),
    (encode(1, 41, 3, 8, 1, 7, 8, 0), 41, 3, 8, "invalid state"),
    (encode(1, 41, 3, 8, 3, 7, 8, 21), 41, 3, 8, "invalid state"),
    (encode(1, 41, 3, 0, 0, 0, 1, 0), 41, 3, 0, "invalid state"),
]
for raw, device, round_id, gen, expected in cases:
    assert admit(raw, device, round_id, gen) == expected
print(f"{len(cases)} record-admission checks passed")
~~~

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-12-recovered-record.svg" width="340" height="378" loading="lazy" decoding="async" alt="Three checks: integrity, format and identity, then independently established generation. A damaged record fails the checksum; an old intact generation seven cannot replace expected generation eight. Only an admitted record may be considered for further recovery, not automatic arming.">
  <figcaption>Integrity does not establish format or freshness. The older record can be intact and still be the wrong revision for recovery.</figcaption>
</figure>

The expected result is fifteen admission checks. The pending record at generation eight and cleared record at generation nine are admitted only for the respective trusted expected generation. A valid checksum cannot make an unsupported version, another device or a stale record current. A recomputed checksum on maliciously modified bytes can also pass; neither the checksum nor this fixture establishes authenticity or flash durability. Even an admitted empty record must pass the sensor and reconciliation rules from the earlier recovery exercises before any new counted arrival is allowed.

**Speak it through:** The device restarts and sees a tray at the mark. The receiver says it already counted the original arrival. Which part can you close, and what must still happen before the next tray?

<details>
<summary>Check your explanation</summary>
<p>Close the pending count without increasing it. Review the tray at the mark and obtain a fresh clear reading before arming the guide. If a sensor was moved or replaced, verify the empty and known-position references first.</p>
</details>

**Remember: check the sensor, clear the mark, reconcile the count.**

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Added a record format, checksum and generation distinction, a checked admission exercise and visual. Kept recovery and physical confirmation separate.</span></li>
  <li><time datetime="2026-12-27">2026-12-27</time><span>Added the save-send-settle sender journal, exact receipt binding and interruption/reopen practice. Distinguished missing storage from a known empty record.</span></li>
  <li><time datetime="2026-12-26">2026-12-26</time><span>Expanded the written recovery lesson with volatile and durable memory, event identity, committed receipts, a SQLite replay and rollback exercise, and a separate admission rule for unresolved work.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a paper failure rehearsal, recovery diagram and eight offline checks for restart, uncertain receipts and replaced sensors.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-12) · [Continue to the capstone](/labs/from-electronics-to-product/#capstone)
