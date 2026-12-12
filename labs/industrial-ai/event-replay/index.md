---
layout: default
title: "When a machine sends the same event twice"
description: "Replay a factory station log in Python and SQLite. Recover from a lost reply, reconcile late events and explain when an SAP confirmation needs review."
permalink: /labs/industrial-ai/event-replay/
status: draft
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-06
hide_global_cta: true
tags: [manufacturing, idempotency, integration, sqlite]
career_impact: mapped
career_skills:
  - integration-recovery
  - delivery-testing
---

# When a machine sends the same event twice

At shift handover, a station sends observation E3. The receiver saves it, but the reply never reaches the station. The receiver restarts. Then E3 arrives again. As the person responsible for the shift report, would you ask the operator to count another part?

I use this simulation to practise a decision I also face in SAP integration. A sender can know that it sent a message and still have no answer to the question the supervisor actually cares about. My goal is to explain which events still count after a restart and which need someone to investigate. Allow about 30 minutes for the first experiment and another 20 minutes for the durable-sender extension. Use Python 3.11 or later with its standard SQLite module. The ESP32 sketch in Lab 02 prints totals. Here a simulated producer supplies the individual event keys needed for recovery.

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

## Second experiment — Make the sender survive too

The first experiment isolates the receiver and leaves E4 missing. Now deliver all four original parts with a durable sender outbox. Use the same `replay_station.py`, plus [durable_delivery.py](./durable_delivery.py) and [test_durable_delivery.py](./test_durable_delivery.py). The extension imports the existing receiver and journal; it does not introduce a different workshop or a second receiver implementation.

There are two separate SQLite files. The sender stores the original key and payload before delivery, with an acknowledgement flag. The receiver stores the ledger, observation counts and conflicts. Every delivery starts a new Python receiver process, and the sender database is reopened between attempts. A valid accepted or duplicate response marks the outbox record acknowledged. A conflict leaves the event pending for investigation. An acknowledged hold means the observation is stored, not that its order has been resolved.

Use the independent inspection decisions from [Lab 03](/labs/industrial-ai/order-handover/): E1 and E3 passed, E2 passed but has uncertain ownership, and E4 was approved for scrap. The proposed quantities are derived from the receiver ledger and this fixed quality fixture. The receiver's observation counts are not quality decisions or SAP confirmations.

```sh
python3 durable_delivery.py demo
python3 -m unittest -v test_replay_station test_durable_delivery
```

For a repeatable investigation with retained database files, use a new empty directory:

```sh
python3 durable_delivery.py demo --workdir replay-evidence
```

The program refuses to overwrite existing evidence. Do not commit local database files. It uses Python 3.11+ and its standard library. No broker, network or SAP access is needed.

### Predict the result before running

| Failure window | What the retry should find | Safe action |
|---|---|---|
| After ledger insert, before counts update and COMMIT | Neither new record survived | Apply the original observation |
| After COMMIT, before application ACK | The observation and count survived | Recognize the same key; do not increment |

The second failure is especially important: an unsuccessful response is not proof of an unsuccessful transaction. The worker exits with code 71 after the real receiver commits. It sends no ACK. When E1 is retried, the same receiver code opens the same database and recognizes it. A separate exit with code 70 interrupts E3 inside the transaction. E3 is accepted only when it is retried.

Observed run:

```text
E1 crash-after pending: E1,E2,E3,E4
E1 duplicate pending: E2,E3,E4
E2 accepted pending: E3,E4
E2 duplicate pending: E3,E4
E3 crash-before pending: E3,E4
E3 accepted pending: E4
E4 accepted pending: none
```

| Proposed quantity | Naive counting | Protected result |
|---|---:|---:|
| A yield | 2 | 1 |
| B yield | 1 | 1 |
| B scrap | 1 | 1 |
| Hold | 2 | 1 |
| Accounted observations | 6 | 4 |

The naive column is a counterfactual: count every attempt reaching a commit point, including a lost response, but exclude the pre-commit crash. It is not a separate database implementation or a performance benchmark. Seven initial attempts lead to four unique committed observations. A final replay of all four returns four duplicates, changes no quantity and leaves no missing expected ID. The held E2 remains one held observation.

Four additional tests passed locally on 2026-12-06 (Linux, Python 3.13.5, SQLite 3.46.1) with the exact receiver source from the first experiment. They check process exit after commit and sender database reopening, exit before commit and retry, all four outcomes under out-of-order delivery and full replay, and the difference between a missing event and a held event. The existing eight receiver tests remain in the repository suite, including parallel delivery and conflicting payloads. The two sets are complementary.

Try changing the order of the attempts. Can the receiver produce the same proposals? Then explain what happens if you acknowledge an event before the receiver commits. Use a copy of the lab for experiments; restore the original files before testing. In a real system the retry scheduler, backoff, timeout policy, bounded storage, recovery after an actual power cut and the disposition history need their own tests. This local extension uses a fixed journal and scripted attempts, not an autonomous sender or an MQTT protocol implementation.

### Connect the layers without mixing their guarantees

- **ESP32:** the current [station counter sketch](../local-lab/station_counter.ino) only reports raw and accepted press counts. It does not create or persist individual event IDs, nor implement replay. In a hardware design keep the original producer/run identity and event ID with every queued payload across restart. Use a durable sequence or collision-resistant identity, and test queue capacity, clock quality, flash wear and overflow handling. See [Espressif non-volatile storage](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/nvs_flash.html).
- **MQTT:** QoS 1 permits duplicates; QoS 2 describes protocol delivery, not a remote database transaction. The simulator's ACK is an application-level response after COMMIT, not an MQTT PUBACK. See [OASIS MQTT 3.1.1](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html), sections 3.3.1 and 4.3. An actual broker and reconnect test remain open.
- **SAP Digital Manufacturing:** SAP documents shop-floor MQTT connectivity through the Windows-based [Production Connector](https://help.sap.com/docs/PRODUCTION_CONNECTOR/4e745bf0056e451c85002c21a51d2ebc/c3ea282aa19940f58bcbd43b885c025b.html) and operation/phase yield and scrap reporting in the [Order POD](https://help.sap.com/docs/sap-digital-manufacturing/execution/order-pod). An adapter must resolve the actual order, operation, resource and inspection disposition before proposing a posting. Verify the supported API, edition, roles and whether that interface has a usable idempotency or correlation contract. A local SQLite commit cannot atomically commit an independent SAP call. Record pending postings and reconcile an unknown response before retrying. One system must own submission of a confirmation. No SAP DM, SFC, connector or API was tested; Public Edition access does not prove DM access.

Sources checked on 2026-12-06: the references above and [SQLite atomic commit](https://sqlite.org/atomiccommit.html). They establish the concepts, not an end-to-end integration guarantee.

### Skill gate

You pass both experiments when you can reproduce the protected result, explain both crash windows, distinguish transport delivery from a stored observation and a posted business confirmation, and show why E2 still needs a decision. For transfer, design an identity that accepts a new part after a station reboot while recognizing yesterday's delayed retry. Explain how you would reconcile a pending queue, retain conflict evidence, and avoid a duplicate manual confirmation. A passing test is evidence of the software behavior, not evidence of hardware or SAP skill.

## Take the same question into SAP

Suppose an integration sent a production order confirmation and lost the reply. The receiver's SQLite commit cannot establish what SAP saved. Keep the outcome open and retain the request reference. In a test tenant with suitable access, start with an existing time ticket confirmation. SAP documents a read operation for an individual production order confirmation using its confirmation group and count (`ConfirmationGroup` and `ConfirmationCount`). Check your tenant's release and access before using that route. [SAP S/4HANA Cloud Public Edition, time ticket confirmation](https://help.sap.com/docs/SAP_S4HANA_CLOUD/d35113ee62644d3abee1aaec148291d9/a1f8c8c3e63d4dac90c198d1d0506676.html)

If the lost reply contained those identifiers, look for a trusted link between the original request and a target record. Two confirmations for the same quantity and operation may both be valid. If the records cannot be matched, keep the request open for the integration and production owners. A second submission needs a verified deduplication guarantee for that operation or reliable evidence that the first request did not post. This optional exercise uses a read operation. The local simulation creates no SAP confirmations.

## Give a 30-second handover

Record a short answer before reading mine. Explain what the team can count now, who owns the exceptions, and what would make you change the report.

> I can assign one observation to each order. One reading crosses the handover, so I need the shift lead to check which order was running. I kept both versions of the changed record for the station owner. One expected event is still missing. I would ask for that original event again under the same key and leave the production totals open until we reconcile the evidence.

For a second round, suppose the station restarts, resets its sequence and produces a new E1 for a different part. The next shift also receives a delayed copy of yesterday's E1. Design a key that accepts the new observation and still recognises the retry. Then remove the station's list of expected events. Which line in your handover would you have to change?

[Previous lab — Which order owns the last part?](/labs/industrial-ai/order-handover/) · [Course overview](/labs/industrial-ai/)
