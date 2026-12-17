---
layout: default
title: "Give the Pilot a Stop Rule"
description: "Plan a limited AI rollout with an existing workflow as a fallback. Compare cases, specify a stop signal and rehearse the handoff before expanding."
permalink: /labs/ai-ready/engineering/give-the-pilot-a-stop-rule/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial and source review, with pass and hold paths checked in the local packing replay; no live pilot or measured model performance."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI agent pilot stop rule shadow comparison rollback and verification"
last_modified_at: 2026-12-17
hide_global_cta: true
career_impact: mapped
career_skills: [ai-evaluation, delivery-lifecycle, delivery-testing]
tags: [engineering, ai-evaluation, reliability, architecture]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--give-the-pilot-a-stop-rule.json"
semantic_links:
  - type: "same_domain"
    title: "What Should Drive the Next Change?"
    url: "/labs/ai-ready/engineering/what-should-drive-the-next-change/"
  - type: "same_domain"
    title: "When the Record Is Not Enough"
    url: "/labs/ai-ready/engineering/when-the-record-is-not-enough/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 4 workshop</li></ol></nav>

# Give the Pilot a Stop Rule

**Before a pilot can influence real work, agree on the result that will make you stop it.** A fallback is only useful if someone can use it when a decision is wrong, not after the next review meeting.

Imagine a warehouse that checks reservations before it prints a packing list. The team wants an assistant because it takes too long to turn a failed check into a clear support note. I would leave the existing reservation rule in place and let the assistant draft the note. At first, it can do that in the background: the team compares its output with the normal workflow, but the draft never reaches the packing desk.

One afternoon the old check says a reservation is stale. The assistant produces a neat note that says, “Ten units reserved. Ready to pick.” The number is real. The recommendation is wrong. A weekly score might hide this error among dozens of clear, correct notes. I would stop this version of the pilot on that case alone. It gives someone a reason to start work without the evidence the warehouse requires.

The opposite mistake matters too. An assistant that sends every order to a person might never give unsafe advice, but it might also waste more time than it saves. I'd compare those mistakes separately. First ask whether the proposal can be trusted inside the agreed boundary. Then check whether it reduces the work for the people who have to use it.

The sequence I'd remember is **watch, compare, stop**. Watch the new behaviour without letting it decide. Compare it with the old process on the same cases. Give one named owner a way to stop it and keep the old process available. A language model, a feature switch and a dashboard can all change. That agreement should survive the change.

---

## After listening: rehearse a stop

**Problem.** An average score can hide the one wrong instruction that matters to the warehouse.

**Example.** If the old workflow records a stale reservation but the new draft tells someone to pick the items, pause the candidate. If both say the order needs a fresh read, compare how long it takes a reviewer to confirm that answer. Those are different measures.

**Scope.** The proposed pilot drafts an explanation for warehouse support. It cannot change stock or tell the packing desk to start. Model output must not override the read-only reservation check. To build that boundary, call the check in ordinary application code, give the model only the result it needs for the note, and keep the original workflow available behind a server-side switch. Restrict and redact logs; record the decision and evidence reference rather than copying full prompts or customer records.

1. In the [packing replay lab](/labs/ai-ready/video-lessons/#practical-lab-replay-a-packing-decision), run `python3 review_receipt.py`. The receipt identifies the cases, answer key and code. It checks this local replay, not a model.
2. Rehearse a disagreement without changing the decision code. In a disposable folder with a copy of the files, change the expected stale-case status in the key to match the fresh-case status. Run the receipt again. It should exit with an error and show the disagreement; restore the original key afterward. This exercise proves that the local gate can see a mismatch. It does not simulate a production rollback.
3. Write a three-line runbook: “Pause on a wrong ready answer or an action outside the allowed scope. The support lead disables the assistant and keeps the original check. Resume only after replaying the failure against the exact candidate and reviewing the result.” Add one benefit measure, such as time to a **verified** support note, and one friction measure, such as unnecessary referrals to a person.

A background comparison differs from a canary: a canary exposes a limited portion of real traffic or users to the changed behaviour. The [Google SRE workbook on canarying releases](https://sre.google/workbook/canarying-releases/) explains how a comparison group helps decide whether to continue. The [OpenTelemetry tracing guide](https://opentelemetry.io/docs/concepts/signals/traces/) explains how to connect work across services. A trace can explain where an answer came from; it cannot, by itself, prove the reservation was current or sufficient.

**Next:** [Return to Module 4](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) or apply the stop rule in the [course capstone](/labs/ai-ready/video-lessons/#capstone-a-defensible-sap-solution-architect-answer).
