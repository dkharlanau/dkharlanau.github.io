---
layout: default
title: "State, Memory, and Provenance: What the System Must Remember"
description: "A practical distinction between context, memory, state, history, and provenance in long-running enterprise AI systems."
permalink: /atlas/ai-operations/prompts-agents-graphs/state-memory-provenance/
atlas_section: ai-operations
domain: Enterprise AI architecture
subdomain: State and operational memory
concept_type: concept deep dive
status: needs_verification
verified: false
level: 1
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
robots: noindex,follow
sitemap: false
tags:
  - state
  - memory
  - provenance
  - operational-memory
  - enterprise-ai
related:
  - /atlas/ai-operations/prompts-agents-graphs/
  - /atlas/ai-operations/prompts-agents-graphs/three-graphs/
  - /atlas/automation/operational-memory-for-sap-ams/
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/atlas/">Knowledge Atlas</a></li><li><a href="/atlas/ai-operations/">AI Operations</a></li><li><a href="/atlas/ai-operations/prompts-agents-graphs/">Prompts → Agents → Graphs</a></li><li aria-current="page">State, memory, provenance</li></ol></nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Architecture layer 4 · Continuity</p>
    <h1>State, memory, and provenance: what the system must remember</h1>
    <p class="note-subtitle">A model call can receive text as context. An operational system needs separately managed state, history and evidence, with their uncertainty and access rules.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>A saved answer can outlive its source. Whether it is safe to reuse depends on who is asking now, which record was read and when that record changed.</p>
    <h2>“Memory” is another word that became too broad</h2>
    <p>An AI product says it has memory. What does that mean? It may mean the model can see the previous ten messages. It may mean a vector store contains old conversations. It may mean user preferences are persisted. Or it may mean a workflow stores a checkpoint from which it can attempt recovery after a crash.</p>
    <p>Those are not equivalent capabilities.</p>

    <div class="decision-table"><table><thead><tr><th>Concept</th><th>What it answers</th><th>Typical representation</th></tr></thead><tbody>
      <tr><td>Context</td><td>What information is available to this model call?</td><td>Prompt / context window / retrieved documents</td></tr>
      <tr><td>Working state</td><td>Where is this run now?</td><td>Structured workflow state, checkpoint</td></tr>
      <tr><td>Memory</td><td>What from previous interactions should influence future work?</td><td>Profiles, summaries, retrieved history, durable facts</td></tr>
      <tr><td>History</td><td>What happened before?</td><td>Events, traces, logs, version history</td></tr>
      <tr><td>Provenance</td><td>Where did this fact, decision, or change come from?</td><td>Source links, evidence IDs, lineage, actor/action relationships</td></tr>
    </tbody></table></div>

    <h2>Context is not memory</h2>
    <p>If you paste yesterday's transcript into today's prompt, the model has context. That does not mean the application has a trustworthy memory system. The transcript can contain outdated assumptions, duplicate statements, contradictions, irrelevant chatter, and conclusions that were later disproved.</p>
    <p>Longer context windows reduce some friction but do not solve the information architecture. In fact, they can make weak memory design less visible because everything appears to be “available somewhere.” Availability is not the same as authority.</p>

    <h2>State answers a more concrete question</h2>
    <p>State is the information required to continue a process correctly. Consider a diagnostic agent:</p>
    <pre><code>case_id = C1842
entity = BP-100023
hypotheses_checked = [H1, H2]
evidence_collected = [E17, E21, E24]
current_hypothesis = H3
proposed_action = null
approval_status = not_required
retry_count = 1
next_allowed_steps = [read_message_history, compare_writer_priority]</code></pre>
    <p>This is much less poetic than a conversational transcript and much more useful for recovery, testing, and control. If the process stops, another worker can inspect a durable, versioned checkpoint. That does not establish whether an external operation completed after the checkpoint; recovery must reconcile the external system before a potentially duplicated action.</p>

    <h2>A checkpoint does not undo an external action</h2>
    <p>Consider a fictional correction request. The service writes the new value, but its response is lost before the workflow records success. On restart the stored step may still say <code>executing</code>; it cannot tell whether the write happened. Record an operation ID before the call and treat this state as <code>outcome_unknown</code>. An authorized worker should query the target and reconcile that ID or business reference before retrying. If the target offers an idempotency contract, use and test it; a client-generated key alone does not guarantee deduplication.</p>
    <p>Recovery semantics depend on the engine. For example, AWS documents that redriving an eligible unsuccessful Standard Workflow can rerun its failed Task state. That makes the target operation's retry behavior important; a resumed workflow is not proof that a side effect happened only once. See <a href="https://docs.aws.amazon.com/step-functions/latest/dg/redrive-executions.html">AWS Step Functions redrive behavior</a>.</p>

    <h2>Good state separates facts from model output</h2>
    <p>A common failure is to let the model's narrative become the state. The model says “replication probably failed,” so the workflow stores that sentence and later components treat it as fact.</p>
    <p>Instead, store different categories explicitly:</p>
    <ul>
      <li><strong>Observation:</strong> monitoring source S reports message M42 as SUCCESS at 10:13; check the source and scope of that status.</li>
      <li><strong>Derived observation:</strong> snapshots S1 and S2 show different field values; their timestamps and entity IDs must match the comparison.</li>
      <li><strong>Hypothesis:</strong> another inbound writer may have overwritten the field.</li>
      <li><strong>Decision:</strong> inspect later inbound changes before proposing correction.</li>
      <li><strong>Action:</strong> queried change history.</li>
      <li><strong>Result:</strong> a change record attributes the earlier value to M57 at 10:19; retain its source and any uncertainty.</li>
    </ul>
    <p>That separation makes an agent easier to challenge. A reviewer can disagree with a hypothesis without accidentally disputing the raw observation beneath it.</p>

    <h2>Memory should be selective</h2>
    <p>Persisting everything is not sophisticated memory. It is postponing the filtering problem.</p>
    <p>A useful memory policy decides what deserves to survive the current run. Durable items might include verified system relationships, known failure patterns, approved runbooks, stable user preferences, validated mappings, or the outcome of a resolved incident. Ephemeral reasoning fragments usually should not become durable truth.</p>
    <p>Give each memory a purpose, owner, access policy, retention limit and correction or deletion path. Remove or update derived indexes as well as the primary record when required. The system should also know when memory expires. A process owner, interface mapping, organizational assignment, or product behavior can change. “Remember forever” is a dangerous default in enterprise operations.</p>

    <h2>Provenance is how memory becomes accountable</h2>
    <p>Suppose the system “remembers” that System A is authoritative for an email field. Where did that fact come from? A design document? A configuration read? A consultant's note? An inference from ten old incidents? Is it still valid?</p>
    <p>A provenance-aware representation attaches evidence:</p>
    <pre><code>Claim: System A owns EMAIL for customer-role BP records
  source: architecture document AD-17
  source_version: 4.2
  observed_config: rule R19
  verified_at: 2026-09-10
  scope: region X
  confidence: high
  supersedes: claim C88</code></pre>
    <p>This record supports inspection and correction; its source and confidence label do not prove the claim. Recheck authority and configuration for the target scope before a consequential action.</p>

    <h2>Time is part of truth</h2>
    <p>Many enterprise statements are only true during an interval. “This BP belongs to sales area X,” “this mapping uses code Y,” or “MDG is authoritative for this attribute” can change after reorganizations, migrations, or cutovers.</p>
    <p>That suggests a stronger state model:</p>
    <pre><code>fact + valid_from + valid_to + source + observed_at</code></pre>
    <p>This distinction matters because <em>when the fact was true</em> and <em>when the system learned the fact</em> are different timestamps. Without that distinction, historical diagnosis becomes surprisingly unreliable.</p>

    <h2>Operational memory is not just for the AI</h2>
    <p>The strongest memory layer improves the human operation even if the LLM is removed. A resolved incident should leave behind a reusable diagnostic pattern. A corrected mapping should update the dependency model. A repeated failure should become an observable control. A business decision should retain its rationale and evidence.</p>
    <p>This is an important test: if your “AI memory” becomes useless without a chatbot, it may be too conversational and not operational enough.</p>

    <h2>What should be inspectable</h2>
    <p>For consequential workflows, a reviewer should be able to answer:</p>
    <ul>
      <li>What did the system know at the time?</li>
      <li>Which facts came from systems versus from model inference?</li>
      <li>What did it try?</li>
      <li>Which branch did it choose and why?</li>
      <li>What action changed the environment?</li>
      <li>Who or what approved that action?</li>
      <li>What did verification observe afterwards?</li>
      <li>What durable knowledge, if any, was updated?</li>
    </ul>
    <p>This is the bridge from a clever agent demo to an operational system.</p>

    <h2>The design principle</h2>
    <blockquote>Do not ask the model to remember what the system can represent explicitly.</blockquote>
    <p>Use model context for interpretation. Use structured state for process continuity. Use memory for selected durable information. Use provenance for accountability. Use event history when sequence and causality matter.</p>

    <h2>Sources and scope</h2>
    <p>Checked 12 December 2026: the <a href="https://www.w3.org/TR/prov-overview/">W3C PROV overview</a> for provenance concepts, <a href="https://docs.aws.amazon.com/step-functions/latest/dg/redrive-executions.html">AWS redrive documentation</a> for the specific recovery example, and the <a href="https://www.nist.gov/privacy-framework">NIST Privacy Framework</a> for privacy risk management. The examples are fictional design guidance, not a tested workflow or proof of legal compliance.</p>
    <p>For a state-machine exercise and a comparison of storage layers, use the <a href="/labs/ai-ready/engineering/memory-state/">Memory and State guide</a>.</p>

    <h2>Next</h2>
    <p>Continue with <a href="/atlas/ai-operations/prompts-agents-graphs/closed-loop-enterprise-ai/">The verified closed loop</a>.</p>
  </div>

  <section class="atlas-related"><h2>Related pages</h2><ul><li><a href="/atlas/ai-operations/prompts-agents-graphs/three-graphs/">Three graph types</a></li><li><a href="/atlas/automation/operational-memory-for-sap-ams/">Operational Memory for SAP AMS</a></li><li><a href="/atlas/ai-operations/ai-ready-process-documentation/">AI-Ready Process Documentation</a></li></ul></section>
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>