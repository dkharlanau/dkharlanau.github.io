# DATA-NULLS — Required-field quality gate

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Explain when an example data batch should be quarantined because too many required values are missing.

## Declared contract

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: null_rate > 0.5 percent | match: QUARANTINE | otherwise: QUALITY_GATE_PASSED

Exception: approved_backfill = true | result: MANUAL_REVIEW

Dependencies: none

Owner: Data policy owner

Source: POL-DATA-NULLS | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The unit is percent, so the threshold means half of one percent. A fraction such as 0.005 is not an interchangeable input without an explicit conversion. Approved backfills follow a review route.

## Worked example

A batch at one percent is quarantined. A batch at exactly 0.5 percent passes this single quality gate. A backfill goes to manual review rather than receiving a silent pass.

## Limits and open questions

The prototype receives a precomputed rate. It does not count rows, validate the denominator, assess bias, or prove that records with populated fields are correct.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# DATA-LATE — Late-arrival replay window

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Help an operator understand which late-arriving data falls inside an invented automatic replay window.

## Declared contract

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: lateness_minutes <= 90 minutes | match: AUTOMATIC_REPLAY_ALLOWED | otherwise: MANUAL_REPLAY_REVIEW

Exception: corrupt_archive = true | result: DO_NOT_REPLAY

Dependencies: DATA-NULLS

Owner: Data policy owner

Source: POL-DATA-LATE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A bounded window limits the amount of historical work a routine replay may touch. A corrupt archive must not be replayed. The quality contract remains a separate prerequisite for data publication.

## Worked example

An event sixty minutes late is inside the window. Exactly ninety minutes is also inside it. Ninety-one minutes needs manual review. A corrupt archive stops replay regardless of age.

## Limits and open questions

This rule does not implement event time, a watermark, duplicate removal, transactional writes, or replay recovery. No pipeline is connected to the demonstrator.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
