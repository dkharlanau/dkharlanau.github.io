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

I would start with something we can settle without a model. Both versions refer to the same contract, but only one applies on the date we care about. I would ask the person who owns the contract to confirm that date and the clause. Now I have an answer I can check against. Otherwise I might spend an afternoon tuning search and still be testing the wrong rule.

Next I would look at three things: what the system was allowed to search, what search actually returned, and what reached the model. Those are different checkpoints. The renewal might be in the system but not available to this user. It might come back from search, then get dropped when the application shortens the context. And if the model receives the right clause and still answers thirty days, that's a different problem. I would check whether the cancellation date was clear and whether the answer used the right version before trying a stronger model.

Here's how I would choose the first fix. If I know the contract number and the date, I want an exact lookup: find that contract, then select the version that was in force. I don't need a passage that sounds like the question. But if the person only remembers something about leaving the service early, searching by meaning can help find the relevant clause. Even then, I want the system to confirm the contract and date before it uses what it found.

To test that choice, I would keep the question and model the same. First I run the request as it normally works. Then, with the same permissions, I give it the confirmed clause and date directly. If that fixes the answer, I have a reason to inspect the path that supplies evidence. If it still gets the answer wrong, there is no point adjusting search until I understand how it read that clause. And if the user is not allowed to see the renewal, I don't give it to the model for that user's request. The useful answer is that the applicable clause could not be verified from the available records.

Think of retrieval as choosing which page lands on your desk. Reading it correctly is a separate job. Test both before replacing the reader.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. The assistant quotes an older contract correctly but ignores the signed renewal. Explain how you'd tell a search problem from a reading problem, without granting the caller extra access.

<details>
<summary>What to listen for in your answer</summary>
<p>Follow the evidence from allowed sources to search results to the actual model input. With authorized evidence, rerun the same question with the confirmed clause and date. If that doesn't fix it, inspect how the model reads or applies the clause; if access is denied, report it as unverified.</p>
</details>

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the contract example to show where the renewal can disappear and how to test search separately from interpretation.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added two contract versions to help separate missing evidence from a model reading the right evidence incorrectly.</span></li>
</ul>
