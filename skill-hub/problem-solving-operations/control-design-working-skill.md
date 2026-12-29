---
topics: ["problem-solving-operations", "control-design"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Control Design — Working Skill"
description: "Design preventive, detective, corrective, and compensating controls around important business and technical risks."
permalink: /skill-hub/problem-solving-operations/control-design-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

# Control Design

A control is not the same thing as another approval button. Sometimes the best control is a deterministic rule, a reconciliation, a limit, or a visible exception.

Use this method to make a risk response specific enough to operate and assess. The owner must still apply the organisation's security, financial, privacy, and regulatory requirements; a useful design worksheet does not itself establish compliance.

## Scope and constraints

Apply the method within the organisation’s approved authority, data-handling and regulatory requirements; the examples do not establish compliance.

## Working method
1. State the risk event and business consequence.
2. Identify the cause or condition the control can influence.
3. Decide whether prevention, detection, correction, or compensation is the right control shape.
4. Choose enforcement and detection boundaries deliberately; independent layers can be valuable where a single control may be bypassed or fail.
5. Define evidence, owner, frequency, threshold, and response.
6. Test bypass paths and privileged operations.
7. Define false-positive cost and operational workload.
8. Define how control effectiveness will be measured.
9. Add periodic review so obsolete controls do not become permanent process friction.

## Example: prevent duplicate supplier payments

In a fictional payment process, the risk is that the same invoice is paid twice. A preventive check compares an agreed supplier and invoice identity before a payment is released. A separate reconciliation reviews paid items for duplicates or bypasses, and a named owner investigates exceptions. The exact matching rule must account for valid credit notes, corrections, and legitimate repeated references; a broad match can hold legitimate payments.

Document what happens when the match is uncertain: who may release or reject the item, what evidence is retained, and how the exception is escalated. If a duplicate payment has already occurred, the response may require contacting the supplier and following an approved recovery procedure. A reconciliation alert is detection, not proof that the money was recovered.

## Test design and operation separately

Before relying on the control, examine whether its design covers the stated risk, including alternative entry points and privileged overrides. Then use authorised test cases to check that the implemented rule blocks a representative duplicate, allows a legitimate payment, creates usable evidence, and routes an exception to the right owner. Define what happens if the check or notification is unavailable. Test results describe the cases and period examined; they do not prove all possible bypasses are closed.

For ongoing monitoring, record the population checked, exceptions, false positives, overrides and unresolved items, together with the owner and review period. Investigate whether a low exception count reflects a well-controlled process or a check that is not running.

## Output
A **Control Design Record** contains risk, control objective, control type, trigger, enforcement point, owner, evidence, response, bypass conditions, testing, and effectiveness metric.

## Lead signal
Strong control design reduces risk without quietly destroying throughput, usability, or ownership.

## Related work and source

Use [Data Reconciliation](/skill-hub/problem-solving-operations/data-reconciliation-working-skill/) for comparing outcomes and [Exception Strategy](/skill-hub/problem-solving-operations/exception-strategy-working-skill/) to design the response when a control detects a problem. NIST's [control assessment overview](https://csrc.nist.gov/projects/risk-management/about-rmf/assess-step) explains assessment of security and privacy controls; this page is a general working method and does not claim to reproduce a formal assessment standard.
