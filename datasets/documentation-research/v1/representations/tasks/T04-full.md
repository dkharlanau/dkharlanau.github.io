# API-RETENTION — Retention review threshold

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Make an example retention threshold visible while keeping deletion approval separate from a calculated age.

## Declared contract

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: age_days > 30 days | match: DELETE_ELIGIBLE | otherwise: KEEP_DATA

Exception: legal_hold = true | result: KEEP_ON_HOLD

Dependencies: none

Owner: Saas policy owner

Source: POL-API-RETENTION | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

Records older than thirty days become eligible for a deletion workflow. A known hold takes priority. If the hold status is unknown, a reviewer needs evidence before using the numeric outcome.

## Worked example

At forty-five days a record is eligible for the workflow. At thirty days it is kept. A record on hold is kept regardless of its age in this model.

## Limits and open questions

The example is not legal advice or a recommended retention period. It does not delete anything, discover hold obligations, or validate geographic residency and contractual commitments.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
