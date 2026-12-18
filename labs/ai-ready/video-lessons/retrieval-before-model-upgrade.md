---
layout: course-lesson
title: "Fix Retrieval Before Buying a Smarter Model"
description: "Improve retrieval before upgrading models: evidence quality, multimodal search, source freshness and SAP RAG evaluation."
permalink: /labs/ai-ready/video-lessons/retrieval-before-model-upgrade/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review retrieval routing, freshness and evidence versus reasoning failure; vendor accuracy claim is not a general result. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "diagnose retrieval failures before upgrading enterprise language models"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-retrieval, ai-evaluation, ai-data-governance]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--retrieval-before-model-upgrade.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# Fix Retrieval Before Buying a Smarter Model

**Check which evidence reached the model before you replace it.** If the current record never made it into the answer, a different model is still being asked to work with the wrong material.

Say a colleague wants to cancel a service. The assistant says they need to give thirty days' notice, and it quotes a contract. The answer looks solid. Then the colleague opens the signed renewal and finds a clause that says sixty days. Both documents are real, and both numbers appear in the file. The question is which clause applies to the proposed cancellation date.

I would first search by contract number and check the effective dates. Then I would look at the actual passage the assistant received. If it only saw the old clause, look for the point where the renewal dropped out. It may never have been indexed, or an older version may have ranked above it. If the assistant had both clauses and still chose thirty days, give it the verified renewal and the relevant date and ask again. Now you can see whether the main problem is finding the evidence or applying it. If the renewal is restricted, a better search match is not a reason to show it. The assistant can say that it could not verify the applicable clause from the records it was allowed to use.

Start with the smallest test you can repeat: one question, two versions, and a clearly agreed answer. Once the right evidence reaches the answer step, it makes sense to compare models. Until then, change the part of the system that lost the clause.

---

**After listening**

**Review context.** Start with a question whose applicable source and effective date are known. Run the same model with the quoted source supplied directly and with normal retrieval, so you can separate search errors from interpretation errors.

Write down what a source has to prove before you change the model. A fresh stock count may be useful and still be the wrong evidence for an order. The [Module 2 workshop](/labs/ai-ready/engineering/when-the-record-is-not-enough/) lets you test that distinction.

In [Better Search Took This AI Agent From 36% to 98% Accuracy](https://www.youtube.com/watch?v=3Ad73Onx3Aw), Aamir Shakir (Mixedbread) attributes a reported customer improvement to retrieval changes. The figure comes from the speaker. It does not tell us how a different corpus or SAP setup will perform.

## A retrieval pipeline loses information at each boundary

The familiar path looks simple:

~~~text
Document -> text extraction -> chunks -> embeddings -> vector search
         -> reranking -> evidence -> language model -> answer
~~~

But real documents include tables, scanned images, diagrams, superseded versions and layout-dependent meaning. OCR can remove the relationship between a caption and its table. Chunking can split a condition from its exception. An embedding may represent multiple important concepts in one vector.

Multimodal retrieval and **late interaction** are alternatives: richer document/page representations can preserve more visual and token-level evidence. They also introduce storage cost, ingestion choices and infrastructure complexity. They are not a universal replacement for exact lookup.

## Route each question to the right evidence access

| Question | Good first retrieval method | Reason |
| --- | --- | --- |
| What is the current value for customer X? | Authorized live SAP/API read | Search indexes may be stale |
| Does an integration error mention code ABC? | Exact/lexical search | Error codes must match exactly |
| Which runbook explains a family of route errors? | Semantic + lexical search | Wording varies |
| Which clause in a scanned contract governs payment terms? | Layout-aware / multimodal retrieval | Tables and page structure matter |
| Which procedure applied on a historic cutover date? | Versioned retrieval with effective dates | Latest document may be wrong |
| Which source-to-target mapping produced a field? | Structured mapping or lineage lookup | Relationships matter more than prose |

The hard part is **retrieval routing** and evidence preservation. Use a structured data tool for exact values; use semantic retrieval where meaning is uncertain; use a version filter where time changes the answer.

## The SAP master-data example

**SAP practice case:** The target system has a blank delivery-related field. Your knowledge assistant retrieves a guide saying the field must be filled for certain sales scenarios. That guide is *not* proof of the field's value, nor of which master-data change request updated it.

Separate three sources: policy ("when required"), observation ("what the system currently contains") and history ("what changed and when"). The answer should name each source and say what remains unverified.

A typed response helps:

~~~json
{
  "question": "Why is the value blank?",
  "rule_source": "rule/customer-shipping-v2",
  "observed_value": null,
  "observation_as_of": "2026-11-11T08:00:00Z",
  "replication_trace": null,
  "conclusion": "insufficient_evidence",
  "next_read": "authorized_target_snapshot"
}
~~~

This is an educational output contract, not a SAP API. Never let the model invent the missing observation.

## An experiment worth running

Build a **30-question golden set**: ten exact identifiers, ten semantic questions, five table/figure questions and five version-sensitive questions.

Test three candidates on the same corpus: lexical search, ordinary hybrid RAG, and layout-/multimodal-aware retrieval. Track **Hit@3**, evidence span correctness, answer correctness, stale version errors, median latency and total cost per correct answer. Review the actual citations manually for a subset. Next, check that each cited result points to the correct document version before comparing the answers.

Run a small diagnostic before the larger experiment: keep the question fixed and give the model the verified renewal clause directly. Compare that answer with normal retrieval. Record whether the clause was missing, present but misread, or present and correctly applied. This tells you which change to try next.

The key diagnostic is not "which model scored highest?" Ask: "Was the evidence absent from the retrieved set, or did the model misread available evidence?" Those are different root causes and require different fixes.

**Architect challenge:** A supplier of retrieval software promises a 98% accuracy score. Which five questions would you ask before recommending it to a customer?

Related: [Data and RAG](/labs/ai-ready/data-rag/) · [Retrieval Benchmark](/labs/ai-ready/practice/retrieval-benchmark/) · [Speaker transcript](https://ainotes.us/summary/better-search-took-this-ai-agent-from-36-to-98-accuracy-aamir-shakir-mixedbread).

**Remember:** Find it, then read it. Test those two jobs separately.

**Source boundary:** The headline improvement and retrieval architecture are speaker claims; all SAP examples and test targets are illustrative.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added two contract versions to help separate missing evidence from a model reading the right evidence incorrectly.</span></li>
</ul>
