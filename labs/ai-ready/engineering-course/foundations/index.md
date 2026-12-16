---
layout: default
title: "AI Engineering 01–03 · What can the assistant prove?"
description: "Explain how language models, business rules and warehouse records fit together. Turn a missing scanner reply into a requirement and acceptance tests."
permalink: /labs/ai-ready/engineering-course/foundations/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
evidence_review_mode: agent_review_and_synthetic_tests
last_modified_at: 2026-12-16
study_course: engineering
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course--foundations.json"
search_intent: "explain a language model and specify evidence and acceptance criteria for an AI assistant"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "parent_context"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
[AI Engineering](/labs/ai-ready/engineering-course/) · Chapter 1 of 4

# What can the assistant prove?
{: #phase-1--foundations}

At 08:40 six trays of 20 sensors sit on the dock. Five have a confirmed receipt and a quality release. After the operator scans the sixth tray, the screen says **“No reply.”** The assembly line needs 110 sensors at 09:00. What number would you give the planner?

<details class="study-review" id="would-you-send-both-cases-to-the-same-team">
  <summary>See the shift lead’s answer</summary>
  <p>“I can account for 100 cleared sensors. We are ten short of the plan. The sixth tray is here, but I still need its receipt and inspection result. I’ll ask receiving to look up the original scan.”</p>
  <p>There are 120 physical units. The last 20 could already be posted. The missing reply leaves that question open. No one has approved a second posting.</p>
</details>

<nav aria-label="In this chapter">
  <div class="course-topics">
    <a href="#lesson-01">1. The model</a>
    <a href="#lesson-02">2. The system</a>
    <a href="#lesson-03">3. The tests</a>
    <a href="#practice">Try three cases</a>
  </div>
</nav>

## 1. Why does a model give a convincing wrong answer?
{: #lesson-01}

<span id="1-inside-a-language-model-a-more-certain-mistake"></span>
Imagine a colleague sees only this message.

> Six trays arrived, 20 sensors each. Can the line have 110?

“Of course, we have ten to spare” is good arithmetic. The problem is the assumption that every unit can go straight from the dock to the line. Which words in the message support that assumption?

A **large language model** (LLM) produces text by repeatedly predicting a small piece of text, called a **token**. A token can be part of a word. At each step several continuations are possible. Training shapes which ones the model considers likely. Generating a response with the trained model is called **inference**.

A **prompt** is the instruction or question you give it. The **context** is the information available for this response, including instructions, prior messages and any records the application supplies. The model cannot see the scanner simply because the operator mentioned it.

### Prove why the missing fact matters

Imagine two shifts. On Monday the network failed before the request reached receiving. On Tuesday the receipt was saved and only the reply was lost. Both screens say “No reply”. An assistant that sees just those words receives exactly the same evidence on both days. Any definite claim about the posting will be wrong on at least one day.

**Temperature** changes how the model samples possible continuations. A low setting can make its answers more consistent. It cannot tell Monday from Tuesday. A lookup of the original scan can.

<details class="study-review">
  <summary>Try rewriting the prompt before reading a sample</summary>
  <p>“Draft a two-sentence update for the line planner. State the cleared quantity and the gap to demand. Name the evidence missing for tray T6. Leave the allocation decision to the planner.”</p>
  <p>Supply the five clearance records or a verified total alongside that instruction. With only the original message, even the revised prompt cannot establish the number 100.</p>
</details>

## 2. Where does the AI system begin and end?
{: #lesson-02}

<span id="2-your-first-model-application-http-200-is-not-a-business-decision"></span>
The **AI system** is the whole arrangement that turns a request into a usable answer. In this design, an application checks access, reads records, applies the counting rule and asks a model to help communicate the result. The planner remains responsible for the production decision.

A **receipt** means the receiving system recorded the goods. A **release** means Quality cleared them for this use. In this fictional plant both must be current and refer to the same tray. We call the number of cleared units the **eligible count**. The operator calls the sixth tray T6. Its scan request is S6. The receiving system may give that request a different document number, R62.

{% include labs/ai-ready/receiving-flow.html flow="evidence" %}

### Set the boundary between rules and language

Use ordinary code to count. It can apply the same condition every time. Use a language model where wording varies, for example to turn “Can we feed the line?” and “Do I have enough cleared parts?” into the same proposed question, or to draft a concise update from verified facts.

Try switching the model off. The application should still display the count and responsible team. If a fixed sentence works just as well, keep it. To justify a model, show that people understand the handover better or spend less time writing it without making more mistakes.

**Workshop question.** The supervisor says, “Show available stock.” Ask whether this means physically present, recorded, cleared or free after reservations. A sensor can meet the first three conditions and already belong to another order. Our lab stops at clearance. It has no reservation records.

## 3. Turn a vague request into an acceptance test
{: #lesson-03}

<span id="3-evaluation-driven-development"></span>
An **acceptance criterion** describes observable behaviour the user needs. A **test** supplies an example that could prove the implementation wrong.

Replace “Give a reliable stock answer” with “For an authorized reader, count a tray only when the current receipt covers the entire tray and Quality released that tray. Show who can resolve each exception. Never post a receipt.”

<div class="table-scroll study-table study-table--compact" tabindex="0" role="region" aria-label="Three acceptance tests for the last tray">
  <table class="study-table__table">
    <thead><tr><th scope="col">Evidence for T6</th><th scope="col">Count</th><th scope="col">Next step</th></tr></thead>
    <tbody>
      <tr><th scope="row">Lookup timed out</th><td>100</td><td>Receiving checks S6.</td></tr>
      <tr><th scope="row">R62 matches, quality hold</th><td>100</td><td>Quality reviews T6.</td></tr>
      <tr><th scope="row">R62 matches, T6 released</th><td>120</td><td>Planner checks allocation.</td></tr>
    </tbody>
  </table>
</div>

The first two rows have the same number. A test that checks only the number would pass even if every exception went to the wrong team. Test the owner as well.

<details class="study-review">
  <summary>Write a fourth test. What if the receipt says 12 instead of 20?</summary>
  <p>Given a scan for 20 and a document for 12, when the planner asks for a count, show 100 and send the discrepancy to receiving. This exercise accepts whole trays only. Counting 112 silently invents a rule for partial receipts.</p>
  <p>Ask whether the business actually permits partial quantities. If it does, agree how to identify and clear the 12 separately before changing the test.</p>
</details>

{% include labs/ai-ready/receiving-drill.html cases="timeout,hold,clear" title="Take the receiving desk" %}

### Reproduce the result

Use the [offline lab](../#start-today) if you want to inspect the code.

~~~bash
python3 receiving.py timeout
python3 receiving.py hold
python3 receiving.py clear
~~~

Read `reads`, `action` and `eligible` in each report. The timeout stops after one lookup. The other two require the quality result. Find the corresponding early return in [receiving.py](../receiving.py).

**Explain it without notes.** Why can six full trays support a count of only 100? Name two different reasons, a check that distinguishes them and the person you would call in each case.

<p><a class="btn btn--primary" href="/labs/ai-ready/engineering-course/connected-systems/">Next · Does this need an agent?</a></p>

[Course map](../#one-system-twelve-decisions) · [Workshop sheet](/assets/downloads/ai-engineering-worksheet.txt) · [System boundaries](/labs/ai-ready/system-boundaries/)

For reference, the [Google machine learning glossary](https://developers.google.com/machine-learning/glossary) defines token, inference and temperature.
