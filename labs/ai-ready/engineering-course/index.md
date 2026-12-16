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

{% include labs/ai-ready/engineering-edition.html %}

At 08:40 the warehouse counts 120 sensors. Quality has cleared 100. The line needs 110 by 09:00. The scanner lost its connection after the last tray.

**Which number would you put in the assistant’s answer?**

My first question to the planner is, “What are you going to do with this number?” If you are looking for a missing box, I’ll tell you 120. If you are deciding whether to start the line, we have a problem.

<p><a class="btn btn--primary" href="/labs/ai-ready/engineering-course/foundations/">Start with the sixth tray</a></p>

## Four chapters, one shift
{: #one-system-twelve-decisions}

{% include labs/ai-ready/engineering-program.html view="route" %}

## Why I’m writing this course
{: #how-to-learn}

I come to AI engineering from SAP and systems analysis. When someone says the material is *available*, I want to see the document, the stock status and the demand we are looking at. Then I’ll ask when the report was refreshed. Here, those two minutes make a difference.

With AI I have a few more questions. What did we actually show the model? Why did it call this tool? If we take the model out, which part of the solution gets worse?

I’m learning this too. A few lines of code can count these sensors. What I want to find out is whether a model can spot a misunderstanding before the line stops. The operator says “available” and means “on the dock”. The planner hears “available” and assumes “cleared for my order”. Can the assistant catch that and ask a useful question?

**How to use the course.** Take one chapter at a time. Try the case first. Make a prediction, change one fact and explain to a colleague why your answer changed. Use the [workshop sheet](/assets/downloads/ai-engineering-worksheet.txt) to keep one design record through the four chapters. I’ve put my answers after the questions.

You can do this in the browser. The [Python lab](#start-today) is optional. The plant, system responses, shift times and policies are fictional. There is one important constraint on the assistant’s scope. It may read records and draft a handover. Only the planner can allocate the parts.

## The 12 lessons and their technologies
{: #where-this-course-fits}

The numbered questions open the lessons. The link below each one takes you to a technique and the problem I would use to test it. For a first reading, follow the chapters in order. For a design review, jump to a specific question.

{% include labs/ai-ready/engineering-program.html view="syllabus" %}

## Follow one decision through the system
{: #shift}

At 08:45 Quality puts the sixth tray on hold. At 08:48 it releases the tray. The planner opens the recommendation, takes a call and comes back at 08:50. In those two minutes Quality has changed its decision.

You can give the planner an accurate description of 08:48 and still create a problem at 08:50. Find the first point in your design where you could catch it.

1. [Read the label](./foundations/#label). What can a photo establish?
2. [Find the procedure](./connected-systems/#hybrid). Can an excellent search result still omit the owner?
3. [Resume the paused review](./reliable-systems/#checkpoint). Which observation expired?
4. [Compare the two runs](./production/#shadow). Would you pay for one more read?

## Try the optional Python lab
{: #start-today}

<a download href="/assets/downloads/ai-engineering-receiving.zip">Download the receiving lab (ZIP)</a>. Extract it and open a terminal in the **ai-engineering** folder. Use Python 3.10 or later. On Windows you can substitute `py` for `python3`. There are no additional packages, accounts or network calls.

~~~bash
python3 receiving.py hold
python3 receiving.py clear
python3 shift.py
~~~

Compare the first two reports. The receipt stays R62. Changing only the quality result moves the count from 100 to 120. Find the line in [the decision function](./receiving.py) that makes this happen. The third command runs the four experiments in [shift.py](./shift.py). Compare the last number in each row of the review.

### Check your copy
{: #reproduce-the-course-before-changing-it}

~~~bash
python3 receiving.py --test
python3 -m unittest -v test_receiving test_shift
~~~

Expect ten decisions, no failed routes and eleven simulated reads in the first report. The tests check the decisions and the steps behind them, including the state that survives closing and reopening the database. In lesson 12 you’ll deliberately break a test and repair it.

## What changed
{: #updates}

**16 December 2026** · I rebuilt the course around the receiving dock. The four chapters now share one design problem, ten browser cases and a second assembly line for the final review. This edition adds a technology guide and four experiments on label capture, retrieval, saved state and evaluation. The model outputs and ranked lists are examples. The code merges rankings, saves and reloads a checkpoint in SQLite and compares the routes.

**12 December 2026** · The [earlier syllabus and exercises](https://github.com/dkharlanau/dkharlanau.github.io/tree/56db4f916dddc6d6e849802e22a9753921e95a04/labs/ai-ready/engineering-course) brought together the first offline pack. I’ve kept those separate [protocol experiments](/assets/downloads/ai-engineering-offline.zip) for readers who want to examine streaming, cancellations and evaluation in detail. They use a different example.

**4 December 2026** · The [earlier course](https://github.com/dkharlanau/dkharlanau.github.io/tree/9f2d9694943fdf8dbee0b05c4baab780e0ed4dde/labs/ai-ready/engineering-course) distinguished checking every case in a small rule table from testing how a model handles unfamiliar language. That distinction still matters in [lesson 10](./production/#lesson-10).

**What I still want to test.** Give the same receiving notes to two groups of planners. One gets the fixed handover, the other gets a draft written with a model. Which group reaches the right person sooner? How often does either group mistake a deadline for a release? The lab cannot answer that for them.

[Engineering handbook](/labs/ai-ready/engineering/) · [Course sources on GitHub](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/labs/ai-ready/engineering-course) · [Video lessons](/labs/ai-ready/video-lessons/)
