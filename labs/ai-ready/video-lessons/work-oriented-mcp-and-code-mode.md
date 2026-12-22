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
last_reviewed: 2026-12-22
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review task-oriented interfaces, sandbox isolation and deterministic composition; SAP interfaces are hypothetical. Original recordings and external product references were not independently rechecked; no live SAP or vendor experiment claimed. The added preview section received a spoken-flow editorial review, was checked against Kubernetes documentation, and tested locally with in-memory writer and sender stand-ins."
search_intent: "design task oriented MCP tools and code mode for enterprise agents"
last_modified_at: 2026-12-22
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

**Give the agent a tool that answers a business question, not a tour of your APIs.** When the same checks are needed every time, put those checks in one tool. Save flexible investigation for the cases where the next step genuinely depends on what you find.

## The address that reached the monitor, not the warehouse

A customer corrects their delivery address from number forty-two to number twenty-four. Their online account shows the new number. The integration monitor shows that it accepted the update. But the warehouse record still shows forty-two. Support asks a reasonable question: did the change reach the warehouse?

If I give the model a list of raw customer and delivery endpoints, it may find the accepted message and finish there. That is an understandable move if the tools don't explain what acceptance means. What we actually need is evidence about three things: what the source currently says, what the message monitor knows and what the warehouse can confirm. A message can be accepted without its contents being applied to the record someone will use.

I'd build a read-only address check. It takes a customer or delivery reference and looks up those three observations. The service verifies that all three refer to the same delivery, not just to someone with the same name. It returns what each source says and when it was read. If the message was accepted and the warehouse still shows forty-two, the answer should say so plainly. If the warehouse lookup timed out, the result is different: we couldn't verify the destination. An empty field is not a sensible way to represent both cases.

## Follow one request through the system

Picture a support analyst typing, “Did the address correction for delivery D204 reach the warehouse?” The language model understands the question and proposes a call to the address check with that delivery reference. It doesn't contact the warehouse itself. A regular support screen could call the same check from a button, with no model at all.

The application knows who is signed in. If it uses the Model Context Protocol, or MCP, it is the host. Its MCP client carries the tool call to the MCP server, where a small adapter invokes the address-check service. The service checks whether the caller can see this delivery before reading any records. It then reads the order, the message monitor and the warehouse, in that order. None of those three reads is a decision for the language model. The warehouse owns the record that staff will use to print the label.

There is a detail worth slowing down for. A match on the street number alone tells us that the warehouse currently shows the same number. It doesn't tell us that this particular correction got there. The customer might have made another change since then. When both systems keep a change reference, check it alongside the delivery reference and the address. If the warehouse cannot tell you which change it applied, say what you know without claiming more. “The number matches; I can't confirm which update applied it” is a useful answer.

The result goes back through the server and client to the application. The application displays the status the check returned. The model can help explain it, but it should not turn “we couldn't verify it” into “it probably worked.” I would keep the result and the evidence visible even if the explanation fails. The same rule applies to permissions: finding a tool in the catalog isn't permission to read a delivery. The signed-in user's access is enforced by the service, not by a name the model puts in the request.

So build the check as a normal function first. If one application owns the whole workflow, a direct call may be all you need. Add MCP when you want different compatible clients to discover and reuse the same check without each team inventing its own tool interface. The protocol carries the request and the result; it doesn't decide what counts as delivery evidence.

## Know when a fixed tool is too narrow

Now suppose support has two approved exports and no single delivery to look up. One file uses a delivery reference, and the other stores a shipment reference that several deliveries can share. Which rows belong together isn't clear yet. A fixed “check this delivery” tool won't answer that question. I would first inspect a few rows and agree on the match rule. If the rule settles down, use a saved query or script. If it keeps changing as you inspect the files, code mode is an option: the agent proposes small programs to run in an isolated environment with only the approved files. The resulting comparison still needs examples someone can check.

The choice isn't between a clever agent and an old-fashioned API. Ask what you already know about the next step. If you can name the same reads and checks every time, put them in code and expose the result. If you can't, give the investigation room to change without giving it more access than the job needs. For the address case, the phrase I'd take away is **find the change, then check the place where it matters.**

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

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a Python preview exercise that catches an unintended write or notification.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Followed one address check from the language model through MCP to the business service. Added an offline Python exercise on change references, unavailable evidence and access checks.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address verification tool, four test cases and a comparison with isolated code.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained when a normal tool interface is enough and when MCP can help. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
