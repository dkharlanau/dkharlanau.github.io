---
layout: course-lesson
title: "Three Graphs Behind a Dependable Agent"
description: "Three graphs for predictable agents: execution, context and procedure, with a SAP exception walkthrough."
permalink: /labs/ai-ready/video-lessons/graph-engineering-execution-context/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review, eight offline proof/approval checks and rerun of both existing labs. No live SAP, carrier or model test."
search_intent: "execution context and procedural graphs for SAP diagnostic agents"
last_modified_at: 2026-12-24
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-agents-mcp, integration-ownership, ai-retrieval]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--graph-engineering-execution-context.json"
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
# Three Graphs Behind a Dependable Agent

[AI Engineering course](/labs/ai-ready/video-lessons/) · Module 2, Lesson 10: Graph Engineering

A graph can help an AI agent find the right information. It can also describe a business procedure or control which operations an application is allowed to perform. These three uses look deceptively similar when we draw them as boxes and arrows.

I'd like to separate them using one delivery problem. Once you've understood the difference, you'll have a better idea of where a graph is useful in agent engineering and where an ordinary database query is enough.

<span id="follow-the-parcel-not-just-the-first-label"></span>

## The problem: a parcel has two labels, but one delivery to prove

A customer contacts support. Her order contained two parcels, but she says only one arrived. The support engineer opens the dispatch list and confirms that the warehouse expected to send two parcels.

The first parcel has a label called P one. The second started with label P two. Somewhere in the warehouse, that second label was replaced. The carrier now knows the same physical parcel as P three.

Let's say our support assistant searches for information about the original labels. It finds a delivery receipt for P one, but nothing under P two. A search which doesn't follow the replacement link may never find P three. If the assistant reports that every parcel it found was delivered, it is answering the wrong question. The expected count comes from the dispatch list, not from the number of results our search happens to produce.

Now suppose we've found P three. Its latest carrier event says that the carrier took possession of the parcel. Does that prove the customer received it?

No, not under the rule we're using in this example. To close the case, we need a receipt for each expected parcel, and the person responsible for the case must authorize the closure. Other businesses may require different evidence. We would clarify the actual policy before turning it into an executable procedure.

So we have three things to do. Find the right parcel across systems. Check whether its evidence satisfies the delivery rule. And decide whether the application may close the case.

These are different tasks, even though they all involve the same parcel.

<span id="three-diagrams-that-answer-different-questions"></span>
<span id="do-not-mix-these-three-graphs"></span>
<span id="graph-as-code-when-to-compile-a-procedure"></span>
<span id="a-small-portable-graph-contract"></span>

## Give each graph one job

A graph is a way to represent objects and their relationships. An object is often called a node. A relationship connecting two nodes is often called an edge.

For our first graph, put the order on the left, and its two expected parcels next to it. The second parcel was identified by P two, and there is a relationship connecting that label to P three. That relationship means the old label was replaced by the new one.

The type of the relationship matters. If P two was loaded next to P three, that would be evidence about two different parcels. We couldn't assume they were the same thing. In graph engineering, the meaning of the connection is every bit as important as knowing which objects it connects.

I'd call this the context graph. It helps the application find records that belong to the current question. It might connect an order to its expected parcels, a label to its replacement and that label to the observed carrier events. Each important connection should have a source and, where necessary, a date or other information about its applicability.

Notice that the discovery of a carrier event doesn't tell us whether we can close the case. Context is information about the world; we still need a business procedure which explains how to interpret it.

Let's describe that second graph. Start with the order and its complete list of expected parcels. Resolve the labels for each parcel. Check the required proof for every one of them. If a label is ambiguous, don't silently choose one of the possible replacements. If we have a handover but no receipt, keep that parcel's proof open. If all the required evidence is present, the case can proceed to the approval decision.

This is a procedure graph. It describes the process: the checks we perform, the order of those checks when it matters and the possible next steps. It can be useful for a person reading a process description or for a program evaluating it.

Our third graph is a little different. In a real application, closing the case is an operation that changes a business record. We need to know which part of the application is allowed to trigger it, under which conditions, and what state the case goes into if something fails.

An execution graph represents the states and transitions the runtime can actually carry out. In the first version of our assistant, for example, we might allow carrier-status lookups and requests for missing evidence. The transition that closes a case has a separate gate, which checks the required proof and approval.

Where would the language model fit? It can interpret the customer's message, propose which evidence to investigate and explain the observations. The application controls the actual tool calls and checks whether a transition is allowed. The language model's conclusion that a case looks complete must not replace that gate.

<figure>
  <img src="/assets/img/learning/ai-engineering/lesson-10-parcel-graphs.svg" width="480" height="384" loading="lazy" decoding="async" alt="Three views of the same parcel case: context links order to P2 to P3; procedure asks for a receipt for every parcel; execution keeps the case open when only handover is known.">
  <figcaption>Finding P3, checking its proof and deciding what may happen next belong to different parts of the system.</figcaption>
</figure>

Here's a design mistake I would look for in a review. A developer creates an arrow between an order and a parcel, labelled delivered. Then the application uses the existence of that arrow as permission to close the case.

What is the arrow really describing? It might be a carrier's reported status, the result of a business proof check, or a state reached after the procedure executed. If nobody can explain which one it means, changes to the data-loading process could unintentionally change when the application is allowed to close cases.

I would also keep a trace of the actual execution. The trace might show that the app found the replacement label, opened the carrier record, found no receipt and left the case open. That is evidence of what happened on this particular run. A diagram showing that an action is possible is not proof that it happened.

The three graph views don't necessarily need three different databases. They can even be represented in code. Context can be stored as typed relationships, the procedure as a set of named checks and branches, and the execution as a workflow that evaluates those branches. If a procedure becomes complex, a team might generate a runnable workflow from its definition, but we still need to verify that the generated workflow follows the agreed procedure.

<span id="start-with-the-smallest-thing-you-can-explain"></span>

## Start with a join, and add a walk only when you need one

Now we can ask a more familiar architecture question. Do we need a graph database to build all of this?

Suppose the warehouse always stores the current label directly against each parcel. A relational query can join the order's expected parcels with the current labels and observed carrier events. If it answers the required questions reliably, I would not replace it merely because the agent uses relationships.

Things change if a label may be replaced several times, or if the relevant relationship crosses several systems. We may need to follow a path of variable length. A recursive query, for instance, repeatedly follows the next relevant relationship. The [SQLite documentation](https://www.sqlite.org/lang_with.html#queries_against_a_graph) describes ways to query graphs using recursive SQL.

Here I would pay special attention to the stop condition. A mistaken replacement record could point back to an older label, creating a cycle. Another error could create two possible current labels for the same original parcel. A search needs to detect those situations instead of treating the first endpoint it finds as correct.

A graph store may be useful when varied relationship queries become an important part of the application. But the technology doesn't determine which types of relationship are valid or what qualifies as evidence. Those details belong to the business model, whichever storage engine we use.

The practical exercise for this lesson helps us test the differences. Remove the replacement link and make sure the missing second parcel remains visible. Restore it but provide only carrier handover evidence; the case should still be open. Then provide both receipts while leaving approval absent. The evidence is complete, but the closing transition still must be blocked.

When you think about graphs in an AI application, try asking three questions without using any technical vocabulary: which records belong to this issue, what do those records tell us to do, and what action may the application actually carry out? Those three answers give you a much better starting point for your architecture than a decision to put everything into a graph database.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

P3 has a carrier handover, and the case owner has already approved closure. Explain in English whether the system can close the case. Then explain what changes if a trusted receipt for P3 arrives.

<details>
<summary>What to listen for in your answer</summary>
<p>A handover isn't proof of receipt, so approval alone isn't enough. If a trusted receipt arrives for P3 and the dispatch list has a trusted receipt for every expected parcel, the workflow can consider closure with current approval. The model explains the result; it doesn't bypass the checks or write the case on its own.</p>
</details>

<span id="try-it-follow-the-parcel-then-check-the-proof"></span>

## Run 1: find the right parcel

Run the [delivery lineage exercise](/labs/ai-ready/video-lessons/examples/delivery-lineage.py) with Python. If you save the file as `delivery-lineage.py`, run `python3 delivery-lineage.py`. In the reissue case the direct join cannot verify P3, while the typed walk finds it. In the loading-scan case the path is still there, but the handover check fails. The exercise verifies handover, not delivery. Keep that boundary for the next run.

## Run 2: hold the path fixed and change the evidence

Copy this block into `parcel_decision.py` and run `python3 parcel_decision.py`. No network, model or company account is involved. The context is one prepared dispatch snapshot with P1 and P3 expected. Compare the cases with the same current labels and change only the kind and source of the evidence or the approval. A real implementation would also check event freshness, authorization and case status before a write. This local exercise produces recommendations only.

~~~python
# The manifest is independent of what the graph happens to find.
REQUIRED = {"P1", "P3"}
CURRENT_LABELS = {"P1", "P3"}
HANDOVER = ("handover", "carrier")
RECEIPT = ("recipient_receipt", "carrier")
SCAN = ("loading_scan", "warehouse")

def next_step(expected, visible, records, owner_approved=False):
    if not expected:
        return "check manifest"
    if not expected <= visible:
        return "check missing links"

    awaiting_receipt = set()
    for parcel in expected:
        proofs = records.get(parcel, set())
        if RECEIPT not in proofs:
            if HANDOVER not in proofs:
                return "verify handover"
            awaiting_receipt.add(parcel)

    if awaiting_receipt:
        return "ask for receipt"
    if not owner_approved:
        return "request close approval"
    return "eligible to close"  # Recommendation only; no write is made.


def both(second):
    return {"P1": {RECEIPT}, "P3": second}


cases = [
    ("manifest missing", set(), CURRENT_LABELS, both({RECEIPT}), False,
     "check manifest"),
    ("current label not found", REQUIRED, {"P1", "P2"},
     {"P1": {RECEIPT}, "P2": {RECEIPT}}, True, "check missing links"),
    ("loading scan only", REQUIRED, CURRENT_LABELS, both({SCAN}), False,
     "verify handover"),
    ("handover only", REQUIRED, CURRENT_LABELS, both({HANDOVER}), True,
     "ask for receipt"),
    ("receipt on old label only", REQUIRED, CURRENT_LABELS,
     {"P1": {RECEIPT}, "P2": {RECEIPT}, "P3": {HANDOVER}},
     True, "ask for receipt"),
    ("receipt from wrong source", REQUIRED, CURRENT_LABELS,
     both({HANDOVER, ("recipient_receipt", "warehouse")}), True,
     "ask for receipt"),
    ("receipts complete", REQUIRED, CURRENT_LABELS, both({RECEIPT}), False,
     "request close approval"),
    ("receipts and approval", REQUIRED, CURRENT_LABELS, both({RECEIPT}),
     True, "eligible to close"),
]

for name, expected_parcels, visible, records, approved, expected_step in cases:
    actual = next_step(expected_parcels, visible, records, approved)
    assert actual == expected_step, (name, actual, expected_step)
    print(f"{name}: {actual}")
print(f"{len(cases)} decision checks passed")
~~~

Start with “handover only” and “receipts and approval.” Both find the same parcels. Only the latter is eligible for closure. Now put a receipt on P2 while P3 still has only a handover. An accurate event for the previous label is not enough to verify receipt for the one in the manifest.

## Stop when a replacement path cannot name one label

**Principle:** If a graph cannot give you one current label, return the reason instead of choosing the last label you saw.

Imagine a support analyst following parcel labels after a reprint. The dispatch record shows P2. One replacement record says P2 became P3. Another says P3 became P2. The analyst can read both records, but going back to P2 does not find a new answer. It brings the search back to its starting point. The problem is not a missing receipt. The replacement history itself needs checking.

In this example, a replacement points from an old label to its successor. The business rule allows one current label per parcel. That leaves three outcomes worth separating. A chain can reach a label with no successor in the available snapshot. A chain can come back to a label already followed, which is a cycle. Or one label can point to two different successors, which is an unresolved fork. The first outcome gives you a candidate to check for proof. The other two call for someone to reconcile the label history. If a shipment really can split, model that as a different relationship. It would be wrong to “repair” a valid split by keeping just one branch.

Put this rule in the lookup that runs around the LLM, not in a prompt asking the model to pick the most likely label. The lookup returns a candidate or a reason it could not resolve one, along with the path. The LLM can explain that result in plain English. The workflow uses the reason to keep the case open. It still checks source coverage and receipt evidence separately, because the absence of another link in a snapshot does not prove no replacement happened.

If a maintained table already gives you the active label, query it directly. A walk is useful when valid replacement chains can have different lengths. The [SQLite graph-query examples](https://www.sqlite.org/lang_with.html#queries_against_a_graph) show how a recursive query can avoid revisiting the same node with `UNION` rather than `UNION ALL`. That works when the recursive rows identify the node alone. If each row also carries a changing hop count or path, those rows are no longer duplicates. Decide how to track visited labels and set a separate limit for the work before you expose the lookup as a tool.

### After listening: test the loop and the fork

The Python example below checks one set of replacement links already selected for the same parcel. The list attached to a label can contain the same next label twice because an imported event was repeated. That is not a fork. Two *different* next labels are. Save the code as `label_lineage.py` and run `python3 label_lineage.py`. It prints `Six label lineage checks passed` without calling a model or a carrier service.

~~~python
def resolve(start, replacements, max_hops=3):
    path = [start]
    seen = {start}
    while True:
        options = set(replacements.get(path[-1], ()))
        if not options:
            return "candidate", tuple(path)
        if len(options) > 1:
            return "fork", tuple(path)
        next_label = options.pop()
        if next_label in seen:
            return "cycle", tuple(path + [next_label])
        if len(path) - 1 >= max_hops:
            return "limit", tuple(path)
        path.append(next_label)
        seen.add(next_label)


assert resolve("P2", {}) == ("candidate", ("P2",))
assert resolve("P2", {"P2": ["P3", "P3"]}) == ("candidate", ("P2", "P3"))
assert resolve("P2", {"P2": ["P3"], "P3": ["P2"]}) == ("cycle", ("P2", "P3", "P2"))
assert resolve("P2", {"P2": ["P3", "P4"]}) == ("fork", ("P2",))
chain = {"P2": ["P3"], "P3": ["P4"]}
assert resolve("P2", chain, max_hops=1) == ("limit", ("P2", "P3"))
assert resolve("P2", chain, max_hops=2) == ("candidate", ("P2", "P3", "P4"))
print("Six label lineage checks passed")
~~~

Change the cycle result to `candidate` and rerun the exercise. It fails even though the lookup stops. Then replace the set of next labels with a list and remove the first item using `pop(0)`. The repeated P3 is now mistaken for a fork. For a real tool, check source coverage before treating a terminal label as current, and choose a hop limit appropriate to the data. Reaching the limit means the search is incomplete, not that the parcel has arrived.

**Say it back:** If P2 points to P3 twice, which label do you check next? If P2 points to both P3 and P4, what will you tell the analyst, and what will you refuse to conclude?


<span id="one-sap-diagnostic-seen-through-three-lenses"></span>
<span id="try-it-can-the-agent-distinguish-missing-evidence-from-disagreement"></span>

## Apply the distinction in an enterprise workflow

The same reasoning helps when an order has a missing route. You can find a related master-data record and still not know whether you have the same mapped object and comparable snapshots. The existing [routing exercise](/labs/ai-ready/video-lessons/examples/graph-routing-lab.py) checks whether a read-only recommendation follows from the evidence. Start with a decision table in code or a small diagram. Revisit the technology only when the work calls for it. See [Agent Architecture](/labs/ai-ready/agent-architecture/) for how to place that logic around the LLM.

<span id="what-the-loan-demo-actually-shows"></span>

The [AI Engineer talk on graph engineering](https://ai.engineer/talks/g_NgCLTibiM-make-your-ai-agents-predictable-graph-engineering) is an optional reference. Its demonstration and reported observations are not independent evidence about this practice case. No carrier, SAP system or model was used for the exercises here.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a replacement-label exercise for repeated records, cycles, forks and a search limit.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a three-part diagram and an eight-case exercise separating carrier handover, receipt evidence and case closure.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with parcel reissue, an independent dispatch list and a concrete distinction between three graphs and one execution trace.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Connected the three graphs to a first implementation with a database and a decision table. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the opening around a parcel with a replacement label. Use it to tell apart finding a record, checking proof and choosing the next step.</span></li>
</ul>
