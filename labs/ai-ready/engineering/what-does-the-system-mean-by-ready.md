---
layout: default
title: "What Does the System Mean by Ready?"
description: "Use one order to separate reservation, release policy and user permission. Practise replacing an ambiguous ready flag with three answers you can test."
permalink: /labs/ai-ready/engineering/what-does-the-system-mean-by-ready/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-17
review_method: "Editorial read-aloud, review of W3C and OMG specifications, and seven offline checks against explicit expected outcomes. No ERP, model, or graph engine was run."
evidence_review_mode: selective_or_heuristic
search_intent: "separate business meaning decision rules and action permission in an AI workflow"
career_impact: mapped
primary_topic: ai-architecture
career_skills: [ai-data-governance, ai-agents-mcp, ai-evaluation]
hide_global_cta: true
tags: [engineering, architecture, ontology, decision-model, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--what-does-the-system-mean-by-ready.json"
semantic_links:
  - type: "same_domain"
    title: "Give the Pilot a Stop Rule"
    url: "/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/"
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
# ai-discovery-managed:end
---
# What Does the System Mean by Ready?

**Give each business state one clear meaning. A fact about an order, a decision about the order, and permission to act on it are three different things.**

Picture an order for ten filters. The warehouse team sets all ten aside and marks the order as ready. At the dispatch desk, someone reads that word as permission to send the shipment. Then the finance team calls: the order is still on credit hold. The warehouse was not wrong about the filters. The dispatch desk was answering a different question with the same word.

I would start by drawing the order and the reservation that belongs to it. That gives the teams a shared way to talk about the first question: does this order have enough stock set aside? A shared business model, sometimes called an ontology, makes these meanings and relationships explicit. It helps when two systems use the word “ready” for different states. It does not tell you whether a reservation exists today. For that you still need a current record from the system that owns it.

The next question is whether this order can move on under the release policy. A credit hold can block it even when every filter is reserved. A missing credit response is different again. You can't say it's blocked by credit policy, but you also can't say it passed. Keep that unknown result visible instead of turning it into a confident yes or no.

Now imagine the credit hold clears. A support analyst and a dispatch supervisor can see the same order and agree it is eligible for release. Only the supervisor, in this example, may request it. One person's lack of permission shouldn't turn an eligible order into an ineligible one. It should change what the application allows that person to do.

If I were putting an assistant on top of this process, I'd let it explain the differences, not decide them. It could say, “All ten filters are reserved, but finance still has a hold on the order.” The reservation service, the release rule and the permission check would remain in the application. Otherwise, a more fluent explanation can hide the fact that “ready” still means three things.

Here's the check I'd take into a design meeting: **What is true? What does the rule say? Who may act?** If the team gives the same answer to all three, try adding a hold or changing the user's role. A good design changes one part of the answer without rewriting the others.

---

## After listening: build the smallest useful semantic layer

**Problem.** A single flag makes three teams agree for the wrong reason. If warehouse writes `ready=true` after reservation and dispatch treats it as permission, the interface has lost the credit decision and the identity of the person requesting release. A second label in the UI will not fix that contract. Return the three answers separately so each caller can use the one it needs.

**Operating context.** The packing lab has a narrow classroom meaning of ready: a current reservation covers the order. This exercise adds a separate question about release policy, then checks whether a user may request release. Assume the facts have already been matched to the right order and passed the [evidence checks](/labs/ai-ready/engineering/when-the-record-is-not-enough/).

~~~text
Reservation record -> Is there enough stock set aside for this order?
Reservation result + credit state -> Does the release policy allow it?
Policy result + user permission -> May this user request release?
~~~

**Worked example.** All ten filters are reserved, and there is no credit hold. Release is eligible under the exercise policy. A read-only user sees those same results, but the application doesn't let that user request release. Now keep the user and amount fixed and add a credit hold. The reservation stays sufficient; the policy result changes to blocked. No permission check can turn a blocked order into an eligible one.

Start with three named fields and a small rule in code. If teams genuinely need to share a model across systems, [OWL](https://www.w3.org/TR/owl2-primer/) can describe classes and relationships. If they already exchange RDF, [SHACL](https://www.w3.org/TR/shacl/) can check, for example, that a reservation has an order link. [Apache Jena](https://jena.apache.org/documentation/shacl/) can run that check. A valid link is not necessarily the right link; the application still needs to match the record to this order. When business owners need to review a growing set of policy combinations, consider a [DMN decision table](https://www.omg.org/spec/DMN/) and specify what happens when multiple rows match. Don't introduce a graph or a rules engine just to replace three clear field names.

Download [the Python exercise](/assets/examples/ai-readiness-contract/readiness_contract.py) and run:

~~~bash
python3 readiness_contract.py
~~~

Before running it, predict the three answers for `read-only-user`, `credit-hold` and `hold-not-checked`. The program checks seven cases against written expected outcomes. Then find `known-block-missing-stock`. Why can the policy report a known block while the reservation remains unknown? Finally, try combining all three outputs into one `ready` flag and explain what a support analyst would no longer be able to tell from it.

**Constraints.** The example assumes one order and three inputs. An actual release service needs to recheck current policy and permissions when the request arrives; it must not rely on a cached assistant answer. The script checks the logic only. It does not call an ERP, run OWL or SHACL, or release an order.

**Follow the course:** [Decision Models Before LLMs](/labs/ai-ready/video-lessons/decision-models-before-llms/) · [Decision tables for SAP teams](/atlas/sap/development-patterns/decision-table/) · [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/) · [AI Engineering course](/labs/ai-ready/video-lessons/).
