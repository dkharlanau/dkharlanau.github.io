---
layout: default
title: "AI Engineering for Consultants and Systems Analysts"
description: "Learn to design and test a read-only AI assistant for a factory receiving dock. Solve 12 practical lessons, replay ten cases and defend a pilot decision."
permalink: /labs/ai-ready/engineering-course/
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
career_skills: [ai-readiness, ai-agents-mcp, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course.json"
search_intent: "practical AI engineering for consultants and systems analysts using a manufacturing case"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "deep_dive"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "deep_dive"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "deep_dive"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "deep_dive"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
# AI Engineering for consultants and systems analysts
{: #ai-engineering-from-first-principles-to-production}

At 08:40 a scanner loses Wi-Fi on the receiving dock. Six trays of sensors are in front of you. The assembly line needs 110 sensors by 09:00. A supervisor asks, **“Can I promise the line all 110?”**

Your goal is to design an assistant that can show the evidence, explain a shortfall and name the person who can resolve it. You can work through all 12 lessons in your browser without coding or an AI account.

<p><a class="btn btn--primary" href="/labs/ai-ready/engineering-course/foundations/">Start with the sixth tray</a></p>

## Four chapters, one shift
{: #one-system-twelve-decisions}

<nav aria-label="AI Engineering chapters">
  <ol class="research-route-list research-route-list--directory">
    <li><a href="/labs/ai-ready/engineering-course/foundations/"><strong>01–03 · What can the assistant prove?</strong><small>Separate the model from the system. Write a requirement and three acceptance tests.</small></a></li>
    <li><a href="/labs/ai-ready/engineering-course/connected-systems/"><strong>04–06 · Does this need an agent?</strong><small>Find the right policy, define a tool and decide who chooses the next step.</small></a></li>
    <li><a href="/labs/ai-ready/engineering-course/reliable-systems/"><strong>07–09 · What happens when a device fails?</strong><small>Reconstruct a lost reply, prevent a duplicate and agree on a fallback.</small></a></li>
    <li><a href="/labs/ai-ready/engineering-course/production/"><strong>10–12 · Would you approve the pilot?</strong><small>Test a flawed assistant, draw the system and defend a decision on a new production case.</small></a></li>
  </ol>
</nav>

## How to study
{: #how-to-learn}

Use the <a download href="/assets/downloads/ai-engineering-worksheet.txt">workshop sheet and worked example (TXT)</a>. Write a prediction before you open an answer. Change one fact, then explain why your decision changes or stays the same.

**Consultants** can take the workshop questions, process map and pilot decision into a design discussion. Start by asking the supervisor what “available” means. Does it include stock still waiting for inspection?

**Systems analysts** can turn each answer into a field, a rule and a test. Start with the record that proves a tray passed inspection. What happens when the record names the wrong tray?

The plant, times, quantities and policies are invented. The key constraint is that the assistant can read records but cannot move stock. The exercises simulate possible model outputs so you can test the surrounding system. They do not measure a live model or describe a universal warehouse rule.

## Find a concept while you work
{: #where-this-course-fits}

- [Language model, prompt and context](./foundations/#lesson-01) · [AI system](./foundations/#lesson-02) · [Acceptance test](./foundations/#lesson-03)
- [Retrieval and RAG](./connected-systems/#lesson-04) · [Tools, APIs and MCP](./connected-systems/#lesson-05) · [Workflow and agent](./connected-systems/#lesson-06)
- [Timeout and idempotency](./reliable-systems/#lesson-07) · [Authorization](./reliable-systems/#lesson-08) · [Latency and fallback](./reliable-systems/#lesson-09)
- [Evaluation and traces](./production/#lesson-10) · [Architecture and monitoring](./production/#lesson-11) · [Pilot review](./production/#lesson-12)

## Try the optional Python lab
{: #start-today}

<a download href="/assets/downloads/ai-engineering-receiving.zip">Download the receiving lab (ZIP)</a>. Extract it, open a terminal in the **ai-engineering** folder and run the commands below one at a time. Use Python 3.10 or later. On Windows you can substitute `py` for `python3`. The exercises use only the standard library and work offline.

~~~bash
python3 receiving.py hold
python3 receiving.py clear
~~~

Compare the two reports. The receipt stays R62. Changing only the quality result moves the count from 100 to 120. Can you find the line in [the decision function](./receiving.py) that makes this happen?

### Check your copy
{: #reproduce-the-course-before-changing-it}

~~~bash
python3 receiving.py --test
python3 -m unittest -v test_receiving
~~~

The first command compares ten decisions to the answer key. Expect an empty list of failures and 11 simulated reads. The second runs seven tests that also check access, tool order, evidence and how a wrong proposal is rejected. Change something in a disposable copy and get a test to fail before you trust it.

For deeper study, see the [source files on GitHub](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/labs/ai-ready/engineering-course), [architecture map](/labs/ai-ready/#architecture-map) and [video lessons](/labs/ai-ready/video-lessons/). The download contains everything needed for this case. Older protocol and model experiments remain in the repository as separate technical references.
