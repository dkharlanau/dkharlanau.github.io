# API-RATE — Shared API request limit

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Explain a shared-plan request limit so support and integration teams can reason about an example client configuration.

## Declared contract

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: requests_per_minute > 120 requests/min | match: THROTTLE | otherwise: WITHIN_LIMIT

Exception: dedicated_plan = true | result: USE_PLAN_CONTRACT

Dependencies: none

Owner: Saas policy owner

Source: POL-API-RATE | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

The numeric input is the count in one already defined measurement window. Requests above the boundary are throttled. Dedicated plans use their own contract and must not inherit a default silently.

## Worked example

A count of two hundred requests exceeds the limit. A count of exactly one hundred and twenty is still inside it. A dedicated-plan client is routed to its own contract.

## Limits and open questions

Window alignment, burst handling, distributed counters, concurrency, and the exact HTTP response are not implemented. This is an invented product policy, not a claim about a cloud provider.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.

---

# API-RETRY — Retry attempt limit

This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.

## Purpose

Show a bounded retry decision for a caller that already knows the operation and its current attempt number.

## Declared contract

Domain: saas

Scope: market=GLOBAL; environment=production; release=2026.1

Rule: attempt_number <= 3 attempts | match: RETRY_ALLOWED | otherwise: STOP_RETRYING

Exception: unsafe_operation = true | result: DO_NOT_RETRY

Dependencies: API-RATE

Owner: Saas policy owner

Source: POL-API-RETRY | revision: 1

Effective: 2026-12-01 | review by: 2027-03-01

Status: synthetic contract; actual runtime NOT_TESTED.

## Reasoning

A permitted attempt must also respect the shared API limit. An operation classified as unsafe must not be repeated through this generic rule. The caller must supply that classification explicitly.

## Worked example

Attempts two and three can proceed in the numeric model. Attempt four stops. If the operation is unsafe, the exception prevents a retry even on attempt one.

## Limits and open questions

The model does not establish idempotency, inspect HTTP methods, schedule a backoff, or prove that a prior request failed. An incorrect unsafe-operation flag remains an input-quality risk.

The rule and all values in this document are synthetic. Discuss an unclear case with the named owner before adapting it.
