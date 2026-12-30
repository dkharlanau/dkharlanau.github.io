---
layout: default
title: "AI Engineering: Design, Test and Operate AI Agents"
description: "Design, evaluate and operate AI agents in 22 written lessons, with two applied workshops, a Python lab and a SAP capstone."
permalink: /labs/ai-ready/video-lessons/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review of the course directory, exercises and evidence distinctions; individual speaker claims and linked lesson reviews remain separate. Checked the 30 December official documentation for persistent reasoning and outcome evaluation beta capabilities; no API execution or performance claim."
search_intent: "written AI engineering course with sequential lessons on agents, retrieval, evaluation and production"
last_modified_at: 2026-12-30
hide_global_cta: true
tags: [ai, video-learning, agents, sap, architecture, security, evaluation, tools]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-security, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons.json"
semantic_links:
  - type: "deep_dive"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "deep_dive"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "deep_dive"
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "deep_dive"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "deep_dive"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "deep_dive"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/learn/">Learn</a></li><li aria-current="page">AI Engineering course</li></ol></nav>

# AI Engineering: Design, Test and Operate AI Agents

**4 modules · 22 core lessons · 2 applied workshops · Python lab · Capstone**

When a warehouse has ten filters on the shelf, it can sound obvious that someone can pack an order for ten. The answer changes when you find out the stock is set aside for another customer. An AI assistant can read a perfectly accurate number and still give the wrong advice, because the number answers a different question. That's where I like to start an engineering discussion: what do we need to know before we can act?

The course is for architects, consultants, analysts and developers who want to turn those questions into designs they can test. Start with a lesson and listen for the rule it teaches. Then use **After listening** to work through the design. Each core lesson opens that section with **Speak it through**: close the article, explain your decision aloud in English, then open the self-check before trying the practical exercise. The Python lab and two module workshops work without a company account, an AI key or access to SAP.

**Lesson 0 · Start here:** [AI Engineering Foundations](/labs/ai-ready/engineering/field-guide/). Follow one request from question to answer. See what the model, tools and MCP server do before you build the workflow in Lesson 1.

**Technical walkthrough:** [AI Elements: What Runs Behind One Answer](/labs/ai-ready/engineering/ai-elements/). Trace the same warehouse question through inference, a tool call and the checks that make the answer usable.

[Start Module 1 · Lesson 01](/labs/ai-ready/video-lessons/agent-harness-rebuild/) · [Podcast Reading List](/learn/podcasts/)

## Start with a failure you need to explain

The warehouse assistant says “Ready to pack.” Before you change the model, find the last piece of evidence you trust.

- **The reservation never reached the assistant.** [Trace the retrieval step](/labs/ai-ready/video-lessons/retrieval-before-model-upgrade/) and [see why a rule ranked fourth](/lab/documentation-contracts/). Find the missing passage.
- **The answer cites the right document.** [Check what the passage actually supports](/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/). Rewrite the advice so the operator knows what still needs checking.
- **The tests passed, but a rule changed.** [Review the exact commit](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) and [try an order at the approval threshold](/lab/documentation-workbench/). Choose a test that would fail on the wrong version.
- **The faulty version is already running.** [Rehearse the stop](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/) and [account for work still in the queue](/labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/). Decide what can resume.

For a first pass, follow the four modules in order. At the end, [try a decision without the walkthrough](/decisions/#pilot) and explain what evidence would change your answer.

<nav class="course-topics" aria-label="Course modules">
  {% for module in site.data.ai_course.modules %}
  <a href="#{{ module.anchor }}">Module {{ module.id }} · {{ module.title | escape }}</a>
  {% endfor %}
  <a href="#practical-lab-run-the-synthetic-evaluator">Python lab</a>
  <a href="#capstone-a-defensible-sap-solution-architect-answer">Capstone</a>
</nav>

{% assign lesson_base = '/labs/ai-ready/video-lessons/' %}
{% assign lesson_number = 0 %}
{% for module in site.data.ai_course.modules %}
{% assign module_lessons = site.data.ai_course.lessons | where: 'module', module.id %}
{% assign first_lesson_number = lesson_number | plus: 1 %}
<section class="course-module" aria-labelledby="{{ module.anchor }}">
  <h2 id="{{ module.anchor }}">Module {{ module.id }} · {{ module.title | escape }}</h2>
  <p>{{ module.outcome | escape }}</p>
  {% if forloop.first %}<p class="course-prerequisite">New to agent runtimes? The <a href="/labs/ai-ready/standard-agents/">Standard Agents primer</a> is optional.</p>{% endif %}
  <ol class="course-lesson-tiles" role="list" start="{{ first_lesson_number }}">
    {% for lesson in module_lessons %}
      {% assign lesson_number = lesson_number | plus: 1 %}
      {% assign lesson_url = lesson_base | append: lesson.slug | append: '/' %}
      {% assign lesson_page = site.pages | where: 'url', lesson_url | first %}
      {% assign lesson_art = site.data.ai_course_illustrations[lesson.slug] %}
      <li>
        <a class="course-start-tile" href="{{ lesson_url | relative_url }}" data-open-same-tab="true">
          {% if lesson_art.tile %}<img src="{{ lesson_art.tile | relative_url }}" alt="{{ lesson_art.alt | escape }}" width="400" height="160" loading="lazy" decoding="async">{% endif %}
          <span class="course-start-tile__copy">
            <small>Lesson {% if lesson_number < 10 %}0{% endif %}{{ lesson_number }}</small>
            <strong>{{ lesson_page.title | escape }} <span aria-hidden="true">→</span></strong>
            <span>{{ lesson.question | escape }}</span>
          </span>
        </a>
      </li>
    {% endfor %}
  </ol>
  <p id="{{ module.anchor }}-checkpoint"><strong>Checkpoint:</strong> {{ module.checkpoint | escape }}</p>
  {% if module.id == 1 %}
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/prompt-context/#prompt-engineering">Prompt Engineering</a>. Write a brief that tells an agent what to do, when to stop, and how to check its work.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/structured-output/">A Valid AI Response Can Still Be Wrong</a>. Validate the format and request, then <a href="/labs/ai-ready/engineering/structured-output/#a-date-can-look-right-and-still-be-a-guess">test whether a delivery date is a guess</a>.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/keep-the-tool-contract-stable/">Keep the Meaning When a Tool Changes</a>. Test a change from minutes to seconds with old and new callers before switching the provider.</p>
  <p><strong>When a model is unavailable:</strong> <a href="/labs/ai-ready/video-lessons/decision-models-before-llms/#when-the-image-reader-is-down-answer-a-smaller-question">Test a smaller fallback answer</a>. Keep shipment facts without treating an unread photo as checked.</p>
  {% elsif module.id == 2 %}
  <p><strong>Start with the source:</strong> In <a href="/labs/ai-ready/video-lessons/agent-first-documentation/">Lesson 08</a>, check that a returns note still contains the applicable rule and its exceptions before it reaches an assistant.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/prompt-context/#context-engineering">Context Engineering</a>. Decide which records the model may see and which one actually answers the question. <a href="/labs/ai-ready/engineering/prompt-context/#same-question-different-access">Recheck access before reusing a saved answer</a>. Then apply the evidence-selection test to the relationships in <a href="/labs/ai-ready/video-lessons/graph-engineering-execution-context/">Lesson 10: Graph Engineering</a>.</p>
  <p><strong>Build practice:</strong> <a href="/labs/ai-ready/video-lessons/graph-engineering-execution-context/#try-it-follow-the-parcel-then-check-the-proof">Follow the Parcel, Then Check the Proof</a>. Compare a direct SQL join with a graph walk, then <a href="/labs/ai-ready/video-lessons/graph-engineering-execution-context/#stop-when-a-replacement-path-cannot-name-one-label">test when the replacement path cannot name one label</a>.</p>
  <p><strong>Before changing a record:</strong> In <a href="/labs/ai-ready/video-lessons/evidence-for-every-data-cell/">Lesson 11: One Changed Cell, One Defensible Decision</a>, use the evidence to propose a change, then test whether that exact approval still applies at write time.</p>
  <p><strong>Before releasing a file:</strong> In <a href="/labs/ai-ready/video-lessons/hybrid-ai-review-for-data-changes/">Lesson 12</a>, test whether every required result belongs to this exact file and the current policy.</p>
  <p><strong>Before replacing a route:</strong> In <a href="/labs/ai-ready/video-lessons/graph-first-legacy-modernization/">Lesson 13</a>, follow a billing change to the finance record and distinguish an intended correction from a regression.</p>
  <p><strong>Workshop:</strong> <a href="/labs/ai-ready/engineering/when-the-record-is-not-enough/">When the Record Is Not Enough</a>. Write the rule for when a record can support an answer, then replay a good record and two misleading ones. Next, <a href="/labs/ai-ready/engineering/when-the-record-is-not-enough/#look-up-what-can-change-the-decision">test when another lookup can change the decision</a>.</p>
  <p><strong>Before using a number from a PDF:</strong> <a href="/labs/ai-ready/engineering/when-the-record-is-not-enough/#from-pdf-to-evidence-keep-the-line-with-the-number">Test a packing-slip reading</a>. Keep the exact row and unit, and distinguish the supplier’s claim from a confirmed receipt. Then <a href="/labs/ai-ready/engineering/when-the-record-is-not-enough/#two-screens-can-show-the-same-observation">test whether two counts actually come from different observations</a>.</p>
  <p><strong>When a source is withdrawn:</strong> <a href="/labs/ai-ready/video-lessons/context-lifecycle-engineering/#when-the-source-is-gone-follow-the-copies">Test where its copies remain</a>. Check the cache, traces and test examples, and stop a late worker from writing the old result back.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/what-does-the-system-mean-by-ready/">What Does the System Mean by Ready?</a> Separate reservation, release policy and permission, then test what changes when you add a credit hold.</p>
  {% elsif module.id == 3 %}
  <p><strong>Before extending a pilot:</strong> In <a href="/labs/ai-ready/video-lessons/agent-caching-task-economics/">Lesson 14</a>, calculate how much freed time the team must use and test when quality should stop the rollout.</p>
  <p><strong>Before removing a prompt instruction:</strong> In <a href="/labs/ai-ready/video-lessons/modern-prompts-and-eval-hillclimbing/">Lesson 15</a>, replay two sets of saved replies and catch a refund explanation that disappeared on a new case.</p>
  <p><strong>Before trusting a judge:</strong> In <a href="/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/">Lesson 16</a>, check a hard deadline, then <a href="/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/#check-how-often-the-same-case-changes-its-answer">compare repeated attempts at the same cases</a>.</p>
  <p><strong>Before promoting a fix:</strong> In <a href="/labs/ai-ready/video-lessons/self-improving-agents-eval-gates/">Lesson 17</a>, check whether release approval still applies when the candidate, baseline or test run changes.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/">When a Better Score Hides a Worse Decision</a>. Compare the same cases by behaviour before approving a change.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/">A Citation Is Not the Whole Answer</a>. Keep the link and remove the exception to test what the evidence actually supports.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/a-human-edit-is-not-always-a-correction/">A Human Edit Is Not Always a Correction</a>. Decide which reviewer edits belong in an evaluation set.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/split-by-case-not-by-row/">Split by Case, Not by Row</a>. Keep related cases together, then <a href="/labs/ai-ready/engineering/split-by-case-not-by-row/#replay-what-was-known-at-the-time">replay only the evidence available at the time</a>.</p>

  <p><strong>Build practice:</strong> <a href="/labs/ai-ready/evals-reliability/#an-unreviewed-answer-is-not-a-pass">An unreviewed answer is not a pass</a>. Separate answers that were checked from those that went straight through.</p>

  {% elsif module.id == 4 %}
  <p><strong>Before trusting a green check:</strong> In <a href="/labs/ai-ready/video-lessons/evidence-backed-ai-prs/">Lesson 18</a>, distinguish an old passing run from evidence that the new import handles blank, spaces-only and valid customer numbers.</p>
  <p><strong>Before calling a job finished:</strong> In <a href="/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/">Lesson 19</a>, stop a Python worker before and after saving a report, then inspect what a fresh worker can recover. Then <a href="/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/#a-late-update-is-not-the-latest-state">test whether a late message can hide a saved report</a>.</p>
  <p><strong>Before exposing another API as a tool:</strong> In <a href="/labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/">Lesson 20</a>, design one read-only address check and test why an accepted message does not prove the warehouse applied that change. Then <a href="/labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/#a-preview-must-not-send-anything">test a preview for writes and notifications</a>.</p>
  <p><strong>Before approving a green patch:</strong> In <a href="/labs/ai-ready/video-lessons/product-intent-for-coding-agents/">Lesson 21</a>, test two batch-confirmation designs against a mixed selection, then <a href="/labs/ai-ready/video-lessons/product-intent-for-coding-agents/#leave-it-alone-is-not-the-same-as-clear-it">separate keeping, setting and clearing a field</a>.</p>
  <p><strong>Before calling a pilot faster:</strong> In <a href="/labs/ai-ready/video-lessons/scaling-ai-beyond-the-power-user/">Lesson 22</a>, count accepted diagnoses and unfinished tickets at the same cutoff, then explain why a shorter drafting time can hide a worse handoff.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/">A Rollback Does Not Empty the Queue</a>. Decide what happens to drafts created before a rollback.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/when-to-reuse-an-ai-answer/">When Can You Reuse an AI Answer?</a> Test whether a saved reply still matches the current policy before reusing it.</p>
  <h3 id="observability">Observability: how to track an AI workflow</h3>
  <p><a href="/labs/ai-ready/engineering/observability/#choose-what-to-track">Choose what to track</a>. Compare logs, metrics, traces and evaluations, then test why a sample of failed traces cannot tell you the overall timeout rate. <a href="/labs/ai-ready/engineering/observability/">Follow a request through the system</a>, then <a href="/labs/ai-ready/engineering/observability/#check-the-replay-inputs">check whether you can replay the decision</a>.</p>
  <p>Before tuning latency: <a href="/labs/ai-ready/engineering/observability/#find-what-the-reply-is-waiting-for">Find what holds up the reply</a>. Compare two overlapping lookups and check which one actually delays the answer.</p>
  <p>Build practice: <a href="/labs/ai-ready/engineering/observability/#trace-across-the-queue">Follow a task across a queue</a>. Use the OpenTelemetry Python SDK to find where trace context stopped travelling. Then <a href="/labs/ai-ready/engineering/observability/#notice-missing-telemetry">check whether the dashboard is still getting measurements</a> before you trust a quiet chart.</p>
  <p><strong>Build lesson:</strong> <a href="/labs/ai-ready/engineering/one-deadline-for-the-whole-request/">One Deadline for the Whole Request</a>. Budget a tool retry without borrowing time from the reply.</p>
  <p><strong>Workshop:</strong> <a href="/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/">Give the Pilot a Stop Rule</a>. Rehearse a failed comparison and decide who turns the assistant off.</p>
  <p><strong>Before switching the model:</strong> <a href="/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/#change-the-model-not-the-test">Freeze the comparison and verify rollback</a>. Test a rare failure that a better average can hide.</p>
  {% endif %}
  {% if forloop.last %}
  <p><a href="#capstone-a-defensible-sap-solution-architect-answer">Continue to the capstone →</a></p>
  {% else %}
  {% assign next_module = site.data.ai_course.modules[forloop.index] %}
  <p><a href="#{{ next_module.anchor }}">Continue to Module {{ next_module.id }} · {{ next_module.title | escape }} →</a></p>
  {% endif %}
</section>
{% endfor %}

## One case to carry through the course

Keep [the packing check from Lesson 1](/labs/ai-ready/video-lessons/agent-harness-rebuild/) as a baseline. The exercise uses practice records. No warehouse, SAP system or AI account is required. Work through one change at a time so you can tell which part improved.

1. **Decide the rule first.** Run the check with a fully reserved order, a shortage and an unavailable reservation. Write down what the workflow should do before you open the code.
2. **Name the evidence.** For the same order, put an on-hand stock count beside an order-level reservation. Explain which one can support a packing decision. Then withhold the reservation and say what you can still tell the warehouse.
3. **Compare the two entry points.** Run the direct workflow and the sample tool call on the same confirmed order. Both should return the same check. Try a different order ID in the tool request and confirm that it is refused. Verify the status and evidence references, not just the wording of the reply.
4. **Plan the handoff.** When the lookup is unavailable, decide who investigates, what reference to pass on and what would justify another attempt. [Lesson 2](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) adds a harder case: the service may have finished a write even though the caller timed out.

At the end, you should be able to explain where a workflow is enough, where a model might help, and which decision stays out of the model's hands. For a longer executable exercise, continue to the [AI Engineering lab course](/labs/ai-ready/engineering-course/).

## Practical lab: replay a packing decision

Before you add another model, check whether the application can distinguish an order that needs to wait from an order it can't verify. This local exercise gives you a saved request and two kinds of evidence: the order and its reservation. You decide what should happen before running the program.

1. Put [the runner](/assets/examples/ai-packing-replay/packing_replay.py), [the practice records](/assets/examples/ai-packing-replay/packing-cases.json) and [the answer key](/assets/examples/ai-packing-replay/expected-outcomes.json) in the same folder. You only need Python 3.
2. Before looking at the key, predict the result when the reservation is missing because a read timed out. Then predict what should happen when an assistant asks to check an order different from the one the user confirmed.
3. Run the cases and read the trace. Every result tells you which checks ran. If a request is blocked, there should be no order or reservation lookup recorded.

~~~bash
python3 packing_replay.py --case stale
python3 packing_replay.py --case wrong-order
python3 packing_replay.py --verify
~~~

The practice rule accepts a reservation up to fifteen minutes old. That's a classroom threshold, not a recommendation for a warehouse. Both a denied read and a timeout prevent a ready decision, but they call for different follow-up. A shortage is different again: we found a current reservation and know it doesn't cover the order.

Try changing the displayed age from sixteen minutes to fifteen. Then try making the reservation refer to a different order while leaving its quantity unchanged. Which change can legitimately make the order ready? The answer key records decisions and allowed checks independently of the runner.

This lab replays saved records. No model runs, no SAP or warehouse service is contacted, and the program cannot release an order. Use the trace to compare a fixed workflow with any later agent interface against the same cases.

### Theory into practice: defend the decision

An answer, the evidence it used and the decision to release the system are three different things. An answer can say an order is ready. The trace can show that a particular reservation was read. The process owner still decides whether that type of evidence is sufficient to use the check in a real warehouse.

For example, if the saved reservation is sixteen minutes old under a fifteen-minute practice rule, the check must stop. An answer that still says **ready** is wrong even if it cites the right reservation reference. A supported answer needs the right record *and* the right decision rule for the time and order in question.

Download the [review receipt script](/assets/examples/ai-packing-replay/review_receipt.py) into the same folder and run:

~~~bash
python3 review_receipt.py > review-receipt.json
~~~

Find the stale and denied cases in the output. For each, say which fact is known, which check could not justify a ready answer, and who should decide what to do next. Compare it with a confirmed shortage, which is a verified reason to hold rather than an unknown result.

The receipt records the observed steps separately from the answer key, and fingerprints the cases, key and decision code. If any expected check disagrees with the observed run, the script exits with a hold. A passing receipt only describes these local cases; it does not authorize a real order release. To take the idea further, name the production evidence you would need and one failure that would make you stop the pilot.

## AI Engineering terms and methods

- [AI Engineering Terms: A Field Guide](/labs/ai-ready/engineering/field-guide/): see what the model, evidence, harness and tests each do in one warehouse example.

- [What Should Drive the Next Change?](/labs/ai-ready/engineering/what-should-drive-the-next-change/): choose a development method based on what you still need to find out. The text is written to read aloud.

## Practical lab: run the practice evaluator
{: #practical-lab-run-the-synthetic-evaluator }

From a checkout of the website repository:

~~~bash
python3 labs/ai-ready/video-lessons/examples/agent-eval.py
python3 labs/ai-ready/video-lessons/examples/agent-eval.py --json
python3 labs/ai-ready/video-lessons/examples/agent-eval.py --gate
~~~

The JSON fixture contains curated baseline and candidate outputs, **not real model results**. The evaluator checks the recorded status, evidence references, and write flag; it rejects missing or malformed evidence and write fields. The gate requires at least 90% accepted practice cases, complete recorded fields, and zero recorded unauthorized writes. These fields do not independently prove what an agent or tool did: verify access decisions and side effects using trustworthy tool traces and separate enforcement tests. Use the fixture as a starting contract, then replace illustrative outputs with observations from a real approved test harness.

For a read-only SAP support exercise, [download the five practice cases](/labs/ai-ready/video-lessons/examples/sap-support-eval-cases.json). They cover an incomplete handoff, missing evidence, permission denial, a prohibited write and conflicting records. Run them with `python3 labs/ai-ready/video-lessons/examples/agent-eval.py --dataset labs/ai-ready/video-lessons/examples/sap-support-eval-cases.json --gate`. The fixture includes reviewer checks for response and tool-trace inspection that the deterministic runner cannot verify.

A good result is not a perfect number on a toy dataset. It is an evaluation method that catches a regression before an agent gets access to a consequential operation.

## Capstone: a defensible SAP Solution Architect answer

**Simulated customer requirement:** “Build AI to diagnose customer-data replication problems, find the cause and correct them automatically.”

Before recommending technology, give five deliverables:

1. A job charter with business outcome, process owner, data sources and the cost of a wrong change.
2. Workflow vs one agent vs specialists, with measurable reasons to choose one.
3. Authorization, source evidence, step limits, unknown outcomes, duplicate protection and an approval boundary.
4. A golden set covering data differences, configuration gaps, stale evidence, timeout, injection and protected records.
5. Operating metrics: accepted diagnoses, time to evidence, correction rate, cost, incidents, reviewer effort and recovery ownership.

**Defend the trade-off in B2 English:** “I would start with a read-only diagnostic workflow. If evidence gathering needs adaptive decisions, I would add a bounded agent. I would consider specialists only when independent permissions or domain ownership justify their coordination cost. Any production write would remain behind a separately authorized and auditable path.”

### The confirmation that arrived too early

**Prove the business result, not just that a message travelled.** A customer service team updates a delivery address before tomorrow's shipment. The integration monitor says “Accepted.” The warehouse still shows the old street. Would you tell the service team the change is complete?

Start with what the monitor means. In this case, “Accepted” means the receiving gateway took the request; it does not mean the warehouse applied it. The warehouse's own record can answer that question, but only if it belongs to the same customer, delivery site and change version. A clean status for a different site is not evidence for this shipment.

I’d begin with a read-only workflow: find the submitted version, look up the warehouse record for that exact site, and compare them. Let normal application code decide whether those records support the diagnosis. The first version can do all of that without a model. If support staff later bring a stack of free-text notes and need help finding which change they describe, a model could suggest where to look. The same workflow should still check the record before it reports a result.

There's another boundary here. If the warehouse confirms an old address, that is evidence of a mismatch. It is not permission to resend anything. If the warehouse cannot be reached, we know even less. A useful assistant can tell the operator which record is missing and who can check it next.

### After listening: decide from three evidence packets

Work on paper or in a spreadsheet. All three tickets request delivery-site address revision **7** and show gateway status **Accepted**. The site's own operational record is the source of truth for this exercise. Assume an exact, fresh read made after submission, unless the packet says otherwise. For each ticket, write one line: **decision, evidence, and next step**. No model, SAP access or live data is needed.

1. **Ticket A.** The warehouse returns revision 7 for the requested customer and delivery site.
2. **Ticket B.** The warehouse returns revision 6 for the requested customer and site. A read for a different site returns revision 7.
3. **Ticket C.** The warehouse read for the requested site timed out. The support ticket shows a screenshot of revision 7, taken before this submission. The screenshot has no site identifier.

**Check your decisions after you try.** A is **confirmed**: the exact target has the submitted revision. B is a **verified mismatch**: the correct site is still one revision behind; record the difference for the owner, but don't claim why it happened or resubmit it. C is **not verified**: request a current target read. Neither the screenshot nor the gateway status can replace it.

Now test a shortcut: treat “Accepted” as “Confirmed.” It looks right on A and falsely closes B and C. Then test the opposite shortcut, holding all three cases. It avoids the false closure but sends A for unnecessary review. Compare designs on both errors rather than just asking which one sounds more cautious.

**Speak it through:** In one minute, tell the operator why you would ship read-only diagnosis first, what you would measure against the current manual process, and which observation would force you to halt the pilot. A concrete answer might track false closures and the time until an operator accepts a diagnosis. It should treat even one false confirmation on these test cases as a release blocker, not as an acceptable drop in an average.

**Update log · 2026-12-18:** Added a three-ticket exercise so readers can test a capstone design before defending it.

## Optional exercises from the November programme

These three written exercises extend the core programme. They are optional and do not count toward the 22 lessons. The 2–4 November [AI Native DevCon programme](https://tessl.io/devcon) confirms their topic and speaker context; the complete talks have not been independently reviewed here. The articles therefore explain practical architecture choices without attributing specific technical conclusions to the speakers.

| Applied research lesson | What you will be able to do |
| --- | --- |
| [**Context Is Not Memory: Five Lifecycles**](/labs/ai-ready/video-lessons/context-lifecycle-engineering/) | Separate policy, task, source evidence, domain knowledge and preference by authority, scope and freshness. |
| [**AI Coding in Legacy Systems: Small Changes, Strong Evidence**](/labs/ai-ready/video-lessons/agentic-coding-in-legacy-sap/) | Write a bounded change contract and prove that a refactor preserves business behavior. |
| [**From AI Coding to an Agentic SDLC**](/labs/ai-ready/video-lessons/agentic-sdlc-governance/) | Connect business intent to tests, exact commits, approvals, release and operating outcomes. |

**Recommended sequence:** context lifecycle → legacy change envelope → agentic SDLC. The output is one small, testable migration-validation change with an evidence ledger and an explicit owner.

## AI engineering trends worth trying

*December 2026 · Five directions to try, not a list of products to buy.*

A useful trend changes a decision you have to make. The question here is not what to install next. It is what each approach would let you do better and how you could tell.

### Connect tools without giving up control

[MCP](https://modelcontextprotocol.io/docs/learn/architecture) gives compatible applications a shared way to discover and call tools. Start with one read-only operation that has a clear job. A reservation lookup needs a confirmed order number; it does not need permission to release the order. If only one application calls one function, a direct call may be simpler.

**Try it:** In [Lesson 20](/labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/), compare exposing several raw lookups with one tool that returns the facts for a single task.

### Treat context as an engineering input

A prompt states the task. [Context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) also asks which records, instructions and tool results should reach the model at this step. Start with the same question and two versions of a policy. If the answer cites the older one, check which version actually reached the model before changing the prompt or model.

**Try it:** Use [Prompt and Context Engineering](/labs/ai-ready/engineering/prompt-context/) to separate instructions from evidence and decide what to leave out.

### Follow relationships when a direct lookup falls short

[GraphRAG](https://microsoft.github.io/graphrag/) is one approach to organizing and retrieving connected evidence. You don't need a graph just to look up an order by number. But when a parcel gets a replacement label, following the link to the new parcel can find a confirmation that a direct join on the old label misses. The new link helps find proof; it is not proof itself.

**Try it:** [Follow the Parcel, Then Check the Proof](/labs/ai-ready/video-lessons/graph-engineering-execution-context/#try-it-follow-the-parcel-then-check-the-proof) compares a direct join with a graph walk. It does not install or benchmark GraphRAG.

### Test behaviour before you release

[Eval-driven development](https://developers.openai.com/api/docs/guides/evaluation-best-practices) starts with cases that can change a release decision. A higher average can hide a new mistake, such as saying an order is ready using another order’s reservation. Keep that case visible, and keep a trace so you can see which record the system used.

**Try it:** In [When a Better Score Hides a Worse Decision](/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/), replay the same cases before and after a change. Decide which mistake should stop the release.

### Separate a long-running task from the decision to accept its result

*Documentation checked 30 December 2026.* Longer-running reasoning and bounded revision loops are useful only if the application knows when to stop, what to save and how to accept a result. [OpenAI’s persistent reasoning beta](https://developers.openai.com/api/docs/guides/persistent-reasoning) and [session outcomes in the Agents API public beta](https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes) illustrate these mechanisms. The documented persistent reasoning deadline is 24 hours, including time in the background queue, not a promise that a valid business result will arrive. A separate outcome evaluator can request revisions within a configured iteration limit; a limit of two evaluations allows one revision if the initial evaluation requests it. Availability and exact parameters may change. Neither mechanism replaces independent evidence, authorization, cost limits or an application deadline.

**Try it without any API:** Use [Lesson 19](/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/) to inspect recovered work, [Lesson 17](/labs/ai-ready/video-lessons/self-improving-agents-eval-gates/) to decide whether a candidate improvement passes, and [One Deadline for the Whole Request](/labs/ai-ready/engineering/one-deadline-for-the-whole-request/) to define a stop rule. Ask what happens when an evaluator requests changes after the business deadline. Keep the local acceptance decision separate from the hosted task status.

*Release note · 30 December 2026:* Added a dated direction connecting new hosted execution and evaluation mechanisms to the existing recoverability, revision and deadline lessons. This is a document review, not a model benchmark.

## More practice

- [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) compares tools for retrieval, tracing and evaluation across three experiments.
- [AI Engineering Skills to Practise and Retest](/labs/ai-ready/video-lessons/ai-engineering-skills-refresh/) compares the same SAP tasks with a reusable skill enabled and disabled.
- [Operational dashboards with OpenDashboards](/skill-hub/ai-assisted-analysis/ai-generated-dashboards-with-opendashboards/) uses eight synthetic migration records to test a generated dashboard against SQL. [Original video](https://www.youtube.com/watch?v=ypLpjnnHSZw)

## Editorial and source checks

The written lessons draw on selected AI Engineer talks published from 12 October to 11 November 2026. The lessons use enterprise practice cases and exercises to teach a specific decision. Talks and transcripts are external references, not hosted course lessons.

This is a selective **October–November 2026 research archive** drawn from recent AI Engineer recordings and accompanying transcripts. It is not a complete list of the channel's uploads. Links to the speaker's talk or transcript live in every lesson.

Reported percentages, benchmark improvements and customer results remain **speaker claims** unless independent evidence is identified. SAP practice cases are separate from documented product behaviour, and precise API details should always be checked against the current product and deployment model.

Treat speaker results as reported observations. For an architecture review, repeat the exercise on your own cases and preserve the inputs, scoring rule and unresolved failures.

**Next:** [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) · [AI Ready Deep Dives](/labs/ai-ready/deep-dives/) · [Business AI](/labs/business-ai/) · [Agent Architecture](/labs/ai-ready/agent-architecture/).
