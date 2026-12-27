---
layout: course-lesson
title: "Fix Retrieval Before Buying a Smarter Model"
description: "Trace an incorrect RAG answer from the search results to the prompt. See why doubling the token budget missed a rule and test a contract renewal in Python."
permalink: /labs/ai-ready/video-lessons/retrieval-before-model-upgrade/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review plus a deterministic offline trace exercise. No SAP, retrieval engine or model benchmark was run."
search_intent: "diagnose retrieval failures before upgrading enterprise language models"
last_modified_at: 2026-12-27
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-retrieval, ai-evaluation, ai-data-governance]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--retrieval-before-model-upgrade.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# Fix Retrieval Before Buying a Smarter Model

When an AI assistant gives us the wrong answer, one of the easier things we can do is try a more powerful language model. We send the same question to the new model, see a nicer response, and conclude that we need to upgrade.

But I would want to know where the information needed for the answer was lost. If the model never received the right document, a change of model is an expensive way to avoid looking at the actual problem.

<span id="the-citation-that-looked-good"></span>

## The problem: two quotes, one decision

Consider a contract specialist preparing a notice for January fifteenth. She asks the company assistant how much notice is required under her contract. We'll call it W fourteen.

The response says thirty days, and underneath it there's a reference to the agreement. The specialist opens the document and finds the quoted sentence. It really does say thirty days.

Then a colleague points out that both of them are looking at the previous agreement. The signed renewal, effective January first, says sixty days.

This is a particularly interesting failure because the citation itself is real. Imagine the team responsible for the application sitting down to review it. Somebody says the search must have returned the wrong document. Somebody else argues that the model should have understood the dates. Both are possible, but at the moment we don't know which happened.

For this example, we have one rule agreed in advance: the notice period is given by the agreement in force when the notice is issued. In a real system the contract owner would have to confirm that convention and the governing document. If we don't know the notice date or the approved sources disagree, we can't establish the answer merely by asking an LLM which number seems more reasonable.

<span id="a-retrieval-pipeline-loses-information-at-each-boundary"></span>

## Look where the handoffs happen

Let's work backwards from that thirty-day answer, examining the different parts of the system.

A typical application receives a question, determines the caller's access and calls a search service. The search returns candidate passages from documents. Another part of the application decides which evidence to include in the model input, and the language model generates an answer using the material the application provides.

That is one common pattern for retrieval-augmented generation, often called RAG. Instead of relying only on information represented in the model's training, we give it relevant external evidence when we ask a question.

In an agent application, the language model may be able to propose searches of its own. The tool service and the application still enforce access. The model cannot decide to read a contract simply because the clause would help it answer the question.

Now imagine a developer opens the recorded search results for our January question. She sees both versions of the agreement, including the signed renewal. At first glance, that seems to rule out a retrieval problem.

But we haven't yet looked at the actual text passed to the model. The code assembling the context could have included the renewal's heading and the complete old clause, without including the new clause itself. Perhaps there was a limit on how much text could be sent. The older passage survived; the newer one did not.

~~~text
Search results: January renewal and older agreement
Sent to the LLM: older clause only
Answer: 30 days
First broken handoff: assembling the evidence, not finding it
~~~

That's why I like to distinguish between three questions: what did the application find, what did it send, and what did the model use?

The part of the application that selects and assembles model input is often called the context builder. A developer can check passage identifiers in the search result and compare them with the evidence actually present in the assembled request. I would protect space for the contract identity, effective date and relevant clause before including supporting explanations. If we cannot include the evidence needed for a decision, report that it is incomplete.

Let's make this example slightly more difficult. Suppose the search returns the new agreement and the old agreement with almost the same title. Both clauses look relevant to the wording of the question. If the context builder selects the longest passage or the highest-ranked passage without checking its effective period, a real citation can still be wrong.

A similarity score tells us why a piece of text looks relevant. It doesn't make that text applicable to the decision.

We need to be able to inspect each boundary. Record the request reference, permitted source identities, found passages, selected versions and the exact evidence fields in the model input. For confidential documents, keep the detailed traces appropriately protected, rather than copying private agreements into ordinary logs.

<span id="route-each-question-to-the-right-evidence-access"></span>
<span id="choose-a-lookup-that-fits-the-question"></span>

## Use the simplest lookup that can do the job

There are different ways to retrieve evidence, and they are useful for different kinds of questions.

Our contract specialist has provided the contract ID and the date. I would start with a structured lookup: find the contract record for W fourteen and select the applicable version by date. A relational database or an authorized contract service can be a very useful source for this information.

Now suppose someone says, "I'm looking for that clause about ending the service early, but I don't remember the contract number." We have a different task. Keyword search can find documents with related words, and semantic search can find candidates that use different wording for a similar concept. For a simple local keyword baseline, you could use [SQLite FTS5](https://www.sqlite.org/fts5.html).

Once the candidate agreement has been identified, however, we must still confirm the agreement and the applicable version. Semantic similarity doesn't replace that step. In a system with a clear business identifier, I would frequently use structured lookup and search together, rather than trying to make a single vector search solve the entire problem.

There is another place where information can be lost before either of those techniques has a chance to work. Suppose the signed renewal is scanned as a document, with a table showing a notice period of sixty days in the column for one type of termination and a different period for another.

The text extraction process may keep the numbers but lose their column headings. The search could retrieve all the extracted words and still not have enough information to determine which number applies. In that situation I'd check the original page and the region around the relevant table cell. Layout-aware document processing may be worth considering when the position of a word or number is part of its meaning.

The same reasoning applies to an enterprise lookup. A written procedure may tell us which value a customer master record should contain. A current authorized read tells us what the record actually contains. Those are different kinds of evidence. If the question depends on the actual system state, a beautiful passage from a manual isn't enough.

<span id="change-one-thing-and-run-the-same-request"></span>

## Run a comparison you can explain

Let's go back to the question about the January notice period. We need a small experiment which can distinguish between missing evidence and incorrect interpretation.

I would take one authorized test request, use the same model and settings, and run it with the ordinary retrieval path. Then repeat the request, but deliberately include the complete confirmed renewal passage in the model input. We have checked that the test caller is allowed to read it. This control is not a way of getting around an access restriction.

If the normal input lacks the relevant clause and the controlled one produces sixty days with the correct version, we have a good reason to investigate the handoff that lost the passage. Fix that handoff and then repeat the ordinary request. What we want is a system that finds and delivers the right evidence on its own.

If the complete clause is already present in both cases and the answer is still thirty, I would inspect the model instructions, raw response and any later code that turns the response into the final answer. Perhaps the instructions prioritize the wrong version. Comparing different models might make sense here, but we don't yet know that the model is the only problem.

A useful experiment changes one thing at a time. In the local exercise accompanying this episode, we examine traces in which the current agreement is missing from search, lost during context assembly, or present alongside an intentionally wrong answer. There is no actual model or retrieval engine involved; the simple answer stub helps us observe the boundary where each failure occurs.

For a real comparison, I would add several questions that use known identifiers, paraphrases, older effective dates and document structures such as tables. We need expected evidence from the responsible owner, independently of what the application happens to generate. If model responses vary, repeat the runs rather than judging the system on one convenient result.

The next time somebody shows you a wrong answer with a convincing citation, ask for evidence of what was found, what was sent and what was used. That gives each team a specific part of the problem to investigate. And it makes the decision to upgrade a model one you can support with evidence.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and explain this in English: search shows W-14's January renewal, but the assistant cites the old notice period. What would you check before changing the model? What should happen if the caller isn't allowed to see the renewal?

<details>
<summary>What to listen for in your answer</summary>
<p>Check the exact clause in the actual model input, not just the search results. Keep the question and settings fixed when you replay it with the complete authorized passage. If the caller cannot access it, stop and report that the notice period cannot be verified for that caller.</p>
</details>

<span id="an-experiment-worth-running"></span>

## Practice: find the first broken handoff

**Would twice as much space recover the missing rule?** In my [42-question retrieval test](/lab/documentation-contracts/#missing-rule), the escalation rule ranked fourth. The search supplied only three candidates. Raising the budget from 512 to 1,024 tokens gave the reader exactly the same 372 tokens. Following an explicit reference recovered the missing fact within 256 tokens on that question.

Try the [model upgrade decision](/decisions/#retrieval) before running the renewal example. Draw a line under the last step you can prove. If the search found the new clause but the prompt contains only its heading, inspect how the passage was assembled. If the full 60-day clause arrived and the answer still says 30 days, keep the input fixed and test the answer separately.

Copy the Python block into `retrieval_trace.py` and run `python3 retrieval_trace.py`. No packages, model, network or business data are needed. January 15 is in the renewal period. The older clause is included as a plausible but wrong answer for that date. The test expectations are set from that exercise policy, separately from the code that labels the traces. The same complete passage is passed into both the working-answer and wrong-answer tests, so you can see why a correct input is not sufficient.

~~~python
from datetime import date

OLD = ("W-14/v1", 30)
RENEWAL = ("W-14/v2", 60)
HEADING_ONLY = ("W-14/v2", None)
EFFECTIVE = date(2027, 1, 1)
JANUARY = date(2027, 1, 15)
DECEMBER = date(2026, 12, 15)


def answer_stub(sent):
    # Stand-in for the explanation stage, not an LLM.
    return next((row for row in sent if row[1] is not None), None)


def first_failure(on, allowed, found, sent, answer):
    expected = RENEWAL if on >= EFFECTIVE else OLD
    version = expected[0]
    if version not in allowed:
        return "access" if answer is None else "unsupported answer"
    if not any(row[0] == version for row in found):
        return "retrieval"
    if expected not in sent:
        return "context"
    if answer != expected:
        return "answer"
    return "passes"


both_versions = {"W-14/v1", "W-14/v2"}
cases = [
    ("no result", JANUARY, both_versions, [], [], None, "retrieval"),
    ("old match", JANUARY, both_versions, [OLD], [OLD], OLD, "retrieval"),
    ("dropped during assembly", JANUARY, both_versions,
     [RENEWAL, OLD], [OLD], OLD, "context"),
    ("heading only", JANUARY, both_versions,
     [RENEWAL], [HEADING_ONLY], None, "context"),
    ("confirmed passage", JANUARY, both_versions,
     [RENEWAL], [RENEWAL], answer_stub([RENEWAL]), "passes"),
    ("bad answer with good passage", JANUARY, both_versions,
     [RENEWAL], [RENEWAL], OLD, "answer"),
    ("renewal not permitted", JANUARY, {"W-14/v1"},
     [OLD], [], None, "access"),
    ("guessed despite missing permission", JANUARY, {"W-14/v1"},
     [OLD], [], RENEWAL, "unsupported answer"),
    ("old clause really applies", DECEMBER, both_versions,
     [OLD], [OLD], answer_stub([OLD]), "passes"),
]

for name, on, allowed, found, sent, answer, expected in cases:
    actual = first_failure(on, allowed, found, sent, answer)
    assert actual == expected, (name, actual, expected)
    print(f"{name}: {actual}")
print(f"{len(cases)} trace checks passed")
~~~

A healthy January trace should end with 60 and the renewal version. The same date should not pass with thirty, even when the old clause is a perfectly good quotation. A missing clause after a successful search is a context problem. An unauthorized renewal is an access decision; every downstream stage should leave it alone.

<span id="the-sap-master-data-example"></span>

### Give each piece of evidence one seat

**Principle:** Remove duplicate evidence before you fill the model’s input, not after.

Suppose a buyer wants to know when a supplier can deliver. The quote has a dispatch date in one paragraph and a three-day transit time in another. The buyer needs both. The search service returns the dispatch paragraph twice: once from its keyword search and once from a search based on meaning. Both references lead to the same passage in the same version of the quote.

Now give the application room for just two passages. If it takes the first two results, the model sees the dispatch date twice and never sees the transit time. Raising the limit might hide the problem for this quote. It costs more space and does not tell you where the missing evidence went. Removing the copy after taking the first two results is not enough either. You would still have only one useful passage.

I would give each passage a stable identity: document, version and passage. After access and applicability checks, the code that prepares the model’s input keeps the highest-ranked copy of each identity. Then it fills the available places. Don’t group by document alone. The two paragraphs we need happen to come from the same quote. And if the search never found the transit paragraph at all, this change cannot recover it. That is a reason to inspect the search results, not a reason to guess a delivery date.

#### After listening: compare the same results with two seats

Save this as `evidence_seats.py` and run `python3 evidence_seats.py`. The list stands in for already permitted, applicable search results in rank order; it does not run search or make the business decision. Predict which evidence reaches the model input in each case.

~~~python
dispatch = ("quote-Q7", "v2", "dispatch")
transit = ("quote-Q7", "v2", "transit")
ranked = [dispatch, dispatch, transit]

def select(candidates, limit):
    unique = list(dict.fromkeys(candidates))
    return unique[:limit]

assert ranked[:2] == [dispatch, dispatch]
assert select(ranked, 2) == [dispatch, transit]
assert list(dict.fromkeys(ranked[:2])) == [dispatch]
assert select(ranked[:2], 2) == [dispatch]
assert select([transit, dispatch, transit], 2) == [transit, dispatch]
assert select(ranked, 0) == []
print("Six evidence-selection checks passed")
~~~

Try slicing the list inside `select` before removing duplicates. Then try keeping only one passage per document. Both changes lose the transit paragraph and fail the second check. In a live system, use a bounded candidate pool and count how often required passages survive into model input. If you already use Elasticsearch, [field collapsing](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/collapse-search-results) is one way to return one ranked hit per indexed key. Check where it fits if you combine results from more than one search. This local test does not measure search quality, permissions or model performance.

## Take the test to a real system

For a development or test environment, record the request ID, the permitted source IDs, the selected passage IDs, the version and the exact evidence fields sent to the model. Avoid copying private agreements or conversations into general logs. Use authorized test evidence for replays and access-controlled traces where full passages are genuinely necessary.

For a real baseline, judge the evidence independently of the answer. Try the [Retrieval Benchmark](/labs/ai-ready/practice/retrieval-benchmark/) or use the [Module 2 workshop](/labs/ai-ready/engineering/when-the-record-is-not-enough/) to practice with a different kind of evidence. In SAP, a procedure can say what a field should contain without proving what the target currently contains. The same distinction tells you when you need a policy passage and when you need an authorized application read. Start small, then add exact identifiers, paraphrases, table cases and historic periods. Track whether the correct passage is found within the first three results, whether the exact evidence survives into the input, and whether the final answer actually cites and applies it.

An optional [industry talk on retrieval changes](https://www.youtube.com/watch?v=3Ad73Onx3Aw) reports a customer improvement. It is a speaker report, not a transferable result or an independent test of this lesson.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-27">2026-12-27</time><span>Connected the renewal trace to a measured fourth-place retrieval failure and a model comparison decision.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a retrieval exercise on removing duplicate evidence before filling the model input.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added separate checks for search results, the exact input sent to the model, and how the model uses that evidence. Included a nine-case Python exercise.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a contract renewal, three evidence checkpoints and a controlled comparison that separates retrieval from interpretation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the contract example to show where the renewal can disappear and how to test search separately from interpretation.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added two contract versions to help separate missing evidence from a model reading the right evidence incorrectly.</span></li>
</ul>
