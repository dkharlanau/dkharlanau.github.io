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
last_reviewed: 2026-12-17
evidence_review_mode: selective_or_heuristic
review_method: "Agent editorial review of the official AI Engineer transcript and timestamped demo notes, with a local routing lab. No live SAP test or independent reproduction of the vendor demo."
search_intent: "execution context and procedural graphs for SAP diagnostic agents"
last_modified_at: 2026-12-17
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

**Decide what each line means before asking a graph to guide an agent.** A line that connects two records tells you where to look. It does not, by itself, tell you what the system is allowed to do.

A customer reports that a parcel never arrived. The dispatch record points to a loading scan. That gives the support team a place to investigate. It doesn't prove the parcel reached the customer, and it doesn't give anyone the right to issue a refund.

Now follow that case through three kinds of work. First, support needs to find the records that belong together: the parcel number, the scan and any delivery confirmation. Next, the team needs a procedure for comparing those records. It might say to check that the scan belongs to this parcel and that it was taken at the right stage. Finally, there is the workflow: who runs the check, what happens when a record is missing and when the case may go to a supervisor. The same drawing could have arrows for all three jobs. If we treat all the arrows alike, we might mistake a useful lead for a decision.

I would start with a short rule for each state and test two cases: one with a matching delivery confirmation and one with only a loading scan. The second case should stay open for investigation. A graph can help later if the team regularly has to follow several records across different systems. The test I would keep is this: joining two records should make an investigation easier without quietly giving the agent permission to close it.

---

**After listening**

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
Route-determination inputs <--- Message evidence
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
