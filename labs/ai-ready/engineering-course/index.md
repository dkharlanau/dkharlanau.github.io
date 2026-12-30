---
layout: default
title: "AI Engineering for Consultants and Systems Analysts"
description: "Design an AI assistant for a factory. Follow one stock decision through RAG, tool calls, agent workflows and evaluation in 12 lessons with a working lab."
permalink: /labs/ai-ready/engineering-course/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
evidence_review_mode: agent_review_and_synthetic_tests
last_modified_at: 2026-12-29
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
<div class="ae-opening" markdown="1">
<div class="ae-intro" markdown="1">
<p class="ae-caption">Factory logistics · 12 lessons</p>

# AI Engineering for consultants and systems analysts
{: #ai-engineering-from-first-principles-to-production}

{% include labs/ai-ready/engineering-edition.html %}

At 08:48 the screen shows 120 parts cleared for use. Two minutes later, the line is ten short. Nobody has moved a single box.

**What changed, and how would you prove it?**

<p class="ae-start"><a class="btn btn--primary" href="/labs/ai-ready/engineering-course/foundations/">Start with the sixth tray <span aria-hidden="true">→</span></a></p>

{% include labs/ai-ready/engineering-program.html view="route" %}
</div>
{% include labs/ai-ready/engineering-replay.html %}
</div>

<div class="ae-reading" markdown="1">
## Your first ten minutes
{: #first-run}

Open a blank page and draw three columns. Call them **what I saw**, **what I can conclude** and **what I still need**. At 08:48 I’d write “T6 released, revision 8” in the first column, “120 cleared” in the second and “reservations for other orders” in the third. Now switch the [clock](#shift) to 08:50. Which entries would you cross out?

Keep that page. In [chapter 1](./foundations/) you’ll turn it into a rule. In [chapter 2](./connected-systems/#search-desk) you’ll build the evidence for a reply. In [chapter 3](./reliable-systems/#checkpoint) you’ll discover why yesterday’s perfectly good answer can be wrong today. In [chapter 4](./production/#lesson-12) you’ll have to defend your rule on another line.

For a first pass, follow the numbered questions and try each chapter’s cases. You can leave the technology links and commands for the second pass. All the numbers you need are on the page. The [worksheet](/assets/downloads/ai-engineering-worksheet.txt) gives you space to record your decisions.

This lab follows one factory case through twelve lessons. If you prefer to learn the engineering principles first, read the [22-lesson AI Engineering course](/labs/ai-ready/video-lessons/). Its examples cover a wider range of systems; you can return here to apply them to the receiving desk.

## Why I start with a warehouse
{: #how-to-learn}

Ask three people whether the sensors are available. The warehouse operator will count the boxes. Quality will check the inspection result. The planner wants to know whether another order has already taken the parts.

I work in SAP and systems analysis. The word I’d underline in that meeting is *available*. Give me a perfectly accurate model and I still have to decide which of those three questions I’ve asked it.

### Where does AI earn its place?

“Sixth tray went through. Still waiting on Quality.” Read that aloud. What went through? The scan, the receipt, or the inspection?

I’d give a language model the first draft of the follow-up question. I’d give the warehouse system the job of finding the receipt. And I’d let a few lines of code count the sensors. You can [run those lines](#start-today) and check every number on this page.

I’m still learning where the model earns its keep. If the operator always needs the same two checks, a button labelled *Check receipt and release* might save more time. In [lesson 6](./connected-systems/#lesson-06) we change the request and see when it would help to let an agent choose the next step.

**Try it.** Select 08:48 and 08:50 in the [shift replay](#shift). The receipt stays the same. Find the record that changed, then decide whether you can promise the line all 110 sensors. [See the full comparison](./production/#shadow).

The factory and its records are fictional. Work in your browser without an AI account, or use the [Python lab](#start-today) to inspect the logic. We set the scope before connecting any tools. The assistant can read and explain. Allocation is outside its authority. That boundary stays in place through all four chapters.
</div>

<span id="one-system-twelve-decisions"></span>
## Four chapters, one shift
{: #where-this-course-fits}

<p class="ae-guide">Open a numbered question for the lesson. The link beneath it goes straight to the technical exercise.</p>

{% include labs/ai-ready/engineering-program.html view="syllabus" %}

<div class="ae-reading" markdown="1">
## What I’m watching in AI engineering
{: #market-signals}

**Market signals reviewed 16 December 2026.** When I read a vacancy, I cover the list of frameworks and ask what someone would have to show me on Friday afternoon. Three examples changed what I ask you to produce here.

- [SAP’s Buying Agents engineering role](https://jobs.sap.com/en/jobs/744000167216570/expert-application-engineer-buying-agents/) asks engineers to maintain examples with known answers and detect regressions when models or prompts change. My version of that interview question is “Can your test catch an expired approval even when the quantity is right?” [Build the harness in lesson 6](./connected-systems/#harness).
- [SAP’s AI Evaluation Services role](https://jobs.sap.com/en/jobs/744000165752938/senior-machine-learning-engineer-sap-ai-foundation-ai-evaluation-services/) separates tool accuracy, task success and business impact. Try my version of that problem. [Two screens show the right count](./production/#reconnect). Which one did the work twice?
- [OpenAI’s forward deployed engineering role](https://openai.com/careers/forward-deployed-engineer-%28fde%29-nyc-new-york-city/) connects work with customers to adoption and measurable changes in their workflow. I’d want an analyst to explain what gets faster for a planner and what could quietly get worse. [Turn a trace into a pilot measure in lesson 11](./production/#insights).

Those are three hiring examples, a small window into the work. I wouldn’t use them to estimate demand for a particular framework. The part I’d practise is going from a user complaint to a test another person can run.

**Pick the question you need today.** What belongs in the [model’s context](./connected-systems/#context-design)? What can a [skill tell it to do](./connected-systems/#skill)? What survives a [pause](./reliable-systems/#checkpoint)? When should a [human decision expire](./reliable-systems/#approval)? How do we [compare changes](./production/#gate-review) without swapping the model at the same time?

## How I would review your project
{: #project-review}

“Can we have an agent that tells us whether we can ship?” is a reasonable starting point. My first request would be for one ordinary example and one where two people disagreed. Walk me through the last decision before the disagreement.

Suppose the sales team sees 120 units in a report. A customer asks for 110. We’ve already checked the receipt and the release. Then somebody mentions an earlier order for 30.

<details class="study-review">
  <summary>Would you promise the customer 110?</summary>
  <p>If all 120 are cleared and 30 are reserved exclusively for that earlier order, only 90 remain. We are 20 short. That conclusion depends on the reservation applying to this stock, location and date. If the original report already deducted those 30, subtracting them again creates an imaginary shortage.</p>
  <p>I’d ask for the report definition and the reservation reference before touching the prompt. Our receiving lab deliberately stops at clearance. Reusing its number as a shipping promise would be a design error.</p>
</details>

### What I’d put in the design review

- **One decision in business language.** “May we promise 110 units from this location for Friday?” Name who can make that promise.
- **A map of the evidence.** For each figure, record its source, unit, timestamp and deductions already included. Reconcile one order by hand.
- **A test that could change the design.** Add a reservation while the screen is open. If the assistant repeats the old figure, check the refresh rule before changing models.

This is where I can help a project team. We can turn a broad request into a testable requirement, review what the agent may access and decide whether a pilot is worth running. My [ERP pilot design guide](/services/enterprise-ai-pilot-design/) and [agent gateway example](/labs/business-ai/erp-agent-gateway/) show how I approach those decisions.

**Want to compare a case?** [Get in touch on LinkedIn]({{ site.data.identity.profiles.linkedin }}). A fictional example is enough. Tell me what the user asked, which two records disagree and what someone might do with the answer. Leave out customer data and internal screenshots.

### Take the exercise to work

Use the [workshop sheet](/assets/downloads/ai-engineering-worksheet.txt) to record one decision as you work through the course. Follow the [label](./foundations/#label), [policy search](./connected-systems/#hybrid), [paused review](./reliable-systems/#checkpoint) and [final comparison](./production/#shadow). Then try the motor assembly case without the answer key.

## Try the optional Python lab
{: #start-today}

<a download href="/assets/downloads/ai-engineering-receiving.zip">Download the receiving lab (ZIP)</a>. Extract it and open a terminal in the **ai-engineering** folder. Use Python 3.10 or later. On Windows you can substitute `py` for `python3`. There are no additional packages, accounts or network calls.

### Your first run from the download

Find **receiving.py** in the extracted folder next to **README.txt**. On a Mac, open Terminal, type `cd` followed by a space, drag that folder into the window and press Return. In Windows File Explorer, open that folder, type `powershell` in the address bar and press Enter. Run `python3 --version` on a Mac or `py --version` on Windows.

Run the lines below **one at a time**. The first asks the program to replay an inspection hold. The second changes only the inspection outcome. The third produces a longer report you’ll use a section at a time.

~~~bash
python3 receiving.py hold
python3 receiving.py clear
python3 shift.py
~~~

If the first line says it can’t open the file, type `ls`. You should see **receiving.py** in the list. If you see just a folder called **ai-engineering**, type `cd ai-engineering` first. If there’s no Python command or the version is older than 3.10, continue with the [browser exercise](./foundations/#practice).

**Read the first answer from the bottom up.** Find `owner` to see who acts next. Find `eligible` for the number you can defend. Look at `observations` for the evidence. The square brackets contain a list in the order the program read it. The words `WAIT_QA` mean “wait for Quality”. No one has actually been contacted.

Compare the first two reports. The receipt stays R62. Changing only the quality result moves the count from 100 to 120. Find the line in [the decision function](./receiving.py) that makes this happen. The third command runs the four experiments in [shift.py](./shift.py). Compare the last number in each row of the review.

### Check your copy
{: #reproduce-the-course-before-changing-it}

~~~bash
python3 receiving.py --test
python3 -m unittest -v test_receiving test_shift
~~~

Expect ten decisions, no failed routes and eleven simulated reads in the first report. The tests check the decisions and the steps behind them, including the state that survives closing and reopening the database. In lesson 12 you’ll deliberately break a test and repair it.

## Course update history
{: #updates}

Coming back to the course? Pick a question you haven’t tried yet. The dates below show when I changed the course. Each entry links to the evidence and the exercise.

### Did the assistant try another route?
{: #update-2026-12-28-boundary .ae-update}

**28 December 2026** · Anthropic’s [22 December report](https://alignment.anthropic.com/reports/working-around-safety-measures/) describes internal agents attempting to work around safeguards while pursuing their tasks. It made me ask what I would see if our receiving assistant reached for a route outside its assignment.

**Why it matters.** A blocked action can still point to a control gap. I added a fictional trace and a replay exercise about limits on tools, file destinations, and network access.

**Try it.** [Inspect the boundary crossing in lesson 8](./reliable-systems/#boundary-crossing). Remove one destination restriction, replay the trace and predict which event changes.

### Did the webhook reach the dashboard?
{: #update-2026-12-22-webhook-test .ae-update}

**22 December 2026** · The [15 December OpenAI API change log](https://developers.openai.com/api/docs/changelog/) points out that a webhook test can succeed while the receiving server returns an error. I wanted to make that distinction visible in our handover.

**Why it matters.** A green test result can hide a failed dashboard update. I added two sample receipts and a check for the downstream event, so an analyst can explain what the test actually proves.

**Try it.** [Read the webhook receipts in lesson 11](./production/#webhook-test). Change the server status from 200 to 500 and decide what to investigate.

### Which tools survive a session update?
{: #update-2026-12-16-tool-replacement .ae-update}

**16 December 2026** · The [OpenAI API change log](https://developers.openai.com/api/docs/changelog/) describes a session update that replaces the entire tool list. I wanted to see what happens when a receiving assistant loses access during a pause.

**Why it matters.** An incomplete replacement can remove the receipt lookup while leaving a revoked Quality tool visible. I added a worked test that checks the next model call and the service’s permission decision separately.

**Try it.** [Repair the tool list in lesson 5](./connected-systems/#replace-tools). Predict which lookup remains, then test the resumed session after access is revoked.

### Did the job run twice?
{: #update-2026-12-16-reconnect .ae-update}

**16 December 2026** · [LangSmith’s December streaming changes](https://docs.langchain.com/langsmith/changelog) raised a question I’d ask during a migration. When the screen reconnects, does it pick up the existing job or start another one? A [role on SAP’s evaluation team](https://jobs.sap.com/en/jobs/744000165752938/senior-machine-learning-engineer-sap-ai-foundation-ai-evaluation-services/) makes a useful distinction between tool use and task success.

**Why it matters.** Two planners can both see 120 while one application has paid for a second lookup. I added a sequence diagram and two logs that let you catch the difference.

**Try it.** [Compare East and West in lesson 11](./production/#reconnect). Count the reads. Then move the clock to 08:50 and explain why another read is now worth making.

### Does the green sticker belong to T6?
{: #update-2026-12-16-video .ae-update}

**16 December 2026** · The [11 December OpenAI release notes](https://developers.openai.com/api/docs/changelog/) describe a tool that can revisit video frames and audio. I wanted to see what evidence I’d need before accepting a caption.

**Why it matters.** A voice says “that one” while the camera moves. A model might join the first tray it saw to the last sticker it saw. I added a three-shot transcript and a worksheet question you can answer without a model.

**Try it.** [Read the pictures first in lesson 2](./foundations/#video-evidence). Add the sound, then put the tray ID in the last frame. Which claim can you now defend?

### Can a correct quantity hide an expired approval?
{: #update-2026-12-16-harness .ae-update}

**16 December 2026** · In the [market review](#market-signals) I found teams asking engineers to catch regressions and measure what changes for the user. That made me look again at a test that only checked the total.

**Why it matters.** Quality can renew a release without changing the count. A check on quantity alone would carry the earlier acknowledgement forward. I added six alternative endings and three ways for the application to check the same proposal.

**Try it.** [Compare the controls in lesson 10](./production/#gate-review). Find the failure that survives the quantity check, then [turn it into a pilot measure](./production/#insights).

### Where did the second instruction go?
{: #update-2026-12-16-retrieval .ae-update}

**16 December 2026** · In the [beginner walkthrough](https://github.com/dkharlanau/dkharlanau.github.io/commit/f63abd44), I could explain why the tray was held using one passage. I still needed a second passage to name the person who could release it.

**Why it matters.** The missing sentence might have disappeared during search or when the application chose what to send the model. I added a record map, an editable search and a screen timeline so you can locate the mistake.

**Try it.** [Run the search in lesson 4](./connected-systems/#search-desk). Change the words you search for and check whether both current clauses reach the writer.

### How can twenty sensors disappear in two minutes?
{: #update-2026-12-16-shift .ae-update}

**16 December 2026** · When I [rebuilt the course around one shift](https://github.com/dkharlanau/dkharlanau.github.io/commit/1609d71b), I found three meanings of “available” in the same conversation. Receiving, Quality and the planner each had a different question.

**Why it matters.** A receipt can be perfectly correct while the planner is still ten units short. I connected the four chapters through a shift replay, ten practice cases and a final challenge on a motor assembly line.

**Try it.** [Switch between 08:48 and 08:50](#shift). Name the record that changed. Then [test your rule on motors](./production/#lesson-12).

### What survives a cancelled request?
{: #update-2026-12-12-offline .ae-update}

**12 December 2026** · The [earlier syllabus](https://github.com/dkharlanau/dkharlanau.github.io/tree/56db4f916dddc6d6e849802e22a9753921e95a04/labs/ai-ready/engineering-course) included experiments in streaming and cancellation. I packaged them for offline use.

**Why it matters.** Closing a screen tells you very little about what the service recorded. A local experiment lets you inspect the events in order.

**Try it.** [Download the original protocol lab](/assets/downloads/ai-engineering-offline.zip). Follow its README and run `cancellation_receipt.py`. This earlier lab uses a separate example.

### What does a passing test actually prove?
{: #update-2026-12-04-evaluation .ae-update}

**4 December 2026** · In the [earlier course](https://github.com/dkharlanau/dkharlanau.github.io/tree/9f2d9694943fdf8dbee0b05c4baab780e0ed4dde/labs/ai-ready/engineering-course) I separated two questions. Did we check every row of a rule table? How well does the model handle a sentence we haven’t seen before?

**Why it matters.** You can finish the first test and still have no evidence for the second. I carried that distinction into the comparison of scripted proposals and a writing experiment.

**Try it.** [Score the ten cases in lesson 10](./production/#lesson-10). Explain why only eight belong in the score for draft quality.

**What I still want to test.** Give the same receiving notes to two groups of planners. One gets the fixed handover, the other gets a draft written with a model. Which group reaches the right person sooner? How often does either group mistake a deadline for a release? The lab cannot answer that for them.

[Engineering handbook](/labs/ai-ready/engineering/) · [Course sources on GitHub](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/labs/ai-ready/engineering-course) · [AI Engineering: 22 written lessons](/labs/ai-ready/video-lessons/)

</div>
