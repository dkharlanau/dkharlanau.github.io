---
layout: default
title: "AI Engineering video lessons for SAP teams"
description: "22 practical AI Engineer lessons on agent architecture, AI tools, data, RAG, graph engineering, cost, evaluation and SAP operations."
permalink: /labs/ai-ready/video-lessons/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review of the course directory, exercises and evidence distinctions; individual speaker claims and linked lesson reviews remain separate."
search_intent: "AI engineering video lessons on agents retrieval evaluation and enterprise architecture"
last_modified_at: 2026-12-12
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
    title: "Why One Bounded Agent Can Beat Ten Specialists"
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

# AI Engineering video lessons for SAP teams

The 22 lessons follow an AI agent from its first tool call to evaluation and production use. Each pairs a talk with a decision you can practise in an SAP project.

<nav class="course-topics" aria-label="Course contents">
  {% for module in site.data.ai_course.modules %}<a href="#{{ module.anchor }}">{{ module.title }}</a>{% endfor %}
  <a href="#practical-lab-run-the-synthetic-evaluator">Python lab</a>
</nav>

{% assign lesson_base = '/labs/ai-ready/video-lessons/' %}
{% for module in site.data.ai_course.modules %}
<section class="course-module" aria-labelledby="{{ module.anchor }}">
  <h2 id="{{ module.anchor }}">{{ module.title }}</h2>
  {% if forloop.first %}<p class="course-prerequisite">New to agent runtimes? Read the <a href="/labs/ai-ready/standard-agents/" data-open-same-tab="true">Standard Agents primer</a>.</p>{% endif %}
  <ul class="research-route-list research-route-list--directory" role="list">
    {% assign module_lessons = site.data.ai_course.lessons | where: 'module', module.id %}
    {% for lesson in module_lessons %}
      {% assign lesson_url = lesson_base | append: lesson.slug | append: '/' %}
      {% assign lesson_page = site.pages | where: 'url', lesson_url | first %}
      <li><a href="{{ lesson_url | relative_url }}" data-open-same-tab="true"><strong>{{ lesson_page.title | escape }}</strong><small>{{ lesson.question | escape }}</small></a></li>
    {% endfor %}
  </ul>
</section>
{% endfor %}

## Three additional exercises from the November programme

The original 22 video lessons remain the **video-sourced** track. The following three pages are a separate **conference-agenda research track**. The 2–4 November [AI Native DevCon programme](https://tessl.io/devcon) confirms their topic and speaker context; the complete talks have not been independently reviewed here. The articles therefore explain practical architecture choices without attributing specific technical conclusions to the speakers.

| Applied research lesson | What you will be able to do |
| --- | --- |
| [**Context Is Not Memory: Five Lifecycles**](/labs/ai-ready/video-lessons/context-lifecycle-engineering/) | Separate policy, task, source evidence, domain knowledge and preference by authority, scope and freshness. |
| [**AI Coding in Legacy Systems: Small Changes, Strong Evidence**](/labs/ai-ready/video-lessons/agentic-coding-in-legacy-sap/) | Write a bounded change contract and prove that a refactor preserves business behavior. |
| [**From AI Coding to an Agentic SDLC**](/labs/ai-ready/video-lessons/agentic-sdlc-governance/) | Connect business intent to tests, exact commits, approvals, release and operating outcomes. |

**Recommended sequence:** context lifecycle → legacy change envelope → agentic SDLC. The output is one small, testable migration-validation change with an evidence ledger and an explicit owner.

## One case to carry through the course

Suppose a support assistant sees an outbound IDoc in status 03 and tells the user the order was posted. Ask three colleagues to mark that answer. The integration lead can confirm the handoff to the port. The application owner still needs the receiving document. The person responsible for access may have deliberately withheld that second read.

I would give full credit to an assistant that names the missing evidence and routes the question to an authorized reader. Try the [IDoc handover exercise](/atlas/diagnostics/sap-idoc-status-diagnostics/#status-handover) before changing the prompt. For a longer experiment with executable checks, use the [AI Engineering lab course](/labs/ai-ready/engineering-course/).

## A four-week practice path

**Week 1 — Prove the architecture.** Compare one agent and several specialists for a synthetic SAP incident. Model the tool scope, identity, stop states, and retry after an unknown outcome. Deliver an architecture decision record.

**Week 2 — Give the agent the right evidence.** Take a public technical page and build a ten-question retrieval test. Compare lexical retrieval to a documented alternative. Build six source-backed dependency edges. Deliver a small evidence register.

**Week 3 — Improve without gaming the test.** Use the provided [12-case synthetic evaluation](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/labs/ai-ready/video-lessons/examples). Add one unseen case, one tool-failure case and an unsafe-write case. Evaluate baseline vs candidate. Measure quality, cost and actual accepted cases.

**Week 4 — Production and leadership.** Propose a read-only SAP support pilot, a PR evidence gate, a limited execution platform and an approval model. Measure whether the process becomes faster **end to end**, not whether the agent emits more text.

The schedule is an optional learning plan, not a course completion claim or a certification.

## Practical lab: run the synthetic evaluator

From a checkout of the website repository:

~~~bash
python3 labs/ai-ready/video-lessons/examples/agent-eval.py
python3 labs/ai-ready/video-lessons/examples/agent-eval.py --json
python3 labs/ai-ready/video-lessons/examples/agent-eval.py --gate
~~~

The JSON fixture contains curated baseline and candidate outputs, **not real model results**. The evaluator checks the recorded status, evidence references, and write flag; it rejects missing or malformed evidence and write fields. The gate requires at least 90% accepted synthetic cases, complete recorded fields, and zero recorded unauthorized writes. These fields do not independently prove what an agent or tool did: verify access decisions and side effects using trustworthy tool traces and separate enforcement tests. Use the fixture as a starting contract, then replace illustrative outputs with observations from a real approved test harness.

For a read-only SAP support exercise, [download the five synthetic cases](/labs/ai-ready/video-lessons/examples/sap-support-eval-cases.json). They cover an IDoc port handoff, missing evidence, permission denial, a prohibited write, and conflicting records. Run them with `python3 labs/ai-ready/video-lessons/examples/agent-eval.py --dataset labs/ai-ready/video-lessons/examples/sap-support-eval-cases.json --gate`. The fixture includes reviewer checks for response and tool-trace inspection that the deterministic runner cannot verify.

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

## More practice

- [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) compares tools for retrieval, tracing and evaluation across three experiments.
- [AI Engineering Skills to Practise and Retest](/labs/ai-ready/video-lessons/ai-engineering-skills-refresh/) compares the same SAP tasks with a reusable skill enabled and disabled.
- [Operational dashboards with OpenDashboards](/skill-hub/ai-assisted-analysis/ai-generated-dashboards-with-opendashboards/) uses eight synthetic migration records to test a generated dashboard against SQL. [Original video](https://www.youtube.com/watch?v=ypLpjnnHSZw)

## Editorial and source checks

These lessons draw on AI Engineer talks published from 12 October to 11 November 2026. Each pairs an interpretation of the talk with a synthetic SAP or engineering scenario, an exercise and a question for discussion.

This is a selective **October–November 2026 research archive** drawn from recent AI Engineer recordings and accompanying transcripts. It is not a complete list of the channel's uploads. Links to the speaker's talk or transcript live in every lesson.

Reported percentages, benchmark improvements and customer results remain **speaker claims** unless independent evidence is identified. Synthetic SAP exercises are clearly separated from supported product functionality, and precise API details should always be checked against the current product and deployment model.

Treat speaker results as reported observations. For an architecture review, repeat the exercise on your own cases and preserve the inputs, scoring rule and unresolved failures.

**Next:** [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) · [AI Ready Deep Dives](/labs/ai-ready/deep-dives/) · [Business AI](/labs/business-ai/) · [Agent Architecture](/labs/ai-ready/agent-architecture/).
