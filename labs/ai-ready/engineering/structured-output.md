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
last_modified_at: 2026-12-17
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
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/labs/ai-ready/">AI Ready</a></li><li><a href="/labs/ai-ready/engineering/">Engineering</a></li><li aria-current="page">Structured Output</li></ol>
</nav>

# A Valid AI Response Can Still Be Wrong

**Check the shape of an AI response before you use it. Then check whether it belongs to the task you actually gave it.** These are two different jobs, and a good format only solves the first one.

Imagine a support desk with two projects. A user picks Project Alpha and reports that login has stopped working. An assistant prepares a neat ticket: short description, high priority, Project Beta. Every field has the right type. Beta exists. If the receiving application just checks the format and looks for a known project, it sends a perfectly well-formed ticket to the wrong team.

I'd let the model suggest a category and write a short summary. I'd keep the selected project in the application, where the user confirmed it. If the model gives us a project anyway, the application can check whether it matches. If nothing needs to be proposed there, leave the project out of the model response completely. There's no reason to ask the model to repeat a decision that is already settled.

Now look at the result from the support desk's point of view. The preview can be useful even if the agent has no right to create a ticket. Preview is a state the application can show. Creating the ticket is an action that needs its own permission and workflow. A field called “approved” inside the response gives you neither.

Think of a parcel label. It can have a street, a postcode and a name in all the right boxes and still point to the wrong house. I’d use three checks to remember the difference: **shape, scope, action**. Can the application read the response? Is it about the thing the person asked for? And who gets to do something with it?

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

## Decision card

Use structured output when another component needs a contract. Keep plain text for an explanation that is only read by people. Use code for identity, scope, permissions and business checks. Keep a separate evaluation for claims a schema cannot verify, such as whether a summary is faithful to the source.

**Further reading:** [Python unittest](https://docs.python.org/3/library/unittest.html) · [Module 1: Agent architecture](/labs/ai-ready/video-lessons/#1-agent-architecture-and-safe-execution) · [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/) · [Tools and MCP](/labs/ai-ready/tools-mcp/).
