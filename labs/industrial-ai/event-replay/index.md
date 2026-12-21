---
layout: default
title: "When a machine sends the same event twice"
description: "Replay a factory station log in Python and SQLite. Recover from a lost reply, reconcile late events and explain when an SAP confirmation needs review."
permalink: /labs/industrial-ai/event-replay/
study_course: industrial
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review of the local receiver and test source; reconstructed SQLite replay fixture passed eight assertions. Full repository tests and SAP posting were not run."
search_intent: "idempotent factory event replay with SQLite and SAP confirmation recovery"
last_modified_at: 2026-12-21
hide_global_cta: true
tags: [manufacturing, idempotency, integration, sqlite]
career_impact: mapped
career_skills:
  - integration-recovery
  - delivery-testing
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "sap-production"
ai_sidecar: "/ai/pages/labs--industrial-ai--event-replay.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "same_domain"
    title: "Who owns the production truth? — From Sensor to Enterprise"
    url: "/labs/industrial-ai/production-truth/"
  - type: "same_domain"
    title: "Production planning and execution in SAP S/4HANA"
    url: "/labs/enterprise-context/production/"
  - type: "same_domain"
    title: "When a button lies — Your first virtual factory station"
    url: "/labs/industrial-ai/local-lab/"
  - type: "same_domain"
    title: "Which order owns the last part?"
    url: "/labs/industrial-ai/order-handover/"
  - type: "integrates_with"
    title: "When can an SAP integration message be retried?"
    url: "/labs/enterprise-context/decisions/retry-idempotency/"
# ai-discovery-managed:end
---
# When a machine sends the same event twice

At shift handover, a station sends observation E3. The receiver saves it, but the reply never reaches the station. The receiver restarts. Then E3 arrives again. As the person responsible for the shift report, would you ask the operator to count another part?

I use this simulation to practise a decision I also face in SAP integration. A sender can know that it sent a message and still have no answer to the question the supervisor actually cares about. My goal is to explain which events still count after a restart and which need someone to investigate. Allow about 30 minutes. Use Python 3.11 or later with its standard SQLite module. The ESP32 sketch in Lab 02 prints totals. Here a simulated producer supplies the individual event keys needed for recovery.

## Five minutes to decide from the shift context

Order A runs before 10:00:00 and order B starts at 10:00:00. Each reading gives a time relative to that change and a margin of error. For this exercise, assume one inspection bench. Its producer identity is `bench-1/run-7`. Its independent list of expected events contains E1 to E4.

| What reached the receiver | Reading | Your decision |
|---|---|---|
| E3 arrives. Its reply is lost. The receiver restarts and gets E3 again. | +4 s, ±1 s both times | How many records belong to order B? |
| E1 reaches the receiver after E3. | −6 s, ±1 s | Which order was running when E1 happened? |
| E2 arrives once. | −1 s, ±2 s | Can you assign it to an order? |
| Another message uses the E3 identity. | +5 s, ±1 s | Both E3 readings fit order B. Is the change safe to accept? |
| The receiver has no E4. | The station lists E4 at +8 s, ±1 s. | Which evidence lets you call it missing? |

Write your order A and B counts before running the files. Give the supervisor two separate numbers for events awaiting attribution and expected events missing at the receiver. Decide who should investigate a change to an existing event.

## Replay the shift locally

Download [replay_station.py](/labs/industrial-ai/event-replay/replay_station.py) and [test_replay_station.py](/labs/industrial-ai/event-replay/test_replay_station.py) into the same directory. Run these commands from that directory.

```sh
python3 replay_station.py
python3 -m unittest -v test_replay_station
```

On Windows, use `py -3` for the same commands. Compare your shift sheet with the output. Then read the test that interrupts a transaction. Decide what the next attempt should find if the interruption happens a moment later, just after the database commit.

The demo creates a fresh temporary database on each run. Within that run it saves E3, closes the connection and opens the same file again. A separate test stops a child process between the two writes, opens its database and delivers the event again.

## Read the result with the shift lead

<details markdown="1">
<summary>Compare your shift sheet with the worked result</summary>

The receiver has **three distinct observations**. E1 belongs to A and E3 to B, giving **one observation for each order**. E2's possible time runs from 09:59:57 to 10:00:01, so one observation needs a decision from the shift team. The repeat of unchanged E3 adds zero to the count. The changed E3 is one conflict. Keep the original and the changed version so the station owner can explain the difference. E4 is one missing event. We can say that because a separate station journal lists it. The journal shows that the station recorded E4. To find out whether it actually sent E4, we would need evidence from its outgoing queue or the transport.

Two messages may have the same event key and different content even when both would count towards the same order. Replacing the first E3 silently would remove the evidence of that change. Both versions place this observation on order B. The report therefore keeps one B observation and leaves the identity conflict open. The two messages alone cannot establish how many physical parts passed. A correction needs a link to the original observation and a recorded decision. These results describe observations at a station. To report yield or scrap, I would also need the operation and its execution or quality decision.

</details>

## What survives a restart at the transaction boundary?

A set of event keys held in memory can be a useful filter during one run. After a restart that set is empty. A key built from the order and time introduces a different risk. Two genuine parts can pass in the same second, and a corrected timestamp can make one part look like two.

Here the event key has two fields, the producer run and the event ID. The same key travels with every retry. If the board restarts, a practical design needs to keep the original key with any unsent event and give a new run its own identity. The local fixture supplies these keys in advance. On the receiver, the event record and its local count change belong to one SQLite transaction. An interruption before the commit leaves neither change in place. A retry after the commit finds the existing record. The uniqueness rule also matters when two workers receive the same event at nearly the same time. The simulator takes a SQLite write lock before it reads the event key. When two workers share this database, one commits first and the other can inspect the result. If the lock times out, the caller still has to retry the original message. Keeping the first observed content lets the receiver tell an ordinary retry from a conflict. [Python sqlite3 transaction control](https://docs.python.org/3.11/library/sqlite3.html#transaction-control) · [SQLite transactions](https://www.sqlite.org/transactional.html)

If we later connect an ESP32 through MQTT, QoS 1 allows a message to arrive again. A broker can acknowledge a publication before it finishes onward delivery. The MQTT DUP flag describes a packet. Repeated application data can even arrive with that flag clear. QoS 2 has stronger delivery rules for a protocol exchange. A downstream SAP posting still has its own result. That is why I keep the producer event key in the message and ask which system can prove each effect. [OASIS MQTT 5.0, sections 3.3.1.1 and 4.3](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html)

## Try one change before opening SAP

Find the line that prints `E3 after restart`. In a copy of the simulator, use a fresh delivery-attempt ID as the event ID. Replace `receive(db, after_handover)` on that line with `receive(db, replace(after_handover, event_id="retry-3"))`. Predict the B total and the missing IDs before running it. The source journal still lists just one E3. Compare your totals, explain what the new ID hid, and restore the original line before running the tests.

## Take the same question into SAP

Suppose an integration sent a production order confirmation and lost the reply. The receiver's SQLite commit cannot establish what SAP saved. Keep the outcome open and retain the request reference. In a test tenant with suitable access, start with an existing time ticket confirmation. SAP documents a read operation for an individual production order confirmation using its confirmation group and count (`ConfirmationGroup` and `ConfirmationCount`). Check your tenant's release and access before using that route. [SAP S/4HANA Cloud Public Edition, time ticket confirmation](https://help.sap.com/docs/SAP_S4HANA_CLOUD/d35113ee62644d3abee1aaec148291d9/a1f8c8c3e63d4dac90c198d1d0506676.html)

If the lost reply contained those identifiers, look for a trusted link between the original request and a target record. Two confirmations for the same quantity and operation may both be valid. If the records cannot be matched, keep the request open for the integration and production owners. A second submission needs a verified deduplication guarantee for that operation or reliable evidence that the first request did not post. This optional exercise uses a read operation. The local simulation creates no SAP confirmations.

## Give a 30-second handover

Record a short answer before reading mine. Explain what the team can count now, who owns the exceptions, and what would make you change the report.

> I can assign one observation to each order. One reading crosses the handover, so I need the shift lead to check which order was running. I kept both versions of the changed record for the station owner. One expected event is still missing. I would ask for that original event again under the same key and leave the production totals open until we reconcile the evidence.

For a second round, suppose the station restarts, resets its sequence and produces a new E1 for a different part. The next shift also receives a delayed copy of yesterday's E1. Design a key that accepts the new observation and still recognises the retry. Then remove the station's list of expected events. Which line in your handover would you have to change?

## A fresh message is not a fresh measurement

**Principle:** Judge a reading by when it was taken, not just when it arrived.

At the start of a shift, a dashboard says the inspection station is clear. It said the same thing ten seconds ago. Is the station still clear? That depends on whether the sensor looked again. A new observation can show the same value. An old observation can arrive in a new message when a gateway reconnects. The two look identical on a dashboard that shows only the word “clear”.

In this exercise, the station is expected to take a fresh sample every two seconds, even if the value stays the same. The station records the sample time. The receiver records when each message arrived. At second twenty, it gets two reports marked clear. One was sampled at second nineteen. The other was sampled at second ten and waited in a buffer. Both arrivals tell us something about the message path. Only the first tells us what the station saw recently.

I would show the last known reading and its age rather than turning a stale display into a false alarm. Stale does not mean occupied, and it does not mean the sensor is broken. The sensor, gateway and receiver are different places to investigate. If a recent read comes through but the device reports that its value is unreliable, that is also not a clear station. Ask the operator to verify the state when it matters, rather than letting the dashboard make a decision on their behalf.

If the device sends updates only when the value changes, the two-second rule does not apply. Agree on a periodic read or an explicit signal that confirms the source has checked the value, not just that a network connection is open. For a read-only dashboard, a simple timing and quality rule is a better start than asking a model why the station has gone quiet. A model can help summarise the evidence later; it cannot establish a reading the source never supplied.

### After listening: replay a delayed reading

Use Python 3 and save the block as `reading_age.py`. Run `python3 reading_age.py`. The times are seconds on the same clock. The five-second limit is a classroom rule. In a real integration, agree on the expected sampling interval, delivery delay and clock tolerance. In OPC UA, read both the [source timestamp definition](https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.3) and the [server timestamp definition](https://reference.opcfoundation.org/specs/OPC-10000-4/7.11.4). Do not assume an unchanged value receives a new source timestamp on every read; verify the device and adapter contract.

Before running, predict which of two clear readings received at second twenty will still show as current. Then predict what happens at exactly five seconds of age, with a future timestamp and with a missing sample time.

```python
def reading_state(sampled_at, received_at, now, usable):
    if sampled_at is None:
        return "unknown sample time"
    if not sampled_at <= received_at <= now:
        return "check timestamps"
    if not usable:
        return "unusable"
    if now - sampled_at > 5:
        return "stale"
    return "current"


cases = [
    (19, 20, 20, True, "current"),
    (10, 20, 20, True, "stale"),
    (15, 20, 20, True, "current"),
    (19, 20, 25, True, "stale"),
    (21, 20, 20, True, "check timestamps"),
    (None, 20, 20, True, "unknown sample time"),
    (19, 20, 20, False, "unusable"),
]
for sample, arrival, now, usable, expected in cases:
    actual = reading_state(sample, arrival, now, usable)
    assert actual == expected, (sample, arrival, now, actual, expected)
    print(actual)
```

Change `now - sampled_at` to `now - received_at` and run it again. The delayed report will look current and the test should fail. Restore the original line. In this exercise, “current” means fresh under the stated rule, not safe, correct or independently calibrated. No hardware, broker, SAP system or model is used.

**Remember:** A new envelope does not make an old reading new.

## An average cannot rule out a peak
{: #keep-the-peak-and-the-gap}

**Principle: keep the evidence your next decision depends on.** An average is useful for a trend. It cannot tell you that every reading stayed below a limit.

Imagine a tabletop workshop with a temperature sensor logging the air next to a small test enclosure. Every minute the gateway sends a summary. The dashboard shows twenty-four degrees in two consecutive windows. In the first window every recorded reading was twenty-four. In the second, four readings were twenty-two and one was thirty-two. The summaries agree, but only one window contains a reading above the practice threshold of thirty degrees.

What if the reading that could have contained the peak never arrived? The other four readings were twenty-two. Their average is valid for those four readings, but the dashboard cannot say that the whole window was below the threshold. The reverse also matters: if a usable reading already crossed the threshold, a missing reading elsewhere does not erase it.

I would send the maximum observed reading as well as the average, with the expected and usable sample counts. If an operator needs to investigate, keep a bounded way to find the raw record for the peak and its timestamp. Don't count duplicated reports as coverage: count unique expected slots after reconciling the messages. If you collect only change events, use a different coverage contract rather than assuming that every slot must contain a sample. OPC UA's [aggregate definitions](https://reference.opcfoundation.org/specs/OPC-10000-13/5.4) illustrate how average, maximum and the time of an observed maximum answer different questions. The exercise below is a simpler rule, not an implementation of OPC UA aggregates.

### After listening: report what the window proves

Save this as `window_summary.py` and run `python3 window_summary.py`. Each example has five expected slots; the receiver has already assigned one usable reading or a missing marker to each. The threshold applies to observed samples, not to how long the temperature stayed high. Predict which windows need investigation before you run the code.

```python
from statistics import mean


def summarise(slots):
    # Five expected slots, in order. None means missing or unusable.
    good = [value for value in slots if value is not None]
    peak = max(good, default=None)
    if peak is not None and peak >= 30:
        result = "threshold observed"
    elif len(good) < 5:
        result = "incomplete"
    else:
        result = "no crossing in samples"
    return (len(good), mean(good) if good else None, peak, result)


flat = summarise([24, 24, 24, 24, 24])
peak = summarise([22, 22, 32, 22, 22])
gap = summarise([22, 22, None, 22, 22])
partial_peak = summarise([22, None, 30, 22, 22])
assert flat == (5, 24, 24, "no crossing in samples")
assert peak == (5, 24, 32, "threshold observed")
assert gap == (4, 22, 22, "incomplete")
assert partial_peak == (4, 24, 30, "threshold observed")
assert summarise([None] * 5) == (0, None, None, "incomplete")

for label, row in zip(("flat", "peak", "gap", "partial peak"),
                      (flat, peak, gap, partial_peak)):
    print(label, row)
```

Read each row as usable count, observed average, observed maximum and decision. Both complete windows average twenty-four. Only one contains a crossing. An incomplete window with a crossing still reports that observation. Without a crossing, the missing slot leaves the result incomplete. Try using the average to check the threshold instead of the maximum. The test for the peak must fail.

**Say it back:** “Below the limit in the samples” is not “below the limit all minute.” Even a complete set of slots cannot see what happened between samples. These are practice readings, not bench measurements or a control or safety rule.

## Update log

- 21 December 2026: Added a window-summary exercise for observed peaks and missing samples; verified offline only.

- 21 December 2026: Added the delayed-reading exercise and checks for timing and reading quality.

[Previous lab — Which order owns the last part?](/labs/industrial-ai/order-handover/) · [Course overview](/labs/industrial-ai/)
