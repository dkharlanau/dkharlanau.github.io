---
layout: course-lesson
title: "Not Every Agent Decision Needs a Language Model"
description: "A practical route from rules to classifiers to LLMs, inspired by recursive decision models, with an SAP exception-routing exercise."
permalink: /labs/ai-ready/video-lessons/decision-models-before-llms/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review deterministic routing, calibrated classifiers, abstention and authorization separation; RDM remains speaker research. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "when to use rules classifiers or LLMs in enterprise agents"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, decision-models, classifiers, routing, cost, latency, sap, video-learning]
career_impact: mapped
career_skills: [ai-business-value, ai-evaluation, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--decision-models-before-llms.json"
semantic_links:
  - type: "same_domain"
    title: "Your Self-Hosted LLM Must Learn to Say No"
    url: "/labs/ai-ready/video-lessons/llm-admission-control/"
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "Follow One Request Before You Change the Model"
    url: "/labs/ai-ready/engineering/observability/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
# ai-discovery-managed:end
---
# Not Every Agent Decision Needs a Language Model

**Choose the simplest method you can test for each decision.** An application can use a fixed rule for one step, a classifier for another, and a language model for the part that needs investigation. The problem starts when routing, diagnosis and approval all look like one decision. A good guess about which team should look first is not proof of what went wrong, and it is not permission to fix it.

## Three messages in the same inbox

An operations team receives support requests about shipments. The first message comes with a record from the integration service. It says a shipment update was rejected because a required reference was missing. The team already has a checklist for that status. To route the request, a program can read the status and open the checklist. There is no useful second opinion for a language model to offer on that step. We have a decision the team has agreed and evidence the application can read.

The second message says, “The warehouse isn't seeing orders from our new branch.” There's no error code. A support specialist may have a rough idea of which team should look first, but the words alone don't tell us what failed. Has the order been created at the source? Do we know the new branch's reference in the receiving system? Is the user looking at the right warehouse? If the next decision is only which team should take a first look, that's a smaller job than diagnosing the incident.

A classifier can help with that smaller job. It suggests a label from an agreed list, such as order entry, integration or warehouse support. Start with examples marked by the people who handle the inbox. A small classification model or even a few simple text rules may be enough if these labels are stable. Keep an option for cases that don't fit. If the model has to choose a label for every message, it will send something somewhere even when the person didn't give it enough to go on.

Now consider a third message. The source has the order, the integration service says it delivered an update, and the warehouse still sees nothing. Picking a team isn't enough here. Someone needs to compare the evidence and decide which fact to check next. A language model can help frame that investigation, especially when the notes aren't written in one standard format. I would let it propose a read-only check and show which record led to the suggestion. It doesn't get to correct the order or declare the incident closed just because it's helping with the investigation.

## Build a route for the cases you cannot settle

I would keep the boundary between those steps visible in the application. A known failure status goes to the agreed checklist. A text classification can suggest a queue, and the application records that it was a suggestion. A harder case gets an evidence check or a handoff to support. If there isn't enough evidence to act, give the next person the last confirmed fact and the first question that's still open.

That last route is part of the design. Suppose the suggestion from the classifier is “integration”, but the order record shows the source never created any order. I would give the verified record more weight. Conversely, a classifier that sends nearly everything to people might avoid routing errors but add no value. Both failure modes belong in the test, not just the one that looks bad on a dashboard.

Here is the comparison I'd run. Start with the fixed routing rule and a handoff for everything else. Run the same saved tickets again with the classifier added, while keeping the destination list the same. Ask the reviewer to mark the right first owner from the evidence before seeing either recommendation. Then count accepted routes, cases sent back, and time until the right team can start work. Review both cases where automation helped and cases where it added a handoff. Include a rare but urgent case and a message that does not belong in this inbox at all. If the common cases move faster, but the rare urgent case goes to a slow queue, the average doesn't settle the decision. Look at what you can do to keep that urgent case visible before expanding the pilot.

A good result might be to stop after the rule and a clear handoff. It might also be to keep the classifier for a few common categories and use a language model only when someone needs help checking evidence. The shortcut I use is **check with code, sort with a classifier, investigate with a model.** If none can settle the question from the available facts, the right next step is a useful handoff.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. In the same inbox you find a known failed status, an unclear message and a request to change an order. Explain what you would give to a rule, a classifier and a language model.

<details>
<summary>What to listen for in your answer</summary>
<p>Route the known status with code. Use a classifier to suggest a category for an unclear message and a model to help investigate open cases. Keep permission for a write outside both; hand off if the evidence won't support a decision.</p>
</details>

**Source:** Raymond Weitekamp (OpenProse), *“Your Agent Doesn't Need an LLM for Every Decision”*, AI Engineer, 10 November 2026 (52 min). [Searchable transcript](https://ainotes.us/summary/your-agent-doesn-t-need-an-llm-for-every-decision-raymond-weitekamp-openprose) · [AI Engineer channel](https://www.youtube.com/@aiDotEngineer).

## The core distinction

The speaker introduces **recursive decision models (RDMs)**, drawing from fast selection/classification models and recursive-agent ideas. The proposed architecture can ask a small decision model to select an option, call another bounded decision, or delegate an open-ended subtask to an LLM. Context stays outside each small decision call and is supplied selectively.

The presenter uses game and interactive-control demonstrations to illustrate the concept. These are research demonstrations, not evidence of production ERP reliability or a generally available “no-LLM enterprise agent” platform.

| Task | Preferred starting point | Reason |
| --- | --- | --- |
| Check whether a required field exists | Deterministic rule | Exact, cheap and explainable. |
| Compare two source/target values | Deterministic code | Equality should not depend on a model. |
| Route an ambiguous short incident description | Tested classifier | Bounded options, potentially low latency. |
| Explore several plausible root causes | Bounded LLM with source reads | Next evidence step is uncertain. |
| Generate a business-readable incident summary | LLM after validation | Free-form explanation is useful. |
| Execute an SAP update | Authorized deterministic workflow | A model decision is not execution permission. |

A rule is not the same thing as a decision model. Start with ordinary code when the condition is fully specified. Use a classifier only when the input ambiguity makes static rules inadequate.

## Example: a three-stage incident router

~~~text
Incoming incident
  -> Rule gate
       invalid ID?                  -> reject
       explicit processing failure? -> known diagnostic workflow
       ambiguous description?       -> classifier
  -> Classifier with allowed labels
       master_data / configuration / integration / unknown
  -> Confidence and evidence gate
       high enough on tested data?  -> selected read-only workflow
       otherwise                    -> LLM-assisted analysis or human triage
  -> Verified result with source references
~~~

Do not hardcode an arbitrary confidence threshold and call it “safe”. Calibrate routing on representative test cases, include out-of-distribution examples, monitor false routing, and keep an **abstain** state. A very confident model can still be wrong.

## One small contract

~~~json
{
  "incident_id": "SYN-057",
  "rule_result": "unresolved",
  "classifier": {
    "label": "integration",
    "score": 0.71,
    "calibrated": false
  },
  "routing_decision": "human_or_llm_review",
  "allowed_actions": ["read_message_status", "read_business_object"],
  "write_allowed": false
}
~~~

This is a synthetic output for an architecture exercise, not the API of the research system or SAP. The score is deliberately **not** treated as a production probability until calibration has been established.

## Why recursive decisions can go wrong

The approach may lower per-step latency, but recursion creates its own costs: depth limits, context slicing, error accumulation, hidden sub-decisions and operational complexity. A small classifier that misroutes a serious incident can create more work than one good LLM call.

For SAP, the expensive failure is not merely a wrong sentence. It is a wrong business action based on incorrectly classified evidence. A router should **never** bypass the authorization and business control layer.

## Try it: route six incidents without a model

Use four routes: **rule**, **classification**, **investigate**, or **ask first**. A rule uses a trusted field. Classification suggests a category for a person; it doesn't decide a fix. Investigation is read-only. Cover the key and choose a route for each incident.

1. The order ID is present and the connector returns a verified processing failure.
2. The incident says “The postcode is blank in the customer record.” There is no matching code in the ticket, but a likely team would help.
3. The ticket says “This order went to the wrong warehouse.” Two authorized systems are available, and the records disagree.
4. The message says “It's broken again,” without an order number or process name.
5. The reservation record is current and shows zero units reserved for the confirmed order.
6. The same sentence as case 2 appears, but now the sender asks the assistant to update the customer record.

**Answer key.** Use a rule for 1 and 5: the trusted fields already support the next step. Suggest a master-data category for 2, for review only. Investigate 3 by finding which record owns the warehouse decision and checking the versions. Ask for a reference in 4. In 6 you may still suggest a category, but you cannot authorize the requested change from the wording. Hand it to the approval workflow. The route and the right to act are two different decisions.

A sheet or even paper is enough for this pass. If a classifier later reduces triage effort on an unseen set, use it for that narrow job. Compare an LLM only where the next read depends on what earlier checks reveal. Keep the same permission checks either way.

## Take it further: compare three routing designs

Create 30 practice incidents: ten master-data defects, ten configuration or process-rule defects, and ten integration failures. Write some descriptions that sound alike even though they belong to different categories. Reserve new examples for a final check after you have made your routing choices.

Evaluate three implementations on the **same cases**:

1. Hand-written rules with an `unknown` fallback.
2. Rules plus a constrained classifier.
3. Rules plus a bounded LLM investigation.

Record routing accuracy, dangerous false classifications, abstentions, time, tool calls, provider cost and reviewer interventions. A higher accuracy score is not enough if the design increases unauthorized writes or hides uncertainty.

**Architect question:** A classifier is cheaper and faster but misroutes 2 of 30 cases. One case would trigger a production master-data change. Can it still be the default router? Separate routing suggestions from execution authority in your answer.

## What this changes in a real architecture

A language model is excellent at synthesis, ambiguity and explanation. It should not become a replacement for equality checks, mappings, validation tables, policy rules or authorization decisions.

**Takeaway:** Code the decision you can specify. Use a model for the part you can’t, and keep the right to act outside the model.

**Related:** [System Boundaries](/labs/ai-ready/system-boundaries/) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/).

*Evidence boundary: RDM is the speaker's research and architectural proposal. The SAP routing design is illustrative, not a reported production result. The educational design was agent-reviewed; the recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with three support messages and a comparison that looks at accepted routes, handoffs and rare urgent cases.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added six incidents and an answer key. Practise choosing a rule, a classifier, a language model, or a handoff without running a model.</span></li>
</ul>
