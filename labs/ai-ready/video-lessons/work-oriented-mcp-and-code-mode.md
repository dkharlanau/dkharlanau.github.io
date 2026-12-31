---
layout: course-lesson
title: "Stop Exposing Every API Method as an Agent Tool"
description: "Practical AI Engineer lesson on MCP design, code mode, tool composition, sandboxes. Source-based insights, SAP decisions and an exercise."
permalink: /labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review task-oriented interfaces, sandbox isolation and deterministic composition; SAP interfaces are hypothetical. Original recordings and external product references were not independently rechecked; no live SAP or vendor experiment claimed. The added preview section received a spoken-flow editorial review, was checked against Kubernetes documentation, and tested locally with in-memory writer and sender stand-ins. The added pagination section was agent-reviewed for spoken flow, checked against official OData and GitHub interface documentation, and tested with local bounded-page fixtures; no live service was used. The opening and response-boundary exercise were reviewed against the MCP 2026-07-28 tools and architecture documentation; the fixture uses local normalized result records, not an actual MCP SDK or deployment."
search_intent: "design task oriented MCP tools and code mode for enterprise agents"
last_modified_at: 2026-12-30
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-security, integration-ownership]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--work-oriented-mcp-and-code-mode.json"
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
# Stop Exposing Every API Method as an Agent Tool

**Principle: expose a business operation with a clear contract, not every method that happens to exist behind it.** Give the agent a reliable way to ask whether a task has succeeded, and let the application establish what the answer means.

First, let us separate the components. An application programming interface, or API, is an agreement between software components about what they can ask for and how the other component responds. A large language model, or LLM, can interpret a question and propose a call. The agent application decides which tools are available, checks the proposed call and receives the result. It is not the model itself that reads the warehouse database.

The Model Context Protocol, or MCP, provides a common way for an application to discover and call tools exposed by another program. In MCP terminology, the agent application is the host. Inside it, a client handles communication with a particular server. The server exposes tool definitions and routes calls to their implementation. A business service behind it might use several APIs to answer one question. Those boundaries matter: MCP provides the connection, not permission to inspect every business record.

A tool definition can describe the expected inputs and, where the server provides one, a schema for its structured output. A schema describes what a value should look like. It does not tell us whether that value is true. We also need to decide what the result actually means. The service should do the comparison, return evidence and report what it could not confirm.

There is another approach called code mode. Instead of presenting every low-level operation as a separate choice for the model, the application allows it to propose a small program. A runner executes the program under defined restrictions, such as access to particular data, approved tools, and a time limit. A sandbox is the restricted execution environment, not a guarantee that any program it runs is safe. Code mode is an application design pattern; it is not a requirement of MCP.

It is useful to keep these alternatives in mind before selecting the technology. The same business function could be called from a dashboard without a model, wrapped as an MCP tool, or used by an approved program inside a sandbox. The question is how much freedom the task actually needs.

<figure>
  <img src="/assets/img/articles/mcp-business-result-boundary.svg" alt="A host checks the request and calls the MCP client. The client communicates with a server adapter; the business service reads source, monitor and warehouse. On the return path the host distinguishes communication, tool execution and business evidence before presenting a result to the person and model." width="440" height="660" loading="lazy" decoding="async">
  <figcaption>The protocol connects the components. The business service owns the evidence, and the host checks the returned contract.</figcaption>
</figure>

## The address that reached the monitor, not the warehouse

A customer changes the number in their shipping address from forty-two to twenty-four. Their online account shows the new value. The integration monitor says the correction was accepted. But the warehouse still uses forty-two.

The support analyst asks whether this particular correction reached the warehouse.

Let's give the model our collection of raw endpoints. It finds an accepted message in the integration monitor and explains that the address update succeeded.

We know that the monitor accepted a message. We don't yet have evidence that the warehouse applied the address, or that the message we found refers to the particular correction. The person preparing a parcel still sees the old number.

A useful operation for this question would read the original correction, the corresponding message observation and the receiving delivery record. It would establish whether those observations relate to the same business object and relevant change. It would show the disagreement or explain which observation couldn't be obtained.

If another support analyst asks the same question tomorrow, I don't want them to depend on the model discovering the same sequence of three reads again. We can design an operation that directly supports the investigation.

## Follow one request through the system

Let's sketch the contract for that operation before we discuss any protocol.

We need an identified delivery and correction. We need to check whether the caller can see the relevant data. The service should read the source, integration and destination records and return the observations that matter to the question, with references and times.

Those observations might reveal three different situations. We could find an original change and the receiving record showing the new value. Or the receiving record might still contain the old value. Or the destination lookup might fail, leaving the result unknown. A meaningful result should preserve that difference instead of returning a generic status saying success whenever the service responds.

There is also a detail worth discussing with a developer. If the receiving record currently has address twenty-four, does that establish which change put it there?

Maybe another authorized update set the same number. Matching values are evidence about the observed state, but not necessarily about the origin of that state. If the warehouse provides an applied change reference, check it against the requested correction. If it doesn't, we can report a current matching address and explain that the origin of that match has not been confirmed.

Now put the operation inside an agent application. The support analyst confirms the delivery and asks for an investigation. The large language model can help interpret that question and propose the appropriate tool. The application validates the request. The service performs the reads and the comparison. The actual observed result comes back to the application, where it can be shown to the analyst and provided to the model for an explanation.

The same function could also be called by a button on a support dashboard, without any language model at all.

If several compatible applications need the same operation, we can expose it through an MCP server. The host uses its client to obtain the available tool definitions and then to invoke the chosen tool. The server's address-check adapter calls the business service. The service implements the actual investigation and enforces record access. We can test it without starting an MCP server.

A tool description helps a caller understand what the tool does, what information to provide and what kind of result to expect. It is not an access credential. Two employees might discover the same address-check tool, but one could be authorized to inspect a warehouse record while the other isn't.

The software establishing the user's identity and the service handling the request must make that difference meaningful. Don't accept an identity or an unrestricted scope simply because a language model includes it in the tool request.

Also, our address-check tool doesn't need to expose an update operation. If the destination differs, the result can explain the disagreement and direct the case to its appropriate owner. Changing the warehouse record is a separate decision.

Where should I begin implementation? I would write the business function first, with small read adapters that have the same expected output shape. Test a matching delivery and change reference, a mismatched reference, a successful integration event with an old destination value, and a failed destination lookup. Inspect the evidence and resulting status for each case.

If we later add the MCP adapter, the same tests should still apply. The protocol provides a way to call the function, but it doesn't change the meaning of the result or the responsibility of the service.

### Three meanings of a successful response

A useful distinction becomes visible when the host receives the tool response. First ask whether communication worked. A time-out is not a normal business answer. The protocol can also reject the request, for example when the named tool does not exist.

Second, examine whether the tool could complete its own work. An MCP call may return an execution error inside a response. The July twenty twenty-six protocol revision also allows a server to indicate that it needs additional input. A completed response and an input request are different outcomes. A host must not pretend that the requested investigation finished simply because it received a message from a server.

Only then should we read the business result. The address-check service may have finished correctly and returned that the destination is unverified. That is a legitimate outcome, not a transport error. The warehouse lookup was unavailable, and the service has explained which evidence it could not obtain.

Think of the difference between a parcel arriving, its contents being usable, and those contents answering our question. The first two qualities are necessary for the third, but they do not establish it.

For the address investigation, I would use a result containing the requested delivery and change references, the source and warehouse observations, and a precise status. If the server reports that the address is confirmed but the receiving change reference is different, we cannot show a confirmation. Even a perfectly shaped response can refer to the wrong delivery. A typed result is easier for the host to inspect than a paragraph it must ask the model to interpret.

The client and service should maintain this contract together. The server returns the agreed meaning; the host checks the result shape and compares its identity to the question it sent. If a reply is inconsistent, show that the investigation could not be verified instead of passing an optimistic summary to the model. The local exercise checks these distinctions without making an actual MCP call.

## A search result is not a complete search

There is a useful test of a task-oriented tool: can it tell me the difference between finding nothing and not finishing the search?

Return to the delivery with the corrected address. A planner wants to know whether any open packaging exception prevents the warehouse from using that address. The exception service returns the first twenty records and a reference to the next page. Those first twenty records contain no blocking exception. If the model receives only that page, it may confidently conclude that the delivery has no blocker. The missing record could be on page two. The tool did exactly what its interface promised, but the caller asked a question the response could not settle.

The decision here is asymmetric. One verified open exception for the delivery is enough to say that at least one exists. You don't need to count the remaining exceptions to establish its existence. For the opposite answer, you need to cover the relevant search. A list that stops because of a timeout, a call budget or a permission problem cannot support the same claim as a list that ends normally.

I prefer to put this rule in the business service. The model asks for a check of the confirmed delivery. The service sends a narrowly scoped query to the exception system, follows the continuation returned by that system, and validates what each response represents. If it finds a blocker, it can return that record with its observation reference. If it reaches the agreed end without finding one, it can report the result for that search. If it has to stop early, it returns an incomplete check and the reason.

A continuation is a reference for the next part of a query. Some services return a token; others provide a complete next-page link. Let the adapter interpret that reference using the documented API contract. Do not let the model construct a new URL or change the delivery halfway through a search. Bind every continuation to the authorized caller and the original query. Check the destination before following a link, and do not attach credentials to an unexpected host.

But there is a second problem. What happens if the exception list changes between pages? A new exception might be inserted into a part of the list that you have already read. Even reaching the last page would not prove that the combined records describe one consistent state. Check whether the source offers a snapshot, a stable revision, or a direct authoritative existence operation. Some services do not provide that guarantee. In that case, explain the limitation rather than adding a made-up snapshot identifier to the response.

If the source has a supported read that directly answers whether a blocker exists, it may be better than a long paginated search. For a general investigation, pagination may still be necessary. Keep the page traversal inside the approved adapter, set a budget and detect repeated continuation references. The tool should retain the references and scope needed to explain its decision. It doesn't need to pass every page to the language model.

Notice what we are not saying. No packaging exception in the authorized query does not mean the delivery is ready. There may be a credit hold, a missing allocation or a separate warehouse rule. Each check owns one part of the decision.

That is a useful distinction when designing an agent tool: finding one witness and proving coverage are different jobs. Ask the service which job it has actually completed before asking the model to explain the answer.

## Know when a fixed tool is too narrow

There is another class of work where an operation as specific as this one won't solve everything.

Suppose the analyst receives two approved exports. One uses delivery numbers. The other uses carrier shipment numbers. We know that one shipment can contain several deliveries, but we haven't yet established exactly how to relate the records.

We need to explore the structure before we can design a reliable comparison. The analyst could start with a small query joining the records, inspect how many matches each delivery gets and check ambiguous cases.

A model might help propose those calculations. For example, if the first query returns two matches for a single delivery, the next useful step could be to examine which keys are identical and where the two rows differ. There is a possibility that the join is wrong rather than the source data being duplicated.

This is where an agent with bounded access to code execution can help. In a code-mode design, the model proposes a small statement or program, and a runner executes it in an appropriately restricted environment. The analyst can inspect the intermediate evidence before choosing the next step.

We can give the runner read access to isolated copies of the two approved files and a dedicated output folder. It doesn't need access to unrelated documents, production credentials or unrestricted network operations just because it can execute code.

Keep the useful queries and tests produced during that investigation. Once the matching rule is understood and the steps become repetitive, consider saving the validated query as a reusable tool. The exploratory capability has helped us discover a predictable operation, which we can now implement with a narrower interface.

I would make the choice between these two approaches based on the job, not the number of API methods that happen to exist. Our address investigation has known required reads. A task-oriented service can give callers the evidence in a consistent form. The export comparison has an unresolved relationship that affects the next query, so a bounded exploratory process may be appropriate until the rule is understood.

The practice exercise for this episode focuses on the distinction. It doesn't establish that a real MCP deployment or execution environment enforces its permissions; those controls need to be verified in the actual implementation.

Before expanding an agent's tool catalog, select one question that regularly comes from the business. Can you express the operation it needs with a precise, reusable contract? What information should the caller receive so that a person can inspect the result? You may find that a single well-designed tool makes the application easier to use and easier to test than a large catalog of raw methods.

Next we'll look at how to preserve the purpose of a product when an agent helps us change its implementation.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An agent needs to verify an address change, then a different team asks it to compare two large files. Explain which task belongs in one read-only tool and where isolated code might be worth it.

<details>
<summary>What to listen for in your answer</summary>
<p>The address check has known steps: read the source, message and destination, and report an unverified destination when needed. File exploration may benefit from small programs in an isolated workspace with approved access. Neither job grants permission to change the address.</p>
</details>

**Tool design problem.** Raw methods let a model choose too much: which records to fetch, which fields to combine, and which credentials to use. For a repeated business task, first give it one narrow read-only tool that returns evidence an owner can check.

Abhi Arya (Reducto) describes a redesign in [Why We Deleted Our MCP Server and Rebuilt It](https://aietalks.com/talks/why-we-deleted-our-mcp-server-and-rebuilt-it). Mikyo King (Arize AI) looks at isolated execution in [Stop Giving Your Agent Tools. Give It a Sandbox](https://aietalks.com/talks/stop-giving-your-agent-tools-give-it-a-sandbox). One changes the tool interface; the other changes where and how work runs.

## Two engineering levers

| Lever | Solves | Doesn't solve |
| --- | --- | --- |
| **Task-oriented MCP** | The model sees domain workflows, state and validators rather than a raw endpoint catalog | Authorization, source truth and transaction semantics still belong to services |
| **Code mode + sandbox** | Dynamic tool discovery, sequential/parallel calls, filtering large outputs | Sandbox escape risk, secrets, resource budgets, unbounded external actions |
| **Plain direct API** | One stable operation with minimal orchestration | Complex multi-step business process without external coordination |
| **Deterministic workflow** | Known sequence, fixed validation and recovery | Adaptive exploration when next evidence is uncertain |

Reducto's redesign used fewer, more meaningful tools and a **state snapshot** tool so agents could inspect the pipeline rather than guess its current state. Code mode, in Arize's account, can cut token-heavy tool catalogs, but requires real isolation, permission controls and careful failure handling. Reported token/cost savings from one benchmark are not portable guarantees.

## SAP tool design: expose the job, not the transaction dump

Instead of twenty raw technical methods, consider these **conceptual** read-only tools:

~~~text
get_customer_consistency_snapshot(customer_ref)
  -> source and target values, observation times, missing evidence

explain_replication_status(business_object_ref)
  -> message IDs, processing states, owner, safe next checks

validate_order_readiness(order_ref)
  -> required inputs, documented gaps, no write operation
~~~

These are **design names, not released SAP APIs or transactions**. The real implementation may call approved OData APIs, integration-monitoring services or existing internal adapters. Its business contract must not imply that a successful message proves an updated customer record.

For the address check, name the source record, destination record and the time each was read. Return a different status when the destination is unavailable. Try a case in which the message was accepted but the warehouse record cannot be read. The result should say that the destination is unverified, not that the address arrived. This check is useful even without a model.

## When code mode is appropriate

Use an isolated code environment when the agent must transform large synthetic files, combine several read tools, extract field-level differences, or run deterministic validations. Keep the high-risk endpoints outside the agent's unrestricted code environment.

For example, a sandbox can compare two synthetic CSV exports and return only mismatched rows and counts. The agent need not read thousands of unchanged customers into its prompt.

A programming shell with broad credentials, filesystem access and unrestricted network egress is **not** safe merely because it is called a sandbox. Set file scopes, allowlisted destinations, time/memory budgets, separate identities, and full tool traces.

## 50-minute exercise: redesign a tool catalog

Start with the **15-minute Python exercise** below. It compares a bad completion rule, “the monitor accepted it,” with a read-only tool contract that reports what the warehouse can actually confirm.

~~~text
Support question → application → LLM proposes check(delivery)
Application / MCP client → MCP server → address check
Address check → order / monitor / warehouse
Address check → application → status and evidence shown
~~~

Save the code as `address_check.py` and run `python3 address_check.py`. All records live in memory. An observation is a tuple: delivery reference, change reference and current number or monitor status. The local test uses a fixed access decision so you can see where validation belongs. It is not a login or a production access check.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    source: tuple
    message: tuple
    warehouse: tuple | None


def address_check(delivery, allowed_deliveries, load_snapshot):
    if delivery not in allowed_deliveries:
        return "denied", {}

    evidence = load_snapshot(delivery)
    src, msg, wh = evidence.source, evidence.message, evidence.warehouse
    visible = {
        "source_change": src[1] if src[0] == delivery else None,
        "message": msg[2] if msg[:2] == src[:2] == (delivery, src[1])
        else "unverified",
        "warehouse_change": None,
    }

    if src[0] != delivery or wh is None or wh[0] != delivery:
        return "unverified", visible

    visible["warehouse_change"] = wh[1]
    visible["warehouse_number"] = wh[2]
    if wh[2] != src[2]:
        return "different", visible
    if wh[1] != src[1]:
        return "value_only", visible
    return "confirmed", visible


source = ("D204", "C8", 24)
accepted = ("D204", "C8", "accepted")
old = ("D204", "C7", 42)
new = ("D204", "C8", 24)
cases = [
    (Snapshot(source, accepted, new), "confirmed"),
    (Snapshot(source, accepted, old), "different"),
    (Snapshot(source, accepted, None), "unverified"),
    (Snapshot(source, accepted, ("D205", "C8", 24)), "unverified"),
    (Snapshot(source, accepted, ("D204", "C7", 24)), "value_only"),
    (Snapshot(source, ("D204", "C7", "accepted"), old), "different"),
    (Snapshot(("D205", "C8", 24), accepted, new), "unverified"),
]

for example, expected in cases:
    decision, facts = address_check("D204", {"D204"}, lambda _: example)
    assert decision == expected, (example, decision, expected)
    if example.message[:2] != example.source[:2]:
        assert facts["message"] == "unverified"


def unexpected_read(_):
    raise AssertionError("Denied callers must not trigger reads")


assert address_check("D204", set(), unexpected_read) == ("denied", {})

# A monitor-only rule gives the same answer for four different states.
wrong_rule = lambda case: "confirmed" if case.message[2] == "accepted" else None
assert sum(wrong_rule(case) != expected for case, expected in cases) == 6
print("8 checks passed; the monitor-only rule missed 6 of 7 cases.")
~~~

The warehouse is authoritative for the address it will use. In this lab, the monitor is useful evidence for diagnosis, not a gate on a confirmed warehouse read. Matching addresses with different change references return `value_only`. A failed lookup returns `unverified`, not `different`. Try changing the timeout case to return `confirmed` and rerun the checks. The expected outcome is an assertion failure, even though the message was accepted.

Use the rest of the exercise to move from the local function to a real interface design:

1. **Define the result.** Record the source, destination, change reference and observation time. Agree which version marker proves application and how old a warehouse read can be before it must be reported as unverified. The in-memory exercise omits timing; don't assume it has solved that problem.
2. **Try the adapter.** If another client needs the check, wrap it with an official MCP SDK. Give the tool one required argument, the delivery reference. Do not accept the user's identity as a model-supplied argument. Use [MCP Inspector](https://github.com/modelcontextprotocol/inspector) to inspect the schema and call the tool directly. [MCP Architecture](https://modelcontextprotocol.io/docs/learn/architecture) explains the host, client and server roles. The [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) describes discovery, calls and structured results.
3. **Compare the designs.** Sketch the original catalog: read order, read warehouse, read message, read trace, resend and edit. Keep resend and edit off both test surfaces. Compare the four-read catalog with the one read-only check on the same cases. If you later run the two with a model, record evidence completeness, incorrect confirmations, tool calls and token use separately. This exercise measures the checker and the monitor-only rule. It does not measure model accuracy or the latency of an MCP transport.

**Architect question:** When should a tool return a structured state snapshot rather than let the LLM query all underlying APIs individually?

**Takeaway:** Give the agent an operation it can name, evidence it can inspect, and no permission beyond the job.

Related: [Tools and MCP](/labs/ai-ready/tools-mcp/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/) · [Reducto transcript](https://aietalks.com/talks/why-we-deleted-our-mcp-server-and-rebuilt-it).

**Source boundary:** Tool redesign and sandbox benefits are speaker-reported. SAP tools and interface names above are synthetic architecture sketches.

*Agent-reviewed educational interpretation; all SAP scenarios are synthetic. Speaker reports are not independent findings.*

## A preview must not send anything

**A preview should calculate what would happen without making it happen.** That sounds obvious until a tool calls several systems and only one of them can undo its work.

A warehouse planner asks an assistant, “What would happen if we moved this pickup from Tuesday to Thursday?” The transport service can check the route and prepare a revised pickup. The warehouse system would save the new date and a carrier would receive a notification. It is tempting to run the whole operation inside a database transaction and then undo it. That can put Tuesday back in the database. It cannot take a message back from the carrier. The database and the carrier are two different places where the change can escape.

The language model can turn the planner's sentence into a proposal: this pickup, this requested date. The application then reads the pickup and calculates a plan using the same rules the real operation would use. The preview returns the old date, the new date and the intended notification, but it never calls either the writer or the sender. If the actual feasibility check needs a system that has no documented read-only or dry-run operation, say what remains unverified. It is better to show a partial plan than to run a real change to make the preview look complete.

A preview is also a statement about the data you read, not a reservation of that state. A dispatcher might change the pickup while the planner is reading the preview. The separate apply operation must still check permissions and the current record before it commits. For the first version of an agent, I would expose only the preview. If another workflow needs to apply changes, give it a separate operation outside this tool and test that boundary directly.

### After listening: test both places a change can escape

In this practice case, two Python lists represent a warehouse writer and a carrier sender. Call the preview directly with Python 3, without an LLM or an MCP server. Both lists must stay empty, even when the preview says a notification is planned. The apply stand-in then writes to both lists so you know that the test would notice either effect. It has no real credentials, network, or permission checks and is not an implementation of production apply.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Plan:
    pickup: str
    before: str
    after: str
    carrier_notice: bool


def preview(pickup, requested, read):
    before = read(pickup)
    if before is None or requested not in {"Tuesday", "Thursday"}:
        return None
    return Plan(pickup, before, requested, before != requested)


def apply_locally(plan, save, send):
    if plan is not None and plan.before != plan.after:
        save((plan.pickup, plan.after))
        if plan.carrier_notice:
            send((plan.pickup, plan.after))


read_pickup = {"P20": "Tuesday"}.get
saved, sent = [], []
plan = preview("P20", "Thursday", read_pickup)
assert plan == Plan("P20", "Tuesday", "Thursday", True)
assert preview("P20", "Tuesday", read_pickup).carrier_notice is False
assert preview("P99", "Thursday", read_pickup) is None
assert preview("P20", "Friday", read_pickup) is None
assert saved == []
assert sent == []

apply_locally(plan, saved.append, sent.append)
assert saved == [("P20", "Thursday")]
assert sent == [("P20", "Thursday")]
print("Eight checks passed: the plan is visible before either effect.")
~~~

Try adding `sent.append(("P20", "Thursday"))` just after the first preview. The proposed plan is still correct, but the empty-sender check fails. Replace it with `saved.append(("P20", "Thursday"))` and check that the writer test fails instead. If you later wrap the preview in MCP, use MCP Inspector to check the returned plan, but keep the writer and sender checks in automated tests. The tool's response alone cannot prove it did not send anything.

[Kubernetes dry-run](https://kubernetes.io/docs/reference/using-api/api-concepts/#dry-run) is a useful API design example: it validates a request without persisting the change and refuses a dry-run request if an admission controller would cause side effects. Its exact permissions and guarantees belong to Kubernetes, not to a warehouse API. For your own tool, ask: *What can this preview calculate, and what can it touch?* The first list should be useful. The second should not include the writer or the sender.

## After listening: distinguish a witness from a complete search

A read-only tool checks whether a delivery has an open packaging exception. In the following local model, each page has already been verified by an adapter to contain blocker references belonging to the same authorized query. The source supports a stable view called `v7`; this is a practice assumption, not a feature promised by OData or MCP. The adapter distinguishes an explicitly valid final page from an incomplete or malformed response. Its opaque page references are local dictionary keys. No network, model, live warehouse or authentication service is involved.

Save this as `page_check.py`. A positive result includes the first observed blocker; a negative result includes the view that was covered. A page budget limits the number of reads, not their duration. A real adapter must also enforce a request deadline and check authorization at each read.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Page:
    delivery: str
    snapshot: str
    blockers: tuple[str, ...]
    continuation: str | None
    end: bool


def check(delivery, allowed, snapshot, read, limit=3):
    if delivery not in allowed:
        return "denied", None
    if not snapshot:
        return "incomplete", "no_consistent_view"
    cursor, seen = "start", set()
    for _ in range(limit):
        if cursor in seen:
            return "incomplete", "repeated_cursor"
        seen.add(cursor)
        try:
            page = read(cursor)
        except (TimeoutError, PermissionError, KeyError):
            return "incomplete", "read_failed"
        if (page.delivery, page.snapshot) != (delivery, snapshot):
            return "incomplete", "wrong_scope_or_view"
        if page.end != (page.continuation is None):
            return "incomplete", "invalid_page_contract"
        if page.blockers:
            return "found", page.blockers[0]
        if page.end:
            return "none_in_view", snapshot
        cursor = page.continuation
    return "incomplete", "page_budget"


first = Page("D204", "v7", (), "two", False)
blocker = Page("D204", "v7", ("B9",), None, True)
clear = Page("D204", "v7", (), None, True)
pages = {"start": first, "two": blocker}

assert check("D204", {"D204"}, "v7", pages.__getitem__) == ("found", "B9")
assert check("D204", {"D204"}, "v7", pages.__getitem__, 1) == (
    "incomplete", "page_budget")
pages["two"] = clear
assert check("D204", {"D204"}, "v7", pages.__getitem__) == (
    "none_in_view", "v7")
pages["two"] = Page("D204", "v8", (), None, True)
assert check("D204", {"D204"}, "v7", pages.__getitem__) == (
    "incomplete", "wrong_scope_or_view")
pages["two"] = Page("D204", "v7", (), "two", False)
assert check("D204", {"D204"}, "v7", pages.__getitem__) == (
    "incomplete", "repeated_cursor")
assert check("D204", set(), "v7", pages.__getitem__) == ("denied", None)
print("Six checks passed")
~~~

Run `python3 page_check.py`. Change the second page from a blocker to a completed empty page, then to a page which belongs to a different view. The outcome must change in each case. Returning `none_in_view` as soon as the first page has no rows would fail the first case. Returning it at the page budget would fail the second. In production, a complete authorized query still cannot establish absence outside that query. If the business needs to rule out exceptions that the caller cannot inspect, use an authorized service with an appropriate existence contract or return an unresolved result.

For API mechanics, [Microsoft's OData server-driven paging documentation](https://learn.microsoft.com/en-us/odata/webapi-8/fundamentals/server-driven-paging) explains following the opaque next link. [GitHub's REST pagination documentation](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) gives another example using the response Link header. These are documented interface examples, not evidence that a particular SAP API offers a stable snapshot. The no-result rule in [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/) explains the wider evidence contract. This exercise tests the continuation boundary itself.


### Verify the tool result before asking the model to explain it

A host may use an SDK to handle protocol details. The [MCP 2026-07-28 tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) distinguishes protocol errors, tool execution errors and input-required results. It also defines structured results and optional output schemas. The earlier [2025-11-25 specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) is still relevant to deployments using that revision. Check the version actually supported by your application and server rather than assuming identical wire formats. The [architecture overview for 2026-07-28](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) describes the host, client and server.

The following fixture models an application adapter that has already normalized the outcome of its SDK call. It is not an MCP protocol parser. For a successful, completed read it expects a structured record with the requested delivery and change, plus the verified adapter's observation. The result shape alone cannot authenticate a server or establish the warehouse's real state.

Save as `result_boundary.py` and run it using Python 3.

~~~python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Reply:
    outcome: str       # normalized by the host's SDK adapter
    is_error: bool
    data: dict | None


def interpret(delivery, change, reply):
    if reply.outcome == "input_required":
        return "await_input"
    if reply.outcome != "complete":
        return "no_usable_reply"
    if reply.is_error:
        return "tool_error"
    d = reply.data
    if not isinstance(d, dict):
        return "invalid_result"
    if (d.get("delivery"), d.get("change")) != (delivery, change):
        return "wrong_request"
    status = d.get("status")
    source = d.get("source_number")
    wh, wh_change = d.get("warehouse_number"), d.get("warehouse_change")
    if type(source) is not int:
        return "invalid_result"
    if status == "unverified":
        return "destination_unverified" if wh is None and wh_change is None else "invalid_result"
    if type(wh) is not int or not isinstance(wh_change, str) or not wh_change:
        return "invalid_result"
    expected = "different" if wh != source else (
        "confirmed" if wh_change == change else "value_only"
    )
    return status if status == expected else "inconsistent_result"


fields = {
    "delivery": "D204", "change": "C8", "source_number": 24,
    "warehouse_number": 24, "warehouse_change": "C8",
    "status": "confirmed",
}
ok = Reply("complete", False, fields)

def data(**changes):
    return replace(ok, data={**fields, **changes})


def check(reply):
    return interpret("D204", "C8", reply)


assert check(ok) == "confirmed"
assert check(replace(ok, outcome="input_required")) == "await_input"
assert check(replace(ok, outcome="protocol_error")) == "no_usable_reply"
assert check(replace(ok, outcome="time_out")) == "no_usable_reply"
assert check(replace(ok, is_error=True)) == "tool_error"
assert check(replace(ok, data=None)) == "invalid_result"
assert check(data(delivery="D205")) == "wrong_request"
assert check(data(change="C7")) == "wrong_request"
assert check(data(warehouse_number=42, status="different")) == "different"
assert check(data(warehouse_change="C7", status="value_only")) == "value_only"
assert check(data(warehouse_change="C7")) == "inconsistent_result"
assert check(data(warehouse_number=None, warehouse_change=None,
                  status="unverified")) == "destination_unverified"
assert check(data(warehouse_number=None, warehouse_change=None)) == "invalid_result"
assert check(data(source_number=True)) == "invalid_result"
print("Fourteen result-boundary checks passed")
~~~

Try removing the check for the execution error, the comparison with the request, or the conditional check of the reported status. Each change should allow a misleading answer in at least one case. The exercise tests application-level interpretation of an already received reply. It does not demonstrate authorization, real SDK validation, a fresh observation or the correctness of the upstream service. In a real implementation, reject malformed results at the client boundary, carry observation identifiers and timestamps, and use a trusted adapter and service for the actual evidence.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Introduced the API, host, MCP client, server, tool schema, runner and sandbox before the case. Added a response-boundary exercise for communication, tool and business outcomes, with the dated MCP 2026-07-28 source. No real model or MCP deployment tested.</span></li>
  <li><time datetime="2026-12-29">2026-12-29</time><span>Explained why a verified witness and a complete search require different coverage. Added a bounded pagination exercise and documented the limits of consistent views.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a Python preview exercise that catches an unintended write or notification.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Followed one address check from the language model through MCP to the business service. Added an offline Python exercise on change references, unavailable evidence and access checks.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address verification tool, four test cases and a comparison with isolated code.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained when a normal tool interface is enough and when MCP can help. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
