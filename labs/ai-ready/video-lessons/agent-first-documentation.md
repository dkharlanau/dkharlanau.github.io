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

**Principle: publish the rule, its exceptions and the conditions for using it as one unit.** A person should not have to read the whole manual to find the exception that changes today's decision. An AI assistant should not be asked to fill that gap either. By the end of this lesson, you'll know what to put in a short decision note and how to test the exact excerpt that reaches a reader.

## A parcel with a torn seal

At the returns desk, a clerk picks up a parcel and notices a torn seal. The guide says a parcel can go back on the shelf after the usual checks. The clerk finds that paragraph through search; the assistant finds it too. Both miss the torn-seal instruction because it sits under another heading. The paragraph they found is not necessarily false. It is incomplete for the question they need to answer.

Start with the words you'd use at the desk: “Where does this parcel go?” An intact seal and completed intake checks let the parcel go back on the shelf. A torn seal sends it to inspection. If the seal has not been checked, check it before deciding. And a parcel with an intact seal but unfinished intake is not ready either. This last distinction matters: a perfectly clear sentence about one condition can still be a bad instruction if it leaves out a second condition.

Notice what we did not do. We did not write a general chapter on returns. We wrote enough to decide this one parcel's next step. The rule is short because the decision is narrow, not because we took the awkward cases out.

## Keep the date with the decision

Suppose the returns desk changes its torn-seal process on the first of December. Before then, those parcels went to a supervisor. After that date, they go straight to inspection. We have to decide which date matters. For this example, the rule follows the date the return was received, according to the intake record. It does not follow the date someone searches the guide or the date the page was edited. If you look up a parcel received in November, the November rule may still explain what should have happened.

I would give the note a stable address and name the person or team responsible for the decision. I'd put the desk it applies to, its version, its start date and its source next to the rule. Keep the earlier version when people need to explain past decisions. A simple date list is enough to start. If the case does not say when the parcel was received, look that up. Do not silently reach for the latest page and call it the right one.

This also makes the change review easier. Moving a sentence next to the rule is an editorial change, so the same cases should still have the same outcomes. Moving torn parcels from a supervisor to inspection is a business change. The process owner must agree to it and say when it starts. In the documentation, make those two changes visible instead of hiding the second inside better wording.

## Follow the excerpt to the reader

Think of the path as three parts. An owner maintains the decision note. A publishing step makes a page for people and an excerpt for search from that same source. A support application gets the parcel's desk and date from the intake record and asks search for the matching note. The controlling details are part of what comes back. If the result has the wrong desk or version, the application asks for the right note or hands the case to the owner.

An AI agent, if you add one, is the application component that uses a model and approved tools to help with the task. The large language model can turn a note into a plain-language explanation and point to the sentence it used. It is not the place to decide whether the note is current, whether the parcel was examined or whether someone may update stock. The application checks the note's identity and scope first. The stock process still owns any write.

A good split makes each excerpt small enough to scan and complete enough to use. Keep the decision and its exceptions in one block; link to the longer notes for context. If the search tool cuts the block in half, inspect what it actually sent. Showing the page title and a link can be better than showing an answer that no longer includes the condition that would change it.

## Test the answer people can actually see

Before rolling this out, replay the same parcels against the whole note and against the search result. Read the exact returned text, not the section you expected the system to select. Try the torn seal the day before and the day the change starts. Try a current parcel with the old note, and try a short excerpt that lost the inspection instruction. In those last two cases I want the system to ask for the complete, applicable note rather than return an answer that sounds finished.

You can do this with one existing guide, a few sample records and a text editor. Add more tooling only once you can name what the simple check misses. The cue I'd use in a review is **same task, right version, whole decision.** If any of those is missing from the answer path, fix that before asking the model to explain the result.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. Search returns only the paragraph saying a parcel may go back on the shelf. Explain how you'd keep the exception with the rule, how the application picks an edition, and what to do if the returned excerpt lacks the exception.

<details>
<summary>What to listen for in your answer</summary>
<p>Put the torn-seal exception next to the rule, name the owner and select the version using the intake date. Ask for a complete note when search omits the exception. Repeat the same cases after an editorial change; their expected decisions should not move.</p>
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

**After:** “A returned parcel with an intact seal and a completed intake check may go back on the shelf. A returned parcel with a torn seal must go to inspection. If the seal has not been checked, check it before choosing a route.” The relevant conditions are now under the same returns question.

For each excerpt, answer “Where should this parcel go?” for three parcels: one with an intact seal and a completed intake check, one with a torn seal, and one whose seal nobody checked. Write down the words that support each answer. If the excerpt or the intake record is missing a fact you need, say what you still need to check.

**Answer key.** The intact parcel may go back on the shelf in both rounds. The torn parcel cannot be routed from the first excerpt alone; it goes to inspection in the second. In the first round, the note does not support routing an unchecked parcel; get the missing fact. In the second, the instruction explicitly says to check the seal. If your rewrite changes the intact case or sends the unexamined parcel back to stock, you changed the rule rather than making it easier to find.

In a real documentation system, keep the owner and effective date with the rule, then inspect the exact excerpt delivered to the assistant. This paper exercise checks the wording of two excerpts, not whether a search tool will select the right one.

## Replay a complete note and a broken excerpt

Save the example as `check_note.py` and run `python3 check_note.py`. It uses only Python's [date support](https://docs.python.org/3/library/datetime.html#datetime.date). The policy owner controls the version list; the second input, `excerpt`, represents what retrieval returned. We use a dictionary so we can remove a rule and see the effect. This example does not parse real prose or run a search service.

Keep the two editions and the input date separate. Try predicting the answers for a torn seal on November 30 and December 1, then for a December parcel with a cropped excerpt. Each expectation is written against the stated policy, not generated by the code under test.

~~~python
from datetime import date

VERSIONS = (
    (date(2026, 11, 1), "returns-v1"),
    (date(2026, 12, 1), "returns-v2"),
)
CURRENT = {
    "desk": "returns",
    "version": "returns-v2",
    "owner": "returns process owner",
    "source": "returns guide / parcel routing",
    "rules": {
        "torn": "inspection",
        "unchecked": "check_seal",
        "intact_pending": "finish_intake",
        "intact_complete": "return_to_shelf",
    },
}
OLD = {
    **CURRENT, "version": "returns-v1",
    "rules": {**CURRENT["rules"], "torn": "supervisor"},
}
REQUIRED = {"torn", "unchecked", "intact_pending", "intact_complete"}


def next_step(desk, received, seal, intake_complete, excerpt):
    if not received:
        return "check_receipt_date"
    if desk != "returns":
        return "request_applicable_note"
    valid = [version for start, version in VERSIONS if start <= received]
    if not valid or (excerpt["desk"], excerpt["version"]) != (desk, valid[-1]):
        return "request_applicable_note"
    rules = excerpt["rules"]
    if (not excerpt.get("owner") or not excerpt.get("source")
            or not REQUIRED <= rules.keys()):
        return "request_complete_note"
    if seal == "intact":
        key = "intact_complete" if intake_complete is True else "intact_pending"
    else:
        key = "torn" if seal == "torn" else "unchecked"
    return rules[key]


nov = date(2026, 11, 30)
dec = date(2026, 12, 1)
cropped = {**CURRENT, "rules": {k: v for k, v in CURRENT["rules"].items()
                                if k != "torn"}}

assert next_step("returns", dec, "intact", True, CURRENT) == "return_to_shelf"
assert next_step("returns", dec, "intact", False, CURRENT) == "finish_intake"
assert next_step("returns", dec, None, True, CURRENT) == "check_seal"
assert next_step("returns", nov, "torn", True, OLD) == "supervisor"
assert next_step("returns", dec, "torn", True, CURRENT) == "inspection"
assert next_step("returns", dec, "torn", True, OLD) == "request_applicable_note"
assert next_step("returns", dec, "torn", True, cropped) == "request_complete_note"
assert next_step("returns", None, "torn", True, CURRENT) == "check_receipt_date"
assert next_step("dispatch", dec, "torn", True, CURRENT) == "request_applicable_note"
assert next_step("returns", dec, "torn", True,
                 {**CURRENT, "source": ""}) == "request_complete_note"

print("10 documentation checks passed")
~~~

**Try breaking it:** choose the newest edition for every date. The November assertion should fail. Then restore the date filter. These checks can detect the missing case and the wrong edition in the example. They cannot tell whether a sentence has been rewritten accurately, a source supports its claim, or a real search engine finds it. Before publishing a change, compare the rendered page and the actual returned excerpt with the owner-approved note. In a real system, also validate the excerpt against its schema before passing it to this kind of decision function.


## A 45-minute experiment on DK Harlanau Labs

Pick one long article (for example, a SAP integration explanation). Before rewriting, prepare **ten questions**: three direct facts, three comparison questions, two failure diagnoses, two "not enough information" cases.

Record: correct page in top three, correct answer, source citation, unsupported claims, and reading time. Split the page into useful sections, improve headings and examples, but keep its canonical URL. Run the exact same questions again.

**Success:** readers and retrieval find the answer more reliably; no needed nuance is removed. **Failure:** fewer words but worse diagnoses, broken links or lost source ownership.

Try a handoff with two people: one edits the exception; the other uses search to check what changed. If they see different advice, fix the route back to the source before adding more documentation.

**Architect question:** Should a documentation team optimize only for agent consumption because traffic is changing? Defend a design where the human author, automated checks and readers each have a clear role.

Further reading: [AI Ready — Data & RAG](/labs/ai-ready/data-rag/) · [Prompt and Context](/labs/ai-ready/engineering/prompt-context/) · [Source transcript](https://ainotes.us/summary/most-of-your-docs-readers-are-now-ai-agents-hahnbee-lee-mintlify-lincoln-murr).

**Remember:** Keep the rule, its exception and its owner together.

**Source boundary:** Traffic and product direction are speakers' accounts. The SAP documentation contract and returns cases were created for practice. The offline replay checks the provided editions and excerpts only.

*Editorial review covers the educational reasoning and practice examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around the same returns desk and added a replay for effective dates, missing exceptions and note ownership.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a returns decision, search excerpts, effective dates and the difference between an editorial and a policy change.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Explained the difference between a documentation edit and a policy change, and added a five-minute exercise to check that moving an exception closer does not change the rule.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a torn-seal example to show why a rule and its exception should be found together.</span></li>
</ul>
