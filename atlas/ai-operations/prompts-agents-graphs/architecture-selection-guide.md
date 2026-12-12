---
layout: default
title: "Choosing an AI Architecture: Workflow, Agent, Retrieval, or Graph"
description: "A practical decision guide for choosing between rules, prompts, workflows, typed decision models, agents, RAG, and graphs without unnecessary complexity."
permalink: /atlas/ai-operations/prompts-agents-graphs/architecture-selection-guide/
atlas_section: ai-operations
domain: Enterprise AI architecture
subdomain: Architecture decisions
concept_type: decision guide
status: reviewed
verified: true
review_method: agent_source_review
level: 2
search_intent: "When to use a workflow, agent, retrieval or knowledge graph for an AI task"
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
robots: index,follow
sitemap: true
tags:
  - architecture
  - agents
  - rag
  - graphs
  - decision-framework
  - typed-decisions
related:
  - /atlas/ai-operations/prompts-agents-graphs/
  - /atlas/ai-operations/prompts-agents-graphs/system-one-models-jev/
  - /atlas/ai-operations/prompts-agents-graphs/context-graph-runtime/
  - /atlas/automation/rule-based-automation-vs-ai/
  - /atlas/ai-operations/ai-agent-for-sap-support/
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/atlas/">Knowledge Atlas</a></li><li><a href="/atlas/ai-operations/">AI Operations</a></li><li><a href="/atlas/ai-operations/prompts-agents-graphs/">Prompts → Agents → Graphs</a></li><li aria-current="page">Architecture selection guide</li></ol></nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Decision guide · Use the smallest sufficient architecture</p>
    <h1>Choosing an AI architecture: workflow, agent, retrieval, or graph</h1>
    <p class="note-subtitle">A mature architecture does not contain the largest number of fashionable components. It contains the smallest set of components that can meet the outcome, evidence, control, and recovery requirements.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Identify the missing capability</h2>
    <p>Start with the task, the decision owner and the failure you need to prevent. Then compare a simple baseline with the additional component. A system can combine several patterns: a fixed workflow might retrieve documents and call a model for one bounded judgment. The terms below are design choices, not a maturity ladder.</p>
    <div class="table-scroll study-table" tabindex="0" role="region" aria-label="AI architecture decision options">
      <table class="study-table__table"><thead><tr><th>Need</th><th>First option to assess</th><th>What still needs checking</th></tr></thead><tbody>
        <tr><td>Apply a specified condition</td><td>Rule or conventional code</td><td>Input quality, exceptions and tests</td></tr>
        <tr><td>Transform supplied text into a bounded result</td><td>One model call with a validated output contract</td><td>Incorrect answers, missing context and evaluation</td></tr>
        <tr><td>Coordinate known steps or branches</td><td>Workflow with explicit state</td><td>Timeouts, recovery and authorization</td></tr>
        <tr><td>Find relevant source material</td><td>Document retrieval and, where useful, generation with citations</td><td>Permissions, freshness, retrieval coverage and claim support</td></tr>
        <tr><td>Choose a next investigation from tool feedback</td><td>Bounded agent loop or explicit routing</td><td>Whether adaptive control improves results enough to justify its cost</td></tr>
        <tr><td>Query connected entities or historical changes</td><td>Relationship model or event history</td><td>Identity, source provenance and whether evidence supports causation</td></tr>
        <tr><td>Change business state</td><td>Authorized action with preconditions and outcome verification</td><td>Approval, uncertain outcomes, recovery and downstream effects</td></tr>
      </tbody></table>
    </div>

    <h2>Three questions, three starting points</h2>
    <p><strong>“Is an invoice missing a required field?”</strong> If the requirement is explicit and the input is structured, start with a deterministic validation. A model may help interpret an unusual note, but it should not override the exact rule. Test missing values and exceptions with the process owner.</p>
    <p><strong>“What does the policy say for this order date?”</strong> Retrieve an authorized policy version applicable to that date and check that the answer is supported by the cited section. If the version is unavailable or sources conflict, report the gap. Retrieval can also be exposed as a tool; the two labels do not imply competing architectures.</p>
    <p><strong>“Why did the latest interface update disappear?”</strong> A bounded investigation may need source and target reads, message history and later-writer evidence. A model could choose the next authorized read, but deterministic branching can also respond to data. Start with the known checks; add model-directed control only if evaluation shows a useful improvement. These are fictional design cases, not measured SAP behavior.</p>

    <h2>Structured decisions need their own evaluation</h2>
    <p>When possible outcomes are known, a classifier, a model with structured output or a typed decision service may be sufficient. Validate the response schema and define a fallback for missing or unexpected output. A syntactically valid label can still be wrong; test errors and any probability calibration on representative cases before using a score as a threshold.</p>
    <p>For example, TypeSafe describes <a href="https://docs.typesafe.ai/primitives">Jev question types</a> that return typed choices, scores and probabilities. That is a vendor-described interface, not evidence of accuracy, calibration or suitability in your environment. Compare it with simpler rules and other candidates on the same task and authorized data before adopting it. The <a href="/atlas/ai-operations/prompts-agents-graphs/system-one-models-jev/">Jev guide</a> explains its documented question types and evaluation limits.</p>

    <h2>When to add state, history or a graph</h2>
    <p>If a run may pause for approval or resume after failure, persist the state, owner, allowed transitions and evidence needed for recovery. A diagram can document transitions; the runtime must enforce them. A timed-out write may already have committed, so reconcile its outcome before retrying unless the receiving contract safely handles repetition.</p>
    <p>For questions such as which interfaces can write an attribute, explicit relationships can help. For a changed value, event history can show sequence and point to possible explanations, but timestamps alone do not prove causation. A graph database is one storage option, not a prerequisite. See <a href="/atlas/ai-operations/prompts-agents-graphs/three-graphs/">Execution, Knowledge, and Provenance Graphs</a> and the fictional <a href="/atlas/ai-operations/prompts-agents-graphs/sap-business-partner-change-case/">Business Partner case</a>.</p>

    <h2>Compare the design against the baseline</h2>
    <ol>
      <li>Define the outcome and a representative set of normal, missing-evidence, permission-denied and failure cases.</li>
      <li>Record the baseline result, cost, latency and review effort using the same cases and an independently checked reference where possible.</li>
      <li>Add one capability that addresses a measured gap. State its owner, permissions, failure behavior and rollback or disable path.</li>
      <li>Compare errors as well as successful answers. A small pilot can expose problems; it does not prove safety or performance on every production case.</li>
    </ol>
    <p>For source selection across live and synchronized systems, see <a href="/atlas/ai-operations/prompts-agents-graphs/context-graph-runtime/">Context Graphs for Enterprise Agents</a>. For an operational evaluation design, see <a href="/labs/ai-ready/evals-reliability/">Evals and Reliability</a>.</p>

    <h2>Sources and scope</h2>
    <p>Checked 12 December 2026: <a href="https://www.anthropic.com/research/building-effective-agents">Anthropic's workflow and agent patterns</a>, <a href="https://docs.typesafe.ai/primitives">TypeSafe's question-type documentation</a>, and the <a href="https://airc.nist.gov/airmf-resources/airmf/5-sec-core/">NIST AI Risk Management Framework Core</a>. The selection table and fictional examples are independent design guidance, not a product benchmark or a mandatory NIST process. Product capabilities and terms change.</p>
  </div>

  <section class="atlas-related"><h2>Related pages</h2><ul><li><a href="/atlas/automation/rule-based-automation-vs-ai/">Rule-Based Automation vs AI</a></li><li><a href="/atlas/ai-operations/prompts-agents-graphs/closed-loop-enterprise-ai/">Verified closed loop</a></li><li><a href="/atlas/ai-operations/prompts-agents-graphs/sap-business-partner-change-case/">SAP Business Partner graph case</a></li><li><a href="/atlas/ai-operations/prompts-agents-graphs/context-graph-runtime/">Context graph selection and evidence design</a></li></ul></section>
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>