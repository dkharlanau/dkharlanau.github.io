---
layout: course-lesson
title: "Fix Retrieval Before Buying a Smarter Model"
description: "Improve retrieval before upgrading models: evidence quality, multimodal search, source freshness and SAP RAG evaluation."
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
last_modified_at: 2026-12-21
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

**Principle: diagnose the first broken handoff, not the last wrong answer.** If an AI assistant never receives the passage it needs, a better model may produce a smoother answer, but the application still hasn't given it a sound basis for the decision.

<span id="the-citation-that-looked-good"></span>

## The problem: two quotes, one decision

A colleague asks, “How much notice do we need to give on January 15 for contract W-14?” The assistant says thirty days and cites a real clause. The sentence it quotes is accurate. It is also from the previous agreement. The signed renewal applies on January 15 and says sixty days. So what should we change: the search, the code that prepares the model input, or the model?

For this practice case, we use a simple policy: the notice period comes from the agreement in force on the day the notice is given. In a real system, I'd ask the contract owner to confirm that rule, the agreement ID and the applicable passage before treating sixty as a test answer. If the date isn't known, ask for it. If two approved sources disagree, leave the answer open until the owner settles which one governs. The application under test should not decide what the expected result is.

<span id="a-retrieval-pipeline-loses-information-at-each-boundary"></span>

## Look where the handoffs happen

The large language model, or LLM, is the part that drafts the answer. It receives the question and any evidence the application sends with it. A worker is the application process that handles the request: it checks access, calls the retrieval tool, selects what to include and sends that input to the model. In an agent, the model might request a search tool itself, but the worker or tool service still decides which sources the caller is allowed to read. The model doesn't get to widen that access.

Imagine you are reviewing the request with a developer. Start by asking which version the caller could read. Next, ask which passages the search actually returned. Finally, ask which passages the application actually sent to the LLM. Those last two lists can differ. The results screen may display the signed renewal while the context builder, the code that selects and assembles the passages, sends only its heading. From the model's point of view, the clause is still missing.

A trace for the January request might look like this:

~~~text
Search results: January renewal and older agreement
Sent to the LLM: older clause only
Answer: 30 days
First broken handoff: assembling the evidence, not finding it
~~~

A shared context window has a practical constraint: the application may set a limit on the space available for evidence. If a summary takes the space meant for the clause, reserve room for the contract ID, effective date and exact rule first. If those fields still won't fit, return an incomplete-evidence state instead of treating the shortened input as complete.

That gives us three different conversations. If the signed renewal was available but search returned only the old agreement, check how search filters, ranks and cuts off results. If the renewal made the search list but the sent passage lost the sixty-day clause, keep the signed date and the rule together or change which passage the context builder keeps. If the complete renewal reached the model and the answer still says thirty, inspect the instructions, the output and any later code that formats it. That's a good time to consider a model comparison, but not proof that the model alone is at fault.

<span id="route-each-question-to-the-right-evidence-access"></span>
<span id="choose-a-lookup-that-fits-the-question"></span>

## Use the simplest lookup that can do the job

For W-14 and a known date, I'd start with a structured query. The exact match is the contract ID. The date selects the effective version. The search score doesn't get to choose a date range. If the user only recalls a phrase like “ending the service early,” keyword or meaning-based search can find a candidate agreement first, but we still need to check its version before answering. [SQLite FTS5](https://www.sqlite.org/fts5.html) is one local option for building a keyword baseline. You don't need a vector database to test the handoffs in this example.

There is a limit: if the renewal is a scanned page, a text extractor may keep the number and lose the cell or heading that tells us what it means. In that case, check the original page and the exact region before changing the ranker. Layout-aware retrieval is worth comparing if the document structure changes the decision. Start with evidence that actually survives extraction. An extra search feature does not make an incomplete passage authoritative.

<span id="change-one-thing-and-run-the-same-request"></span>

## Run a comparison you can explain

Use one authorized test request and keep the question, model settings and output format the same. In the first run, let the application find evidence as usual. In the second, put the complete confirmed passage directly into the model input. This is a test control, not a permission workaround: if the test caller can't read a document, don't inject it.

What changes your conclusion? If the first trace lacks the renewal and the controlled answer uses sixty days correctly, fix the missing handoff and try again with ordinary retrieval. If both traces already contain the full clause and the answer still says thirty, study how the system applies the clause before blaming search. Repeat a live comparison if answers vary. The offline practice below uses a deterministic answer stub plus one deliberately wrong answer. It shows how to locate a fault in a trace. It measures neither search quality nor model performance.

**Remember: found, sent, used.** Those are three different statements. Ask for proof of each before asking for a bigger model.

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
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a retrieval exercise on removing duplicate evidence before filling the model input.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added separate checks for search results, the exact input sent to the model, and how the model uses that evidence. Included a nine-case Python exercise.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a contract renewal, three evidence checkpoints and a controlled comparison that separates retrieval from interpretation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the contract example to show where the renewal can disappear and how to test search separately from interpretation.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added two contract versions to help separate missing evidence from a model reading the right evidence incorrectly.</span></li>
</ul>
