---
layout: default
title: "From AI Coding to an Agentic SDLC: Who Owns the Release?"
description: "A practical architecture and leadership lesson on scaling coding agents through specifications, evidence, controls and delivery ownership."
permalink: /labs/ai-ready/video-lessons/agentic-sdlc-governance/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review release ownership, review queue, change contract and business outcome metrics; original design, not a vendor implementation claim. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "govern agentic software delivery and release ownership"
last_modified_at: 2026-12-21
hide_global_cta: true
tags: [ai, sdlc, software-factory, governance, release, leadership]
career_impact: mapped
career_skills: [delivery-cicd, lead-evidence, lead-team]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agentic-sdlc-governance.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Rollback Does Not Empty the Queue"
    url: "/labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/"
  - type: "same_domain"
    title: "AI Ready — Agent Architecture"
    url: "/labs/ai-ready/agent-architecture/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
# ai-discovery-managed:end
---
[AI Ready](/labs/ai-ready/) / [Video Lessons](/labs/ai-ready/video-lessons/)

# From AI Coding to an Agentic SDLC: Who Owns the Release?

*The bottleneck moves from writing code to deciding what can safely ship.*

**Source boundary:** Original analysis of themes in the confirmed [AI Native DevCon 2026 agenda](https://tessl.io/devcon): “From AI Coding to the Agentic SDLC: Booking.com's Journey Toward Autonomous Software Delivery” (Valerio Panzica), “1,000 Coding Agents, One Main” (Patrick Debois), “Minimize Review and Increase Trust: A Verification-Aware Process for Agentic Programming” (Fernanda Graciolli and Nada Amin), and “More Team Automation, Less Agent Autonomy” (Katharina Dzialets). **This is not a recap of the presentations or a claim that these organizations use the design below.**

## The change in economics

Imagine that an agent can prepare 50 code changes in a day. That sounds like a productivity win. But your team can safely review only five. You have not solved the delivery problem. You have moved the queue.

The right unit of productivity is **verified, useful change reaching its intended outcome**, not lines of code, number of PRs or agent-hours.

## Compare the cost of an accepted change

A leadership decision needs the whole delivery path. Include implementation, review, test maintenance, corrections, release preparation and the work after an escaped defect. Compare changes of similar risk and scope that meet the same acceptance standard. A team may deliver the first draft faster and still spend more time getting it accepted.

Consider a fictional team completing ten comparable changes. The numbers are invented and are not measurements from a client or this site.

| Work over the comparison period | Existing approach | Agent-assisted approach |
| --- | ---: | ---: |
| Implementation | 35 hours | 20 hours |
| Review and verification | 10 hours | 20 hours |
| Corrections before acceptance | 5 hours | 15 hours |
| Total team work | 50 hours | 55 hours |
| Work per accepted change | 5 hours | 5.5 hours |

Both approaches deliver ten accepted changes in this illustration. The agent-assisted team saves 15 implementation hours, but review and corrections add 20 hours. Its total is five hours higher. Waiting time in a queue is separate from the person-hours in the table, and defects found after acceptance are not included. If the assisted changes have a different risk profile or acceptance quality, the comparison is incomplete.

[DORA's 2026 analysis](https://dora.dev/insights/balancing-ai-tensions/) describes verification and review overhead in 1,110 open-ended responses from Google software engineers. It is qualitative research about that population, not a measurement of this fictional team. In a [2025 METR trial](https://arxiv.org/abs/2507.09089), 16 experienced open-source developers completed 246 tasks in familiar repositories; the tested AI tools increased completion time in that setting. METR later reported that [selection and measurement problems limited its follow-up study](https://metr.org/blog/2026-02-24-uplift-update/). These findings do not determine the effect of current agents on a particular enterprise team.

## What I would measure before changing the team

1. **Choose the work.** Compare a defined set of task types, such as mapping validations or routine interface changes. Record the owner, business acceptance condition and changes that are out of scope.
2. **Keep quality comparable.** Use the same acceptance tests, review requirements and release criteria. Track escaped defects and reversions after release separately from pre-release corrections.
3. **Include people’s time.** Measure the team's implementation, review, testing, correction and coordination effort. Record elapsed wait separately. Include the time spent maintaining fixtures and tool access.
4. **Preserve learning and recovery.** Check that more than one person can explain the change, diagnose a failed test and restore the previous release. Give less-experienced engineers supervised opportunities to practise those skills.
5. **Review the decision.** Agree on a review date and a stop condition before increasing agent-generated work. A worsening review queue or an unowned release is a reason to inspect the workflow and pause expansion where needed.

Use aggregated team-level observations and agree on appropriate access and retention before collecting detailed work records. Released capacity becomes a cash saving only when spending actually changes. Otherwise, name the valuable work the team can perform with the time and check whether it happens. Avoid inferring individual performance or staffing needs from a small, mixed set of tasks.

**Source check:** The DORA and METR publications above were checked on 21 December 2026. The comparison and management approach are illustrative.

## The five ownership boundaries

| Boundary | Human or system owner | What the agent can contribute |
| --- | --- | --- |
| Business intent | Product owner / functional lead | Draft acceptance criteria and expose ambiguities |
| Design | Solution architect | Compare options, dependencies and risks |
| Implementation | Engineering owner | Generate bounded code changes and tests |
| Verification | CI + independent reviewer | Prepare fixtures, inspect failures, propose fixes |
| Release and operations | Release owner / support | Build release notes, monitor signals, prepare rollback |

These responsibilities can be delegated differently in different organizations, but **accountability must remain explicit**. “The agent did it” is not an ownership model.

## A change contract worth versioning

~~~yaml
change_id: SYN-VALIDATION-017
business_goal: "Reject missing mandatory mapping before upload"
owner: "data-migration-lead"
scope:
  allowed_paths: ["src/validator.py", "tests/test_validator.py"]
  forbidden: ["production-secrets", "deployment-config"]
acceptance:
  - "unknown mappings produce an explicit error"
  - "upload template columns remain unchanged"
  - "golden fixtures pass on the final commit"
review:
  required: true
release:
  mode: "manual"
  rollback: "revert commit and restore previous validator version"
~~~

This is a **sample contract**, not a supported schema of any vendor's coding agent. It becomes useful only when CI or policy software enforces the relevant rules.

## The PR is not the outcome

A successful pull request can still fail to improve the business process. Build a traceable chain:

~~~text
Business problem
  -> accepted requirement
  -> architecture decision
  -> change contract
  -> code + tests
  -> CI evidence on exact SHA
  -> approved release
  -> production observation
  -> business acceptance
~~~

The chain does not need a heavyweight graph database. A small manifest, stable identifiers and normal GitHub/CI artifacts may be enough. Add a graph when cross-repository traceability and dependency queries become too expensive otherwise.

## Measure the whole delivery system

A useful scorecard includes **lead time to accepted change**, change failure rate, time to restore service, review queue age, escaped defects, and the proportion of claims supported by exact test evidence.

Avoid using “number of AI-generated PRs” as the north-star metric. A hundred trivial PRs can consume more reviewer time than they save.

## 45-minute architect workshop

You lead an SAP-adjacent data migration team. The team introduces a coding agent for mapping scripts and validators. After two weeks, code throughput triples but UAT defect volume increases.

Do not immediately ban the agent or buy a stronger model. Ask: Which requirements are ambiguous? Which golden cases are missing? Did tests run on the final SHA? Who approves changes to mapping semantics? Which defects came from the agent, and which existed before?

Produce a **two-week correction plan**: freeze broad refactors, define a small change envelope, expand business regression fixtures, require exact-SHA evidence and review results before restoring autonomy.

**Lead interview question:** *“How would you scale AI-assisted engineering without turning your senior engineers into full-time reviewers?”* A strong answer will discuss task selection, automated checks, risk tiers, explicit ownership and meaningful outcome metrics.

**Related:** [Evidence-Backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Build and Operate](/labs/ai-ready/build-operate/) · [Agent Skills Supply Chain](/labs/ai-ready/video-lessons/agent-skills-supply-chain/).

*Agent-reviewed educational design; all implementation contracts and SAP examples are synthetic.*
