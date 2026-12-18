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

**Write the rule and the exception where a person can find both in one visit.** The instruction should still work when someone sees it in a search result rather than reading the whole manual from the beginning.

## The instruction the returns desk actually needs

At the returns desk, a clerk notices that the seal on a parcel is torn. They search the guide and find a paragraph saying that returned stock can go back on the shelf. The assistant finds the same paragraph and repeats it. Farther down the guide, under a heading about damaged goods, there's an exception: if the seal is broken, send the item to inspection.

The team may have written both parts correctly. The problem is how people reach them. The clerk is not reading a manual during a quiet afternoon. They have one parcel in front of them and need a decision. Search has taken them to a paragraph that answers the usual case and leaves out the detail that changes this one. Making the reply friendlier would make that mistake easier to follow.

I would start with the question the clerk asks: “Can I put this parcel back on the shelf?” Put the relevant conditions next to the decision. If the seal is intact, follow the normal returns checks. If it's broken, send the parcel to inspection. If nobody checked it, check it before choosing either route. The third case matters. Otherwise an assistant might quietly treat an unchecked seal as an intact one, especially if a short summary makes the usual route sound automatic.

## Keep one place where the rule can change

I would give that instruction a single owner, a stable address and an effective date. If two warehouses use different rules, say which location the instruction covers instead of keeping two pages with the same title and hoping search picks the right one. You don't have to move to a new documentation platform to do this. One maintained page and a direct link can be enough. If a team also needs a checklist in the returns screen, link it to the maintained rule or generate it from the same source instead of copying the prose into another page.

Then decide what search should bring back. Some systems split a page into smaller passages before they index it. If the passage about the normal route doesn't include the exception, the best written page can still produce a wrong answer downstream. Keep the decision and exceptions close, and check the actual passage the assistant receives. If a search result is cropped after the first sentence, adjust the excerpt or direct the user to the section rather than letting the assistant complete the missing policy from memory.

There's also a change-control question here. Moving a torn-seal exception next to its rule is an editorial change; letting those parcels return to stock is a policy change. If I'm only rewriting the guide, I expect each of the existing cases to lead to the same action afterward. If the policy has changed, I want the process owner to confirm the new behavior and when it applies. A smoother paragraph should not silently change what happens to a parcel.

## Check the page the way people use it

Before changing the whole guide, I would ask two people to try three parcels: intact, torn, and unchecked. One person can read the full page; the other can use only the passage search returned. Ask for a decision and the sentence that supports it. If they both reach the right outcome, try it again with an out-of-date version in the results. If the older rule applied on the date of the return, it might still be the right one. On a new return, it might be wrong. Give each document version a date and a scope, and test both cases before treating the latest search result as the latest policy.

The same check works without a language model. You can do it with a browser, the guide your team already uses and a colleague at the desk. Add an assistant only if it helps people find the right question or read the applicable part faster without losing the conditions. The phrase I'd use in a review is **keep the exception within reach of the rule.** A reader arriving halfway down a page should still know what to do with the parcel in front of them.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a returns decision, search excerpts, effective dates and the difference between an editorial and a policy change.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Explained the difference between a documentation edit and a policy change, and added a five-minute exercise to check that moving an exception closer does not change the rule.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a torn-seal example to show why a rule and its exception should be found together.</span></li>
</ul>
