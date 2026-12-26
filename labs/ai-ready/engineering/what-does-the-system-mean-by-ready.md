---
layout: default
title: "What Does the System Mean by Ready?"
description: "Use one order to separate reservation, release policy and user permission. Practise replacing an ambiguous ready flag with three answers you can test."
permalink: /labs/ai-ready/engineering/what-does-the-system-mean-by-ready/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-26
review_method: "Editorial read-aloud and primary source review; original seven-case and twelve evidence checks rerun, plus local OWL RL inference and SHACL validation using prepared RDF graphs. Diagram inspected. No ERP, model, external graph service or release transaction was run."
evidence_review_mode: selective_or_heuristic
search_intent: "separate business meaning decision rules and action permission in an AI workflow"
career_impact: mapped
primary_topic: ai-architecture
career_skills: [ai-data-governance, ai-agents-mcp, ai-evaluation]
hide_global_cta: true
tags: [engineering, architecture, ontology, decision-model, ai-evaluation]
source_links:
  - title: "W3C — OWL 2 Primer"
    url: https://www.w3.org/TR/owl2-primer/
  - title: "W3C — Shapes Constraint Language (SHACL)"
    url: https://www.w3.org/TR/shacl/
  - title: "OMG — Decision Model and Notation"
    url: https://www.omg.org/spec/DMN/
  - title: "RDFLib — pySHACL"
    url: https://github.com/RDFLib/pyshacl
  - title: "OWL RL — DeductiveClosure"
    url: https://owl-rl.readthedocs.io/en/latest/stubs/owlrl.DeductiveClosure.html
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--what-does-the-system-mean-by-ready.json"
semantic_links:
  - type: "same_domain"
    title: "Give the Pilot a Stop Rule"
    url: "/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/"
  - type: "same_domain"
    title: "What Should Drive the Next Change?"
    url: "/labs/ai-ready/engineering/what-should-drive-the-next-change/"
  - type: "same_domain"
    title: "When the Record Is Not Enough"
    url: "/labs/ai-ready/engineering/when-the-record-is-not-enough/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
# ai-discovery-managed:end
---
# What Does the System Mean by Ready?

**Give each business state one clear meaning. A fact about an order, a decision about the order, and permission to act on it are three different things.**

A dispatch department wants to introduce an AI assistant. Its first task sounds simple: tell an operator whether an order is ready. The warehouse has set aside all ten filters for an order. A service returns the word ready. The assistant gives a confident answer. The operator asks for the shipment to be sent. Only then does the team discover that finance has placed the order on credit hold.

The warehouse did not necessarily make a mistake. Its application used ready to mean that the required stock had been reserved. The dispatch desk used ready to mean that the order could be released. And a supervisor might use it to mean that they personally have permission to request release. These are three different questions. The same word answered each one, and the AI assistant could not see the difference.

When we talk about AI engineering, we often discuss models, prompts and retrieval. But this problem begins before any of those choices. The assistant needs to understand the terms used in a business process, and the application needs to enforce their meaning. A large language model can produce a fluent explanation from an ambiguous flag. That does not make the flag less ambiguous.

## Start with a business glossary that can change a design

Bring a warehouse representative, a finance representative and a dispatch supervisor into the same workshop. Instead of trying to define every term in the enterprise, start with one order and a few variations of its state.

For the first order, all the filters are reserved and finance has no hold. For the second, there is enough stock, but finance has placed a hold. For the third, the credit service has not answered us yet. For the fourth, the order is eligible but the person looking at it is not allowed to release it. If every team still describes all four orders with a single ready field, we have not finished the workshop.

Write down the separate questions and the owner of each. The reservation service tells us whether enough stock is set aside for the order, according to the agreed definition of reservation. The finance service tells us the credit state. A release policy decides whether those facts satisfy the agreed business conditions. The access control service establishes whether the current requester has permission to request the action. These owners can share identifiers and information without sharing responsibilities.

An important detail is that a reservation is not just a number. Ten filters are enough for our order only if those units correspond to the correct item, unit of measure, warehouse or allocation scope and the correct order. Another customer may also have ten filters reserved. That record is not evidence for ours. A business glossary becomes useful when it helps us decide what a valid relationship must mean.

It also helps to identify the lifetime of each fact. The credit response may be true when we fetched it and no longer true when the operator requests release. The same is possible for the stock reservation and the user's permissions. A model might remember yesterday's answer. The business system must answer today's question.

## What an ontology actually adds

An ontology is a way to describe concepts and the relationships between them with a defined vocabulary. In our case, I might start with an order, an order item, a reservation, a product and a release decision. A reservation refers to an order item and a quantity of product. A release decision refers to the order, the applicable rules and the evidence used to make the decision. Notice that these are not simply five words in a glossary. They are the things we need to distinguish and the relationships we need to preserve.

A semantic model can be expressed with familiar data structures. We could use a relational database with an order item identifier on every stock reservation. We could define a typed application contract that requires a reservation to identify its source and the item it belongs to. If multiple systems exchange the same concepts and relationships, a formal ontology can help express shared definitions and support reasoning over them.

Resource Description Framework, or RDF, is a standard way to represent data as relationships. For example, reservation R42 belongs to order item I7. Each relationship has a subject, a property and a value or another resource. OWL, the Web Ontology Language, adds formal ways of describing classes and properties and expressing relationships among concepts. Its defined semantics allow software to derive some conclusions from the statements and rules in the ontology. SHACL, the Shapes Constraint Language, can validate RDF data against defined requirements.

There is one thing none of those standards can establish by itself. An ontology cannot establish that a physical warehouse currently holds ten filters merely because the concepts are well defined. A graph validator can check that a reservation has an order-item link. It cannot independently establish that someone scanned the right carton, that the link reflects the correct business object, or that the source is still current. Those are evidence and operational questions.

There is a second distinction that matters when using formal semantic models. A missing fact in an open-world reasoning system does not in general establish that the opposite fact is true. If the graph does not contain a credit hold, we cannot automatically conclude that there is no hold. A data-validation rule might require the credit state to be present, and the business decision must specify what to do when it is not available. Defining missing information is as important as defining a successful case.

## Give the reasoner and the validator different jobs

Let us put the ontology to work before we introduce an agent. The finance application has a relationship called finance credit state. Our shared vocabulary uses a more general relationship called credit state. If the finance team confirms that its relationship is a special case of the shared one, we can represent that agreement in the ontology. An inference engine can then derive the shared relationship from a finance observation. For order A7, a finance state of clear supports a shared state of clear.

The direction of that mapping matters. The shared state might also contain observations supplied by other applications. We cannot infer that finance issued all of them. In the small graph we will build, the mapping goes in one direction, from the more specific relationship to the general one. We keep the original finance observation and the derived relationship separate so we can explain where the conclusion came from.

What if the finance observation is absent? The inference engine has no positive fact from which to derive a credit state. It does not create a clearance simply because there is no recorded hold. An architect can now ask a more precise question. Does our application have the information it requires at the point where it makes a decision?

That question belongs to a validator. A SHACL shape can require order A7 to have exactly one value for the shared credit state, and require that value to be either clear or hold. A missing value fails. Two different values fail as well. A value called ready fails even though it looks familiar. We know what the consumer of this data needs, so we can express a test that rejects an incomplete or incompatible input.

Here is the distinction I find particularly useful. A graph with a confirmed hold can pass the validation. It contains exactly the kind of information we requested. The business rule will still block the order. Validation tells us whether the input meets the contract. It does not tell us whether the business outcome is favourable. If the graph fails validation, our small decision service treats that credit information as unknown. A known shortage may still block release, independently of the credit check.

In the exercise, we will run real local graph software against prepared records. RDFLib holds the triples, an OWL RL reasoner derives the agreed relationship, and pySHACL checks the required values. A short Python function turns the accepted credit state and the separate reservation result into an eligibility decision. The assistant receives those results, not an instruction to find a plausible meaning in an arbitrary graph. For a single stable interface we may not need a formal graph at all. When several producers really do use different vocabularies, the shared meaning and the validation contract can be changed and tested separately from the release policy.

A real connector must still establish where a fact came from, which order it applies to and when it was observed. The shape we just described has no such proof built into it. A carefully constructed false statement could pass. Keep the validation and inference results as evidence about the input, not as evidence that somebody has performed the business action.

<figure>
  <img src="/assets/img/learning/ai-engineering/semantic-gate.svg" width="480" height="400" loading="lazy" decoding="async" alt="OWL RL derives a shared credit relationship from a specific finance relationship; SHACL checks exactly one recognized state; release policy keeps a valid hold blocked, and action authority remains separate.">
  <figcaption>A conforming credit record can still block release. A missing or conflicting record supplies no usable credit state to the policy.</figcaption>
</figure>

## From an agreed meaning to a decision

We now have a correctly matched, current reservation for all ten filters. We know what that means. We still do not know whether the dispatch team may release the order. That question is answered by a policy.

Start with a deliberately small decision model. If there is a known credit hold, the order is blocked. If there is a known shortage, it is also blocked. If there are neither known blocks nor enough current evidence to establish all the required facts, the result is unknown. If all required facts are positive under this exercise's policy, the order is eligible. The policy can therefore establish a known block even when another required fact is missing. It does not need to wait for a stock answer before reporting a confirmed credit hold.

Decision Model and Notation, or DMN, is useful when business rules need to be expressed and reviewed in a shared, structured form, including decision tables. For our small example, a few lines of code and explicit tests are enough. As the policy grows, a decision table can help the warehouse and finance owners review the conditions. But I would still ask how overlapping rows are handled, what an absent input means and exactly which rule version applies. A rules engine is not a replacement for defining the business rule.

A new policy becomes active on Monday. It adds a second finance condition. A decision that was eligible on Friday under the old rule is not automatically an eligible decision on Monday. Store the rule version with the result, together with references to the input facts and their observation times. This record is useful when explaining what happened earlier. It is not a permission to reuse the old conclusion on a new request.

We can also make the system easier to change by giving each decision a narrow interface. For example, reserve stock might have its own API; assess release eligibility might have a separate endpoint that reads the required facts; the actual release request might go to the authoritative transactional service. The assistant can call a permitted read-only assessment and explain the response. I would not give a model unrestricted database access and ask it to infer the rules from table names.

## The result belongs to a person, a record and a time

The finance hold now clears. A support analyst and a dispatch supervisor can see the same eligible order. The analyst has read access, but only the supervisor is allowed to request release. The policy has not changed when the requester changes. The action permission has.

The application should expose these three results separately: reservation status, release eligibility and whether this requester may request release. A fourth element belongs to the actual action result: has the authoritative system processed the request? A preview or permission does not prove that the system committed the business change.

At the boundary, the service should check the current identity, permissions, relevant order revision and applicable business conditions. If a permission or a material fact has changed, the earlier assessment must not be accepted as the final decision. The exact way to avoid conflicting changes depends on what the particular transactional system supports. A version check or a fresh assessment can help identify stale input, but a last-minute check that is separate from the business transaction does not eliminate every race. I would look for a supported business operation that performs the required checks where the effect is actually committed.

Return to the AI assistant. Its job is to generate the human explanation from these named outputs and their allowed evidence. It could say: the ten filters are reserved; finance still has a hold; the order cannot be released. If the credit data is unavailable, it should say so rather than conclude that finance approved it. This gives the language model a useful role. It translates defined business results into an explanation, without being the source of the results or the authority to act.

The first acceptance requirements are quite simple. Show that the same reservation can be sufficient for a blocked order. Show that two people can see the same eligible order but have different action permissions. Show that an expired or unrelated source record cannot establish readiness, even when its value is convenient. Finally, demonstrate that no decision preview is reported as completed release. None of these checks requires a powerful model. They require a well-defined system.

A common question in an architecture interview is whether we need a graph database, an ontology engine or an AI agent to solve this type of problem. I would answer with the requirements rather than a product list. First agree on the business meaning and identity. Then choose the simplest representation that preserves it. Add a formal ontology when shared definitions and reasoning across systems justify it. Add a decision model when business rules need to be owned and reviewed independently. Let the language model explain or help explore evidence. Keep decisions and mutations under the corresponding application authority.

The memory cue is **fact, rule, authority, result**. Ask what is true, what the policy concludes, who may act, and what actually happened. When a project exposes those four answers, an architect can explain a difficult business process without confusing a confident description with a completed transaction.

---

## After listening: build the smallest useful semantic layer

**Problem.** A single flag makes three teams agree for the wrong reason. If warehouse writes `ready=true` after reservation and dispatch treats it as permission, the interface has lost the credit decision and the identity of the person requesting release. A second label in the UI will not fix that contract. Return the three answers separately so each caller can use the one it needs.

**Operating context.** The packing lab has a narrow classroom meaning of ready: a current reservation covers the order. This exercise adds a separate question about release policy, then checks whether a user may request release. Assume the facts have already been matched to the right order and passed the [evidence checks](/labs/ai-ready/engineering/when-the-record-is-not-enough/).

~~~text
Reservation record -> Is there enough stock set aside for this order?
Reservation result + credit state -> Does the release policy allow it?
Policy result + user permission -> May this user request release?
~~~

**Worked example.** All ten filters are reserved, and there is no credit hold. Release is eligible under the exercise policy. A read-only user sees those same results, but the application doesn't let that user request release. Now keep the user and amount fixed and add a credit hold. The reservation stays sufficient; the policy result changes to blocked. No permission check can turn a blocked order into an eligible one.

Start with three named fields and a small rule in code. If teams genuinely need to share a model across systems, [OWL](https://www.w3.org/TR/owl2-primer/) can describe classes and relationships. If they already exchange RDF, [SHACL](https://www.w3.org/TR/shacl/) can check, for example, that a reservation has an order link. [Apache Jena](https://jena.apache.org/documentation/shacl/) can run that check. A valid link is not necessarily the right link; the application still needs to match the record to this order. When business owners need to review a growing set of policy combinations, consider a [DMN decision table](https://www.omg.org/spec/DMN/) and specify what happens when multiple rows match. Don't introduce a graph or a rules engine just to replace three clear field names.

Download [the Python exercise](/assets/examples/ai-readiness-contract/readiness_contract.py) and run:

~~~bash
python3 readiness_contract.py
~~~

Before running it, predict the three answers for `read-only-user`, `credit-hold` and `hold-not-checked`. The program checks seven cases against written expected outcomes. Then find `known-block-missing-stock`. Why can the policy report a known block while the reservation remains unknown? Finally, try combining all three outputs into one `ready` flag and explain what a support analyst would no longer be able to tell from it.

**Constraints.** The example assumes one order and three inputs. An actual release service needs to recheck current policy and permissions when the request arrives; it must not rely on a cached assistant answer. The script checks the logic only. It does not call an ERP, run OWL or SHACL, or release an order.

**Follow the course:** [Decision Models Before LLMs](/labs/ai-ready/video-lessons/decision-models-before-llms/) · [Decision tables for SAP teams](/atlas/sap/development-patterns/decision-table/) · [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/) · [AI Engineering course](/labs/ai-ready/video-lessons/).


## After listening: identify a fact you can actually use

Take a credit record from order A7, then a record from order B7 with the same value. A decision for A7 must not accept the second record. Next, inspect a record that expired at 20 and evaluate the request at exactly 20. Its former value is no longer current. Finally, compare a release preview under rule version 3 with a new evaluation under rule version 4, even if both say eligible.

Save the example as `fact_boundary.py` and run `python3 fact_boundary.py`. It uses a deliberately simple clock, explicit source labels and an exercise rule. In an actual application, source identity comes from a trusted connector rather than a label supplied by a model, time from a trusted clock, and the policy and current permissions from authoritative services.

~~~python
"""Offline illustration of source identity, freshness and rule ownership."""
from dataclasses import dataclass

@dataclass(frozen=True)
class CreditEvidence:
    order: str
    source: str
    hold: bool
    observed: int
    expires: int

def credit_for(order, record, now):
    if (record is None or record.order != order
        or record.source != "finance"
        or not record.observed <= now < record.expires):
        return None
    return record.hold

def preview(order, reservation, credit, now, rule_version):
    hold = credit_for(order, credit, now)
    if reservation == "short" or hold is True:
        decision = "blocked"
    elif reservation != "sufficient" or hold is None:
        decision = "unknown"
    else:
        decision = "eligible"
    return order, rule_version, decision

def may_request(p, current, permitted):
    # A preview is never a posting. Reassess before requesting.
    return permitted and p == current and current[2] == "eligible"

if __name__ == "__main__":
    clear = CreditEvidence("A7", "finance", False, 10, 20)
    held = CreditEvidence("A7", "finance", True, 10, 20)
    other = CreditEvidence("B7", "finance", False, 10, 20)
    wrong = CreditEvidence("A7", "warehouse", False, 10, 20)
    p = preview("A7", "sufficient", clear, 15, 3)
    assert p == ("A7", 3, "eligible")
    assert preview("A7", "sufficient", other, 15, 3)[2] == "unknown"
    assert preview("A7", "sufficient", wrong, 15, 3)[2] == "unknown"
    assert preview("A7", "sufficient", clear, 20, 3)[2] == "unknown"
    assert preview("A7", "sufficient", clear, 9, 3)[2] == "unknown"
    assert preview("A7", "unknown", held, 15, 3)[2] == "blocked"
    assert preview("A7", "short", None, 15, 3)[2] == "blocked"
    assert may_request(p, p, True)
    assert not may_request(p, p, False)
    assert not may_request(p, preview("A7", "sufficient", held, 15, 3), True)
    assert not may_request(p, preview("A7", "sufficient", clear, 15, 4), True)
    assert not may_request(p, preview("B7", "sufficient", other, 15, 3), True)
    print("12 illustrative evidence-boundary checks passed")
~~~

This is a local check of the preview boundary, not evidence of transactional release, distributed locking, graph validation or live SAP authorisation. To challenge it, remove the order identity check and observe that another order's matching record would now be accepted. Remove the expiry check and the exact-boundary case becomes unsafe. The authoritative write service must still enforce its own business checks.

## After listening: run the actual inference and validation engines

The earlier two exercises use Python decisions with prepared inputs. This one runs an RDF graph through a small OWL RL forward-chaining reasoner and an actual SHACL validator. The graph contains only prepared facts about the same toy dispatch decision. The rule is a single directional subproperty relationship, not a complete enterprise ontology. The validation target is explicitly order A7, even if it has no credit triples; targeting only nodes that happen to be returned by a query could otherwise hide missing data. The graph shape describes one required property rather than closing every possible property in the graph.

Use Python 3.12 and a local virtual environment. These package versions were used for the exercise on 26 December 2026; no account, external graph endpoint or model is required. Download the dependencies once from the normal package index. The runtime uses only local prepared data.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install rdflib==7.6.0 owlrl==7.6.2 pyshacl==0.40.2
~~~

Save the following as `semantic_gate.py` and run `python semantic_gate.py`. The application separates the asserted graph from its inferred copy. It then checks the copy without requesting a second inference pass. The selected SHACL constraint components explain why missing, conflicting or unrecognised values fail; a conforming hold remains a valid input to the rule. A real implementation would also use trusted source identity, order revision and freshness checks from the preceding exercise.

~~~python
from rdflib import Graph, Namespace, RDF, RDFS
from owlrl import DeductiveClosure, OWLRL_Semantics
from pyshacl import validate

EX = Namespace("https://example.org/dispatch/")
SH = Namespace("http://www.w3.org/ns/shacl#")

SHAPES = """
@prefix ex: <https://example.org/dispatch/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
ex:CreditShape a sh:NodeShape ;
    sh:targetNode ex:OrderA7 ;
    sh:property [
        sh:path ex:creditState ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:in (ex:Clear ex:Hold)
    ] .
"""
shapes = Graph().parse(data=SHAPES, format="turtle")


def make_graph(*facts):
    graph = Graph()
    # The finance term is more specific than the shared term.
    graph.add((EX.financeCreditState, RDFS.subPropertyOf, EX.creditState))
    for subject, predicate, value in facts:
        graph.add((subject, predicate, value))
    return graph


def expand(raw):
    graph = Graph()
    for triple in raw:
        graph.add(triple)
    DeductiveClosure(OWLRL_Semantics).expand(graph)
    return graph


def check(graph):
    ok, report, _ = validate(
        graph, shacl_graph=shapes, inference="none",
        advanced=False, do_owl_imports=False
    )
    # Only a conforming graph supplies the required credit state.
    values = list(graph.objects(EX.OrderA7, EX.creditState))
    credit = values[0] if ok and len(values) == 1 else None
    causes = set(report.objects(None, SH.sourceConstraintComponent))
    return ok, credit, causes


def release_policy(stock, credit):
    if stock == "short" or credit == EX.Hold:
        return "blocked"
    if stock != "sufficient" or credit != EX.Clear:
        return "unknown"
    return "eligible"


def assess(raw, stock, permitted):
    _, credit, _ = check(expand(raw))
    decision = release_policy(stock, credit)
    # This is permission to request, never a committed release.
    return decision, decision == "eligible" and permitted is True


# 1. Known finance state expressed with a more specific relationship.
alias = make_graph((EX.OrderA7, EX.financeCreditState, EX.Clear))
assert (EX.OrderA7, EX.creditState, EX.Clear) not in alias
assert check(alias)[0] is False
derived = expand(alias)
assert (EX.OrderA7, EX.creditState, EX.Clear) in derived
assert (EX.OrderA7, EX.creditState, EX.Clear) not in alias
assert check(derived)[:2] == (True, EX.Clear)
assert assess(alias, "sufficient", True) == ("eligible", True)
assert assess(alias, "sufficient", False) == ("eligible", False)

# 2. Missing information and a record for another order.
missing = make_graph()
unknown = expand(missing)
assert not list(unknown.objects(EX.OrderA7, EX.creditState))
ok, credit, causes = check(unknown)
assert not ok and credit is None
assert SH.MinCountConstraintComponent in causes
assert assess(missing, "sufficient", True) == ("unknown", False)
assert assess(missing, "short", True) == ("blocked", False)
other = make_graph((EX.OrderB7, EX.financeCreditState, EX.Clear))
assert assess(other, "sufficient", True) == ("unknown", False)

# 3. Both clear and hold under one order: not a trustworthy input.
conflict = make_graph(
    (EX.OrderA7, EX.financeCreditState, EX.Clear),
    (EX.OrderA7, EX.creditState, EX.Hold)
)
ok, credit, causes = check(expand(conflict))
assert not ok and credit is None
assert SH.MaxCountConstraintComponent in causes
assert assess(conflict, "sufficient", True) == ("unknown", False)

# 4. Unknown code: one state alone is not enough to pass.
bad_code = make_graph((EX.OrderA7, EX.creditState, EX.Ready))
ok, credit, causes = check(expand(bad_code))
assert not ok and credit is None
assert SH.InConstraintComponent in causes

# 5. Valid structure can still encode a business block.
hold = make_graph((EX.OrderA7, EX.financeCreditState, EX.Hold))
assert check(expand(hold))[:2] == (True, EX.Hold)
assert assess(hold, "sufficient", True) == ("blocked", False)
assert assess(alias, "unknown", True) == ("unknown", False)
assert assess(alias, "short", True) == ("blocked", False)

print("22 semantic gate checks passed.")
~~~

**Expected result:** all 22 checks pass. Before expanding the specific finance relationship, the graph has no shared credit state and the shape fails. After expansion, clear is available for A7 and the shape conforms. The missing and conflicting cases do not supply a credit state. The hold case conforms but blocks release. A read-only requester cannot request release even when the policy result is eligible.

**Challenge:** remove the subproperty declaration and rerun. The assertion that the shared relationship is derived should fail. Make the shape allow zero or two values; the original missing or conflicting case must no longer pass its expected validation test. The purpose is to distinguish an inference failure from a contract failure and a business decision, not to force the model to answer every question.

**Boundary:** these are actual local graph-software checks, not proof of the source data, a full OWL consistency audit, live SAP authorization, inference performance at scale or transaction execution. No language model is called. Use the existing source-evidence exercise for matching and freshness and the authoritative service for the final write.

## Update log

- 2026-12-26: Tightened the spoken explanation, added a directional semantic mapping and a local OWL RL/SHACL exercise with 22 checks, kept both existing decision exercises, and added a three-layer sketch.

- 2026-12-24: Expanded the spoken explanation of ontology, decision policy, evidence identity and freshness, and action authority; retained the original seven-case exercise and added twelve illustrative identity, freshness, version and permission checks.
