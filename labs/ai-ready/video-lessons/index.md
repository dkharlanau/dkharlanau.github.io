---
layout: default
title: "AI Engineering: Design, Test and Operate AI Agents"
description: "A written course for architects, consultants and developers: design, evaluate and operate AI agents in 22 lessons, with a Python lab and SAP capstone."
permalink: /labs/ai-ready/video-lessons/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review of the course directory, exercises and evidence distinctions; individual speaker claims and linked lesson reviews remain separate."
search_intent: "written AI engineering course with sequential lessons on agents, retrieval, evaluation and production"
last_modified_at: 2026-12-17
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

**4 modules · 22 written lessons · Python lab · Capstone**

An integration service accepts an update from SAP. An AI assistant tells the planner the warehouse has applied it. What did it actually check? That gap between a status message and a business result is where this course starts.

I wrote this course for solution architects, consultants, analysts and developers who need to decide where an AI agent helps, what it should be allowed to do, and how to tell whether it did the job. The cases use SAP and other enterprise workflows. The decisions apply well beyond those examples. You can work through the written lessons without a SAP system or a paid AI account. Basic Python helps if you want to run the lab.

[Start Module 1 · Lesson 01](/labs/ai-ready/video-lessons/agent-harness-rebuild/)

The four modules build on each other: design the agent, give it evidence, evaluate its answers, then decide whether it is ready for a limited pilot. At each checkpoint, try the idea on a different case. Can you explain why your design works, what could break it, and how you would find out?

I update the course as the field changes. I select recent engineering talks, documentation and experiments for what they help you understand or test. The written lessons stand on their own; the external references are there when you want to go deeper.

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
  <ol class="research-route-list research-route-list--directory" role="list" start="{{ first_lesson_number }}">
    {% for lesson in module_lessons %}
      {% assign lesson_number = lesson_number | plus: 1 %}
      {% assign lesson_url = lesson_base | append: lesson.slug | append: '/' %}
      {% assign lesson_page = site.pages | where: 'url', lesson_url | first %}
      <li><a href="{{ lesson_url | relative_url }}" data-open-same-tab="true"><strong>Lesson {% if lesson_number < 10 %}0{% endif %}{{ lesson_number }}. {{ lesson_page.title | escape }}</strong><small>{{ lesson.question | escape }}</small></a></li>
    {% endfor %}
  </ol>
  <p id="{{ module.anchor }}-checkpoint"><strong>Checkpoint:</strong> {{ module.checkpoint | escape }}</p>
  {% if forloop.last %}
  <p><a href="#capstone-a-defensible-sap-solution-architect-answer">Continue to the capstone →</a></p>
  {% else %}
  {% assign next_module = site.data.ai_course.modules[forloop.index] %}
  <p><a href="#{{ next_module.anchor }}">Continue to Module {{ next_module.id }} · {{ next_module.title | escape }} →</a></p>
  {% endif %}
</section>
{% endfor %}

## One case to carry through the course

A warehouse service accepts a delivery update. The planner wants to know whether it can be used for the next pick. The integration team can trace the request through the service; the warehouse team can check the delivery record that drives the pick. An assistant should say which of those facts it actually checked, and ask for the second one when it has only the first. For example, if the service confirms acceptance but the warehouse record is not visible, the assistant can say, “Update accepted; warehouse result not checked.” It can then give the warehouse team the original request reference to check.

Use [Lesson 2](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) to decide when to wait, when to investigate and what would justify another attempt. For a longer experiment with executable checks, use the [AI Engineering lab course](/labs/ai-ready/engineering-course/).

## Two guides to keep nearby

- [Prompt engineering with GPT-6.3 Astra](/labs/ai-ready/engineering/prompt-context/#gpt-63-astra-one-task-one-checked-result): write a clear brief and choose how to verify the result.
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

## Optional exercises from the November programme

These three written exercises extend the core programme. They are optional and do not count toward the 22 lessons. The 2–4 November [AI Native DevCon programme](https://tessl.io/devcon) confirms their topic and speaker context; the complete talks have not been independently reviewed here. The articles therefore explain practical architecture choices without attributing specific technical conclusions to the speakers.

| Applied research lesson | What you will be able to do |
| --- | --- |
| [**Context Is Not Memory: Five Lifecycles**](/labs/ai-ready/video-lessons/context-lifecycle-engineering/) | Separate policy, task, source evidence, domain knowledge and preference by authority, scope and freshness. |
| [**AI Coding in Legacy Systems: Small Changes, Strong Evidence**](/labs/ai-ready/video-lessons/agentic-coding-in-legacy-sap/) | Write a bounded change contract and prove that a refactor preserves business behavior. |
| [**From AI Coding to an Agentic SDLC**](/labs/ai-ready/video-lessons/agentic-sdlc-governance/) | Connect business intent to tests, exact commits, approvals, release and operating outcomes. |

**Recommended sequence:** context lifecycle → legacy change envelope → agentic SDLC. The output is one small, testable migration-validation change with an evidence ledger and an explicit owner.

## More practice

- [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) compares tools for retrieval, tracing and evaluation across three experiments.
- [AI Engineering Skills to Practise and Retest](/labs/ai-ready/video-lessons/ai-engineering-skills-refresh/) compares the same SAP tasks with a reusable skill enabled and disabled.
- [Operational dashboards with OpenDashboards](/skill-hub/ai-assisted-analysis/ai-generated-dashboards-with-opendashboards/) uses eight synthetic migration records to test a generated dashboard against SQL. [Original video](https://www.youtube.com/watch?v=ypLpjnnHSZw)

## Editorial and source checks

The written lessons draw on selected AI Engineer talks published from 12 October to 11 November 2026. They add a synthetic enterprise scenario, an exercise and a decision to think through. Talks and transcripts are external references, not hosted course lessons.

This is a selective **October–November 2026 research archive** drawn from recent AI Engineer recordings and accompanying transcripts. It is not a complete list of the channel's uploads. Links to the speaker's talk or transcript live in every lesson.

Reported percentages, benchmark improvements and customer results remain **speaker claims** unless independent evidence is identified. Synthetic SAP exercises are clearly separated from supported product functionality, and precise API details should always be checked against the current product and deployment model.

Treat speaker results as reported observations. For an architecture review, repeat the exercise on your own cases and preserve the inputs, scoring rule and unresolved failures.

**Next:** [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) · [AI Ready Deep Dives](/labs/ai-ready/deep-dives/) · [Business AI](/labs/business-ai/) · [Agent Architecture](/labs/ai-ready/agent-architecture/).
