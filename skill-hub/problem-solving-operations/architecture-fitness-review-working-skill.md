---
topics: ["problem-solving-operations", "architecture-fitness-review"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Architecture Fitness Review — Working Skill"
description: "Check whether an architecture still satisfies its intended outcomes, quality attributes, boundaries, controls, and operating assumptions after real change."
permalink: /skill-hub/problem-solving-operations/architecture-fitness-review-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

# Architecture Fitness Review

An architecture diagram can remain unchanged while the architecture itself drifts underneath it.

Use this review after a material change, recurring incident, or planned checkpoint to ask whether the decisions and operating assumptions still support the business outcome. It is a structured investigation, not a certification that every failure mode has been eliminated.

## Working method
1. Recover the intended outcomes, constraints, and key architecture decisions.
2. Review current quality attributes and whether workload or business criticality changed.
3. Compare current dependencies, data flows, ownership, controls, and deployment boundaries with the intended model.
4. Review incidents, operational metrics, exception volume, change lead time, and recurring workarounds.
5. Test important architecture principles as observable fitness conditions.
6. Identify drift: accidental coupling, duplicated rules, ownership gaps, hidden manual steps, unsupported technology, or monitoring blind spots.
7. Classify findings as healthy, watch, corrective action, or architecture decision required.
8. Record evidence and the next review trigger.

## Example: a fulfillment dependency becomes critical

A fictional order flow was designed to accept orders even when a notification service is unavailable. A later release makes order acceptance wait for that service. The diagram still looks the same, but the failure behavior has changed. The review compares the original decision with the actual call path and tests a controlled notification outage in a safe environment. If order acceptance now fails, the team records the impact, owner, evidence and a decision: restore the intended fallback or approve and document the new dependency.

The test does not by itself measure production availability or prove that all failure modes are covered. Include representative workload, observation and cleanup in the test plan, and use production evidence where authorised to assess the operational impact.

## Turn an expectation into a reviewable check

| Expected property | Evidence or check | Decision if evidence is missing or fails |
| --- | --- | --- |
| A dependency can fail without stopping order acceptance | Controlled failure test and observed order outcome | Investigate whether implementation or the approved expectation should change |
| A critical integration has a named recovery owner | Current support agreement and an owner walkthrough | Assign an owner or record an operational gap and escalation |
| A business flow meets its agreed freshness objective | Defined data timestamps, scope and observation window | Check measurement coverage, lag and business impact before changing the design |

For each check, name the property, scope, data source, owner, expected result, observation period and response. A failed check is a finding, not necessarily proof of a defect; an unavailable metric is **unknown**, not a pass. Automated tests can catch repeatable violations, while ownership and business assumptions may need a documented review.

## Make the next decision explicit

Separate an intentional, approved change from unexplained drift. For each material finding, record options, consequences, the accountable decision maker, target date and the event that will reopen the review. Link the decision to the evidence and update the architecture record or runbook when the team changes its assumptions.

## Output
An **Architecture Fitness Review** contains intended properties, current evidence, fitness checks, drift findings, risk, action, owner, and review triggers.

## Lead signal
The goal is not architectural purity. The goal is to know whether the system is still fit for the business conditions it now has.

## Related work and source

Use [Service Dependency Mapping](/skill-hub/problem-solving-operations/service-dependency-mapping-working-skill/) to map the path, [Failure Mode / Resilience Review](/skill-hub/problem-solving-operations/failure-mode-resilience-review-working-skill/) to examine recovery, and [Technical Debt Decision](/skill-hub/problem-solving-operations/technical-debt-decision-working-skill/) to compare remediation options. AWS describes its [architecture review process](https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/the-review-process.html); this page is independent working guidance and is not an AWS Well-Architected assessment.
