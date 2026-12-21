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
last_modified_at: 2026-12-21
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

**Principle: a connection helps you find a record. It does not decide what that record proves or what the agent may do.** In an agent that can update business systems, I want those three questions answered in different places.

<span id="follow-the-parcel-not-just-the-first-label"></span>

## The problem: a parcel has two labels, but one delivery to prove

A customer says part of an order never arrived. The dispatch list expects two parcels. One kept its original label, P1. The other started as P2, but the warehouse replaced that label before dispatch. The carrier now knows it as P3.

The support assistant checks the order and sees a carrier handover for P3. It wants to close the case as delivered. What did it actually find? That the carrier took the parcel. That is useful evidence, but it doesn't answer the customer's question. For this case, the process requires a receipt for each expected parcel and approval from a case owner before closing. Other delivery policies may use different evidence. The important part is to say what counts before the assistant starts searching.

There's another way to get this wrong. Say the assistant never finds the link from P2 to P3. It sees a receipt for P1 and announces that every parcel it found was delivered. That sentence hides the gap. The assistant compared the evidence against its search results instead of the dispatch list. Start with what you expect, not with what your query happened to return.

<span id="three-diagrams-that-answer-different-questions"></span>
<span id="do-not-mix-these-three-graphs"></span>
<span id="graph-as-code-when-to-compile-a-procedure"></span>
<span id="a-small-portable-graph-contract"></span>

## Give each graph one job

A graph is a set of things and relationships. An order and a parcel label can be two things in the graph. An arrow between labels can mean “was replaced by.” If it means “was loaded alongside,” following it for the same purpose would be a mistake. Labels on the arrows are part of the meaning, not decoration.

The **context graph** gives you the relationships that let you find candidate evidence. In this case it takes you from the order to P2 and then to its replacement, P3. Keep the source and observation time of the link so a reviewer can tell why you followed it. The graph can tell you how you got to P3. It doesn't certify what the carrier event says.

The **procedure graph** shows what to check, and in which order. Begin with the dispatch list. Resolve both current labels. Check each parcel's receipt. If you find a handover but no receipt, ask for the missing evidence. This is the business procedure, written down so a person or a program can follow it.

The **execution graph** shows the actions the running workflow allows. Reading carrier status is one step. Asking for more evidence is another. Closing a case is a separate action with a gate. A large language model, or LLM, can read the customer's message, propose which records to check and explain why the case is still open. But the workflow enforces the proof and approval requirements. In this example, even a correct explanation does not give the model permission to close anything.

<figure>
  <img src="/assets/img/learning/ai-engineering/lesson-10-parcel-graphs.svg" width="480" height="384" loading="lazy" decoding="async" alt="Three views of the same parcel case: context links order to P2 to P3; procedure asks for a receipt for every parcel; execution keeps the case open when only handover is known.">
  <figcaption>Finding P3, checking its proof and deciding what may happen next belong to different parts of the system.</figcaption>
</figure>

One more distinction matters to the developer on call. A **trace** is not another plan. It records what the program did this time. If the trace says “P3 found, handover present, receipt missing, case kept open,” you can tell the system followed the right rule. If it says “P3 not found,” that is a different fault to investigate. The design says what may happen. The trace says what did.

<span id="start-with-the-smallest-thing-you-can-explain"></span>

## Start with a join, and add a walk only when you need one

If the order stores the current parcel ID and the carrier event uses the same ID, start with a database join. It puts records together by a shared identifier. If a label can be replaced more than once, the path can have a different length for each parcel. A recursive query follows a link and then uses the next result to look again. The [SQLite documentation](https://www.sqlite.org/lang_with.html#queries_against_a_graph) shows how this works for graph queries without a separate graph database.

The constraint stays the same whichever tool you pick: follow only relationships with the meaning your question needs, and only among records the caller can read. A graph store might help if your team needs many such lookups across systems. First prove that the typed path earns its keep. A graph store won't make loading scans count as receipts, and it won't replace case approval.

**Remember: find the record, name the proof, check the permission.** If one arrow is meant to do all three jobs, split it before you build.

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
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a replacement-label exercise for repeated records, cycles, forks and a search limit.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a three-part diagram and an eight-case exercise separating carrier handover, receipt evidence and case closure.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with parcel reissue, an independent dispatch list and a concrete distinction between three graphs and one execution trace.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Connected the three graphs to a first implementation with a database and a decision table. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the opening around a parcel with a replacement label. Use it to tell apart finding a record, checking proof and choosing the next step.</span></li>
</ul>
