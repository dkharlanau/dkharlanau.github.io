---
layout: course-lesson
title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
description: "How to write documentation for humans and AI agents from one source, with clear evidence, compact structure and measured retrieval tests."
permalink: /labs/ai-ready/video-lessons/agent-first-documentation/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review one-source documentation model, retrieval metrics and synthetic BP evidence exercise; vendor traffic claim remains attributed. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "write evidence-aware documentation for humans and AI retrieval"
last_modified_at: 2026-12-29
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-retrieval, ai-data-governance, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-first-documentation.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
  - type: "same_domain"
    title: "Three Graphs Behind a Dependable Agent"
    url: "/labs/ai-ready/video-lessons/graph-engineering-execution-context/"
# ai-discovery-managed:end
---
# Documentation for Humans and Agents: Small, Clear, Verifiable

A business rule should travel with the conditions that make it true. A person and an AI assistant can read the same perfectly accurate sentence and reach the same wrong decision if neither has found the exception.

Good documentation is part of the architecture of an AI application. How can we organize a rule so that a human can use it, a retrieval system can find it, and an agent can explain it without losing its meaning?

## A parcel with a torn seal

Let's visit a returns desk. A clerk has received a small parcel. The seal is torn, and she needs to know whether she can put the goods back into stock.

She searches the company procedure guide. The search returns a paragraph saying that returned goods may go back to stock after the normal intake checks. She asks the company assistant, which retrieves the same paragraph and explains it very nicely.

But a few pages later, the document describes the procedure for parcels with a damaged seal. They need inspection before they can go back into stock. Neither the clerk nor the assistant found that part.

If we look at the assistant's answer alone, perhaps it even includes a valid reference to the first paragraph. The AI hasn't necessarily invented a rule. It has explained a rule without its controlling condition.

I'd like to take this as a documentation problem before making it a model problem. What does the clerk actually need at the moment of decision? She needs to understand the relationship between the condition of the seal, the intake checks and the place where the parcel should go next.

For our example, let's express this as one small unit of information. A parcel that has passed the required intake checks and has a confirmed intact seal can return to stock. If the seal is torn, send it to inspection. If the seal hasn't been checked, inspect it before making that decision. An intact seal doesn't replace any other required intake check.

Notice what we have achieved. The answer and the conditions that control it are in one place. The clerk could read that note and understand exactly which details to verify.

## Keep the date with the decision

Suppose the guide is organized by department and has twenty pages. Your retrieval system divides it into pieces of approximately equal size. When somebody asks a question, the search finds pieces that seem relevant and sends them to an application or language model.

This is often called chunking. The problem with fixed-size chunks is that the split might come between an instruction and its exception. Both chunks may contain useful words, and the first might even rank higher for the phrase return to stock.

Instead of trying to get the perfect chunk size, I would ask how the information will be used. In our returns case, there is a decision about the next location of the parcel. I want the rule for that decision to be retrievable together with its controlling conditions. That unit can be relatively small, and we can link to the longer procedure when more detail is necessary.

The next complication comes when the procedure changes. In our example, a parcel with a torn seal used to go to a supervisor. From December first, the company introduces a separate inspection team, and these parcels go there directly.

Somebody investigating an old return needs to know why a parcel was sent to a supervisor on November thirtieth. The latest document might tell them to send it for inspection. Both rules are valid, but not at the same time for the same kind of record.

We need to decide what makes a rule applicable. For this example, the business follows the receipt date recorded at intake. That is an important convention to confirm with the process owner. In another process, the applicable date may be the order date, the delivery date or the date on which a contract was signed. The technology can't determine that convention on its own.

I would document which desk the rule applies to, which date is used, the effective date and the version. I'd add a stable reference to the original authoritative procedure and identify who maintains the rule. Retain the prior version for historical investigations. This is a little more work when we write the note, but think about the value when somebody needs to explain a decision months later.

We are not just writing documentation to help the agent find an answer today. We are preserving the connection between an answer and the circumstances in which it applies.

## Follow the excerpt to the reader

Let's see how this could work technically.

The owner maintains a source document. A publishing step produces a page for people to read and a form of the content for search. A retrieval application receives the question and, where available, the context of the case. That context might include the intake desk and the receipt date.

With those details, the application can request the correct note and the available version. A language model may then receive the selected passage and explain it in terms of the question.

There might be two different desks with different rules. If we cannot establish which desk received the parcel, and the policies differ, the application needs to clarify that information. It should not pick the first result from search simply because that result uses similar wording.

I would also look at the publishing step. Perhaps the website has a beautiful page that displays all the conditions, but the search excerpt only retains the first part. The model then receives something different from what a person would read on the page. There are two outputs to validate, not two independent policies that the team should maintain.

We can use a common structured source for them. An ordinary document or Markdown page can have a section which contains the full decision and its controlling conditions, plus metadata about its scope and version. We then produce the page and retrieval representation from the same source. The important point is to verify that the information available through search still carries the necessary conditions.

What if the clerk hasn't checked the seal yet? The assistant could ask the clerk to check it and explain why that matters. It should not decide that an unchecked seal is intact. If the complete, applicable rule isn't available, the application should hold the decision or direct the person to the process owner rather than accept whatever answer the model produces.

And keep the references visible. If the assistant says the parcel needs inspection, link to the correct version of the note and the instruction it relied on. The model is there to help the clerk understand the policy in the context of her question. The business owner decides what the policy means, and the application supplies the trustworthy facts about the return.

## A correct edition number is not the same as correct content

There is a subtle failure we have not tested yet. The publishing team has moved the torn-seal exception into the right place, and the search index returns a note marked as the December edition. It contains all four decisions that we expect. But someone has changed the instruction for a torn seal to say that the parcel may go back into stock.

We can reach a wrong decision without losing a field or selecting the wrong edition. Even more interesting, the note may contain the correct owner and source reference. Those are useful identifiers, but if they arrive from the same unverified copy as the rules, they cannot independently establish that the copy is correct.

Consider how the note travels. The returns owner approves the actual procedure. A publishing process takes the approved material, produces a readable page and creates the retrieval representation. Search may store that representation separately. A later editor changes the layout of the page or updates the search export. We want readers to get the same approved decision even though the way it is displayed can change.

I would give the publishing process a small, independently approved record of the structured decision content. It includes the identity and scope of the procedure, its edition, the owning source and the four possible actions. The application can obtain this approved record from a controlled registry. The search engine can suggest an edition, but its own description of that edition is not the registry.

One option is simply to compare the retrieved decision record, field by field, with the approved version. For a larger collection, we may compare a content fingerprint instead. A fingerprint, often called a hash or digest, is a value calculated from the content. If two copies differ, a suitable cryptographic hash will almost certainly differ too. But it only gives us useful evidence if we obtain the expected fingerprint independently, from a source we are entitled to trust. Ask the retrieved note to send its own fingerprint and a modified copy can calculate a new one.

We also have to agree on the representation. Two objects can contain the same fields in a different order. If we use a defined, repeatable way of arranging those fields before calculating the fingerprint, an unimportant change of order need not invalidate the record. However, changing the action for a torn seal is a different decision and must be detected. A new version of the actual policy can be approved, recorded and published instead.

This technique does not decide whether the original rule was right. It does not prove that a natural-language paraphrase preserves its meaning, and it does not check that the person using the rule is authorised to carry out the action. It gives us one narrower piece of evidence: the structured note being used matches the content we independently approved for this edition.

If the system finds a difference, it should not ask the language model to decide which of the two versions sounds more plausible. Request the exact approved note or send the discrepancy back to the document owner. The application can refuse to make the routing recommendation until that evidence is available. Once the verified note is loaded, the assistant can explain why a torn parcel needs inspection, and the clerk can see the original source.

For a documentation team doing a migration, this is especially valuable. We can permit a new layout, reorganise the navigation and change the search technology without silently changing the answers. The owner's decisions should survive the change of representation. A good publication check tells us when that did not happen.

## Test the answer people can actually see

Here's a simple way to investigate the quality of documentation before investing in improvements to a language model.

Give one person the whole procedure. Give another person only the exact text retrieved by the application for the same question. Ask both where they would send a parcel with a torn seal. If they make different decisions, look for a condition or exception that one of them was not given. Neither person needs to use an AI model for this initial test.

Then try a few cases that change the context. A November parcel and a December parcel need the appropriate version. A parcel whose seal hasn't been checked should not automatically return to stock. And when the excerpt is missing the relevant inspection instruction, the system should ask for the complete rule.

This helps us separate two kinds of problems. The source document may itself be unclear. Or the document may be correct and our retrieval process is losing the part that matters. We would fix those problems in different places.

The practice material accompanying this episode lets you examine a few such decisions with example records. For a real knowledge base, you could repeat this experiment on the exact excerpts your search actually returns. Don't just measure how often the search finds something related to the question. Check whether it gives the reader enough information to reach the supported answer.

Think back to the clerk with the torn parcel. She didn't need a longer manual or a more confident assistant. She needed the right small part of the manual, including the conditions and the version that applied to her case.

When you open a procedure your own team uses, find one normal instruction and the exception that changes what people should do. Ask whether those details would arrive together when an agent searches for that instruction. If not, you have a practical engineering improvement to make.

In the next episode, we'll stay with retrieval but get closer to the runtime. When an answer uses the wrong source, we'll trace what the search found, what actually reached the model, and what the model did with it.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. Search returns only the paragraph saying a parcel may go back on the shelf. Explain how you'd keep the exception with the rule, how the application picks an edition, and what to do if the returned excerpt lacks the exception.

<details>
<summary>What to listen for in your answer</summary>
<p>Put the torn-seal exception next to the rule, name the owner and select the version using the intake date. Ask for a complete note when search omits the exception. Repeat the same cases after an editorial change; their expected decisions should not move.</p>
</details>

That is how I read [Most of Your Docs Readers Are Now AI Agents](https://aietalks.com/talks/most-of-your-docs-readers-are-now-ai-agents), a discussion with Hahnbee Lee (Mintlify) and Lincoln Murr (Coinbase). The speakers report that agent visits rose on Mintlify-hosted docs. That describes their observations, not the audience of every website.

<figure>
<img src="/assets/img/articles/agent-docs-evidence-loop.svg" alt="One canonical article feeds a human reading path and a structured agent retrieval path, both checked against a shared evidence quality gate." width="760" height="610" loading="lazy" decoding="async">
<figcaption>The same source must stay readable to people and precise enough for a retrieval system; editing one view must not silently contradict the other.</figcaption>
</figure>

## The real failure: a precise question finds the wrong paragraph

Suppose a SAP consultant asks: "Does the source BP contain the transport zone, or did replication fail?" A search tool retrieves a page titled *Customer Master Data* that contains 8,000 words of unrelated fields. The model gets a few fragments, misses the ownership rule and invents a cause. Increasing the model's context window does not repair a weak document boundary.

A stronger page answers a specific task: **compare source and target master-data fields without interpreting a blank field as proof of failed replication**. It starts with the decision, then gives relevant field ownership, required evidence, exception states, and links.

| For the human reader | For retrieval and tools |
| --- | --- |
| What problem does this solve? | Stable title, canonical URL, concise description |
| What is the normal process? | One section per answerable task |
| Which alternatives could explain the symptom? | Explicit source of truth, date, system scope |
| What can I check next? | Typed objects, readable tables and short examples |
| What is not yet proven? | Source references and clear uncertainty |

## One source, not two conflicting manuals

A practical documentation contract:

~~~yaml
id: sap-bp-replication-diagnosis
title: Diagnose an out-of-date BP field
scope: synthetic-example
question: Why does the target not show the source value?
sources:
  - source_record_snapshot
  - target_record_snapshot
  - interface_processing_state
outcomes:
  - difference_confirmed
  - values_match
  - evidence_missing
owner: integration-and-master-data
review_due: 2026-12-01
~~~

This is an **illustrative content record**, not a schema supported by SAP or Mintlify. Keep the explanation in Markdown, and generate search metadata from the same owner file where possible. Do not manually maintain a second JSON explanation that can drift from the article.

API documentation is the lower layer. An agent may access it through an SDK, direct API, CLI, or MCP tool. MCP is a useful wrapper, not a substitute for stable API contracts or authorization. The speakers emphasize that practical agent accessibility depends on what the business exposes and how it is controlled.

## Five changes to make in an existing knowledge site

1. **Remove duplicate pages.** Identify a canonical owner for each question and use links for neighboring processes.
2. **Lead with the decision.** "When does the route determination fail?" is more useful than "Introduction to Logistics".
3. **Expose evidence boundaries.** Distinguish established system behavior, configuration-dependent behavior and hypotheses.
4. **Make examples deterministic.** Use practice inputs with known expected outputs and cite relevant sources.
5. **Test retrieval.** Ask representative questions and inspect the returned page and answer evidence, not only the quality of the prose.

Do **not** optimize for minimum tokens at any cost. Removing context that changes the decision makes a document shorter and more dangerous. Measure whether a qualified reader can find the correct answer.

## Try it in five minutes: move the exception beside the rule

A returns assistant receives just one excerpt in each round. Keep the question and the parcels the same. Change only what the excerpt contains. You can practise on paper; no model or search service is needed.

**Before:** “A returned parcel with an intact seal and a completed intake check may go back on the shelf.” The inspection rule for torn seals is on a different page and is not in the excerpt.

**After:** “A returned parcel with an intact seal and a completed intake check may go back on the shelf. A returned parcel with a torn seal must go to inspection. If the seal has not been checked, check it before choosing a route.” The relevant conditions are now under the same returns question.

For each excerpt, answer “Where should this parcel go?” for three parcels: one with an intact seal and a completed intake check, one with a torn seal, and one whose seal nobody checked. Write down the words that support each answer. If the excerpt or the intake record is missing a fact you need, say what you still need to check.

**Answer key.** The intact parcel may go back on the shelf in both rounds. The torn parcel cannot be routed from the first excerpt alone; it goes to inspection in the second. In the first round, the note does not support routing an unchecked parcel; get the missing fact. In the second, the instruction explicitly says to check the seal. If your rewrite changes the intact case or sends the unexamined parcel back to stock, you changed the rule rather than making it easier to find.

In a real documentation system, keep the owner and effective date with the rule, then inspect the exact excerpt delivered to the assistant. This paper exercise checks the wording of two excerpts, not whether a search tool will select the right one.

## Replay a complete note and a broken excerpt

Save the example as `check_note.py` and run `python3 check_note.py`. It uses only Python's [date support](https://docs.python.org/3/library/datetime.html#datetime.date). The policy owner controls the version list; the second input, `excerpt`, represents what retrieval returned. We use a dictionary so we can remove a rule and see the effect. This example does not parse real prose or run a search service.

Keep the two editions and the input date separate. Try predicting the answers for a torn seal on November 30 and December 1, then for a December parcel with a cropped excerpt. Each expectation is written against the stated policy, not generated by the code under test.

~~~python
from datetime import date

VERSIONS = (
    (date(2026, 11, 1), "returns-v1"),
    (date(2026, 12, 1), "returns-v2"),
)
CURRENT = {
    "desk": "returns",
    "version": "returns-v2",
    "owner": "returns process owner",
    "source": "returns guide / parcel routing",
    "rules": {
        "torn": "inspection",
        "unchecked": "check_seal",
        "intact_pending": "finish_intake",
        "intact_complete": "return_to_shelf",
    },
}
OLD = {
    **CURRENT, "version": "returns-v1",
    "rules": {**CURRENT["rules"], "torn": "supervisor"},
}
REQUIRED = {"torn", "unchecked", "intact_pending", "intact_complete"}


def next_step(desk, received, seal, intake_complete, excerpt):
    if not received:
        return "check_receipt_date"
    if desk != "returns":
        return "request_applicable_note"
    valid = [version for start, version in VERSIONS if start <= received]
    if not valid or (excerpt["desk"], excerpt["version"]) != (desk, valid[-1]):
        return "request_applicable_note"
    rules = excerpt["rules"]
    if (not excerpt.get("owner") or not excerpt.get("source")
            or not REQUIRED <= rules.keys()):
        return "request_complete_note"
    if seal == "intact":
        key = "intact_complete" if intake_complete is True else "intact_pending"
    else:
        key = "torn" if seal == "torn" else "unchecked"
    return rules[key]


nov = date(2026, 11, 30)
dec = date(2026, 12, 1)
cropped = {**CURRENT, "rules": {k: v for k, v in CURRENT["rules"].items()
                                if k != "torn"}}

assert next_step("returns", dec, "intact", True, CURRENT) == "return_to_shelf"
assert next_step("returns", dec, "intact", False, CURRENT) == "finish_intake"
assert next_step("returns", dec, None, True, CURRENT) == "check_seal"
assert next_step("returns", nov, "torn", True, OLD) == "supervisor"
assert next_step("returns", dec, "torn", True, CURRENT) == "inspection"
assert next_step("returns", dec, "torn", True, OLD) == "request_applicable_note"
assert next_step("returns", dec, "torn", True, cropped) == "request_complete_note"
assert next_step("returns", None, "torn", True, CURRENT) == "check_receipt_date"
assert next_step("dispatch", dec, "torn", True, CURRENT) == "request_applicable_note"
assert next_step("returns", dec, "torn", True,
                 {**CURRENT, "source": ""}) == "request_complete_note"

print("10 documentation checks passed")
~~~

**Try breaking it:** choose the newest edition for every date. The November assertion should fail. Then restore the date filter. These checks can detect the missing case and the wrong edition in the example. They cannot tell whether a sentence has been rewritten accurately, a source supports its claim, or a real search engine finds it. Before publishing a change, compare the rendered page and the actual returned excerpt with the owner-approved note. In a real system, also validate the excerpt against its schema before passing it to this kind of decision function.


### Verify the exact approved structured note

The previous exercise checks the edition, required fields and decision selection. It intentionally does not check whether the field values are the ones that the owner approved. Try it with a copy of `CURRENT` in which only the torn-seal action is changed to `return_to_shelf`: the original function returns that action. That is a limitation of the teaching model, not evidence about a deployed application.

For this second offline example, separate the approved content fingerprints from the retrieval result. The policy registry is fixed by the exercise at approval time. A matching edition and complete record are required, but neither is sufficient without a match to the expected fingerprint. The two editions use a limited, deterministic representation of ASCII string fields and maps only; key order in these maps is not significant. For other data types or cross-language systems, agree on and test a real canonical serialization contract, such as the [JSON Canonicalization Scheme (RFC 8785)](https://www.rfc-editor.org/rfc/rfc8785.html). The Python [JSON](https://docs.python.org/3.12/library/json.html) and [hashlib](https://docs.python.org/3.12/library/hashlib.html) libraries provide the primitives used here. This small serialization is not a JCS implementation.

Save as `approved_note.py` and run `python3 approved_note.py`.

~~~python
"""Check one exact structured note with a separately trusted registry."""
import hashlib
import json
from datetime import date
from copy import deepcopy
from itertools import product

def note(version, start, torn):
    return {"desk": "returns", "version": version, "effective_from": start,
            "owner": "returns process owner", "source": "returns guide / parcel routing",
            "rules": {"torn": torn, "unchecked": "check_seal",
                      "intact_pending": "finish_intake",
                      "intact_complete": "return_to_shelf"}}

OLD = note("returns-v1", "2026-11-01", "supervisor")
NEW = note("returns-v2", "2026-12-01", "inspection")
FIELDS = {"desk", "version", "effective_from", "owner", "source", "rules"}
RULES = {"torn", "unchecked", "intact_pending", "intact_complete"}

def valid_shape(value):
    return (type(value) is dict and set(value) == FIELDS
            and all(type(value[k]) is str and value[k] for k in FIELDS - {"rules"})
            and type(value["rules"]) is dict and set(value["rules"]) == RULES
            and all(type(v) is str and v for v in value["rules"].values()))

def fingerprint(value):
    # Fixture-local deterministic representation of simple string maps.
    # Not a general cross-language JSON canonicalizer.
    data = json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()

# Simulates the policy owner's registry at approval time, independent
# of subsequent retrieval results. In a real service authenticate it.
TRUSTED = (
    (date(2026, 11, 1), "returns-v1", fingerprint(OLD)),
    (date(2026, 12, 1), "returns-v2", fingerprint(NEW)),
)

def route(desk, day, seal, intake_complete, excerpt):
    if type(day) is not date:
        return "check_receipt_date"
    if desk != "returns":
        return "request_applicable_note"
    valid = [entry for entry in TRUSTED if entry[0] <= day]
    if not valid:
        return "request_applicable_note"
    if not valid_shape(excerpt):
        return "request_complete_note"
    effective, version, expected = valid[-1]
    if (excerpt["desk"], excerpt["version"], excerpt["effective_from"]) != (
            desk, version, effective.isoformat()):
        return "request_applicable_note"
    if fingerprint(excerpt) != expected:
        return "request_approved_note"
    if seal == "intact":
        key = "intact_complete" if intake_complete is True else "intact_pending"
    else:
        key = "torn" if seal == "torn" else "unchecked"
    return excerpt["rules"][key]

def checks():
    nov, dec = date(2026, 11, 30), date(2026, 12, 1)
    changed = deepcopy(NEW)
    changed["rules"]["torn"] = "return_to_shelf"
    cropped = deepcopy(NEW)
    del cropped["rules"]["torn"]
    reordered = dict(reversed(list(deepcopy(NEW).items())))
    reordered["rules"] = dict(reversed(list(reordered["rules"].items())))
    same_label_old_action = deepcopy(NEW)
    same_label_old_action["rules"]["torn"] = "supervisor"
    cases = [
        ("returns", dec, "torn", True, NEW, "inspection"),
        ("returns", nov, "torn", True, OLD, "supervisor"),
        ("returns", dec, "torn", True, changed, "request_approved_note"),
        ("returns", dec, "torn", True, same_label_old_action, "request_approved_note"),
        ("returns", dec, "torn", True, reordered, "inspection"),
        ("returns", dec, "torn", True, cropped, "request_complete_note"),
        ("returns", dec, "torn", True, OLD, "request_applicable_note"),
        ("returns", nov, "torn", True, NEW, "request_applicable_note"),
        ("returns", None, "torn", True, NEW, "check_receipt_date"),
        ("returns", "2026-12-01", "torn", True, NEW, "check_receipt_date"),
        ("dispatch", dec, "torn", True, NEW, "request_applicable_note"),
        ("dispatch", dec, "torn", True, {**NEW,"desk":"dispatch"}, "request_applicable_note"),
        ("returns", date(2026,10,31), "torn", True, OLD, "request_applicable_note"),
        ("returns", dec, "torn", True, {**NEW,"owner":"different"}, "request_approved_note"),
        ("returns", dec, "torn", True, {**NEW,"source":"wrong source"}, "request_approved_note"),
        ("returns", dec, "torn", True, {**NEW,"effective_from":"2026-11-01"}, "request_applicable_note"),
        ("returns", dec, "torn", True, {**NEW,"desk":"dispatch"}, "request_applicable_note"),
        ("returns", dec, "torn", True, {**changed,"digest":fingerprint(changed)}, "request_complete_note"),
        ("returns", dec, "torn", True, {**NEW,"owner":""}, "request_complete_note"),
        ("returns", dec, "torn", True, {**NEW,"rules":[]}, "request_complete_note"),
        ("returns", dec, "torn", True, None, "request_complete_note"),
        ("returns", dec, "torn", True, {**NEW,"rules":{**NEW["rules"],"torn":False}}, "request_complete_note"),
        ("returns", dec, "intact", None, NEW, "finish_intake"),
    ]
    for *args, expected in cases:
        actual = route(*args)
        assert actual == expected, (args, expected, actual)
    count = 0
    for seal, complete, candidate in product(("torn", None, "intact"),
                                            (True, False), (NEW, changed)):
        # Independent expected mapping, not generated by route.
        expected = {("torn", True): "inspection", ("torn", False): "inspection",
                    (None, True): "check_seal", (None, False): "check_seal",
                    ("intact", True): "return_to_shelf",
                    ("intact", False): "finish_intake"}[(seal, complete)]
        if candidate is changed:
            expected = "request_approved_note"
        assert route("returns", dec, seal, complete, candidate) == expected
        count += 1
    print(f"{len(cases)} named and {count} combined note checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected: `23 named and 12 combined note checks passed`. Reordered keys do not change the meaning. A copied edition number with a different action, a changed owner or a different source reference cannot justify the routing recommendation; a self-declared fingerprint is not accepted. The outdated edition and unavailable receipt date still hold their own decisions. The trusted registry is a prepared fixture, not a real signature or access-control system. Recalculating the expected fingerprint from untrusted retrieved data defeats the check. A real system needs authenticated owner-controlled publication, strict parsing and version management, and must separately test the visible human prose and actual retrieved text; this test proves neither semantic equivalence nor a business right to execute an action. No search engine, model or live returns system is used.

## A 45-minute experiment on DK Harlanau Labs

Pick one long article (for example, a SAP integration explanation). Before rewriting, prepare **ten questions**: three direct facts, three comparison questions, two failure diagnoses, two "not enough information" cases.

Record: correct page in top three, correct answer, source citation, unsupported claims, and reading time. Split the page into useful sections, improve headings and examples, but keep its canonical URL. Run the exact same questions again.

**Success:** readers and retrieval find the answer more reliably; no needed nuance is removed. **Failure:** fewer words but worse diagnoses, broken links or lost source ownership.

Try a handoff with two people: one edits the exception; the other uses search to check what changed. If they see different advice, fix the route back to the source before adding more documentation.

**Architect question:** Should a documentation team optimize only for agent consumption because traffic is changing? Defend a design where the human author, automated checks and readers each have a clear role.

Further reading: [AI Ready — Data & RAG](/labs/ai-ready/data-rag/) · [Prompt and Context](/labs/ai-ready/engineering/prompt-context/) · [Source transcript](https://ainotes.us/summary/most-of-your-docs-readers-are-now-ai-agents-hahnbee-lee-mintlify-lincoln-murr).

**Remember:** Keep the rule, its exception and its owner together.

**Source boundary:** Traffic and product direction are speakers' accounts. The SAP documentation contract and returns cases were created for practice. The offline replay checks the provided editions and excerpts only.

*Editorial review covers the educational reasoning and practice examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-29">2026-12-29</time><span>Added independently verified structured-note identity, including a same-edition wrong-action example and 35 local fixture checks. The original decision and date exercise remains. No real service or model run claimed.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken lesson around the same returns desk and added a replay for effective dates, missing exceptions and note ownership.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a returns decision, search excerpts, effective dates and the difference between an editorial and a policy change.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Explained the difference between a documentation edit and a policy change, and added a five-minute exercise to check that moving an exception closer does not change the rule.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a torn-seal example to show why a rule and its exception should be found together.</span></li>
</ul>
