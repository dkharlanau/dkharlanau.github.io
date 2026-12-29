---
topics: ["problem-solving-operations", "solution-option-evaluation"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Solution Option Evaluation — Working Skill"
description: "Compare options against required outcomes, constraints, cost and risk. Record the evidence behind the choice and what would change it."
permalink: /skill-hub/problem-solving-operations/solution-option-evaluation-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

# Solution Option Evaluation

Architects, product owners and delivery teams can use this method to make an important choice visible before committing to a solution.

## When to use it
Use this skill when a team has several technical or process directions, when a vendor is being selected too early, or when a proposal sounds attractive but its trade-offs are still hidden.

## Evaluation steps
1. State the business outcome and the decision to make.
2. Separate hard constraints from preferences and assumptions.
3. Define evaluation criteria before scoring options: capability fit, data fit, integration fit, security, operability, resilience, cost, delivery effort, reversibility, and organizational fit.
4. Create materially different options and, where relevant, include the current approach as a baseline. Two products using the same system shape may still differ in cost or operations, but do not represent two distinct architectures.
5. Record benefits, disadvantages, dependencies, failure modes, migration impact, and operational tax for every option.
6. Use evidence where possible. Mark estimates and assumptions explicitly.
7. Identify irreversible or expensive commitments.
8. If using weighted criteria, explain the weights and test whether plausible changes to scores or assumptions change the ranking.
9. Record the preferred option, rejected options, decision owner, evidence gaps, and conditions that could reverse the decision.

## Decision rules
Do not hide a veto condition inside a weighted score. A legal, security, or mandatory business constraint can disqualify an option regardless of its average score. Avoid false precision: a score of 4.2 is not knowledge if the evidence is weak.

## Example: improving an integration
A team can keep its current scheduled file exchange, improve its monitoring, or introduce an event-driven interface. Suppose a business requirement allows a four-hour delay, while the existing exchange runs every hour. An event-driven design may reduce latency but adds delivery, replay and monitoring responsibilities. Compare the cost and failure handling of each option against the agreed requirement; if the allowed delay later falls to minutes, revisit the decision. This is a hypothetical example, not a recommendation for every integration.

## Next action and output
Use this site's **Solution Option Evaluation Record** as a working format: decision and owner; baseline and alternatives; non-negotiable constraints; evidence and assumptions; comparable benefits, costs and risks; recommendation; unresolved questions; and a date or trigger for review. A decision can remain open when the evidence does not separate the options.

The UK government's [multi-criteria appraisal guidance](https://www.gov.uk/government/publications/green-book-supplementary-guidance-multi-criteria-decision-analysis/use-of-multi-criteria-decision-analysis-in-options-appraisal-of-economic-cases) explains sensitivity testing in public-sector economic appraisal. The working method here adapts that principle for solution decisions; it does not claim to implement the government's full appraisal process.

## Lead signal
A strong answer explains why an option wins, what it costs, what risk remains, and what would make the team reconsider. A weak answer names a technology and then invents reasons after the fact.

## Related skills
- [Option Comparison Matrix](/skill-hub/decision-validation/option-comparison-matrix-working-skill/) — a tool for making scoring assumptions explicit.
- [Assumption and Constraint Mapping](/skill-hub/business-analysis/assumption-constraint-mapping-working-skill/) — separate facts, assumptions and vetoes.
- [Non-Functional Requirements](/skill-hub/problem-solving-operations/non-functional-requirements-working-skill/)
- [Decision Facilitation](/skill-hub/problem-solving-operations/decision-facilitation-working-skill/)
- [Architecture Decision Record](/skill-hub/architecture/architecture-decision-record-working-skill/)
- [Failure Mode / Resilience Review](/skill-hub/problem-solving-operations/failure-mode-resilience-review-working-skill/)
