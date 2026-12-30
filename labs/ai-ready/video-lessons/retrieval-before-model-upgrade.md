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
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review plus a deterministic offline trace exercise. Also reviewed primary vector-index migration and rank-fusion guidance, and checked prepared two-space and hybrid-ranking exercises. No SAP, retrieval engine or model benchmark was run."
search_intent: "diagnose retrieval failures before upgrading enterprise language models"
last_modified_at: 2026-12-30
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

**Principle: before improving the model's answer, establish that the model received the right evidence.** Search relevance, business applicability and the final interpretation are three separate engineering problems. A better language model can help with the last one, but it cannot reliably reconstruct an authoritative fact that never reached its input.

What do we mean by retrieval in an AI application?

Start with a collection of documents, such as signed contracts. The system reads the documents, divides them into searchable passages and gives those passages identifiers. A search index lets us locate the passages without opening every file each time. It should preserve the relationship to the original document, including its revision and the information needed to check access.

There are several ways to find passages. A lexical search engine matches words and terms. It is often a useful starting point when a question contains an exact contract number or a technical identifier. An embedding model converts text into numerical representations. A vector index supports comparing the representation of a question with those of passages. This can help us find related meanings even when the words are different.

We can combine these approaches. That is called hybrid search. A ranking stage orders the candidates, and an optional reranker examines a smaller set of them again against the question. For example, a [cross-encoder reranker](https://www.sbert.net/examples/cross_encoder/applications/README.html) can consider the question and a candidate passage together rather than comparing two separately calculated vectors. Neither a high similarity score nor a reranker is responsible for deciding which contract is legally or operationally in force.

The application then prepares the context for a large language model, or LLM. The context includes the question, the selected evidence and instructions about how to use it. The model interprets that material and proposes an answer. The application checks the response and provides references to the source. This pattern is called retrieval-augmented generation, or RAG.

Think of the distinction as find, admit and interpret. Find suitable evidence. Admit the evidence that is allowed and applicable to the question, in a form that fits the model input. Interpret it without inventing what is missing. Those responsibilities remain separate whether RAG runs inside a fixed workflow or an agent can choose to search again.

<span id="the-citation-that-looked-good"></span>

## The problem: two quotes, one decision

A contract specialist is preparing a notice for January fifteenth. The assistant is asked how much notice is required under contract W fourteen.

The response says thirty days, and underneath it there's a reference to the agreement. The specialist opens the document and finds the quoted sentence. It really does say thirty days.

Then a colleague points out that both of them are looking at the previous agreement. The signed renewal, effective January first, says sixty days.

This is a particularly interesting failure because the citation itself is real. The application team could investigate the search index, the way the input was assembled or the model's interpretation of the dates. We do not yet know which part failed.

For this example, we have one rule agreed in advance: the notice period is given by the agreement in force when the notice is issued. In a real system the contract owner would have to confirm that convention and the governing document. If we don't know the notice date or the approved sources disagree, we can't establish the answer merely by asking an LLM which number seems more reasonable.

<span id="a-retrieval-pipeline-loses-information-at-each-boundary"></span>

## Look where the handoffs happen

Let's work backwards from that thirty-day answer, examining the different parts of the system.

A typical application receives a question, determines the caller's access and calls a search service. The search returns candidate passages from documents. Another part of the application decides which evidence to include in the model input, and the language model generates an answer using the material the application provides.

That is one common pattern for retrieval-augmented generation, often called RAG. Instead of relying only on information represented in the model's training, we give it relevant external evidence when we ask a question.

In an agent application, the language model may be able to propose searches of its own. The tool service and the application still enforce access. The model cannot decide to read a contract simply because the clause would help it answer the question.

The developer opens a trace of the January question and finds both versions of the agreement, including the signed renewal. At first glance, that seems to rule out a retrieval problem.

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

Here is another useful example. A question about the renewal needs one passage giving the notice period and a second passage defining where the notice must be sent. Keyword search finds the notice period first. Semantic search finds the delivery instruction first. Both also find an older, very well-worded agreement, which ranks second in each list.

How should a hybrid system combine those two lists? Adding a keyword score to a vector similarity is not generally meaningful without a defined score-combination method. They may have different scales. Reciprocal rank fusion, or RRF, is one practical alternative. It rewards a passage for its position in each list and adds those contributions. A passage that appears near the top of both lists can outrank two different passages that each appear first in only one list. [Elasticsearch documents this technique](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion), including the separate result window used by each retriever.

In our example the old agreement therefore ranks first in the combined list. This is not necessarily a faulty ranking algorithm. It has done what we asked it to do. The problem is that the governing revision was not established. If we reserve room for two passages and take the first two, an irrelevant revision takes a place that we need for the delivery instruction or notice period. Filtering it out after that limit leaves an incomplete answer.

For an identified contract and date, I would request the approved revision before searching its passages where the search engine supports that constraint. For less structured discovery, first search within the caller's allowed sources, then confirm the applicable document and revision. If we have only a bounded group of authorized candidates, remove inapplicable versions and rank the remaining candidates before applying the final evidence limit. Check that limit against the information actually needed. No rearrangement of existing results can recover a passage that never entered the candidate pool.

<figure>
<img src="/assets/img/articles/retrieval-hybrid-admission.svg" alt="Keyword search ranks current notice first and old revision second. Semantic search ranks current delivery address first and old revision second. Fusion ranks the old revision highest, then the application excludes it and retains both current passages before the final two-passage limit." width="560" height="590" loading="lazy" decoding="async">
<figcaption>Rank and eligibility answer different questions. The old version can score highly while failing the selected date rule.</figcaption>
</figure>

A reranker may improve the order within a suitable candidate pool. It cannot grant access, confirm that a document is the governing version, or recover an absent candidate. In a real test I would measure whether both necessary passages are found, whether they survive the final selection and whether the answer uses them correctly. That is more informative than asking whether the first ranked document looks good.

There is another place where information can be lost before either of those techniques has a chance to work. Suppose the signed renewal is scanned as a document, with a table showing a notice period of sixty days in the column for one type of termination and a different period for another.

The text extraction process may keep the numbers but lose their column headings. The search could retrieve all the extracted words and still not have enough information to determine which number applies. In that situation I'd check the original page and the region around the relevant table cell. Layout-aware document processing may be worth considering when the position of a word or number is part of its meaning.

The same reasoning applies to an enterprise lookup. A written procedure may tell us which value a customer master record should contain. A current authorized read tells us what the record actually contains. Those are different kinds of evidence. If the question depends on the actual system state, a beautiful passage from a manual isn't enough.

## When the search model changes as well
{: #keep-query-and-index-in-the-same-space}

There is a different way to lose the renewal. Suppose we improve the embedding model, the part of the search system that turns text into a list of numbers. The search engine compares those numbers to find related passages. This is not the language model that writes the final answer. It is a separate component, and it has its own compatibility requirements.

Think of two maps of the same building. One has north at the top, and the other is turned ninety degrees. Both maps use two coordinates, and both describe the same rooms. If we take a coordinate from one map and look it up on the other without translating it, we can end up in the wrong room.

The same number of coordinates does not establish that two embedding systems represent meaning in the same way. An embedding space is the arrangement of these representations and the relationships between them. A query representation needs to be compatible with the document representations it will be compared with. Some models even use different, jointly designed query and document encoders. Compatibility is a property of that supported pair, not of their dimensions alone.

In our contract example, suppose a new query encoder is deployed while the document index still contains vectors from the previous version. The system might return a passage without producing any error. The search service knows the vector has the right length; it may have no way of knowing that the numbers come from the wrong space. The language model then reads a different passage, although nobody changed the contract.

I would treat the encoder and its document index as a release unit. Record the compatible query and document profiles, the similarity measure, the index generation and the document revisions it covers. Build a new representation of the approved documents beside the old one. A list of source identifiers and revisions tells us whether the new index contains the right membership. Merely comparing document counts will not reveal that the old version of a contract replaced the new one.

Keep the old path available while the new one is prepared. When a document is revised or withdrawn during the rebuild, carry that change to the candidate index too. If the migration cannot safely handle a deletion, pause the affected updates at an agreed boundary. Alternatively, keep the candidate out of service until reconciliation succeeds. Then compare both retrieval paths on the same authorized questions. Confirm the expected passages survive, including rare cases and current versions, before switching traffic. A request should use one compatible pair throughout its search, even if a switch happens while it is running.

It costs additional storage and ingestion work to keep both representations for a time. For a small corpus, rebuilding during a planned maintenance window may be simpler. In either design, never use the old index as a fallback for a query encoded in an incompatible space. Switch the whole pair or report that retrieval is unavailable. A successful search response is not by itself evidence that the migration was correct.

<span id="change-one-thing-and-run-the-same-request"></span>

## Run a comparison you can explain

Let's go back to the question about the January notice period. We need a small experiment which can distinguish between missing evidence and incorrect interpretation.

I would take one authorized test request, use the same model and settings, and run it with the ordinary retrieval path. Then repeat the request, but deliberately include the complete confirmed renewal passage in the model input. We have checked that the test caller is allowed to read it. This control is not a way of getting around an access restriction.

If the normal input lacks the relevant clause and the controlled one produces sixty days with the correct version, we have a good reason to investigate the handoff that lost the passage. Fix that handoff and then repeat the ordinary request. What we want is a system that finds and delivers the right evidence on its own.

If the complete clause is already present in both cases and the answer is still thirty, inspect the model instructions and its raw response. Then examine any code that transforms that response into the final answer. Perhaps the instructions prioritize the wrong version. Comparing different models might make sense here, but we don't yet know that the model is the only problem.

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

### Keep an embedding migration coherent
{: #test-the-embedding-space-boundary}

[Qdrant's embedding migration guide](https://qdrant.tech/documentation/tutorials-operations/embedding-model-migration/) describes parallel collections and, in supported releases, separate named vectors. [Pinecone's index documentation](https://docs.pinecone.io/guides/indexes/index-data-overview) explains how query vectors and document vectors must match the embedding configuration. Use the selected engine's supported metric and query/document encoder pairing; do not assume that equal dimensions mean compatibility.

This small local comparison uses hand-assigned unit vectors, not outputs from a trained model. The two spaces are deliberately rotated so that mixing them produces the wrong first result. Assume both passages are authorized and applicable search candidates for the same January question; the search result still has to pass the lesson's existing contract-version and evidence checks. The release controller selects a pair against an approved snapshot. It does not implement synchronization with a live source.

Use Python 3.10 or later. Save as `embedding_pair.py` and run `python3 embedding_pair.py`.

~~~python
from dataclasses import dataclass

@dataclass(frozen=True)
class Index:
    profile: str
    rows: dict

def best(query_profile, query, index):
    if query_profile != index.profile:
        return "incompatible"
    if not index.rows:
        return "empty"
    return max(index.rows, key=lambda key: sum(
        a * b for a, b in zip(query, index.rows[key][1], strict=True)))

def ready(index, approved_revisions, quality_accepted):
    return quality_accepted is True and {
        key: revision for key, (revision, _) in index.rows.items()
    } == approved_revisions

approved = {"notice": "v2", "invoice": "v3"}
old = Index("space-1", {
    "notice": ("v2", (1, 0)), "invoice": ("v3", (0, 1))})
new = Index("space-2", {
    "notice": ("v2", (0, 1)), "invoice": ("v3", (-1, 0))})
stale = Index("space-2", {
    "notice": ("v1", (0, 1)), "invoice": ("v3", (-1, 0))})
wrong_member = Index("space-2", {
    "invoice": ("v3", (-1, 0)), "withdrawn": ("v4", (0, 1))})
missing = Index("space-2", {"notice": ("v2", (0, 1))})

assert best("space-1", (1, 0), old) == "notice"
assert best("space-2", (0, 1), new) == "notice"
assert best("space-2", (0, 1), old) == "incompatible"
# If the caller lies about the profile, the wrong result looks normal.
assert best("space-1", (0, 1), old) == "invoice"
assert ready(new, approved, True)
assert not ready(new, approved, False)
assert len(stale.rows) == len(new.rows) and not ready(stale, approved, True)
assert len(wrong_member.rows) == len(new.rows) and not ready(wrong_member, approved, True)
assert not ready(missing, approved, True)
print("Nine checks passed: paired spaces, required revisions and membership.")
~~~

The old and new paths both select the notice passage with their own query coordinates. The mismatched pair must be refused; bypassing that guard can select the invoice with no shape error. In the prepared release gate, a successful quality comparison is separate from exact snapshot coverage: the same number of entries cannot prove that all current, approved revisions are present. The toy code uses exact inner products on two-dimensional unit vectors; it does not measure real embedding quality, approximate search, authorization, synchronization, cost or latency.

For an implementation, use a versioned configuration that binds the encoder pair, preprocessing, target index and metric. Record which target was used per request. Reconcile backfill against authoritative document revisions and deletions at a defined cutoff, and handle ongoing changes so they cannot reintroduce withdrawn content. Run the same retrieval evaluation on both paired paths with the same approved source snapshot and access policy. Switch the routing configuration as one operation; test in-flight calls and rollback of both encoder and target rather than redirecting an already encoded query. A rollback also needs the old index to remain current and authorized, or a controlled catch-up before reopening it. Retaining a stale copy is not sufficient. If a backend alias only switches the collection, it cannot switch application-side query encoding for you.

### Rank only evidence that can answer the question

This prepared comparison uses two already-authorized ranked lists. The older revision is permitted for historical work but not applicable to the selected notice date. The two current passages are both needed. We use reciprocal rank contributions with a constant of sixty, as documented by [Elasticsearch](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion). The exact tie-break below is local to this exercise. This is not a search-engine or model benchmark.

~~~python
from fractions import Fraction

period = "W14/v2/period"
address = "W14/v2/address"
old = "W14/v1/period"
keyword = [period, old]
semantic = [address, old]
required = {period, address}


def fuse(ranked_lists):
    scores = {}
    for ranked in ranked_lists:
        if len(ranked) != len(set(ranked)):
            raise ValueError("duplicate identity within a list")
        for rank, passage in enumerate(ranked, 1):
            scores[passage] = scores.get(passage, 0) + Fraction(1, 60 + rank)
    return sorted(scores, key=lambda ID: (-scores[ID], ID))


def admit(ranked, applicable, limit):
    if type(limit) is not int or limit < 0:
        raise ValueError("invalid limit")
    return [p for p in ranked if p in applicable][:limit]


ranked = fuse([keyword, semantic])
assert ranked[0] == old
assert len(admit(ranked[:2], required, 2)) == 1
assert set(admit(ranked, required, 2)) == required
assert len(admit(ranked, required, 1)) == 1
assert admit(ranked, required, 0) == []
only_keyword = fuse([keyword])
assert admit(only_keyword, required, 2) == [period]
assert set(admit(fuse([semantic, keyword]), required, 2)) == required
assert admit(ranked, set(), 2) == []
assert admit([], required, 2) == []
print("9 rank and admission checks passed")
~~~

The combined ranking favours the old revision because it receives a contribution from both lists. In this example, applying the final limit before the applicability check loses one required passage. Admit only applicable identities before filling the final places. If the address is missing from the candidate pool, report incomplete evidence instead of guessing. Actual engines may implement filtered search, fusion and reranking in different orders; verify the actual authorized candidate window and the final model input. This exercise is not an access-control implementation.

## Take the test to a real system

For a development or test environment, record the request ID, the permitted source IDs, the selected passage IDs, the version and the exact evidence fields sent to the model. Avoid copying private agreements or conversations into general logs. Use authorized test evidence for replays and access-controlled traces where full passages are genuinely necessary.

For a real baseline, judge the evidence independently of the answer. Try the [Retrieval Benchmark](/labs/ai-ready/practice/retrieval-benchmark/) or use the [Module 2 workshop](/labs/ai-ready/engineering/when-the-record-is-not-enough/) to practice with a different kind of evidence. In SAP, a procedure can say what a field should contain without proving what the target currently contains. The same distinction tells you when you need a policy passage and when you need an authorized application read. Start small, then add exact identifiers, paraphrases, table cases and historic periods. Track whether the correct passage is found within the first three results, whether the exact evidence survives into the input, and whether the final answer actually cites and applies it.

An optional [industry talk on retrieval changes](https://www.youtube.com/watch?v=3Ad73Onx3Aw) reports a customer improvement. It is a speaker report, not a transferable result or an independent test of this lesson.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Explained RAG components before the contract example and added a bounded hybrid-ranking and applicability exercise.</span></li>
  <li><time datetime="2026-12-30">2026-12-30</time><span>Distinguished compatible embedding spaces from equal vector dimensions and checked the index coverage needed for a paired migration.</span></li>
  <li><time datetime="2026-12-27">2026-12-27</time><span>Connected the renewal trace to a measured fourth-place retrieval failure and a model comparison decision.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a retrieval exercise on removing duplicate evidence before filling the model input.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added separate checks for search results, the exact input sent to the model, and how the model uses that evidence. Included a nine-case Python exercise.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a contract renewal, three evidence checkpoints and a controlled comparison that separates retrieval from interpretation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the contract example to show where the renewal can disappear and how to test search separately from interpretation.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added two contract versions to help separate missing evidence from a model reading the right evidence incorrectly.</span></li>
</ul>
