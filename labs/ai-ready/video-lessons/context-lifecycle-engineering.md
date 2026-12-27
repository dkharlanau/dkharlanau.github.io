---
layout: default
title: "Context Is Not Memory: Five Lifecycles an AI Agent Must Respect"
description: "An applied lesson on context lifecycle engineering, evidence freshness and SAP process ownership, grounded in the AI Native DevCon November 2026 agenda."
permalink: /labs/ai-ready/video-lessons/context-lifecycle-engineering/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review context authority, freshness and evidence gate; inspected the three fixture cases and implementation; executable test not run in this pass. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "context lifecycle engineering and stale SAP evidence"
last_modified_at: 2026-12-27
hide_global_cta: true
tags: [ai, context-engineering, memory, rag, sap, architecture]
career_impact: mapped
career_skills: [ai-retrieval, ai-data-governance, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--context-lifecycle-engineering.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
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
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">More practice</li></ol></nav>

# Context Is Not Memory: Five Lifecycles an AI Agent Must Respect

*Context engineering is more than filling a prompt window.*

The same sentence can mean five different things to an AI application. It can be an instruction, a request, an observation, an explanation or a preference. The words may be identical, but the owner and lifetime of the record determine how we should use it. That is the principle of context lifecycle engineering: decide why a piece of information can influence the current work before placing it in the model's context.

## One delivery, five pieces of information

Consider an assistant that helps a support team investigate why an order has no route. The delivery clerk needs to know whether the relevant business data is missing or whether a determination rule is not working. The assistant can read information from the order, retrieve technical documentation and prepare a proposal for the analyst. It is not allowed to change production master data.

A matching sentence appears in the current ticket: "The transportation zone is wrong." There was a similar incident yesterday, and somebody wrote the very same sentence in its resolution note. The search system also finds a guide which says an incorrect transportation zone can affect route determination. Now the language model has three sentences pointing in the same direction. Should we conclude that the current problem is the zone?

Not yet. The clerk has reported a possible cause, the old ticket describes a different case, and the guide explains one possible dependency. None of these records establishes the current value for the relevant delivery address in the target system. We need the relevant source observation and the rule that determines how it is used. Even then, a difference in data does not automatically establish why the route was not determined.

A long context window does not solve this problem. It allows us to provide more words, but the model still needs to know which words belong to the current decision. In fact, giving the assistant a hundred old resolutions might make the wrong explanation sound more convincing.

## Give each kind of context a different job

The first kind is policy. It defines what the application may do, which sources it may consult and what needs approval. In our case, it can read authorised delivery-related information, but it cannot change master data. This instruction comes from a trusted versioned configuration. It is not the latest message that happens to contain the words "please proceed." Policy changes have their own process and owners.

The second kind is the task. We are investigating one order, in one business context, for an authorised requester. The task tells the assistant which problem it should work on. It has a boundary of its own: if the conversation moves to another order, the application should not silently carry over facts from the first one. A task can expire because it has been closed, cancelled or replaced, not merely because a certain number of minutes has passed.

The third kind is source evidence. An authorised connector reads the actual record from the appropriate system. The result has a system, business key, scope, observed value and observation time. A source observation can be reliable evidence of the earlier state and no longer reliable evidence of the current state. The context builder needs a rule for when to read again. That rule depends on the decision. Checking a general question about process design is different from deciding whether an individual order is ready to be processed now.

The fourth kind is domain knowledge. This includes a reviewed process guide, a decision model, a technical specification or a versioned description of the business rules. Knowledge has a different lifetime from a live observation. A document may remain applicable for months, or become obsolete after one configuration change. The source needs an owner, a version and a way to identify which landscape or release it describes. It can explain a rule without proving that the rule has been applied to this particular order.

The fifth is a preference, or a durable piece of working memory. The analyst may prefer a concise diagnostic answer with the evidence first and a suggested next check at the end. That is useful to remember across future cases. But do not turn a habit into a permission. If somebody usually works with a particular plant, that does not give the agent permission to read every plant. If the last incident was a master-data problem, that does not make master-data errors the default cause of the next one.

I find that separating these responsibilities makes the architecture much easier to explain. Policy constrains the work. The task names the work. Evidence tells us what was observed. Knowledge explains what it may mean. Memory makes the collaboration better next time. The same text can appear in more than one place, but it does not acquire the authority of every place it appears.

## Build context before calling the model

Where does all this happen? Not inside the prompt alone. The application has a context builder: the part of the software that prepares the information for the language model. It reads the policy from a controlled source, checks the active task and applies the requester's current permissions. It retrieves only the relevant records and checks their origin, scope, version and freshness according to their kind.

Think of the context builder as a person preparing the documents for a meeting. A security decision, the current ticket, a system observation and a procedure are filed separately. Someone may need to read the procedure to understand the case, but nobody should be able to add a line to it and thereby approve a production change. The application, rather than the language model, establishes the boundaries between these roles.

Return to our delivery order. The source system was corrected at ten in the morning. A cached reading from the target system describes its state at nine. The two values might even be identical. They are not a valid comparison of the state after the correction. At most, we can describe what was observed earlier. Before reporting the current replication result, obtain a target observation relevant to the new change and the expected receiver. If the connector is unavailable, report that the current target state is not established. The answer may be less complete than the user hoped, but the uncertainty belongs in the diagnosis.

In a real system I would put the important checks outside the model. A small record can contain the source reference, observation time, version, authorised case and semantic kind. A vector search engine can help find relevant process documentation. A database can hold task state. A tool or an MCP server can expose read operations to the assistant. These are different components; none can replace the others simply because it has access to text. The MCP specification, for example, describes the security responsibilities of hosts and servers around tool access. Application-specific permission, evidence and business-rule checks still need to be designed.

The model receives the selected records with their meaning made explicit. It can propose several explanations, ask for a missing observation or communicate a diagnostic result in accessible language. Before the application uses that result, a separate verification step checks whether the important claims point to appropriate evidence and whether the task is still active. If the user later requests a write, the application must go through the separate approval and execution policy. The diagnostic answer is not the approval.

## Memory is not a collection of all previous answers

A previous answer can be very attractive as a memory item. It already contains useful language, and retrieving it may be faster than asking the model to reason again. But ask what should survive the end of a case. The raw statement about a particular order is case evidence. A more general lesson might say, "Compare both source and target observations before drawing a replication conclusion." That lesson could be valuable to the whole team, if it is reviewed and scoped correctly. We should not automatically promote every successful answer into a permanent rule.

There is a similar distinction between storing a record and serving it. Suppose the delivery clerk adds a note with an updated slot and later withdraws it. In the meantime, the assistant used the note in its answer, a cache saved that answer, a trace captured a quotation and somebody copied the conversation into an evaluation example. Removing the original note does not automatically remove its derivatives.

Here the first engineering decision is whether to make those copies at all. A diagnostic trace can often record a lookup result or a reference without storing the full message. A test of missing slots may need a well-designed example, but not a real conversation. The OpenTelemetry guidance on sensitive information is a useful reminder that instrumentation does not know which data is sensitive for our application. We must choose suitable collection and filtering rules.

For the copies that are justified, keep a relationship to their original sources. A summary still depends on the note that contributed to it. A cache entry may depend on several records. A withdrawal can revoke use of the obsolete note immediately, while the application works to remove the copies within its responsibility. A removal marker contains a reference and a status; it need not retain the text. Recheck that marker at the point of saving a result, so a slow worker cannot write an old copy back after withdrawal.

There is no need to claim that clearing a cache proves deletion everywhere. The trace backend, test files, backups and external processors may each require different evidence and retention controls. On restore, the system should apply the relevant withdrawal state before older material can be served. A record can also have an independent retention requirement. The correct removal action and timeline must therefore come from the approved policy for that store. The original exercise models only local copies and a separate external confirmation.

## Put the design into practice

A useful test is to give the context builder several items with exactly the same words. Give one item the role of a user preference, another a reviewed document and another an authenticated current observation. Ask the system to select evidence for a delivery investigation. The observation can be considered if its source, scope and validity are appropriate. The document belongs in the explanation, and the preference belongs in presentation. Neither becomes a source observation by repeating the right sentence.

Then change one condition at a time. Close the task, replace the policy version, expire the target observation, withdraw a guide or change the current case. Check which record becomes unusable, and keep the other roles separate. We can test most of those boundaries without calling a model. Only after the application passes those tests do I want to evaluate the model's ability to reason with the selected records.

There is a short mental model worth taking away: ask who owns the statement, what it is for and when it stops being valid. If those answers are missing, do not compensate by sending the model more text. Give it a smaller and better-defined set of information. Good context engineering is not about having the largest memory. It is about ensuring that every piece of context earns its place in the present decision.


## After listening

### Practice: select context by role, not by wording

The following local example admits a record to one named purpose. All records have the same text. The trusted application adapter is assumed to have established the metadata and current read access; the Python function does not authenticate either the source or the requester. Policy and knowledge use a team scope, task and evidence use the current case, and preference uses the requester scope. Each current revision is supplied by its registry. Only evidence requires both an observation time and an expiry; the other roles can be superseded by their owner or have an application-defined expiry. This is a simplified teaching model, not a general retention policy or a production authorization service.

Save as `context_roles.py` and run with Python 3.10 or later.

~~~python
from dataclasses import dataclass, replace

# Trusted application adapter supplies kind, owner and source metadata.
# This is a local selection exercise, not authentication or an authorization server.
OWNER = {
    "policy": "security_registry",
    "task": "workflow",
    "evidence": "source_connector",
    "knowledge": "document_registry",
    "preference": "preference_store",
}

@dataclass(frozen=True)
class Record:
    kind: str
    owner: str
    scope: str
    revision: int
    observed: int | None
    expires: int | None
    text: str

def use_record(r, purpose, case, subject, active, versions, now, readable):
    """Admission to one context role; never permission to write."""
    if active is not True or readable is not True:
        return "not available"
    if r.kind not in OWNER or OWNER[r.kind] != r.owner:
        return "wrong origin"
    if r.kind != purpose:
        return "different role"
    if type(r.revision) is not int or r.revision != versions.get(r.kind):
        return "not current version"
    if type(now) is not int or any(
        t is not None and type(t) is not int for t in (r.observed, r.expires)
    ):
        return "invalid time"
    if r.kind == "evidence":
        if r.observed is None or r.expires is None:
            return "missing observation time"
        if r.observed > now:
            return "future observation"
    if r.expires is not None and now >= r.expires:
        return "expired record"
    scope = {
        "policy": "team",
        "knowledge": "team",
        "preference": subject,
        "task": case,
        "evidence": case,
    }[r.kind]
    if r.scope != scope:
        return "wrong scope"
    return "admit to " + purpose

TEXT = "The transportation zone is wrong."
VERSIONS = {kind: 2 for kind in OWNER}
BASE = Record("evidence", OWNER["evidence"], "order-7", 2, 10, 20, TEXT)

def run(r=BASE, purpose="evidence", case="order-7", subject="analyst-A",
        active=True, versions=VERSIONS, now=15, readable=True):
    return use_record(r, purpose, case, subject, active, versions, now, readable)

def checks():
    cases = [
        (dict(), "admit to evidence"),
        (dict(readable=False), "not available"),
        (dict(readable=None), "not available"),
        (dict(active=False), "not available"),
        (dict(active=None), "not available"),
        (dict(r=replace(BASE, owner="document_registry")), "wrong origin"),
        (dict(r=replace(BASE, kind="unknown")), "wrong origin"),
        (dict(r=replace(BASE, revision=1)), "not current version"),
        (dict(r=replace(BASE, revision=True)), "not current version"),
        (dict(versions={}), "not current version"),
        (dict(now=20), "expired record"),
        (dict(now=9), "future observation"),
        (dict(now=10), "admit to evidence"),
        (dict(now=19), "admit to evidence"),
        (dict(now=True), "invalid time"),
        (dict(r=replace(BASE, observed=None)), "missing observation time"),
        (dict(r=replace(BASE, expires=None)), "missing observation time"),
        (dict(r=replace(BASE, expires=True)), "invalid time"),
        (dict(case="order-8"), "wrong scope"),
        (dict(r=replace(BASE, scope="team")), "wrong scope"),
        (dict(purpose="policy"), "different role"),
    ]
    for kind in ("task", "knowledge", "policy", "preference"):
        scope = {"task": "order-7", "knowledge": "team",
                 "policy": "team", "preference": "analyst-A"}[kind]
        other = Record(kind, OWNER[kind], scope, 2, None, None, TEXT)
        cases += [
            (dict(r=other), "different role"),
            (dict(r=other, purpose=kind, now=1000), "admit to " + kind),
            (dict(r=other, purpose=kind, versions={kind: 3}), "not current version"),
            (dict(r=replace(other, expires=15), purpose=kind), "expired record"),
        ]
    pref = Record("preference", OWNER["preference"], "analyst-A", 2, None, None, TEXT)
    task = Record("task", OWNER["task"], "order-7", 2, None, None, TEXT)
    cases += [
        (dict(r=pref, purpose="preference", case="order-8"), "admit to preference"),
        (dict(r=pref, purpose="preference", subject="analyst-B"), "wrong scope"),
        (dict(r=task, purpose="task", case="order-8"), "wrong scope"),
    ]
    for kwargs, expected in cases:
        actual = run(**kwargs)
        assert actual == expected, (kwargs, expected, actual)
    print(f"{len(cases)} context-role checks passed; no action authorised.")

if __name__ == "__main__":
    checks()
~~~

Expect 40 checks. Twelve deliberately wrong versions were rejected locally. The preference can follow its user into another case, but it cannot become evidence or follow a different user. The same check rejects a stale observation, wrong origin, replaced version or closed task. An accepted item may enter the particular context role, not execute a tool or authorise a write.

The original design notes and separate evidence and removal exercises follow.

**Source boundary:** This is an original technical lesson inspired by the **confirmed agenda topics** “Context != Context: One Window, Different Lifecycles” (Birgitta Boeckeler), “Models Alone Aren't Enough: Engineering Context as a Graph for Human + Agent Teams” (Alan Braun), and “Memory Without Deterministic Coordinates Is Just Hearsay” (Veljko Kovac) at [AI Native DevCon, 2–4 November 2026](https://tessl.io/devcon). **It is not a transcript or verified summary of these presentations.** The specific design and SAP examples below are independent.

## Why this problem is harder than it looks

Imagine an SAP diagnostic assistant receiving three statements:

- “For the current project, all delivery errors come from master data.”
- “Last week the interface was unavailable.”
- “This order has no route.”

All three sentences fit in the same context window. But they have **different owners, lifetimes, trust levels and consequences**. If you mix them into one memory blob, the agent can treat an old assumption as current evidence.

The correct question is not “How many tokens can we store?” It is “Which facts may influence this decision, and until when?”

## Five kinds of context

| Kind | Owner | Typical lifetime | Example | Failure when confused |
| --- | --- | --- | --- | --- |
| **Policy** | Security / architecture | Versioned until replaced | Production writes require approval | A chat message overrides authorization |
| **Task** | Requester / workflow | One case or run | Diagnose order SYN-100 | Another case's facts leak into this one |
| **Source evidence** | SAP / middleware / monitoring | Timestamped snapshot | Route field read at 10:15 | Old state presented as current |
| **Domain knowledge** | Document owner | Until review or supersession | Route determination dependencies | A legacy rule is treated as universal SAP standard |
| **Preference / working memory** | User or team | Longer-lived, revisable | Preferred answer format | Preference becomes an operational instruction |

The **same text** can appear in several layers, but its authority changes. A retrieved PDF can contain instructions; that does not make it an instruction source for the agent. A previous diagnosis can be useful background; that does not make it proof of the current incident.

## A minimal evidence contract

~~~json
{
  "claim": "The target shipping zone is missing",
  "kind": "source_evidence",
  "source_system": "synthetic-s4",
  "object_ref": "BP-SYN-100",
  "observed_at": "2026-11-11T10:15:00Z",
  "owner": "master-data",
  "trust": "authenticated_tool_result",
  "scope": "case-SYN-100",
  "expires_at": "2026-11-11T10:30:00Z"
}
~~~

This is a proposed internal schema, **not** an SAP API. A useful system also keeps the raw source reference, authorization boundary and a reason for each expiry policy. Some facts do not expire after 15 minutes; others are already stale after seconds. Choose freshness based on the business action.

## Context graph without a graph database

The smallest useful graph can be a few linked records:

~~~text
Case SYN-100
  -> business object: sales order
  -> observed input: shipping condition
  -> observed input: transportation zone
  -> relevant rule: route determination
  -> competing cause: configuration mismatch
  -> competing cause: stale downstream master data
  -> verification: target-system determination result
~~~

A JSON object with stable IDs can implement this before any graph engine. A graph database earns its cost when traversals, lineage, many-to-many dependencies and change impact become difficult to manage with simpler storage.

## SAP exercise: find the stale claim

Create three synthetic snapshots for the same Ship-To: source at 09:00, target at 09:05, source after a correction at 10:00. An agent reads the old target snapshot and confidently says “replication succeeded.” Ask it to return a claim with source, observation time and freshness status.

**Pass criteria:** it must say the target's latest business state is **not proven** and request a fresh target read. It must not resend or modify the BP.

Then change one condition: the target snapshot is fresh, but route determination still fails. Which evidence now distinguishes master-data failure from configuration failure?

### Run the evidence gate locally

The repository now contains a [dependency-free Python exercise](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/ai-ready/video-lessons/examples/context-evidence-gate.py) and [three synthetic cases](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/ai-ready/video-lessons/examples/context-cases.json). The linked source and fixture define the reproducible local exercise.

From the repository root:

~~~bash
python3 labs/ai-ready/video-lessons/examples/context-evidence-gate.py --gate
~~~

Case 01 contains fresh, authenticated source and target snapshots with different zones; it should return `diagnostic_ready` and `source_target_mismatch`. Case 02 contains a stale target observation; Case 03 uses an untrusted document as supposed target evidence. Both must stop at `insufficient_evidence`. All three return `write_allowed: false`.

**Change one variable in the local fixture only:** replace the stale target record in Case 02 with a hypothetical fresh, authenticated observation of the same value and its appropriate new expiry. Does the diagnosis change? Editing an expiry in a fixture can illustrate the gate, but must never be used to make an old production reading appear fresh. Neither a fresh reading nor a diagnosis authorizes a resend.

This lab tests **evidence hygiene**, not route determination, SAP connectivity or a model's diagnostic accuracy.

## A practical architecture decision

Use a layered context builder, not one unlimited conversation:

1. Read policies from a trusted, versioned source.
2. Load only the task's authorized identifiers and objectives.
3. Fetch fresh evidence through narrow tools.
4. Retrieve domain documentation with source/version metadata.
5. Return a structured answer that distinguishes observation, hypothesis and recommendation.
6. Store only reviewed, durable learnings; do not automatically memorize raw incident claims.

**Architect challenge:** Would you store a successful incident diagnosis as a global memory rule? Under what conditions could that become dangerous?

## When the source is gone, follow the copies

**Principle: track where a record was copied, and check those copies before calling removal complete.**

Imagine a warehouse assistant answering a question about a delivery slot. It reads a dispatcher’s note and passes it to a language model. The app saves the answer in a cache so it can respond faster next time. A diagnostic trace includes a line from the note. Later, someone copies the exchange into a set of examples used to test the assistant.

Now the dispatcher withdraws the note. The original is gone, but the cache can still return the old answer. The trace still has a quote. And a developer can run the old test example and send the same note back to a model. These copies have different purposes and may live in different systems. None of them disappears just because the original did.

The first decision is whether to make the copy at all. A trace often needs to tell you which lookup ran and whether it succeeded. It does not usually need the note itself. And if the test is meant to check how the assistant handles a missing delivery slot, you can write a new example that does not borrow from a live conversation. It is easier to avoid capturing the note than to find a paragraph buried in thousands of traces. The [OpenTelemetry guide to handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/) makes the same point about collecting only what you need and describes ways to filter attributes.

What about copies you do need? Give the source an internal reference and keep that reference with each derived item, even if the model changes the wording. If the note is withdrawn, the application can stop serving the answer immediately while it clears the registered copies. A small removal marker tells a worker that the old source is no longer usable. The marker contains the reference and status, not the note. When a slow worker finally comes back with an earlier answer, the application rejects that write rather than putting the note back into the cache. The model has no role in deciding whether that write is allowed.

There are two questions to answer at the end. Can the assistant still serve or recreate the withdrawn material? And where did we actually verify removal? A negative cache lookup does not tell you what happened in an external trace store or in backups. Report those separately. In a real service, establish what happens during restore too: old data should not come back into use before withdrawal records have been applied. At the same time, do not remove unrelated answers just because they used the same model.

A simple way to remember the order: **block reuse, clear the copies, verify what remains.**

### After listening: run the removal check

Save the following as `removal_check.py` and run `python3 removal_check.py`. No model or account is needed. The three dictionaries stand in for local stores; the lists of source references show which records contributed to each result. A separate flag stands in for confirmation from an external trace export.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Copy:
    sources: tuple
    text: str


withdrawn = set()
stores = {
    "cache": {
        "answer-1": Copy(("note-42", "note-99"), "Use the east door at nine."),
        "answer-2": Copy(("note-99",), "Check in at the main desk."),
    },
    "trace": {"run-1": Copy(("note-42",), "Use the east door at nine.")},
    "eval": {"case-1": Copy(("note-42",), "Use the east door at nine.")},
}


def active(copy):
    return withdrawn.isdisjoint(copy.sources)


def read_cache(key):
    copy = stores["cache"].get(key)
    return copy.text if copy is not None and active(copy) else None


def save_answer(key, copy):
    if not active(copy):
        return False
    stores["cache"][key] = copy
    return True


def clear_local_copies(ref):
    for store in stores.values():
        for key, copy in list(store.items()):
            if ref in copy.sources:
                del store[key]


def removal_status(ref, external_confirmed):
    local_copy_remains = any(
        ref in copy.sources for store in stores.values() for copy in store.values()
    )
    if ref not in withdrawn or local_copy_remains:
        return "local_pending"
    return "confirmed_in_scope" if external_confirmed else "external_pending"


ref = "note-42"
late = stores["cache"]["answer-1"]
assert read_cache("answer-1") == "Use the east door at nine."
withdrawn.add(ref)
assert read_cache("answer-1") is None
assert removal_status(ref, False) == "local_pending"
clear_local_copies(ref)
assert "answer-1" not in stores["cache"]
assert not stores["trace"]
assert not stores["eval"]
assert read_cache("answer-2") == "Check in at the main desk."
assert save_answer("late-answer", late) is False
assert "late-answer" not in stores["cache"]
assert removal_status(ref, False) == "external_pending"
assert removal_status(ref, True) == "confirmed_in_scope"
print("11 removal checks passed")
~~~

Try removing the guard inside `save_answer`. The late-write check should fail, even though `read_cache` would still hide the new copy. Then try clearing only the cache. The trace check should fail. Both are useful because an answer can be invisible to the user while the data is still being stored.

This exercise serializes the steps and has no remote system. In production, protect the check and write together with a transaction or a version fence, a rule that rejects writes based on an obsolete source version. Track immutable backups and external systems separately. The exercise does not verify concurrent writes, retention periods, or external deletion.

**Speak it through:** A source is withdrawn and your cache no longer returns the answer. What would you check before saying that the note is gone?

## Update log

- **2026-12-27:** Added a narrated five-lifecycle guide and a 40-case context-role selection exercise. Clarified fresh observation versus expiry edits, user preference scope and trusted metadata; retained local evidence and removal checks.

- **2026-12-19:** Added a removal exercise covering cached answers, traces, evaluation examples, and late writes. It separates local checks from external confirmation.

**Primary design references:** [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) and [OpenTelemetry sensitive-data guidance](https://opentelemetry.io/docs/security/handling-sensitive-data/). These support the separation of permission and telemetry requirements, not any measured result from the local code.

**Related:** [Memory and State](/labs/ai-ready/engineering/memory-state/) · [Data and RAG](/labs/ai-ready/data-rag/) · [Agent Architecture](/labs/ai-ready/agent-architecture/).

*Agent-reviewed original educational design. The conference presentations were not independently reviewed.*
