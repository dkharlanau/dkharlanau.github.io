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
last_reviewed: 2026-12-18
evidence_review_mode: selective_or_heuristic
review_method: "Editorial read-aloud, four local routing tests and seven SQLite delivery cases. No live SAP test or independent reproduction of the vendor demo."
search_intent: "execution context and procedural graphs for SAP diagnostic agents"
last_modified_at: 2026-12-18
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

**A relationship that helps you find a record is not a rule that lets you act.** Graphs are useful when they make that difference visible. They cause trouble when all the arrows look alike and nobody can say what each arrow means.

## Follow the parcel, not just the first label

Imagine that a customer says part of an order never arrived. The order left in two parcels. The system links it to parcel one and parcel two. The warehouse replaced the second label before dispatch, so the carrier knows that parcel as parcel three. A simple query might find a loading scan for parcel two and stop there. The scan is a real event, but it doesn't show the parcel was handed over under its current label. What we need is a matching carrier confirmation for parcel three.

I'd start by asking which parcels ought to be there in the first place. Use the dispatch list for that, not just the list of parcels the search happened to find. If the dispatch list expects two parcels and the search can only link one to the order, there is still an open question. It would be tempting to say, “Everything I found has a confirmation.” That is not the same as verifying the whole delivery.

A graph is one way to describe this. A point represents something, like an order or a parcel label. A connection says how two points are related. The phrase “reissued as” matters because it tells us how to follow the next link. “Loaded onto a truck” is a different relationship. If we treat both as a generic connection, it becomes easy to use the wrong record as proof. I'd keep the source and time of the link as well, so a reviewer can see whether it belongs to this shipment.

## Three diagrams that answer different questions

The first diagram is the context graph. It says what relates to what, such as which label replaced an earlier label. It helps the assistant find candidate records. It doesn't decide whether a particular record proves delivery. That's a check the team has to define.

The second is the procedure. It describes how support should investigate: read the dispatch list, resolve the parcel labels, then check the confirmation for each expected parcel. If the problem comes back next week, the same procedure gives a different person a stable way to work through it. The procedure sets the checks. The application still needs to decide which step it may take in each state.

That brings us to the execution graph. After reading the dispatch list, the application can look up a parcel. If the confirmation is missing, it may ask a person to review the case. It must not jump straight to closing the case as delivered. I want that restriction in the application, not just in a prompt. A trace is different from all three diagrams. It shows what happened on one run: which parcel the application looked up, what evidence it got, and how it reached its next step. The diagram describes what may happen. The trace lets us check what did.

## Start with the smallest thing you can explain

If each order has a fixed path to a current parcel number and its confirmation, I would start with a normal database join. That's a query that puts records together using a common reference. It is enough when the relationships are known and the number of steps doesn't change. If the first replacement label can itself be replaced, the path may be longer. Then I'd try a query that follows the “reissued as” link repeatedly. You can do that in SQLite for this exercise. You don't need a new graph database just because the relationship has a name.

Before adding a graph service, compare the two ways of finding the confirmation. Try a delivery where the labels don't change, a delivery with a replacement label, and one where the link to the new label is missing. In the last case the carrier may have a confirmation that the application can't connect to the order. The answer should say “not verified,” not “not delivered.” Then keep the link but change the carrier confirmation to a loading scan. Now the search works but the proof is wrong. I want the test to tell those failures apart.

A larger graph may be worth it if the team repeatedly follows changing relationships across several systems and the simpler queries are becoming hard to maintain. Even then, it doesn't own the decision to close a case. My rule in a review is **follow the link to find the record, check what the record proves, and consult the workflow before acting.** If one arrow is supposed to do all three jobs, I'd start by splitting it.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. The warehouse has reprinted a parcel label. Explain which graph helps find the new number, which graph orders the checks, and what you need to show that the agent actually took an allowed step.

<details>
<summary>What to listen for in your answer</summary>
<p>The context graph connects the old and new records; the procedural graph orders the checks; the execution graph describes allowed transitions. The trace records the actual path. Use a matching confirmation as proof, not the link between labels.</p>
</details>

**Modeling problem.** An edge that locates a source record and an edge that permits a next step answer different questions. Test the missing-evidence case before letting either edge influence execution.

In [Make Your AI Agents Predictable With Graph Engineering](https://ai.engineer/talks/g_NgCLTibiM-make-your-ai-agents-predictable-graph-engineering), Zachary Blumenfeld of Neo4j separates three jobs: running steps, recording what happened and specifying what is allowed. The distinctions below let us reason about those jobs without choosing a graph database first.

## Do not mix these three graphs

| Graph | What an edge means | Typical owner | Example |
| --- | --- | --- | --- |
| **Execution graph** | Which task may run next | Workflow/harness | Read order → check evidence → return diagnosis |
| **Context graph** | How facts and decisions are related | Evidence/knowledge layer | BP → sales order → delivery → message trace |
| **Procedural graph** | How a repeatable skill is performed | Process/rules owner | Validate fields → compare snapshots → request review |

A graph node should not be created just because a label sounds technical. A useful model defines **node identity, ownership, edge semantics, observation time, and evidence**.

## What the loan demo actually shows

At [11:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=660s) the demo shows two runs that reach a decision through different paths. One finds a useful precedent. That difference makes sense; I would not try to make every run take the same steps. The question is whether a run can take a shortcut around a rule that must always apply.

At [14:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=870s), the team turns earlier successful runs into a reusable YAML procedure backed by scripts and policy references. Hard checks run before the model handles cases that are still open. Some outcomes go to a person for review. The important change is who owns the branch: the procedure decides when a check is mandatory, rather than asking the model to remember the instruction in every run.

At [17:42](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1062s), the inspector compares what the procedure allows with what individual runs actually did. That gives me a useful question to ask of any successful demo: **which allowed branch has not been tried yet?** A trace lets me find the gap. It does not prove the policy is right, the cited record is current, or an untested branch is safe.

The speaker describes faster earlier runs, but the live run was delayed and the later comparison also changes the model. I would treat the figures as observations about that demonstration, not as a speed or cost estimate for SAP.


## One SAP diagnostic seen through three lenses

**SAP practice case:** A route is missing from an order. We want to distinguish source data, copied order fields, target master data, and route-determination configuration.

**Execution:** Validate the order ID. Read the actual order values. Choose the next read based on what is missing. Stop if you lack authorization.

**Context:** Sold-To and Ship-To relationships, plant, relevant transportation attributes, replicated BP record, order and source message, plus timestamps. A relationship does **not** itself prove a causal error.

**Procedure:** Compare source/target snapshots, evaluate the required route inputs, apply configuration-specific checks, and produce an evidence-backed owner recommendation.

~~~text
Observed order
   | has ship-to
   v
Target BP --replicated-from--> Source BP
   | transport data                 | source version
   v                                v
Route-determination inputs ←── Message evidence
   |
   v
Candidate route / no match
~~~

The diagram is a conceptual map. Actual determination behavior depends on SAP configuration and deployment. Never let graph edges silently replace SAP's system-owned logic.

## A small portable graph contract

~~~yaml
nodes:
  - id: order:synthetic-51
    kind: sales_order
    owner: target_system
  - id: bp:synthetic-77
    kind: business_partner
    owner: master_data
edges:
  - from: order:synthetic-51
    to: bp:synthetic-77
    relation: ship_to
    source_ref: snapshot-51
    as_of: "2026-11-11"
~~~

This is **not** a Neo4j schema or SAP interface payload. It illustrates the missing contract many quick graph demos ignore: explicit provenance and type. A deterministic validator should reject broken references and duplicate IDs.

## Graph as code: when to compile a procedure

The talk describes turning procedural graph logic into execution steps. This is particularly useful when the sequence is stable and compliance-sensitive. If the procedure says **every write needs approval**, the generated workflow should enforce it in code, not only repeat it to the model.

A graph database is one way to store relationships. A small YAML/JSON model and a graph renderer may be simpler for a bounded pilot. Do not adopt a graph database because the diagram has arrows.

## Try it: follow the parcel, then check the proof

**Use a direct join when the path is fixed. Follow typed links when the number of steps can change. In both cases, get the list of required records from an independent source.**

Two parcels leave on the same order. One is reissued under a new label. The dispatch manifest now expects parcels P1 and P3, but the original order still points to P1 and P2. There is a carrier handover for P2 in the records. It cannot stand in for P3.

In the [Python and SQLite exercise](/labs/ai-ready/video-lessons/examples/delivery-lineage.py), the first query joins the original order links to the carrier records. That is enough when neither parcel changes. The second query starts in the same place and keeps following links marked “reissued as.” SQL calls this a [recursive common table expression](https://www.sqlite.org/lang_with.html#recursive_common_table_expressions): each result can lead to the next lookup. You can test that idea in SQLite before choosing a separate graph database.

Now remove the link between P2 and P3. The carrier still has the handover for P3, but this lookup can no longer connect it to the order. If you count only the parcels you found, the result can look complete. Compare it with the dispatch manifest instead. It tells you exactly which parcel is still missing proof in this lookup. The right conclusion is “P3 not verified,” not “P3 was not delivered.”

~~~bash
python3 labs/ai-ready/video-lessons/examples/delivery-lineage.py
~~~

The script prints what each query could not verify. Before running it, predict the result for the unchanged split, the reissue and the missing link. Then change the P3 carrier handover to a loading scan. The path is still there, but the proof is no longer there. Seven local cases check this distinction without SAP, an AI model or a separate database server.

The exercise uses one prepared snapshot. In a real integration, keep the source and observation time on each link, scope every lookup to records the caller may read, and flag conflicting evidence rather than picking a convenient match. A graph can find more records. It cannot decide on its own that you have found enough.

## Try it: can the agent distinguish missing evidence from disagreement?

Take the missing-route example above. If the source and target values differ on the **same mapped record** at a comparable point in time, check replication first. If both values agree, move the investigation to the values on the order and the rules that selected the route. Neither result authorizes a write. If access is denied or the snapshots cannot be compared, stop before drawing a conclusion from them.

The [local Python exercise](/labs/ai-ready/video-lessons/examples/graph-routing-lab.py) deliberately uses a small decision table in code. No model, SAP system, graph database or account is required.

~~~bash
python3 labs/ai-ready/video-lessons/examples/graph-routing-lab.py
~~~

First look at the two ordinary cases. They both get the expected recommendation, yet they leave two branches untouched: **access denied** and **evidence missing or unfit for comparison**. Add the four exception cases, then compare the observed routes with the written policy. All four tests passed locally on the six practice inputs. This checks the expected recommendations and branch coverage in a toy procedure. It says nothing about model quality, live SAP behavior or production recovery.

For a useful variation, imagine the target value is from yesterday while the source value is current. Should the agent report a replication defect? Change only the snapshot assumption and explain why the answer changes. Then ask what evidence would let it return to the replication branch.

I would keep a small state machine or decision table if it makes the route and the evidence easy to inspect. I would add a graph store only if the team repeatedly needs to follow relationships across systems and time, such as tracing many orders through shared master data and earlier decisions, and can show that the extra store improves the investigation.


If using the DK Harlanau ecosystem, compare [Visual Workbench](https://github.com/dkharlanau/visual-workbench) for semantic diagrams, [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map) for lineage, and [Transformation Graph](https://github.com/dkharlanau/transformation-graph) for dependencies before building another renderer.

**Architect challenge:** When should a graph be the source of truth, and when should it remain a projection of SAP and integration evidence?

Related: [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Official talk and transcript](https://ai.engineer/talks/g_NgCLTibiM-make-your-ai-agents-predictable-graph-engineering).

**Remember:** Follow relationships for evidence. Follow the workflow for permission.

**Source boundary:** Graph distinctions and demonstration are drawn from the speaker. The SAP case is a training example, not a report from a live deployment. The speaker’s demo was not independently reproduced.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with parcel reissue, an independent dispatch list and a concrete distinction between three graphs and one execution trace.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Connected the three graphs to a first implementation with a database and a decision table. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the opening around a parcel with a replacement label. Use it to tell apart finding a record, checking proof and choosing the next step.</span></li>
</ul>
