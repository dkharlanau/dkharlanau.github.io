---
layout: course-lesson
title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
description: "How to write documentation for humans and AI agents from one source, with clear evidence, compact structure and measured retrieval tests."
permalink: /labs/ai-ready/video-lessons/agent-first-documentation/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review one-source documentation model, retrieval metrics and synthetic BP evidence exercise; vendor traffic claim remains attributed. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "write evidence-aware documentation for humans and AI retrieval"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-retrieval, ai-data-governance, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-first-documentation.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
  - type: "same_domain"
    title: "Three Graphs Behind a Dependable Agent"
    url: "/labs/ai-ready/video-lessons/graph-engineering-execution-context/"
# ai-discovery-managed:end
---
# Documentation for Humans and Agents: Small, Clear, Verifiable

**Write the rule once, with its exceptions beside it, in a place both people and tools can find.** A short answer that leaves out the detail that changes the decision is not a good answer.

At the returns desk, a clerk turns over a parcel and notices that the seal is torn. The returns guide says stock can go back on the shelf. Farther down, in a section about damaged products, it says stock with a broken seal must go to inspection. The assistant finds the first line and repeats it. Nothing in that line is false, but if the clerk follows it, the parcel goes to the wrong place.

I would put the decision on one page under the question people ask at the desk: can I put this parcel back on the shelf? The first answer would cover both cases. An intact seal may allow a return to stock under the normal rules. A broken seal means inspection. The same page would say who owns the rule and when this version takes effect. Search can point to that page instead of keeping another explanation someone has to remember to update.

Then I would ask the same question twice, first with the seal intact and then with it torn. I want to see the answer change for the right reason, with both answers pointing to the same rule. If search still finds the wrong paragraph, fix the headings or search result before building a separate documentation system. The aim is for someone at the desk to get the right instruction, even when they read only the part that applies to their parcel.

There are two different edits here. Moving the torn-seal exception closer to the rule is a documentation change; sending torn parcels back to stock would be a policy change. If I edit the document, I expect the clerk to reach the same decisions as before, with less searching. I would ask the process owner to agree on the decisions first. Then I would ask a colleague to read only the part our search tool returns. That tells us whether the document still works when someone lands in the middle of it.

The third parcel is worth keeping in the test: nobody checked its seal. A shorter guide might make the usual instruction sound like a default, but we still have to check. You don't need a model to spot that mistake. If the decision changes after an edit, find out whether the rule changed, the relevant line went missing, or the reader had to guess.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. Search returns only the paragraph saying a parcel may go back on the shelf. Explain what you would change in the guide and how to check that you didn't change the underlying policy.

<details>
<summary>What to listen for in your answer</summary>
<p>Put the broken-seal exception beside the rule and identify who owns it. Compare intact, torn and unchecked seals before and after. The expected decisions stay the same; somebody reading only the search result should no longer have to guess.</p>
</details>

That is how I read [Most of Your Docs Readers Are Now AI Agents](https://aietalks.com/talks/most-of-your-docs-readers-are-now-ai-agents), a discussion with Hahnbee Lee (Mintlify) and Lincoln Murr (Coinbase). The speakers report that agent visits rose on Mintlify-hosted docs. That describes their observations, not the audience of every website.

<figure>
<img src="/assets/img/articles/agent-docs-evidence-loop.svg" alt="One canonical article feeds a human reading path and a structured agent retrieval path, both checked against a shared evidence quality gate." width="760" height="610" loading="lazy" decoding="async">
<figcaption>The same source must stay readable to people and precise enough for a retrieval system; editing one view must not silently contradict the other.</figcaption>
</figure>

## The real failure: a precise question finds the wrong paragraph

Suppose a SAP consultant asks: "Does the source BP contain the transport zone, or did replication fail?" A search tool retrieves a page titled *Customer Master Data* that contains 8,000 words of unrelated fields. The model gets a few fragments, misses the ownership rule and invents a cause. Increasing the model's context window does not repair a weak document boundary.

A stronger page answers a specific task: **compare source and target master-data fields without interpreting a blank field as proof of failed replication**. It starts with the decision, then gives relevant field ownership, required evidence, exception states, and links.

| For the human reader | For retrieval and tools |
| --- | --- |
| What problem does this solve? | Stable title, canonical URL, concise description |
| What is the normal process? | One section per answerable task |
| Which alternatives could explain the symptom? | Explicit source of truth, date, system scope |
| What can I check next? | Typed objects, readable tables and short examples |
| What is not yet proven? | Source references and clear uncertainty |

## One source, not two conflicting manuals

A practical documentation contract:

~~~yaml
id: sap-bp-replication-diagnosis
title: Diagnose an out-of-date BP field
scope: synthetic-example
question: Why does the target not show the source value?
sources:
  - source_record_snapshot
  - target_record_snapshot
  - interface_processing_state
outcomes:
  - difference_confirmed
  - values_match
  - evidence_missing
owner: integration-and-master-data
review_due: 2026-12-01
~~~

This is an **illustrative content record**, not a schema supported by SAP or Mintlify. Keep the explanation in Markdown, and generate search metadata from the same owner file where possible. Do not manually maintain a second JSON explanation that can drift from the article.

API documentation is the lower layer. An agent may access it through an SDK, direct API, CLI, or MCP tool. MCP is a useful wrapper, not a substitute for stable API contracts or authorization. The speakers emphasize that practical agent accessibility depends on what the business exposes and how it is controlled.

## Five changes to make in an existing knowledge site

1. **Remove duplicate pages.** Identify a canonical owner for each question and use links for neighboring processes.
2. **Lead with the decision.** "When does the route determination fail?" is more useful than "Introduction to Logistics".
3. **Expose evidence boundaries.** Distinguish established system behavior, configuration-dependent behavior and hypotheses.
4. **Make examples deterministic.** Use practice inputs with known expected outputs and cite relevant sources.
5. **Test retrieval.** Ask representative questions and inspect the returned page and answer evidence, not only the quality of the prose.

Do **not** optimize for minimum tokens at any cost. Removing context that changes the decision makes a document shorter and more dangerous. Measure whether a qualified reader can find the correct answer.

## Try it in five minutes: move the exception beside the rule

A returns assistant receives just one excerpt in each round. Keep the question and the parcels the same. Change only what the excerpt contains. You can practise on paper; no model or search service is needed.

**Before:** “A returned parcel with an intact seal and a completed intake check may go back on the shelf.” The inspection rule for torn seals is on a different page and is not in the excerpt.

**After:** “A returned parcel with an intact seal and a completed intake check may go back on the shelf. A returned parcel with a torn seal must go to inspection.” Both rules are now under the same returns question.

For each excerpt, answer “Where should this parcel go?” for three parcels: one with an intact seal and a completed intake check, one with a torn seal, and one whose seal nobody checked. Write down the words that support each answer. If the excerpt or the intake record is missing a fact you need, say what you still need to check.

**Answer key.** The intact parcel may go back on the shelf in both rounds. The torn parcel cannot be routed from the first excerpt alone; it goes to inspection in the second. The unknown-seal parcel still needs a seal check in both rounds. If your rewrite changes the intact case or sends the unexamined parcel back to stock, you changed the rule rather than making it easier to find.

In a real documentation system, keep the owner and effective date with the rule, then inspect the exact excerpt delivered to the assistant. This paper exercise checks the wording of two excerpts, not whether a search tool will select the right one.

## A 45-minute experiment on DK Harlanau Labs

Pick one long article (for example, a SAP integration explanation). Before rewriting, prepare **ten questions**: three direct facts, three comparison questions, two failure diagnoses, two "not enough information" cases.

Record: correct page in top three, correct answer, source citation, unsupported claims, and reading time. Split the page into useful sections, improve headings and examples, but keep its canonical URL. Run the exact same questions again.

**Success:** readers and retrieval find the answer more reliably; no needed nuance is removed. **Failure:** fewer words but worse diagnoses, broken links or lost source ownership.

Try a handoff with two people: one edits the exception; the other uses search to check what changed. If they see different advice, fix the route back to the source before adding more documentation.

**Architect question:** Should a documentation team optimize only for agent consumption because traffic is changing? Defend a design where the human author, automated checks and readers each have a clear role.

Further reading: [AI Ready — Data & RAG](/labs/ai-ready/data-rag/) · [Prompt and Context](/labs/ai-ready/engineering/prompt-context/) · [Source transcript](https://ainotes.us/summary/most-of-your-docs-readers-are-now-ai-agents-hahnbee-lee-mintlify-lincoln-murr).

**Remember:** Keep the rule, its exception and its owner together.

**Source boundary:** Traffic and product direction are speakers' accounts. The SAP documentation contract and exercise were created for practice.

*Editorial review covers the educational reasoning and practice examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Explained the difference between a documentation edit and a policy change, and added a five-minute exercise to check that moving an exception closer does not change the rule.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a torn-seal example to show why a rule and its exception should be found together.</span></li>
</ul>
