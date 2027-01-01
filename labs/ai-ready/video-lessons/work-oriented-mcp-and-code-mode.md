---
layout: course-lesson
title: "Stop Exposing Every API Method as an Agent Tool"
description: "Design a read-only MCP tool for a corporate delivery case. Separate tool execution from business evidence and choose when to use bounded code mode."
permalink: /labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2027-01-01
evidence_review_mode: selective_or_heuristic
review_method: "Reviewed the protocol and application boundaries against the MCP tools and architecture documentation. Ran local Python fixtures for address evidence, preview, pagination and normalized replies. The SAP architecture is fictional and the fixtures use in-memory data."
search_intent: "design task oriented MCP tools and code mode for enterprise agents"
last_modified_at: 2027-01-01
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

**Give the agent a business question it can ask. Give the software a rule for deciding what the evidence proves.**

[Read the podcast script](#podcast-script) · [Try the Python exercise](#50-minute-exercise-redesign-a-tool-catalog)

## An accepted message and an old shipping address
{: #the-address-that-reached-the-monitor-not-the-warehouse}

A parcel is about to leave a distribution centre. Customer support changed its street number from 42 to 24 in the order system. The integration monitor shows that it accepted the message. The warehouse still shows 42. The analyst asks, “Can I tell the customer the label will use the new address?”

In this fictional company, an order system based on SAP sends delivery changes through an integration platform to a separate warehouse system. The warehouse record is the service's source for the address it currently holds. Whether a label was already printed is a separate question, with its own evidence. That distinction matters when someone is waiting for a yes or no.

An API gives one system a defined way to ask another for data or an action. If the agent can call several raw APIs, it can stop at the first useful-looking result. One run might find an accepted message. Another might read the right warehouse record and a message from a different correction. A human analyst already knows which records to compare. When the question repeats, I would put that comparison in a read-only service and give it one name, `check_delivery_address_change`. The model can recognise the request. The same rule should produce the decision each time.

## Follow one request through the system

The support analyst identifies the delivery and the specific correction. The model proposes the tool and those two references. The host is the application that runs the interaction. It checks the proposal and uses its MCP client to send the request to an MCP server. MCP stands for Model Context Protocol. It gives the applications a common way to list and call tools. The server's adapter passes the two references and trusted caller context to the business service.

<figure>
  <img src="/assets/img/articles/mcp-business-result-boundary.svg" alt="An analyst asks the host to check a delivery correction. The model proposes a call. The host's MCP client exchanges messages with the server adapter. A business service checks access, reads the order record, integration monitor and warehouse, and compares their evidence. The reply returns through the adapter and client for checks in the host." width="480" height="706" loading="lazy" decoding="async">
  <figcaption>The service decides what the observations support. The host checks the reply before the analyst or model sees a conclusion.</figcaption>
</figure>

The service first checks the real caller's access to that delivery and its data. Identity comes from trusted application or server context. The delivery reference is a lookup key. The service uses approved read adapters to gather three observations. It reads the requested source change, the monitor event about that change and the warehouse state. I would keep resending and editing outside this diagnostic tool. A dashboard button could call the same service directly. MCP earns its place when multiple compatible applications need a common interface.

A value can match for more than one reason. If the warehouse has 24 but its applied change reference is missing or points to another correction, the service can report the current match and leave the origin unverified. If the warehouse has 42, the analyst can report a current difference. The old value alone cannot tell us whether 24 was applied briefly and then replaced. For a confirmation I would require a trusted warehouse record with the requested applied reference, the expected value and an observation recent enough for the decision. The reply should carry the record references, observation times and any gap that matters.

### Three meanings of a successful response

First, did the host receive a usable protocol reply? A timeout leaves the result unknown. A protocol error, such as an unknown tool, gives the host a different technical failure to handle.

Second, what happened to the tool call? A tool result can report an execution error with `isError`. In the MCP revision dated July 28, 2026, the server can also return an input-required result. The host treats that as a pending step and handles it according to the supported protocol and application policy. Check the version used by both sides.

Third, what did the business service establish? A completed call can report that the warehouse lookup was unavailable. The host can validate the structured result against an output schema when the tool provides one. It should also compare the returned delivery and change references with the request and check that the claimed status agrees with the evidence. A well-formed reply can still describe the wrong delivery. The host gives the model only the result the checks support.

## When can a search rule out a blocker?
{: #a-search-result-is-not-a-complete-search}

The planner asks a related question. Does an open packaging exception block this delivery? The first page has no matching rows. One verified blocker on a later page is enough to answer yes. To answer no for a defined scope, the service needs a complete, sufficiently consistent view or a trusted source that can answer the existence question directly. A timeout or page limit leaves the search incomplete. A moving dataset can also hide a row between page reads. A last page tells us we reached the end of that traversal. The source contract tells us what that end covers.

Keep continuation handling in the approved adapter and within the original query and access scope. Reaching the end of a search the caller can see only supports an answer about that scope. Credit holds and other release conditions have their own checks.

## Know when a fixed tool is too narrow

If the analyst gets two approved exports and needs to discover how delivery numbers map to carrier shipment numbers, each result can change the next question. A first join may match a delivery twice. The analyst can inspect the keys and ask whether the join is too broad or whether several matches are valid. In code mode the model proposes a short program and an isolated runner executes it. Give the runner access to the approved copies and a place to write results. Set time and memory limits, and restrict network access and credentials. Code mode is an application design choice. When the team can state and test a stable matching rule, it has a candidate for a reusable operation.

I would review the address tool with one question. Which warehouse observation would let the analyst say the correction is in effect, and which observation would change that answer? A tool contract is ready to test when two people can answer that question the same way.

<h2 id="podcast-script">Podcast script</h2>

### One address, three answers

A parcel is about to leave a warehouse. The customer asked support to change the street number from forty-two to twenty-four. The order system shows twenty-four. The integration monitor says the change message was accepted. The warehouse still shows forty-two.

What can the support analyst safely tell the customer? I would start by asking a smaller question. What address does the warehouse hold for this delivery, and can we tie it to this exact correction? If someone already printed the label, I would check the label separately. The address on a record can change after it was printed.

This is a fictional company with an order system based on SAP, an integration platform and a separate warehouse system. The three systems can give accurate answers about different parts of the process. The trouble starts when we take an answer from one system and use it to make a claim about another.

That is my starting point for agent tools. Give the agent a business question it can ask, and give the software a rule for deciding what the answer proves. A list of API methods gives the model options. Somebody still has to decide which observations belong together and what conclusion those observations support.

### Where I would put the comparison

A support analyst could open the order, find the integration message and check the warehouse. A model can propose those same three reads. There is a cost to leaving the sequence open every time. One run might stop after seeing “accepted”. Another might compare the warehouse with a message from an older correction. A third may do exactly what the analyst would do. I want the result of this repeated check to depend on the evidence. I would give callers one read-only operation that uses the same rule each time.

It needs two references. Which delivery are we talking about? Which correction are we checking? The service starts by checking the caller’s access. The application supplies the caller’s identity through a trusted path. A delivery number identifies a record. It carries no permission to open that record.

Now the service can read the three systems and compare what they observed. Think about what it can say in three versions of the case. The warehouse shows forty-two. That is a difference at the time of the read. It tells us what the warehouse holds today. An earlier correction may still have been applied and later replaced.

Now the warehouse shows twenty-four, but we have no reference for the change it applied. The value matches. Another update might have set the same number. The service can report both facts in plain language. The address matches, and we could not confirm which correction put it there.

Finally, say the warehouse shows twenty-four and gives a trusted reference to the exact correction we asked about. If the read is recent enough for the analyst’s decision, the service can confirm the warehouse state for that correction. If the read times out, the service can tell us that the warehouse is unverified. The monitor still helps us understand where the message got to. It cannot fill in an observation the warehouse never returned.

### What MCP carries

How does this check become an agent tool? Start with the same business service you could put behind a dashboard button. If several applications need to call it in a common way, add an interface using the Model Context Protocol, or M C P.

Here is the path I have in mind. The analyst asks the question in a host application. The language model proposes the check and its two references. The host checks the proposal. Its M C P client communicates with a server, and the server’s tool adapter calls the business service. The service checks access and does the comparison. The reply comes back through the server and client. Now the host can decide what result it is safe to show and what the model may explain.

I find three questions useful on the way back. Did we receive a usable protocol reply? A lost response leaves the business outcome unknown. An unknown tool can produce a protocol error. Next, what happened to the tool call? A tool can report an execution error. The July twenty twenty-six revision of M C P also lets a server say that it needs more input. The host then has a pending step. It may ask the user for the missing detail if the application allows that. The host still has to wait for a completed result before it gives a business answer.

Finally, what did the check establish? The service can finish normally and tell us that the warehouse was unavailable. That is a meaningful business answer. The host should verify that the reply belongs to the delivery and correction it sent. It can also check that the evidence supports the reported status. A result can have all the right fields and still name a different delivery. A schema helps check the shape. The real claim depends on trusted observations.

What should the analyst see? I would show the conclusion next to the observation that supports it. “Warehouse shows forty-two, checked at ten past two” gives the analyst something to verify or hand to the warehouse team. If the operation returns only a paragraph, the host may have to ask the model to work out which observation is missing. A small structured reply gives the application enough information to show the gap directly. It also helps a colleague check the same result later, after another correction may have arrived.

### What would justify a clear answer?

The planner has one more question. Is there an open packaging exception for the delivery? The exception system returns its first page. It contains no blockers. Then the service follows the next-page reference and finds one.

One verified record is enough to show that a blocker exists within the scope of the check. A clear answer takes more work. We need to know which records the service searched and whether it finished. If it hit a call limit or lost access along the way, it can report an incomplete search. Even an ordinary final page can mislead us if records moved between pages. I would look for a source that can answer the question directly, or for a stable view that covers the whole query. If neither is available, say how far the search got.

There is a business consequence. The planner may be allowed to check packaging exceptions and still lack access to credit holds. A clear packaging check answers the packaging question. A release decision needs evidence from the owners of the other conditions as well.

The boundary is just as important when the planner asks about a possible change. Say they want to see the effect of moving a pickup from Tuesday to Thursday. A preview can show the proposed date and the planned carrier notice. It should have no route to save the date or send that notice. Rolling back a database change cannot bring back a message a carrier already received. If someone later applies the change, the application needs to check the current record and permissions again.

### When I would let the agent use code

Sometimes the next useful step depends on what you just found. Two approved exports arrive. One lists deliveries. The other lists carrier shipments. The analyst wants to learn how the records fit together. A first join returns two matches for one delivery. That could be a valid relationship. It could also mean the join used a key that was too broad. The next query should help tell those explanations apart.

Here I would try code mode. The model proposes a small program and a restricted runner executes it. Give the runner the two approved files, a place for its output, and limits on time and memory. Set network access and permissions outside the model. The analyst can inspect the results before deciding what to try next. Once the team can state and test a reliable match rule, it can put the validated check behind a regular interface.

Before you add another tool, take one recurring business question and ask what evidence would change your answer. In our case, a trusted warehouse observation with the right change reference moves the analyst from “the address matches” to “we confirmed this correction”. If changing one piece of evidence changes the answer, put that rule where you can test it.

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An agent needs to verify an address change, then a different team asks it to compare two large files. Explain which task belongs in one read-only tool and where isolated code might be worth it.

<details>
<summary>What to listen for in your answer</summary>
<p>The delivery check has a stable rule. It verifies the requested change against an authorized warehouse observation and reports missing evidence. An isolated runner can help when the next query depends on what two approved files reveal. Explain which permissions each task needs.</p>
</details>


| Warehouse observation for this delivery | Business result | What the analyst can say |
| --- | --- | --- |
| 24 and the applied reference is C8 | `confirmed` | The warehouse shows the corrected number for the requested change. |
| 24 and the applied reference is C7 or unavailable | `value_only` | The current number matches. The source of the match is unverified. |
| 42 with a usable warehouse read | `different` | The warehouse still shows a different number at the time of the read. |
| The warehouse read failed | `unverified` | We could not verify the warehouse address. |

## Two engineering levers

Choose the smallest interface that serves the job. A direct service call fits a dashboard with a fixed action. An MCP adapter makes that same action available to other compatible applications. An existing deterministic workflow can own the fixed sequence and recovery rules. Bounded code mode fits exploration when intermediate evidence changes the next step.

### Three tool sketches for SAP teams
{: #sap-tool-design-expose-the-job-not-the-transaction-dump}

- `get_customer_consistency_snapshot(customer_ref)` returns source and destination values, observation times and evidence gaps.
- `explain_replication_status(business_object_ref)` returns message references, processing states and the next safe check.
- `validate_order_readiness(order_ref)` reports required inputs and gaps.

These are fictional tool designs. The systems and permissions available in an SAP landscape depend on its configuration and supported interfaces.

### Code mode in practice
{: #when-code-mode-is-appropriate}

For a first experiment, give a runner two synthetic CSV exports, compare the counts and return only mismatches. Keep approved inputs, resource bounds and the execution trace visible to the analyst. Before turning the result into a stable tool, test duplicate keys and missing matches with known examples.

## 50-minute exercise: redesign a tool catalog

Start with the **15-minute Python exercise** below. It compares a bad completion rule, “the monitor accepted it,” with a read-only tool contract that reports what the warehouse can actually confirm.

Save the code as `address_check.py` and run `python3 address_check.py`. All records live in memory. An observation is a tuple with a delivery reference, change reference and a street number or monitor status. A warehouse observation can have a street number and no applied change reference. The access decision is a fixed set in this local fixture.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    source: tuple
    message: tuple
    warehouse: tuple | None


def address_check(delivery, change, allowed_deliveries, load_snapshot):
    if delivery not in allowed_deliveries:
        return "denied", {}

    evidence = load_snapshot(delivery)
    src, msg, wh = evidence.source, evidence.message, evidence.warehouse
    if src[:2] != (delivery, change):
        return "unverified", {}

    visible = {
        "source_change": change,
        "message": msg[2] if msg[:2] == (delivery, change) else "unverified",
        "warehouse_change": None,
    }
    if wh is None or wh[0] != delivery:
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
    decision, facts = address_check("D204", "C8", {"D204"}, lambda _: example)
    assert decision == expected, (example, decision, expected)
    if example.source[:2] == ("D204", "C8") and example.message[:2] != example.source[:2]:
        assert facts["message"] == "unverified"


def unexpected_read(_):
    raise AssertionError("Denied callers must not trigger reads")


assert address_check("D204", "C8", set(), unexpected_read) == ("denied", {})

assert address_check("D204", "C9", {"D204"}, lambda _: cases[0][0]) == (
    "unverified", {})
for number, expected in [(24, "value_only"), (42, "different")]:
    no_reference = Snapshot(source, accepted, ("D204", None, number))
    decision, _ = address_check("D204", "C8", {"D204"}, lambda _: no_reference)
    assert decision == expected

# Compare the monitor-only shortcut on the seven original cases.
wrong_rule = lambda case: "confirmed" if case.message[2] == "accepted" else None
assert sum(wrong_rule(case) != expected for case, expected in cases) == 6
print("11 address cases passed. The monitor-only rule missed 6 of the original 7 cases.")
~~~

The warehouse is authoritative for the address it will use. In this lab, the monitor is useful evidence for diagnosis, not a gate on a confirmed warehouse read. A matching warehouse number with a missing or different applied reference returns `value_only`. A known different number returns `different` even when the applied reference is missing. A failed warehouse lookup returns `unverified`. Try changing the timeout case to return `confirmed` and rerun the checks. The expected outcome is an assertion failure, even though the message was accepted.

Use the rest of the exercise to move from the local function to a real interface design:

1. **Define the result.** Record the source, destination, change reference and observation time. Agree which version marker proves application and how old a warehouse read can be before it must be reported as unverified. The in-memory exercise omits timing; don't assume it has solved that problem.
2. **Try the adapter.** If another client needs the check, wrap it with an official MCP SDK. Require the delivery and the change reference in the tool input. Do not accept the user's identity as a model-supplied argument. Use [MCP Inspector](https://github.com/modelcontextprotocol/inspector) to inspect the schema and call the tool directly. [MCP Architecture](https://modelcontextprotocol.io/docs/learn/architecture) explains the host, client and server roles. The [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) describes discovery, calls and structured results.
3. **Compare the designs.** Sketch the original catalog: read order, read warehouse, read message, read trace, resend and edit. Keep resend and edit off both test surfaces. Compare the four-read catalog with the one read-only check on the same cases. If you later run the two with a model, record evidence completeness, incorrect confirmations, tool calls and token use separately. This exercise measures the checker and the monitor-only rule. It does not measure model accuracy or the latency of an MCP transport.

**Architect question:** When should a tool return a structured state snapshot rather than let the LLM query all underlying APIs individually?

**Takeaway:** Give the agent an operation it can name, evidence it can inspect, and no permission beyond the job.

Related: [Tools and MCP](/labs/ai-ready/tools-mcp/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/) · [Reducto transcript](https://aietalks.com/talks/why-we-deleted-our-mcp-server-and-rebuilt-it).

For other approaches, see Abhi Arya’s [Reducto tool redesign](https://aietalks.com/talks/why-we-deleted-our-mcp-server-and-rebuilt-it) and Mikyo King’s [discussion of sandboxed execution](https://aietalks.com/talks/stop-giving-your-agent-tools-give-it-a-sandbox). The talks describe the speakers’ own approaches. The lesson uses fictional SAP scenarios and local fixtures.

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

A read-only tool checks whether a delivery has an open packaging exception. In the following local model, each page has already been verified by an adapter to contain blocker references belonging to the same authorized query. The source supports a stable view called `v7`; this is a practice assumption, not a feature promised by OData or MCP. The adapter distinguishes an explicitly valid final page from an incomplete or malformed response. This fixture requires a stable view for both outcomes. A separately verified witness can support a positive finding even when a full stable search is unavailable. Its opaque page references are local dictionary keys. No network, model, live warehouse or authentication service is involved.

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

The following fixture models an application adapter that has already normalized the outcome of its SDK call. It is not an MCP protocol parser. For a completed read it expects a verified source number and a structured record tied to the requested delivery and change. An unavailable warehouse observation can be a valid business result. Optional warehouse change references use `None` when absent. The result shape alone cannot authenticate a server or establish the warehouse's real state.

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
    if type(wh) is not int:
        return "invalid_result"
    if wh_change is not None and (not isinstance(wh_change, str) or not wh_change):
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
assert check(data(warehouse_change=None, status="value_only")) == "value_only"
assert check(data(warehouse_change=None)) == "inconsistent_result"
assert check(data(warehouse_number=42, warehouse_change=None,
                  status="different")) == "different"
assert check(data(warehouse_change="", status="value_only")) == "invalid_result"
print("Eighteen result-boundary checks passed")
~~~

Try removing the check for the execution error, the comparison with the request, or the conditional check of the reported status. Each change should allow a misleading answer in at least one case. The exercise tests application-level interpretation of an already received reply. It does not demonstrate authorization, real SDK validation, a fresh observation or the correctness of the upstream service. In a real implementation, reject malformed results at the client boundary, carry observation identifiers and timestamps, and use a trusted adapter and service for the actual evidence.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2027-01-01">2027-01-01</time><span>Reworked the corporate delivery case and architecture diagram, added a written solo podcast script, and aligned the address and response exercises when the applied change reference is missing.</span></li>
  <li><time datetime="2026-12-30">2026-12-30</time><span>Introduced the API, host, MCP client, server, tool schema, runner and sandbox before the case. Added a response-boundary exercise for communication, tool and business outcomes, with the dated MCP 2026-07-28 source. No real model or MCP deployment tested.</span></li>
  <li><time datetime="2026-12-29">2026-12-29</time><span>Explained why a verified witness and a complete search require different coverage. Added a bounded pagination exercise and documented the limits of consistent views.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a Python preview exercise that catches an unintended write or notification.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Followed one address check from the language model through MCP to the business service. Added an offline Python exercise on change references, unavailable evidence and access checks.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address verification tool, four test cases and a comparison with isolated code.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained when a normal tool interface is enough and when MCP can help. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
