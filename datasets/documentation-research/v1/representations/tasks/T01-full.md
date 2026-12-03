# COM-APPROVAL — Order approval threshold

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Give an order reviewer a clear boundary for when an external order needs an additional approval in the example market.

## Declared contract

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: amount >= 10000 EUR | match: APPROVAL_REQUIRED | otherwise: NO_APPROVAL_REQUIRED

Exception: internal_order = true | result: EXEMPT

Dependencies: none

Owner: Commerce policy owner

Source: POL-COM-APPROVAL | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A threshold is useful only when the amount basis, currency, comparison operator, and exception are visible together. A reference to a threshold without these conditions can lead to a different decision.

## Worked example

An external order for EUR 12,000 needs approval. An order for exactly EUR 10,000 also needs approval. An internal order is exempt under this invented policy.

## Limits and open questions

The amount is an input to this example; tax calculation, credit checks, exchange rates, and the identity of an approver are not modeled. This is not standard SAP behavior.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# COM-RELEASE — Review delayed orders

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Identify delayed orders for an expediter to review without treating the age of an order as permission to release it.

## Declared contract

Domain: commerce

Scope: market=DE; environment=production; release=2026.1

Rule: order_age > 2 days | match: EXPEDITE_REVIEW | otherwise: KEEP_STANDARD_QUEUE

Exception: payment_hold = true | result: DO_NOT_EXPEDITE

Dependencies: COM-APPROVAL

Owner: Commerce policy owner

Source: POL-COM-RELEASE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

An order older than two days enters a review queue. An active payment hold overrides that route. The separate approval contract must also be checked; the age rule does not replace it.

## Worked example

An order aged three days enters expedite review. An order aged exactly two days stays in the standard queue. A payment hold prevents expedition in either case.

## Limits and open questions

The rule does not reserve stock, change a delivery date, release a credit block, or bypass another approval. Its dependency is related required context, not a second outcome silently evaluated by this prototype.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
