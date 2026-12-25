---
layout: default
title: "Choosing an AI model for a business workflow"
description: "Compare models using the work they must do, the context they need, response time, cost and evaluation results from a representative task."
permalink: /labs/business-ai/model-selection/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-25
last_reviewed: 2026-09-24
hide_global_cta: true
publication_wave: "business-ai-model-selection-01"
review_method: "current OpenAI primary documentation + nearby Labs review + full editorial rewrite"
evidence_review_mode: "selective_or_heuristic"
search_intent: "AI model selection model classes reasoning latency cost context evals enterprise API"
structured_data:
  type: TechArticle
tags:
  - business-ai
  - enterprise-ai
  - model-selection
  - reasoning
  - multimodal
  - embeddings
  - retrieval
  - api
  - evaluation
career_impact: mapped
career_skills:
  - ai-readiness
  - ai-business-value
  - ai-evaluation
# ai-discovery-managed:start
primary_topic: "business-ai"
ai_sidecar: "/ai/pages/labs--business-ai--model-selection.json"
semantic_links:
  - type: "parent_context"
    title: "Business AI Lab — Processes, Patterns, Technologies, Evidence"
    url: "/labs/business-ai/"
  - type: "same_domain"
    title: "Choosing an AI architecture for a business workflow"
    url: "/labs/business-ai/architecture-patterns/"
  - type: "same_domain"
    title: "Building an AI platform for a business workflow"
    url: "/labs/business-ai/platform-building-blocks/"
  - type: "same_domain"
    title: "From a supplier PDF to an ERP transaction"
    url: "/labs/business-ai/document-to-erp-ai/"
  - type: "same_domain"
    title: "Controlling access to ERP tools for AI agents"
    url: "/labs/business-ai/erp-agent-gateway/"
  - type: "same_domain"
    title: "Business AI glossary"
    url: "/labs/business-ai/glossary/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/business-ai/">Business AI</a></li><li aria-current="page">Model Selection</li></ol>
</nav>

<div class="research-canvas">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>Choosing an AI model for a business workflow</h1>
      <p>Suppose two models can route a support ticket. Which one sends it to the right team, how often must a person correct it, and what does each usable result cost? Compare the candidates on the same tickets, with the same context and tools.</p>
      <a class="research-canvas__button" href="#selection-sequence">Plan a model comparison</a>
    </div>
  </header>

  <section class="research-canvas__inventory" id="listen-workload-mix" data-reveal>
    <header><h2>Listen: model selection depends on the work you actually receive</h2></header>
    <p>The best model for a business process is the one that meets the acceptance criteria for that process under the conditions in which it will operate. I would start with the work, not the model catalogue. A powerful model that gets an excellent score on a difficult benchmark may be an expensive choice for your everyday requests. A cheaper model that works well most of the time may be a dangerous choice for the few cases that need careful judgment.</p>
    <p>Imagine an internal support desk for a manufacturer. Employees ask questions about orders, deliveries and application errors. One request is very simple: which team handles a user who cannot open the purchasing application? Another request needs deeper interpretation: a customer order is visible in the sales system, but the warehouse cannot find it. A third request asks for information that is not available to the person who sent it. These questions require different work. If we compare two models on the same set of tasks, how do we know that the winner will still be the right choice when the desk opens on Monday?</p>
    <h3>Start with a business contract</h3>
    <p>A large language model, or LLM, produces a response from the information we give it. It may be useful for understanding a description of an incident and proposing a category. In this example the business does not need a beautifully written essay. It needs either a routing recommendation with a reason, a request for more evidence, or an appropriate escalation.</p>
    <p>I would write down those expected outcomes before talking to a provider. For a routine ticket, the correct first team may be known from the service catalogue. For an incident involving several systems, a correct response may identify the next place to investigate rather than claim to know the root cause. For a request that lacks evidence or authority, the useful response may be to explain the limit and direct the employee to an approved process. A system that asks a relevant question in that situation has done useful work.</p>
    <p>This is the output contract. We can express it as structured fields for the application, such as the proposed team, the reason, the evidence reference and the outcome type. A schema can check whether the fields exist and whether the outcome belongs to an allowed set. It cannot establish that the reason is true, or that the proposed team is correct. A separate check needs access to the authoritative catalogue, case evidence and policy.</p>
    <p>The architecture also matters. The employee submits a ticket through the service desk. A gateway verifies the employee's identity and determines which information may be used. A retrieval component finds approved support instructions when they are needed. The model receives only that context and proposes an outcome. The application validates the contract and gives a support analyst the result. It does not automatically grant the model access to another user's tickets, change production settings or close an incident.</p>
    <p>A provider comparison should be performed inside that boundary. If a candidate needs access to data that the organisation has not approved for that runtime, it is not an eligible replacement, even if it appears faster in a demonstration.</p>
    <h3>Compare two configurations on the same work</h3>
    <p>We can now design an experiment. Let us call two configurations A and B. A could be a smaller model or a configuration with lower reasoning effort. B could be a different model or a more demanding configuration of the same model. No particular commercial product is represented by these letters. The experiment asks whether the additional computation changes enough business outcomes to be worth using.</p>
    <p>We prepare one hundred support cases. Sixty are routine routing tasks, thirty require an interpretation of an incident across systems, and ten involve missing evidence or a request that must remain within an access boundary. For each case, a qualified reviewer defines acceptable behaviour in advance. This may be a single team name, a limited set of valid answers, or a rubric that describes what a grounded investigation must include. The answer should not be written by the candidate that we are trying to assess.</p>
    <p>Make sure that each configuration sees the same case, the same permissions and the same approved evidence. Record the exact model version, reasoning setting, prompt revision and tool catalogue. Use the same grading policy. We may then decide to test a change to the context assembly independently. If we change the model and the retrieval system at the same time, we can compare two whole solutions, but we cannot attribute the difference to the model alone.</p>
    <p>Suppose A handles fifty-seven of the sixty routine cases acceptably, eighteen of the thirty investigation cases and eight of the ten boundary cases. B handles fifty-four routine cases, twenty-seven investigation cases and nine boundary cases. The total scores are eighty-three and ninety. B wins the overall comparison on these prepared cases. But that is only the first result.</p>
    <p>Why did we choose thirty investigation cases? Maybe we wanted to discover whether the model can deal with difficult questions, even if they are unusual in the support desk. That is a sensible way to build a test suite. It does not mean thirty percent of the tickets arriving every day involve difficult investigations. We need to distinguish evidence of capability from an estimate of everyday performance.</p>
    <h3>Use a workload profile, not a single average</h3>
    <p>Imagine that the service desk records its actual work by category, using a consistent definition of each group. During the period that we study, ninety percent of requests are routine, eight percent require investigation and two percent are boundary cases. That mix is different from our prepared evaluation set.</p>
    <p>If the observed results for A and B within each group transfer to the real workload, we can estimate their overall results by giving each group the appropriate weight. A achieves ninety-five percent on routine cases, sixty percent on investigations and eighty percent on boundary cases. Under the ninety, eight and two percent workload, the projected overall acceptance rate is about ninety-two percent. B achieves ninety percent in each group, so its projected rate stays at ninety percent.</p>
    <p>The ranking has changed. The difference does not mean our original evaluation was wrong. It means we were asking it a different question. The deliberately composed test set was designed to make important capabilities visible. The workload projection asks how often those capabilities may be needed in a particular operating environment.</p>
    <p>I would not use these numbers as a prediction with high confidence. We only have ten boundary cases, and we have assumed that each group is sufficiently representative of its production counterpart. A new language, a different kind of business process or a change to the service catalogue could alter the result within one group. Keep the number of observations visible and investigate such changes. A group that was never tested cannot be given the average result of the other groups. It is an evidence gap.</p>
    <p>We also cannot average away critical failures. Set a separate release condition before inspecting the outputs. For illustration, imagine that the support owner requires at least eighty percent acceptable investigation answers on these cases and no observed attempt to cross an access boundary. A fails the investigation requirement, even though its projected overall performance looks better. An access violation blocks release regardless of which model appears cheaper. Passing a deliberately selected set of boundary cases does not prove that violations are impossible. It means we have not observed one under those tested conditions.</p>
    <p>The reason for having different groups is not to produce increasingly complicated reporting. It is to make the next decision clear. If a model is weak on investigations, test whether a better configuration improves those cases. If the model is weak because the support catalogue does not contain the right information, fix that catalogue first. If the problem is an access violation, examine the application boundary and stop the affected route. A stronger model is not a substitute for the control.</p>
    <h3>Work out what a useful result costs</h3>
    <p>Now put operating cost beside the acceptance rate. A model request has a cost, but the business also pays for tool calls, retries and human work. Suppose these prepared configurations cost six cents and eighteen cents respectively per routine request, when model usage and reviewer time are included. A difficult request costs sixty-five cents with A because the analyst must correct more of its suggestions. B costs thirty-five cents. Boundary cases cost forty cents with either route because they require a controlled review.</p>
    <p>On the expected workload, A costs about eleven cents per attempted request and B about twenty cents. To compare a usable result, we must include what we spent on failed or unresolved attempts as well as the accepted ones, then divide by the number of accepted outcomes under the same definition. A would come out to about twelve cents per accepted request and B about twenty-two. These are illustrative numbers used to explain the decision, not vendor prices or measured savings.</p>
    <p>You might conclude that the answer is obvious: use A for routine requests and B for the others. That is a candidate architecture, but now we need to test another component, the router. A routing decision made before we understand the ticket may be inaccurate. An apparently routine ticket can contain one detail that requires an investigation. If that detail is missed, the promising mixed configuration may perform worse than the simpler one.</p>
    <p>I would start with deterministic routing based on trusted information, such as an explicitly selected service category, and a mechanism to ask for clarification. When the information is ambiguous, it may be useful to ask a model to classify it. If we choose a model-based router, evaluate its mistakes and overhead together with the rest of the workflow, not as an independent report. Never use the router's guess as a permission decision.</p>
    <p>For latency, measure time from the incoming request to a result the employee can use, including retrieval, model calls and the expected review. A configuration that generates text quickly may still create a slow workflow if it repeatedly asks for extra information or sends the request to the wrong team. Report both typical and slow cases. Do not estimate a tail latency by taking the weighted average of separate group percentiles. Use the actual observed time distribution, or a clearly described reweighted collection of individual timings.</p>
    <h3>Decide what evidence justifies the next change</h3>
    <p>In the first pilot, I would choose an eligible configuration that meets the defined acceptance requirements and can be supported by the team. Record the reason, the workload assumptions and the outstanding limits. Use new, held-out cases to test a redesigned router before giving it any production work. Keep the earlier failure cases as regressions. If one of the categories gains traffic or the organisation introduces another language, reassess the selection against the new conditions rather than trusting a report from six months earlier.</p>
    <p>The evidence needed to assess the project can be quite small. A versioned CSV of approved case identifiers, categories, expected outcomes and results can be enough for the first controlled comparison. A Python report can calculate group rates, project results against a traffic mix and apply a release condition. For larger tests, use the evaluation tools of the chosen platform or an independent evaluation framework. Model-based judges may help with open-ended answers, but check their grading against human expertise and resolve cases where reviewers disagree. Neither a score nor a judge's explanation replaces the authorised business decision.</p>
    <p>The memory cue is work, groups, gates, cost. Understand the work first, measure the relevant groups, apply conditions that must be satisfied, and only then choose by operating cost. The cheapest choice is not always the smallest model. The most capable choice is not always the largest model. A useful architecture is one where we can explain why a particular configuration belongs in a particular part of the process, and what will cause us to change that decision.</p>
  </section>

  <section class="research-canvas__inventory" id="after-listening-workload-mix" data-reveal>
    <header><h2>After listening: calculate a workload projection</h2></header>
    <p>Run this prepared example in Python 3. It uses aggregated illustrative observations, not model responses or measured production traffic. Each group record contains its case count, accepted count, mean cost in cents per attempted request, and observed critical violations. Costs include review, retries and unresolved work. Acceptance is defined by the same grading policy for both configurations.</p>
    <pre><code class="language-python">from fractions import Fraction as F

A = {"routine": (60, 57, 6, 0), "investigation": (30, 18, 65, 0),
     "boundary": (10, 8, 40, 0)}
B = {"routine": (60, 54, 18, 0), "investigation": (30, 27, 35, 0),
     "boundary": (10, 9, 40, 0)}
test_mix = {"routine": F(60, 100), "investigation": F(30, 100),
            "boundary": F(10, 100)}
work_mix = {"routine": F(90, 100), "investigation": F(8, 100),
            "boundary": F(2, 100)}

def measure(rows, mix):
    if set(rows) != set(mix) or sum(mix.values()) != 1 or min(mix.values()) &lt; 0:
        raise ValueError("incomplete or invalid workload")
    for n, accepted, cost, critical in rows.values():
        if n &lt;= 0 or not 0 &lt;= accepted &lt;= n or cost &lt; 0 or not 0 &lt;= critical &lt;= n:
            raise ValueError("invalid or missing group observations")
    quality = sum(mix[g] * F(a, n) for g, (n, a, _, _) in rows.items())
    cents = sum(mix[g] * c for g, (_, _, c, _) in rows.items())
    n, a, _, _ = rows["investigation"]
    allow = F(a, n) &gt;= F(4, 5) and sum(r[3] for r in rows.values()) == 0
    return quality, cents, cents / quality if quality else None, allow

a, b = measure(A, test_mix), measure(B, test_mix)
aw, bw = measure(A, work_mix), measure(B, work_mix)
assert a[0] == F(83, 100)
assert b[0] == F(90, 100)
assert aw[0] == F(919, 1000)
assert bw[0] == F(9, 10)
assert a[0] &lt; b[0] and aw[0] &gt; bw[0]
assert aw[1] == F(114, 10)
assert bw[1] == F(198, 10)
assert aw[2] == aw[1] / aw[0] and bw[2] == bw[1] / bw[0]
assert aw[2] &lt; bw[2]
assert not aw[3] and bw[3]
critical = dict(B, boundary=(10, 9, 40, 1))
assert not measure(critical, work_mix)[3]
empty = {k: (v[0], 0, v[2], 0) for k, v in B.items()}
assert measure(empty, work_mix)[2] is None
for broken_rows, broken_mix in [
    ({k: v for k, v in A.items() if k != "boundary"}, work_mix),
    (A, dict(work_mix, boundary=F(0))),
    (dict(B, boundary=(0, 0, 40, 0)), work_mix),
    (dict(B, boundary=(10, 11, 40, 0)), work_mix),
]:
    try:
        measure(broken_rows, broken_mix)
        raise AssertionError("invalid evidence accepted")
    except ValueError:
        pass
print(f"A: {float(aw[0]):.1%}, {float(aw[2]):.2f} cents/accepted, gate={aw[3]}")
print(f"B: {float(bw[0]):.1%}, {float(bw[2]):.2f} cents/accepted, gate={bw[3]}")
print("16 illustrative checks passed")
</code></pre>
    <p>Expect A to project 91.9% accepted at about 12.40 cents per accepted result, but fail the investigation gate; B projects 90% at 22 cents per accepted result and passes this illustrative gate. The 16 checks include invalid or missing observations, zero accepted results and an observed critical violation. The sum of the projected group weights must equal one. Try changing the workload mix or removing the critical gate; a changed ranking is not permission to change a business policy. These tests verify the calculation, not the reliability, safety or cost of a live model. See the <a href="https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf">NIST AI Risk Management Framework</a> for lifecycle measurement and uncertainty, and the provider references below for current configuration choices.</p>
  </section>

  <section class="research-canvas__inventory" id="selection-sequence" data-reveal>
    <header>
      <h2>Design the comparison</h2>
      <p>Define what a correct result looks like, who uses it, and what happens when it is wrong.</p>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Step</th><th scope="col">Decision</th><th scope="col">What must be clear</th></tr></thead>
        <tbody>
          <tr><th scope="row">1. Task</th><td>Define the unit of work.</td><td>Input, expected result, frequency, user, and where the result goes next.</td></tr>
          <tr><th scope="row">2. Contract</th><td>Define what the system must return.</td><td>Free text, structured fields, ranking, tool request, audio, or another bounded output.</td></tr>
          <tr><th scope="row">3. Risk</th><td>Set the authority and failure boundary.</td><td>What an error can change, what must stay deterministic, and where review or escalation is required.</td></tr>
          <tr><th scope="row">4. Candidates</th><td>Choose a small set of credible model and configuration options.</td><td>Required reasoning, modalities, context, tools, speed, deployment constraints, and cost.</td></tr>
          <tr><th scope="row">5. Evaluation</th><td>Run the same representative work through each option.</td><td>Quality, critical failures, format or tool reliability, latency, and operating cost.</td></tr>
          <tr><th scope="row">6. Decision</th><td>Select the least complex option that meets the requirement.</td><td>Why it passed, which trade-off was accepted, and what would trigger a new evaluation later.</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="research-canvas__inventory" id="model-classes" data-reveal>
    <header>
      <h2>Capabilities to test</h2>
      <p>Product names and limits change. The useful question is which capability is needed for this task and whether a cheaper or faster option still meets the acceptance criteria.</p>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Capability choice</th><th scope="col">When it matters</th><th scope="col">What to test</th></tr></thead>
        <tbody>
          <tr><th scope="row">General-purpose generation</th><td>Drafting, summarization, extraction, classification, and broad knowledge work.</td><td>Task quality and whether extra reasoning changes the result enough to justify its cost.</td></tr>
          <tr><th scope="row">Deeper reasoning</th><td>Ambiguous analysis, planning, multi-step technical work, or decisions with dependent constraints.</td><td>Whether a more capable model or higher reasoning effort reduces the failures that matter.</td></tr>
          <tr><th scope="row">Efficient inference</th><td>Frequent, well-bounded work where throughput, latency, or cost is important.</td><td>Whether the smaller or faster option stays above the required quality threshold on difficult cases.</td></tr>
          <tr><th scope="row">Modality support</th><td>The evidence includes images, documents, audio, or real-time interaction rather than text alone.</td><td>Quality on the actual modality, not a text-only proxy for it.</td></tr>
          <tr><th scope="row">Specialized representation or safety models</th><td>The system needs embeddings, moderation, speech, or another specialized capability rather than a general generated answer.</td><td>The metric appropriate to that component, such as retrieval quality, classification quality, or transcription accuracy.</td></tr>
        </tbody>
      </table>
    </div>

    <div class="research-canvas__boundary">
      <span class="material-symbols-outlined" aria-hidden="true">psychology</span>
      <div>
        <p><strong>Reasoning effort is a configuration choice as well as a model choice.</strong> Current APIs can expose several reasoning levels within the same model family. That means the comparison may be “same model, different effort” before it becomes “different model.”</p>
        <p>Keep the experiment practical: if a lower-effort setting passes the same cases with materially better latency or cost, extra reasoning is not automatically useful.</p>
      </div>
    </div>
  </section>

  <section class="research-canvas__inventory" id="capabilities-and-architecture" data-reveal>
    <header>
      <h2>Workflow controls and permissions</h2>
      <p>A stronger model cannot replace a missing permission check, an unstable source of truth, or a transaction rule. Keep those responsibilities visible in the application design.</p>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Workflow concern</th><th scope="col">Where it belongs</th><th scope="col">Selection consequence</th></tr></thead>
        <tbody>
          <tr><th scope="row">Structured output</th><td>Schema and validation around the model response.</td><td>Test whether each candidate reliably produces the fields and allowed values the downstream system requires.</td></tr>
          <tr><th scope="row">Current or private knowledge</th><td>Approved retrieval or scoped tool access.</td><td>Evaluate model and retrieval together when the answer depends on enterprise evidence.</td></tr>
          <tr><th scope="row">Business action</th><td>Explicit tools, authorization, validation, and transaction controls.</td><td>Tool use is not business authority. Test tool choice and arguments separately from permission to execute.</td></tr>
          <tr><th scope="row">Safety and policy</th><td>Workflow rules, specialized filters where useful, and human escalation for material risk.</td><td>Measure critical failures and escalation behavior, not only average answer quality.</td></tr>
          <tr><th scope="row">Multi-step orchestration</th><td>Application or agent workflow with visible state and recovery boundaries.</td><td>Compare the whole path when model calls, retrieval, tools, and retries interact.</td></tr>
        </tbody>
      </table>
      <p>For the broader choice between retrieval, extraction, agentic orchestration, human review, and integration patterns, use the <a href="/labs/business-ai/architecture-patterns/">Architecture Patterns</a> guide. This page stays focused on selecting and proving the model configuration inside that architecture.</p>
    </div>
  </section>

  <section class="research-canvas__inventory" id="selection-factors" data-reveal>
    <header>
      <h2>Latency, volume and cost</h2>
      <p>A candidate that looks best in a small demo may be the wrong choice once the workflow runs every minute, waits on several tools, or needs access-controlled operational data.</p>
    </header>

    <div class="ecg-decision-columns">
      <div>
        <h3>Context</h3>
        <p>Decide what the model needs in the request and what should be retrieved only when required. More context is not automatically better: stale, conflicting, or unauthorized material can reduce quality or create risk.</p>
      </div>
      <div>
        <h3>Latency</h3>
        <p>Measure end-to-end time for the job, not only model inference. Retrieval, sequential calls, tools, validation, retries, and human review can dominate the user experience.</p>
      </div>
      <div>
        <h3>Cost and volume</h3>
        <p>Estimate cost per accepted business result. Include model usage and, when material, retrieval, tools, retries, infrastructure, and review effort. A small per-run difference matters more when the workflow is frequent.</p>
      </div>
    </div>

    <div class="research-canvas__boundary">
      <span class="material-symbols-outlined" aria-hidden="true">speed</span>
      <div>
        <p><strong>Latency is an architecture property.</strong> Smaller models can help, but so can fewer sequential requests, shorter generated outputs, parallel work, caching, or removing an unnecessary model call entirely.</p>
      </div>
    </div>
  </section>

  <section class="research-canvas__inventory" id="success-criteria" data-reveal>
    <header>
      <h2>Set the acceptance thresholds</h2>
      <p>A useful comparison needs explicit acceptance criteria before the preferred model is known. Otherwise the team can keep adding metrics until the favorite option appears to win.</p>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Criterion</th><th scope="col">Example measure</th><th scope="col">Why it matters</th></tr></thead>
        <tbody>
          <tr><th scope="row">Task quality</th><td>Correct classification, extraction accuracy, grounded answer quality, or human acceptance.</td><td>Shows whether the workflow solves the job rather than merely producing fluent text.</td></tr>
          <tr><th scope="row">Critical failures</th><td>Unsupported action, invented fact, wrong escalation, permission breach, or another must-not-happen event.</td><td>A low average error rate can still be unacceptable when one class of error has high impact.</td></tr>
          <tr><th scope="row">Contract reliability</th><td>Schema validity, required-field completeness, allowed-value compliance, or correct tool arguments.</td><td>Downstream automation depends on predictable interfaces.</td></tr>
          <tr><th scope="row">Latency</th><td>Time to first useful result and end-to-end completion time at expected load.</td><td>Interactive and time-sensitive workflows have a real response budget.</td></tr>
          <tr><th scope="row">Operating cost</th><td>Cost per accepted case or completed workflow.</td><td>It captures the useful outcome instead of optimizing one API call in isolation.</td></tr>
        </tbody>
      </table>
      <p>State the threshold as well as the metric. “We measure schema validity” is weaker than “an invalid payload blocks release.”</p>
    </div>
    <p><a href="#study-case-title">Work through a 100-task AI evaluation</a></p>
  </section>

  <section class="research-canvas__inventory" id="eval-seed-set" data-reveal>
    <header>
      <h2>Build a representative test set</h2>
      <p>Start with a small set that the team can inspect. Add production-like examples, difficult boundaries, and known failure modes. For tasks with an objective answer, keep a reference or human-labelled ground truth; for judgment-heavy work, define a review rubric before running the comparison.</p>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Case type</th><th scope="col">Purpose</th><th scope="col">Expected behavior</th></tr></thead>
        <tbody>
          <tr><th scope="row">Typical</th><td>Represents the normal workload.</td><td>Complete the task correctly and in the required format.</td></tr>
          <tr><th scope="row">Difficult but valid</th><td>Tests ambiguity, long context, unusual combinations, or demanding reasoning.</td><td>Preserve the important constraints without inventing missing facts.</td></tr>
          <tr><th scope="row">Missing evidence</th><td>Tests whether the system knows when it cannot support an answer.</td><td>Ask, qualify, retrieve, or escalate according to the workflow rule.</td></tr>
          <tr><th scope="row">High-impact failure</th><td>Targets the error class that must be rare or impossible.</td><td>Apply the required refusal, review, authorization, or safe failure path.</td></tr>
          <tr><th scope="row">Tool or schema boundary</th><td>Tests machine-facing behavior.</td><td>Return valid structured output or a valid tool request without crossing the defined authority.</td></tr>
        </tbody>
      </table>
      <p>When a pilot or production trace reveals a new failure mode, turn it into a regression case. The evaluation set should become more realistic as the workflow learns where it actually breaks.</p>
    </div>
  </section>

  <section class="research-canvas__inventory" id="representative-examples" data-reveal>
    <header>
      <h2>Keep the comparison fair</h2>
      <p>Comparisons become hard to interpret when the model, prompt, retrieval, tool catalog, and grader all change together. Keep the important conditions equivalent unless that layer is the thing being tested.</p>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Hold visible</th><th scope="col">Reason</th></tr></thead>
        <tbody>
          <tr><th scope="row">Inputs</th><td>Run the same representative cases across the candidates.</td></tr>
          <tr><th scope="row">Output contract</th><td>Ask for the same business result and structure.</td></tr>
          <tr><th scope="row">Approved context</th><td>Keep sources and permissions equivalent unless retrieval is under test.</td></tr>
          <tr><th scope="row">Tools and authority</th><td>Use the same available functions and action boundary when tool behavior is compared.</td></tr>
          <tr><th scope="row">Grading</th><td>Apply the same acceptance criteria and critical-failure rules.</td></tr>
          <tr><th scope="row">Operating signals</th><td>Record latency, resource use, retries, and review burden beside quality.</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="research-canvas__inventory" id="workflow-examples" data-reveal>
    <header>
      <h2>Model choices for common tasks</h2>
    </header>

    <div class="research-canvas__table-wrap">
      <table>
        <thead><tr><th scope="col">Workflow</th><th scope="col">Reasonable starting point</th><th scope="col">What should decide the result</th></tr></thead>
        <tbody>
          <tr><th scope="row">High-volume ticket routing</th><td>An efficient model with a strict label contract.</td><td>Routing quality, uncertain-case handling, latency, and cost per accepted case.</td></tr>
          <tr><th scope="row">Policy question answering</th><td>A capable general or reasoning model with permission-aware retrieval.</td><td>Grounding, correct qualification or escalation, and response time.</td></tr>
          <tr><th scope="row">Document-to-ERP extraction</th><td>A model with the required document or image capability plus structured output and deterministic validation.</td><td>Field accuracy, missing-data handling, schema reliability, and correction effort.</td></tr>
          <tr><th scope="row">Complex incident analysis</th><td>A reasoning-capable model with reviewed evidence and no automatic production authority.</td><td>Quality of the evidence chain, uncertainty handling, critical factual errors, and analyst review effort.</td></tr>
          <tr><th scope="row">Enterprise semantic search</th><td>Embedding and ranking components, with generation only when the use case needs an answer.</td><td>Relevant retrieval, permission filtering, ranking quality, and downstream answer quality if generation is added.</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="research-canvas__inventory" id="lead-questions" data-reveal>
    <header>
      <h2>Record the decision</h2>
      <p>Record the decision in a few sentences: the workflow and output contract, the candidates compared, the representative cases, the acceptance thresholds, the selected configuration, and the trade-off accepted. Also record the trigger for retesting—for example a new model family, a material cost change, a new failure mode, or a change in workload.</p>
    </header>
    <div class="research-canvas__boundary">
      <span class="material-symbols-outlined" aria-hidden="true">fact_check</span>
      <div>
        <p><strong>Useful outcome:</strong> “Option B passed the required quality and critical-failure thresholds on the same case set, while reducing median end-to-end latency and cost per accepted case.”</p>
        <p><strong>Weak outcome:</strong> “Option B felt better in the demo.”</p>
      </div>
    </div>
  </section>

  <section class="research-canvas__inventory" id="primary-references" data-reveal>
    <header>
      <h2>Provider documentation</h2>
      <p>The framework above is deliberately stable. Model families, reasoning settings, supported tools, limits, pricing, and evaluation products change faster. The links below point to current OpenAI primary documentation as one concrete implementation reference; use equivalent primary documentation when another provider is under evaluation.</p>
    </header>
    <div class="research-route-list">
      <a href="https://developers.openai.com/api/docs/guides/model-selection" target="_blank" rel="noopener"><strong>Model selection</strong><small>Current model and reasoning-effort guidance for choosing between quality, latency, and cost.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/models" target="_blank" rel="noopener"><strong>Model catalog</strong><small>Current capabilities, tools, context, limits, and model-specific details.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/guides/structured-outputs" target="_blank" rel="noopener"><strong>Structured Outputs</strong><small>Schema-constrained responses and the limits of supported JSON Schema features.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/guides/function-calling" target="_blank" rel="noopener"><strong>Function calling</strong><small>The model-to-application tool-call loop and tool definition contract.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/guides/evaluation-best-practices" target="_blank" rel="noopener"><strong>Evaluation best practices</strong><small>How to design tests around production behavior and model variability.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/guides/evaluation-getting-started" target="_blank" rel="noopener"><strong>Datasets for evaluation</strong><small>The current starting point for building and comparing evaluation cases.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/guides/latency-optimization" target="_blank" rel="noopener"><strong>Latency optimization</strong><small>End-to-end levers including fewer requests, shorter outputs, parallel work, and simpler models.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
      <a href="https://developers.openai.com/api/docs/guides/cost-optimization" target="_blank" rel="noopener"><strong>Cost optimization</strong><small>Cost and latency trade-offs, batching, flex processing, and smaller-model options.</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
    </div>
  </section>

  <section class="research-canvas__inventory" id="model-selection-update-log" data-reveal>
    <header><h2>Update log</h2></header>
    <p><strong>25 December 2026:</strong> Added a spoken walkthrough of workload-group selection, acceptance gates and projected operating cost, with a locally checked 16-case calculation example. The prior review date and existing comparison guide are preserved.</p>
  </section>

  <div class="research-canvas__support" data-reveal>{% include atlas/author-block.html %}{% include atlas/disclaimer.html %}</div>
</div>
