---
topics: ["problem-solving-operations", "exception-strategy"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Exception Strategy — Working Skill"
description: "Choose how to handle a failed business step in context. Decide when to retry, escalate or wait for an owner to correct the record."
permalink: /skill-hub/problem-solving-operations/exception-strategy-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

# Exception Strategy

A process is not designed when only the happy path has a diagram.

Use this method when a workflow crosses systems or teams and an unsuccessful step can leave a business item waiting, duplicated, partly completed, or in an unknown state. The goal is an agreed response for likely exceptions and a route for cases the design did not anticipate.

## Working method
1. Define the normal path and business completion state.
2. Enumerate expected exception classes: validation, missing data, authorization, dependency outage, timeout, duplicate, sequencing, partial completion, business rejection, and manual hold.
3. Separate expected exceptions from unknown failures.
4. Define detection and evidence for every important class.
5. Define whether the response is reject, hold, retry, compensate, reroute, correct-and-resubmit, approve, or escalate.
6. Define ownership and decision rights.
7. Define idempotency and duplicate protection before enabling automatic retries.
8. Define maximum retry or waiting boundaries.
9. Define reconciliation for partial or uncertain outcomes.
10. Feed recurring exceptions into root-cause analysis or process redesign rather than treating permanent workarounds as normal operations.

## Choose the response from evidence

| Observation | Starting response | What still needs a decision |
| --- | --- | --- |
| Required value is missing | Hold or reject with a reason the owner can act on | Who can correct the source, and whether resubmission changes the business key |
| Dependency is temporarily unavailable | Consider bounded retries with delay | Whether the operation is safe to repeat, when to stop, and who owns the backlog |
| Request times out after sending | Treat the target outcome as unknown | How to check for a completed side effect before retry or compensation |
| One step succeeded and the next failed | Preserve the state and route to the process owner | Whether to continue, compensate, or hold; which actions cannot be undone |
| Failure does not match a known class | Capture safe evidence and escalate | Who can investigate and how long the case may wait |

These are starting points, not automatic decisions. A retry can make a transient outage worse, and a compensating action is a new business operation that may itself fail or be unable to reverse an external effect.

## Example: an order is reserved but not confirmed

In a fictional order flow, inventory is reserved and a later confirmation request times out. The strategy identifies the order key, reservation ID, request ID, current state, and deadline for a decision. The support owner checks whether the target created the confirmation before attempting another request. If the confirmation exists, the team repairs the missing handoff; if it did not occur and repeating the request is safe under the contract, the team follows the approved retry policy. An uncertain outcome stays on hold for investigation.

If the business elects to cancel, releasing the reservation may be the compensating action, but only after checking that fulfillment has not progressed. The owner records the action and confirms the final reservation and order states. Sending a retry or moving a message to an exception queue is not, on its own, business closure.

## Record and review the outcome

For each class, document its trigger, evidence, allowed action, responsible owner, escalation point, maximum waiting or retry boundary, and closure evidence. Record policy versions and unresolved cases. Review age, recurrence and business impact alongside counts; an empty queue does not establish that all downstream outcomes are correct. Keep sensitive data out of shared incident records unless it is necessary and appropriately protected.

## Output
An **Exception Strategy Record** contains exception classes, detection, action, owner, retry/compensation policy, evidence, escalation, and closure criteria.

## Related work and sources

Use [Batch & Queue Troubleshooting](/skill-hub/problem-solving-operations/batch-queue-troubleshooting-working-skill/) to investigate stalled work, [End-to-End Flow Trace](/skill-hub/problem-solving-operations/end-to-end-flow-trace-working-skill/) to follow the business object, and [Data Reconciliation](/skill-hub/problem-solving-operations/data-reconciliation-working-skill/) to verify state across systems.

AWS describes [retry with backoff](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/retry-backoff.html) for transient faults and its idempotency considerations. Microsoft describes [compensating transactions](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction), including actions that cannot simply be undone. The example and decision framework above are independent working guidance; apply the actual process and interface rules.
