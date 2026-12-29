---
topics: ["problem-solving-operations", "technical-debt-decision"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Technical Debt Decision — Working Skill"
description: "Decide when technical debt should be accepted, contained, paid down, or removed based on business impact, change frequency, risk, and future cost."
permalink: /skill-hub/problem-solving-operations/technical-debt-decision-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

# Technical Debt Decision

Calling everything old "technical debt" is easy. Deciding what deserves money is the actual work.

Use this method when an implementation constraint makes future change, operation, or risk management harder. Separate evidence of recurring cost from guesses about what a rewrite might save. A defect or unsupported product can need immediate action under policy even when it is also recorded as debt.

## Decision steps
1. Describe the debt as a concrete structural limitation, workaround, unsupported dependency, duplication, or complexity source.
2. Explain the business or delivery impact it creates now.
3. Measure frequency: how often does this area change, fail, slow delivery, create manual work, or block architecture choices?
4. Estimate risk of keeping it and risk of changing it.
5. Identify containment options, not only full rewrite.
6. Estimate payoff horizon and dependencies.
7. Decide: accept, monitor, contain, refactor, replace, or retire.
8. Define trigger conditions that change the decision.
9. Record owner and evidence for future review.

## Example: a brittle integration mapping

A fictional team changes a mapping about three times per quarter. Recent change records suggest each change needs roughly four extra engineering hours for manual verification. The observed burden is therefore about twelve hours per quarter under the assumption that the change rate remains similar. That estimate excludes incident impact and may be wrong if the samples are atypical; keep the underlying records and uncertainty visible.

The team could accept the burden until a review date, add a small regression suite around the mapping, refactor the mapping, or replace the integration. Compare the expected reduction in repeated work with implementation effort, testing, delivery interruption, dependencies and migration risk. A full replacement is not automatically justified by a twelve-hour estimate. If an unsupported component creates a security or contractual deadline, address that requirement separately instead of treating the arithmetic as permission to defer.

## Compare decisions, not labels

| Option | When it may fit | Evidence to record |
| --- | --- | --- |
| Accept and review | Low impact and no mandatory remediation deadline | Named risk owner, review date, and a trigger such as rising change frequency |
| Contain | A focused test, monitoring or boundary reduces the immediate exposure | What remains unresolved and who maintains the containment |
| Refactor | A bounded change removes repeated friction | Expected benefit, regression coverage, dependencies and an exit condition |
| Replace or retire | The capability is unsupported, unsuitable, or no longer needed | Migration and data risks, transition cost, rollback or recovery, and ownership |

For each option, state whether the cost is observed, estimated, or unknown. The debt metaphor is a planning aid, not a literal interest rate: some costs arise only when the affected area changes, while others arise from incidents, security exposure, or ongoing manual operations.

## Next action: review the outcome

Record the decision, evidence, assumptions, accountable owner, next review and the event that would change the decision. After action, compare observed change effort or failure rate with the earlier baseline where feasible; do not claim a saving from an estimate alone. Keep unresolved deadlines and dependencies visible in the delivery backlog.

## Output
A **Technical Debt Decision Record** contains debt statement, evidence, cost of carry, change frequency, risk, options, decision, trigger conditions, owner, and review date.

## Lead signal
A Lead can defend why some debt stays. Architecture maturity is not measured by the number of rewrites approved.

## Related work and sources

Use [Release Readiness](/skill-hub/problem-solving-operations/release-readiness-working-skill/) when an improvement changes production, and [Regression Test Planning](/skill-hub/testing-quality-delivery/regression-test-planning-working-skill/) to establish change coverage. Carnegie Mellon SEI describes [identifying and assessing technical debt items](https://www.sei.cmu.edu/library/managing-technical-debt-identify-technical-debt-items/); Martin Fowler discusses the [limits of the debt metaphor](https://martinfowler.com/bliki/TechnicalDebt.html). The example above is an independent illustration, not a measured case study.
