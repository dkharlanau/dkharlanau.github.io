---
layout: default
title: "A Valid AI Response Can Still Be Wrong"
description: "Test a model output contract in Python. Learn what JSON Schema can check and why a valid project ID may still be wrong for the request."
permalink: /labs/ai-ready/engineering/structured-output/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial read-aloud and local validation of recorded responses, including a known but incorrect project. No model or write operation was run."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "validate structured AI output against JSON Schema and trusted application context"
career_impact: mapped
career_skills: [ai-agents-mcp, delivery-testing]
last_modified_at: 2026-12-27
hide_global_cta: true
tags: [ai, structured-output, json, schema, validation, contracts]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--structured-output.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "Keep the Meaning When a Tool Changes"
    url: "/labs/ai-ready/engineering/keep-the-tool-contract-stable/"
  - type: "same_domain"
    title: "AI Ready — Agent Architecture"
    url: "/labs/ai-ready/agent-architecture/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/labs/ai-ready/">AI Ready</a></li><li><a href="/labs/ai-ready/engineering/">Engineering</a></li><li aria-current="page">Structured Output</li></ol>
</nav>

# A Valid AI Response Can Still Be Wrong

**A structured AI response should make uncertainty visible rather than hide it in a valid object.** Before a software component uses a response from a model, it needs to know whether the response is complete, whether its structure is acceptable, and whether the information supports the next step. Those are three different questions. A well-designed output contract gives each question its own answer.

Consider an internal support desk that receives messages from staff. An employee has selected Project Alpha and writes that login has stopped working. A large language model, or LLM, reads the message and prepares a short description, a category and a proposed priority. The support application uses these fields to build a ticket preview. The employee can review that preview before submitting anything.

For the first attempt, the model returns a category of bug, a priority of high, the correct summary and a project identifier for Project Beta. Beta exists. On a technical level, every field has the expected type and value range. The application can read the response. But it is the wrong project, and if the preview enters a real workflow, it could send the report to a team that has nothing to do with the incident.

On a second attempt, the model correctly names Project Alpha and gives the issue high priority. Is this a better answer? It solves the routing error, but we have not established urgency. The text tells us that someone cannot log in. It does not tell us whether the whole company is affected, whether a critical process has stopped, or whether there is another way to work. A valid priority field does not prove that the incident deserves that priority.

This lesson is about making the difference between a generated proposal and a verified business decision visible in the software. We can follow that difference through the design, from the model's response to the screen where the employee sees the result.

## What a schema can actually do

Consider the form used by the support team. It has a few fields, and the category must be one of bug, question or request. The description should be short enough to fit on the screen. The priority has a small set of allowed values. A form can prevent us from entering a paragraph in the project field, but it cannot know that we selected a project that has nothing to do with the problem.

A schema is the machine-readable description of such a structure. JSON is a text format for exchanging data between programs. JSON Schema is one language we can use to define which JSON objects a program should accept. For example, we can require that a description is text, that the category is one of an agreed set, and that no unknown fields appear. If we later allow a new category, we have to consider how the consumer will interpret it.

Some model interfaces support schema-constrained generation. Instead of merely telling the model to return JSON in natural language, we supply a supported representation of the structure we need. The generation mechanism constrains the allowed output. This can save us from an entire class of formatting mistakes. But it is not a proof that the fields represent what happened in the business. If we constrain the project to Alpha or Beta, the model may still choose the wrong one.

There is also a difference between asking for JSON and asking for conformity to a particular schema. A system might generate a valid object with a description and no category. A model interface may offer several levels of formatting support, and some support only a subset of the rules in a full JSON Schema implementation. Check the documented capabilities for the model and endpoint that your application actually calls. The consumer should still enforce the required contract.

In our example, the employee selected Alpha before the model started. Why ask the model to reproduce that information? Keep that identifier on the server, inside the application context established by the user's selection and current access. Ask the model to suggest only what it needs to infer from the text. The application can attach the confirmed project to the preview, rather than letting a generated field override it.

The same principle applies to user identity, organization, currency, document version and authorization. If the application already knows which order is open on the screen, let that order be the context for the task. Adding a generated order identifier may be useful when the task is to extract a reference from a document, but that extracted identifier is evidence to compare, not a new authority.

## Design a response for the case where the model cannot decide

Let's focus on priority. If the only allowed response values are low, medium and high, what can the model say when it genuinely cannot decide? We have built a form that requires a choice even when the user has not provided enough information. A better prompt might tell it to be careful, but we have not given the model a way to express the desired outcome.

Give the model two possible kinds of response. The first describes a draft and includes the proposed fields. The second asks for clarification, with a reason from an agreed set. For example, the application may ask how many people are affected. The second response is normal. It does not represent a broken model or a technical exception. It represents an unfinished business conversation.

This is sometimes called a discriminated union. It sounds more complicated than it is. Picture an envelope with a label on the outside that identifies what kind of message is inside. If the label says draft, the receiver expects the fields needed for a draft. If the label says clarification, the receiver expects a reason, not a half-completed ticket with an invented priority. With a full JSON Schema validator, one way to express such alternatives is to define disjoint branches with different required fields and a distinct kind value. Use the corresponding supported shape for the model provider, and enforce the complete application contract locally.

The model may still choose the wrong branch. We could receive a structurally correct draft even though impact is unknown. If priority depends on that information, the system must independently determine whether the information was supplied. In the small example, the user can choose an impact classification in the application. The organization's agreed rule maps individual impact to normal priority and a defined critical outage to high priority. That is a deliberately simplified, local ticket policy, not a universal incident management rule. We want to demonstrate how a trusted business input limits the proposal.

When the impact has not been confirmed, the application should request clarification even when the model returns a valid draft. When the model returns a clarification result although the user has supplied impact, it might be worth asking another question, but it is not evidence that the earlier user selection was invalid. Other missing information could still matter. We should be careful not to turn a safety check into a new rule that blocks every legitimate draft.

## Know whether the response has arrived

So far we have assumed that a complete response is available. But the application might receive a partial answer and then a timeout. It might receive a provider error or a refusal rather than the requested object. Those are not the same as a model choosing the clarification branch inside a completed response.

There are two layers here. The model output is a payload, which might contain a draft or a question. The model interface also tells the application something about the outcome of the request. For example, the OpenAI Structured Outputs documentation distinguishes completed output from refusals and incomplete responses. The specific fields depend on the API. In the integration, handle these paths in an adapter and translate the observed outcomes into a small set of internal states. Do not ask a generated field called completed to prove that the response actually finished.

Streaming makes this distinction easier to see. Suppose a component shows incoming model text as it is generated. The user can watch the summary appear. The model might not yet have produced the category, or the connection might stop just before it finishes. Displaying draft text can be useful, but the stream is not the final object. Even if the characters currently received happen to form a valid JSON object, the application's accepted terminal state and validation must precede a business action.

The same is true when several requests are being made. The employee may open a new incident while the old model request is still in flight. A response from the previous incident might arrive after the new one. If both incidents belong to Project Alpha, checking the project alone will not catch the problem. The application must associate each response with the request that produced it. A field written by the model, even if it happens to contain the right ID, is not enough.

There is a less obvious version of this problem. The employee starts a draft for Alpha and then realises the issue belongs to Beta. They change the selection while the model is still working. The old reply arrives a second later. Its summary contains a detail that was only relevant to Alpha. We kept the project identifier outside the generated response, so the object contains no project field at all. Does this make it safe to attach Beta to the old answer?

No. We would be joining a response from one moment to the context of another. The model used the information from the original request. A schema check cannot find that mismatch because the identifier was deliberately omitted from the payload.

Here is how I would design the boundary. When the server sends a request to the model, it saves a small, fixed record of the inputs for that attempt. Include the request identity, the selected project, the known impact and a revision of the incident text. The revision changes whenever a relevant input changes. The model adapter, the piece of software that communicates with the model service, associates its reply with that saved record. It does not look at the latest form to reconstruct the original input.

When a complete reply arrives, compare the saved record with the active request before using the result. If the project has changed, if the employee has corrected the description, or if there is a new impact assessment, the old result must not replace the current preview. In each case, the application can continue with the new request or ask the employee to review it. It can keep a minimal diagnostic record of why the reply was rejected, subject to its retention and access rules.

In a small program the same incident identifier can be combined with an incrementing revision. In a service that creates a unique identifier for every submission, the server can instead look up the original context under that identifier. Choose one consistent convention. The invariant is that an accepted result must belong to the inputs which are still active. It is not enough that the result belongs to a model request that once completed.

This also explains why pressing Cancel in a browser is not the validation rule. Cancellation can help save work, but the response may already be on its way. Even if the earlier and later responses arrive out of order, the application must know which one it is allowed to display. Apply the same check before accepting a question from the model: an old clarification about Alpha is not necessarily the right question for Beta.

<figure>
  <img src="/assets/img/learning/ai-engineering/structured-output-request-binding.svg" width="960" height="540" loading="lazy" decoding="async" alt="Application saves the original Alpha request at revision 1; the LLM generates a proposal and the trusted adapter binds it to that snapshot. The active form changes to Beta revision 2, so the gate rejects the old reply before preview. A matching new reply still requires schema and business checks.">
  <figcaption>Correlation uses the saved inputs of the original request and the current active revision, not the identifiers in generated text.</figcaption>
</figure>

Think of this as opening a labelled envelope after a courier has delivered it. First, confirm that it is the complete envelope for the request you are dealing with. Second, check that its contents fit the form. Third, decide how much of that information can be used. You would not accept an old envelope just because it contains a familiar project name.

## Parse once, and be deliberate about what follows

A subtle problem appears even before schema validation. A JSON document may contain two properties with the same name. For example, one project field can say Alpha and another can say Beta. Different parsers may handle repeated names differently. If we decode the object with a parser that simply keeps the last occurrence, the resulting dictionary looks completely ordinary. The conflict has disappeared before the schema sees it.

For this contract, reject ambiguous names when the input is first parsed. The existing exercise shows one way to do this in Python by inspecting the name-value pairs before they become a dictionary. We can also reject nonstandard numeric constants. The JSON specification recommends unique object names for interoperability, and does not allow special numeric values such as infinity in its number grammar. These are deliberate parsing decisions, not responsibilities to pass back to a language model.

If using an SDK parser rather than receiving raw text, find out what it preserves and what it rejects. The supported generation mechanism may already prevent many invalid objects, but we should verify that the actual consumer's behavior matches the contract. A local service can use a standard JSON parser and a suitable schema validation library, with size limits and controlled failure behavior. One ticket form is not a reason to build a custom general-purpose parser.

After validation, keep the parsed object on the server. A valid object is a proposal for preview. It does not grant the user's session permission to create a ticket or send a notification. That step has its own access check, current scope and business validations. An extra field called approved must have no power simply because the model included it in its response.

## What would I test?

Begin with a local acceptance matrix using prepared replies. There is no need to spend model calls on errors that the application can already reproduce. Send a complete draft with the right project, a complete draft with the wrong project, and a valid but unjustified priority. Test an unknown impact, a valid clarification, a clarification mixed with fields that belong only to a draft, and a response from a different request. Change the selected project or the incident revision while the original reply is still pending. Then add a refusal, an error and an incomplete result that looks valid when decoded. We should observe a different outcome for those conditions where the next action is different.

Once this contract is stable, I would separately evaluate the real model with permitted incident examples. Can it classify the described problem? Does the summary preserve the meaning of the report? How often does it ask a useful question instead of guessing? That requires evaluation of the actual model output, not just testing the consumer. The exercises below use recorded or prepared objects. They cannot establish the quality of a real model or the security of a deployed help desk.

My memory cue is to check the envelope, the form and the meaning. The application establishes which completed response belongs to which request. The parser and schema establish whether the object meets the agreed form. The business rules and evidence establish whether we can use it. When those responsibilities are separate, changing a prompt or trying another model becomes a much more manageable engineering decision.

---

## After listening: build the contract

**Problem and scope.** Accept a draft for preview only when its project matches context that did not come from the model. The exercise checks recorded proposals without calling a model, looking up real projects or creating a ticket.

**Constraints.** The validator can reject a malformed proposal or a project mismatch. It cannot tell whether the report is accurate, whether high priority is justified, or whether the requester may create a ticket. Keep those decisions outside the preview path: verify claims against the source and check permissions immediately before any write.

**Operating context.** Use a response contract when another component will read the model's output. If the result is only an explanation for a person, start with plain text. Add a contract when you know which fields the application needs and what it will do if one is missing.

## Start from the consumer

Write the preview's four fields before choosing a framework: category, priority, project ID and summary. **Worked example.** Start with a ticket preview for Project Alpha:

~~~json
{"category":"bug","priority":"high","project_id":"alpha","summary":"Login fails"}
~~~

[JSON Schema](https://json-schema.org/understanding-json-schema/reference/object) can describe an object with required fields, text length and allowed values. If your contract must reject extra properties, say so explicitly. The Python example implements the checks directly so you can read them without a dependency; it is not a general JSON Schema engine. For a shared API, publish a versioned schema and use a compatible validator in the service and its tests. The [example JSON Schema](/labs/ai-ready/examples/structured_output_contract.json) describes the payload format; it does not decide which project is allowed. The app also treats a summary containing only whitespace as empty. If your model supports schema-constrained output, it can reduce formatting errors, but keep the service-side checks.

## Schema-valid is not business-valid

Check three boundaries in order: parse and validate the object, compare the proposed project with the confirmed request, and authorize an action separately. In a new design, omit the project from the model response and attach the confirmed project to the preview on the server. Keep the comparison in this lab for an existing interface that already expects a project in every proposal. A valid priority is not proof that the issue is urgent. If urgency affects a real queue, define which evidence or operator decision can set it.

## Prefer enums over vague labels

Keep categories and priorities in small, documented sets. If a category is ambiguous, route it to review instead of letting a spelling correction select a business outcome. Define how older consumers handle new values before expanding the set.

## Separate data from explanation

The application returns a stable decision and reason, such as `reject: different_project`. A person can see a short explanation. Do not copy decoded input into telemetry by default; a reason code is usually enough to count failures without collecting ticket text.

## Repair carefully

A formatting retry can be reasonable when the operation is only building a draft. A wrong project is not a formatting issue. Don't ask the model to guess a replacement ID or quietly route to the other team. Use the confirmed context or ask the user to select the project again.

## Structured output vs tool call

Structured output gives your application a proposal. A tool call asks it to use a capability. Even if they use the same schema format, treat preview and write as separate routes. Code should enforce scope and authorization before it calls a write tool.

## Runnable example

Save [the Python validator](/labs/ai-ready/examples/structured_output_validation.py) and [the tests](/labs/ai-ready/examples/test_structured_output_validation.py) into the same folder. Then run:

~~~bash
python3 structured_output_validation.py
python3 -m unittest -v test_structured_output_validation
~~~

Change only the project in the JSON below. Predict the result with `beta`, replace it with `alpha`, then rerun. Both project IDs exist and the payload has the same shape.

~~~bash
python3 structured_output_validation.py --project alpha --proposal '{"category":"bug","priority":"high","project_id":"beta","summary":"Login fails"}'
~~~

## Test cases

The tests distinguish a valid preview, an invented project, a different known project, missing context and malformed input. The wrong-project case should fail even if every field passes its shape check. The extra action field should fail before any business check. Try adding one positive case using a confirmed Project Beta; a validator that rejects everything is not useful either.

## A date can look right and still be a guess

**Principle:** Check how the source date was written before you trust a model's normalized date.

A supplier sends a message with a delivery date written as “zero four, slash, zero five, slash, twenty twenty-seven.” An assistant returns May fourth in the required year-month-day format. That is a real date, and the response has the right shape. The problem is that the supplier may have meant April fifth. If the receiving team books a dock on the wrong day, a valid JSON object doesn't help.

Keep the exact date text next to the proposal. If the date came from an agreed partner file, take the format from that file's configured contract. If it came from a free-text message and the convention is unknown, ask for the date in words or year-month-day order. The application, not the model, supplies the convention. When that convention is known, a deterministic parser can normalize the value and compare it with the proposal. In a new service that already receives typed dates, skip model normalization altogether. Use the LLM where reading mixed text helps, for example to point to the claimed date in the message. A person or another source check still has to verify that the selected text is the delivery date rather than, say, a quote expiry.

Keep the kind of value explicit as well. A delivery day is a calendar date, not a time of day. The [RFC 3339 grammar](https://www.rfc-editor.org/rfc/rfc3339.html#section-5.6) describes a full date separately from a date and time. In this exercise we keep the date only. If the booking later needs a 10 a.m. slot in a specific dock's time zone, that is a separate requirement. Don't invent midnight in UTC just to fit a timestamp column.

### After listening: validate a delivery date

Save this Python example as `delivery_date.py` and run `python3 delivery_date.py`. It takes the literal date as given and receives a declared format from a trusted intake route, or no format at all. The date it checks is a preview, not a dock booking. No model, service or account is involved.

~~~python
import re
from datetime import date

ISO = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
SLASH = r"[0-9]{2}/[0-9]{2}/[0-9]{4}"


def check_date(raw, convention, proposal):
    try:
        if re.fullmatch(ISO, raw):
            observed = date.fromisoformat(raw)
        elif re.fullmatch(SLASH, raw):
            if convention not in {"DMY", "MDY"}:
                return "ask_for_date"
            first, second, year = map(int, raw.split("/"))
            month, day = (second, first) if convention == "DMY" else (first, second)
            observed = date(year, month, day)
        else:
            return "source_format_not_supported"
        if not re.fullmatch(ISO, proposal):
            return "invalid_calendar_date"
        proposed = date.fromisoformat(proposal)
    except ValueError:
        return "invalid_calendar_date"
    return "preview" if proposed == observed else "different_date"


assert check_date("04/05/2027", "DMY", "2027-05-04") == "preview"
assert check_date("04/05/2027", "MDY", "2027-04-05") == "preview"
assert check_date("2028-02-29", None, "2028-02-29") == "preview"
assert check_date("04/05/2027", None, "2027-05-04") == "ask_for_date"
assert check_date("04/05/2027", "MDY", "2027-05-04") == "different_date"
assert check_date("2027-02-29", None, "2027-02-28") == "invalid_calendar_date"
assert check_date("2027-05-04T00:00:00Z", None, "2027-05-04") == "source_format_not_supported"
print("Seven delivery-date checks passed")
~~~

As a negative control, default an unknown slash-format date to day-first. The exercise then accepts the fourth case, which must ask for clarification. Next, accept any proposal that is a valid calendar date without comparing it with the source. The fifth case now passes even though it points to the wrong day. Decide what to ask next instead of retrying the model.

**Say it back:** What does the parser know, what does the source contract establish, and what can neither of them tell you if the message contains two dates?


## Exercise: handle a response that is not ready for preview

The original validator checks the proposal against the confirmed project. This second local exercise uses a new response contract that omits the project from the model payload and attaches it from trusted application context. It distinguishes a completed reply, refusal and incomplete or other transport outcome. The request key, outcome and original context are provided by a controlled adapter in this model; they are not extracted from model-generated JSON. A real adapter must bind the reply to the original request at dispatch, not to the latest form. The revision here represents an edit to the active incident inputs. It is not a version of an SAP object.

For this illustrative support policy, individual impact requires medium priority; a confirmed critical outage requires high priority. Unknown impact requires clarification. The model may also ask for more details. The application never treats that question as a draft. These rules are not a general incident classification standard, and the check says nothing about summary truth, actual user access or production safety.

Save the following as `envelope.py`, then run `python3 envelope.py`.

~~~python
"""Read-only contract exercise. Transport fields stand in for trusted adapter observations."""
import json
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Request:
    key: str
    project: str
    impact: str | None
    revision: int = 1

@dataclass(frozen=True)
class Reply:
    # Populated by the application adapter, not decoded from model text.
    key: str
    outcome: str
    raw: str
    bound_request: Request

def unique(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError("duplicate property")
        obj[k] = v
    return obj

def reject_constant(value):
    raise ValueError("not a JSON number")

def decide(request, reply):
    if (not request.key or reply.key != request.key
            or reply.bound_request != request
            or type(request.revision) is not int or request.revision < 1
            or request.project not in {"alpha", "beta"}
            or request.impact not in {None, "individual", "critical"}):
        return "review_context", None
    if reply.outcome == "refused":
        return "refused", None
    if reply.outcome != "complete":
        return "unavailable", None
    if not isinstance(reply.raw, str) or len(reply.raw) > 4096:
        return "invalid_contract", None
    try:
        payload = json.loads(reply.raw, object_pairs_hook=unique,
                             parse_constant=reject_constant)
    except (ValueError, RecursionError):
        return "invalid_contract", None
    if not isinstance(payload, dict):
        return "invalid_contract", None
    kind = payload.get("kind")
    if kind == "clarification":
        if (set(payload) != {"kind", "reason"}
                or not isinstance(payload["reason"], str)
                or payload["reason"] not in {"impact", "details"}):
            return "invalid_contract", None
        if payload["reason"] == "impact" and request.impact is not None:
            return "review_clarification", None
        return "ask_" + payload["reason"], None
    if (kind != "draft"
            or set(payload) != {"kind", "category", "priority", "summary"}
            or any(not isinstance(v, str) for v in payload.values())
            or payload["category"] not in {"bug", "question", "request"}
            or payload["priority"] not in {"medium", "high"}
            or not payload["summary"].strip() or len(payload["summary"]) > 240):
        return "invalid_contract", None
    if request.impact is None:
        return "ask_impact", None
    expected = "high" if request.impact == "critical" else "medium"
    if payload["priority"] != expected:
        return "review_priority", None
    # Attach the confirmed project here; this object is only a preview.
    return "preview", {
        "project": request.project, "category": payload["category"],
        "priority": expected, "summary": payload["summary"],
    }

def checks():
    req = Request("incident-1", "alpha", "individual")
    draft = {"kind": "draft", "category": "bug", "priority": "medium",
             "summary": "Login fails"}
    reply = Reply(req.key, "complete", json.dumps(draft), req)
    question = {"kind": "clarification", "reason": "impact"}
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1
    def run(fields=draft, q=req, r=None):
        # Without an explicit reply, simulate a NEW submission bound at dispatch.
        # Providing r replays an already existing adapter reply.
        if r is None:
            r = Reply(q.key, "complete", json.dumps(fields), q)
        return decide(q, replace(r, raw=json.dumps(fields)))
    preview = {"project":"alpha","category":"bug","priority":"medium",
               "summary":"Login fails"}
    check(run(), ("preview", preview))
    # A fresh submission for Beta is valid; the earlier Alpha reply is not.
    beta = replace(req, project="beta", revision=2)
    check(run(q=beta), ("preview", preview | {"project":"beta"}))
    check(run(q=beta, r=reply), ("review_context",None))
    check(run(q=replace(req, impact="critical", revision=2), r=reply),
          ("review_context",None))
    check(run(q=replace(req, revision=2), r=reply), ("review_context",None))
    check(run(question, q=beta, r=reply), ("review_context",None))
    check(run(q=replace(req, key="incident-2"), r=reply), ("review_context",None))
    check(run(q=replace(req, revision=0)), ("review_context",None))
    check(run(q=replace(req, revision=True)), ("review_context",None))
    # An ID alone is not sufficient when context was accidentally changed.
    check(run(q=replace(req, project="beta"), r=reply), ("review_context",None))
    check(run(q=replace(req, impact=None), r=reply), ("review_context",None))
    check(run(q=replace(req, revision=2)), ("preview", preview))
    check(run(fields=draft | {"priority":"high"}), ("review_priority",None))
    check(run(fields=draft | {"priority":"high"}, q=replace(req, impact="critical")),
          ("preview", preview | {"priority":"high"}))
    check(run(q=replace(req, impact="critical")), ("review_priority",None))
    check(run(q=replace(req, impact=None)), ("ask_impact",None))
    check(run(question, q=replace(req, impact=None)), ("ask_impact",None))
    check(run(question), ("review_clarification",None))
    check(run(question | {"reason":"details"}), ("ask_details",None))
    check(run(question | {"priority":"high"}), ("invalid_contract",None))
    check(run(question | {"reason":"other"}), ("invalid_contract",None))
    check(run(question | {"reason":[]}), ("invalid_contract",None))
    check(run(draft | {"project":"beta"}), ("invalid_contract",None))
    check(run(draft | {"approved":True}), ("invalid_contract",None))
    check(run(draft | {"category":"other"}), ("invalid_contract",None))
    check(run(draft | {"priority":"low"}), ("invalid_contract",None))
    check(run(draft | {"summary":" "}), ("invalid_contract",None))
    check(run(draft | {"summary":"x"*241}), ("invalid_contract",None))
    check(run(draft | {"summary":[]}), ("invalid_contract",None))
    check(run({}), ("invalid_contract",None))
    check(run([]), ("invalid_contract",None))
    check(decide(req, replace(reply, raw=reply.raw[:-1]+',"kind":"draft"}')),
          ("invalid_contract",None))
    check(decide(req, replace(reply, raw=reply.raw[:-1]+',"summary":NaN}')),
          ("invalid_contract",None))
    check(decide(req, replace(reply, raw=reply.raw[:-1])), ("invalid_contract",None))
    check(decide(req, replace(reply, raw=reply.raw+" "*4096)), ("invalid_contract",None))
    check(run(r=replace(reply, outcome="refused")), ("refused",None))
    check(run(r=replace(reply, outcome="incomplete")), ("unavailable",None))
    check(run(r=replace(reply, outcome="error")), ("unavailable",None))
    check(run(r=replace(reply, outcome="unknown")), ("unavailable",None))
    check(run(r=replace(reply, key="incident-0")), ("review_context",None))
    check(run(q=replace(req, project="gamma")), ("review_context",None))
    check(run(q=replace(req, impact="unknown")), ("review_context",None))
    print(f"{count} checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected: `42 checks passed`. A complete, correctly correlated draft about an individual-impact incident produces a candidate preview for the server-confirmed project. A valid high-priority proposal for the same incident requires review. Unknown impact asks a question, a completed clarification remains a question, and an incomplete reply cannot become a preview just because its payload looks valid. A stale reply is rejected before parsing whether it is a draft or a clarification. A fresh Beta submission can succeed; an Alpha reply with the same incident key cannot be relabelled. No actual model, SDK request, UI, access decision, ticket creation or provider protocol was tested.

**Say it back:** The incident key stays the same, but the employee changes the text. Why is the old answer still unsuitable even if its JSON is valid? What information must the adapter preserve from dispatch?

The adapter in a real service should use actual provider response metadata and server-held request correlation rather than these prepared values. The [Python dataclasses documentation](https://docs.python.org/3/library/dataclasses.html#frozen-instances) explains frozen data records. For complex mutable input, capture an independent snapshot or a stable authoritative version instead of retaining a mutable reference. The fixture assumes that the active revision changes whenever relevant inputs change and that the adapter does not forge its original binding. It does not simulate a race between reading and replacing a live UI; the final check and preview replacement must use a consistent active version. The [OpenAI Structured Outputs documentation](https://developers.openai.com/api/docs/guides/structured-outputs) describes refusal and incomplete-response handling for the supported API formats; [JSON Schema composition](https://json-schema.org/understanding-json-schema/reference/combining) describes how alternative branches can be represented by a full validator. [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html#section-4) describes object-member interoperability, and [Python's JSON library](https://docs.python.org/3/library/json.html) documents pair-based decoding and numeric constants. Check the current provider's supported schema subset and failure states before adopting any specific representation.

## Decision card

Use structured output when another component needs a contract. Keep plain text for an explanation that is only read by people. Use code for identity, scope, permissions and business checks. Keep a separate evaluation for claims a schema cannot verify, such as whether a summary is faithful to the source.

**Further reading:** [Python unittest](https://docs.python.org/3/library/unittest.html) · [Module 1: Agent architecture](/labs/ai-ready/video-lessons/#1-agent-architecture-and-safe-execution) · [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) · [Tools and MCP](/labs/ai-ready/tools-mcp/).

## Update log

- 2026-12-22: Added a delivery-date exercise that checks source format, the proposed date and ambiguity.
- 2026-12-25: Expanded the spoken lesson with response completion, request correlation, explicit clarification, trusted impact and strict parsing. Reran the original contract and delivery-date checks; added 32 local response-envelope checks and 13 rejected faulty variants. Original review record and practical sections retained.
- 2026-12-27: Clarified asynchronous request binding and active revisions in the spoken lesson. Expanded the local response-envelope exercise from 32 to 42 checks; retained the original schema validator and date checks. No live model, provider protocol or SAP system tested.
