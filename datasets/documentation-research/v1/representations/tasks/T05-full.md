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

# DATA-FRESH — Publication freshness gate

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

State the allowed age of data before a publisher considers it fresh enough for the example consumer.

## Declared contract

Domain: data

Scope: market=EU; environment=production; release=2026.1

Rule: age_hours <= 6 hours | match: FRESHNESS_GATE_PASSED | otherwise: STALE

Exception: maintenance_window = true | result: PUBLISH_BLOCKED

Dependencies: DATA-NULLS

Owner: Data policy owner

Source: POL-DATA-FRESH | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

Fresh data can still be incorrect, which is why the quality-gate contract is required context. A maintenance window blocks publication even if the age is acceptable. Passing freshness alone does not authorize publication.

## Worked example

Data aged two hours passes the freshness condition. Exactly six hours also passes. At 6.01 hours the data is stale. The maintenance exception overrides those comparisons.

## Limits and open questions

The model does not inspect lineage, synchronize clocks, or check the upstream system. It evaluates a supplied age and keeps dependency decisions separate.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
