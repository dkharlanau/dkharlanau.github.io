---
layout: blog
title: "The missing row in an AI comparison"
description: "A SAP Fiori comparison missed a required relationship view. A practical method for checking AI research against data, screens, user tasks and evidence."
slug: the-missing-row-in-an-ai-comparison
permalink: /blog/the-missing-row-in-an-ai-comparison/
date: 2026-12-09
author: "Dzmitryi Kharlanau"
language: en
category: "Working with AI"
tags:
  - ai-assisted-research
  - sap-fiori
  - business-partner
  - requirements-traceability
canonical_url: https://dkharlanau.github.io/blog/the-missing-row-in-an-ai-comparison/
status: needs_verification
verified: false
last_modified_at: 2026-12-09
robots: noindex,follow
sitemap: false
reading_time_minutes: 14
search_intent: "How to check AI research for missing requirements in a software comparison"
related_articles:
  - /blog/why-green-interfaces-still-produce-broken-business-processes/
reading_sections:
  - {label: "The feature the comparison missed", id: "the-feature-the-comparison-missed"}
  - {label: "Use the data model as a second checklist", id: "use-the-data-model-as-a-second-checklist"}
  - {label: "Check the mapping in both directions", id: "check-the-mapping-in-both-directions"}
  - {label: "A small test that challenges a broad claim", id: "a-small-test-that-challenges-a-broad-claim"}
  - {label: "Decide when the research is sufficient", id: "decide-when-the-research-is-sufficient"}
  - {label: "A skill and a prompt to reuse", id: "a-skill-and-a-prompt-to-reuse"}
  - {label: "Sources and their limits", id: "sources-and-their-limits"}
---

A long comparison can leave out the one feature that changes the decision. The sources may be real. Many individual statements may be correct. The missing requirement simply never gets a proper row.

I came across a case involving two SAP Fiori applications: **Manage Business Partner Master Data, F3163**, and **Manage Customer Master Data, F0850A**. An AI-assisted comparison collected documentation, limitations and SAP Knowledge Base Articles. Later, someone tried to use the customer application to see the BP relationships they needed. That view was not available in the configuration being examined, and the comparison had not made the gap clear.

What interests me is the research failure. How can an analysis look detailed while leaving an important question unanswered? More practically, how would I change the work so that the missing question becomes difficult to ignore?

The method I would use starts with three lists: what the user needs to do, what the data represents, and what the application exposes. Then I reconcile them in both directions.

## The feature the comparison missed

A phrase such as “supports partner relationships” would be too broad for this comparison. It sounds precise enough to fit in a table, but it can hide several different requirements.

A contact person, a general BP relationship and a customer sales-area partner assignment need separate checks. A screen showing contacts does not establish which other relationship categories a user can see. A list of ship-to assignments does not answer that question either.

SAP's own documentation gives reasons to be careful. [KBA 3523614](https://userapps.support.sap.com/sap/support/knowledge/en/3523614) describes contact relationship directions appearing differently between the Relationships and Contacts sections of F3163. [KBA 3428341](https://userapps.support.sap.com/sap/support/knowledge/en/3428341) describes missing relationship categories in that application's value help. Both previews include S/4HANA 2023 in their product scope. Neither supplies a complete comparison with F0850A.

That should change the research question from “Does the app have relationships?” to:

> Can the intended user display each required relationship category, with the related partner, direction and validity, in this application and release?

There is another boundary to preserve. The case above is a reported observation about a particular configuration. It does not prove that F0850A never exposes relationship-related functionality. In fact, [KBA 3555604](https://userapps.support.sap.com/sap/support/knowledge/en/3555604) names F0850A alongside F3163 and F1053A in a symptom about a BP relationship dropdown. Its preview does not settle the exact screen coverage, but it is enough to challenge a blanket statement about all installations.

An honest comparison has room for both facts: a required view was unavailable in the reported case, and the universal product claim remains unproven.

## Use the data model as a second checklist

My first improvement would be to build an inventory before comparing the applications. Starting with the underlying data gives the research another route to discover a forgotten concept.

For this case, `BUT050` and `BUT051` are useful starting points. SAP's legacy [BP Relationships extractor documentation](https://help.sap.com/saphelp_snc70/helpdata/EN/c6/8d80fc1597417787cf548d04216881/content.htm?no_cache=true) maps relationship category and validity to `BUT050`, and contact-related attributes such as department and function to `BUT051`. It also mentions other structures, including `BUT053` and address data. Even this small example warns against stopping after the two most familiar tables.

The following is a **seed inventory**, not a complete BP schema or a verified list of the tables used by either Fiori application. The historical extractor is a discovery source; current definitions and mappings must be checked against the installed release.

<div class="table-scroll study-table" role="region" aria-label="Business partner concepts and data anchors to investigate" tabindex="0" markdown="1">

| Business concern | Data anchors to investigate | Question to keep separate |
|---|---|---|
| BP identity | `BUT000`; relevant customer/BP mappings | Which identifier does this screen or service use? |
| General BP relationships | `BUT050`; category-specific structures | Which categories, directions and validity periods are exposed? |
| Contact relationship details | `BUT051`; associated communication and address data | Are these attributes of the relationship or of the person's own record? |
| Customer contact mapping | `KNVK`, `CVI_CUST_CT_LINK` | Does the expected customer/contact mapping exist? |
| Customer partner assignments | `KNVP` | Which sales area, partner function and repeated assignments are covered? |

</div>

The last two rows have their own evidence. [KBA 3761387](https://userapps.support.sap.com/sap/support/knowledge/en/3761387) describes relationships present in `BUT050` while entries are missing from `KNVK` and `CVI_CUST_CT_LINK`. [KBA 2904323](https://userapps.support.sap.com/sap/support/knowledge/en/2904323), for Public Edition, ties `KNVP` partner assignments to a customer and sales-area key. I use these sources to distinguish the concepts, not to transfer their release-specific behavior into the original case.

This is where the table approach helps. An inventory containing a separate row for general relationships would force the researcher to ask where those relationships appear in each application. The question would survive even if the first ten search results discussed only contact persons.

### A complete list of tables is still the wrong finish line

A table is an investigation anchor. It is not a promise about a screen.

One screen can combine several objects. One service can expose data that a particular screen never uses. A displayed value may be derived. Configuration, authorization, organizational scope and data state can change the result. A long list of tables can miss these conditions just as a long list of links can.

I would therefore define the inventory around **business concepts and operations**, with technical objects attached as evidence. For a broader BP comparison, I would deliberately review families such as identity, roles, addresses, relationships, customer organizational data, tax, classification, texts and attachments. Every family would receive a disposition: included, excluded with a reason, or still unresolved.

I would also check where each family came from. Was it suggested only by the model? Did it appear in the product documentation, the installed data model or an actual user scenario? Asking the same model for a longer list is useful for brainstorming; it is not an independent check that the list is complete.

## Write the decision before the comparison

“Compare these applications” leaves too much room for a convincing overview. A useful brief says what the comparison must decide.

For example:

> Select an application for a display-only customer review. The user must see all relationship categories included in the agreed scope, including a non-contact category. Record the exact release, launch target, application variant, role and data state. Creation and maintenance are outside this decision.

This gives the research a boundary. It also prevents a “yes” for viewing from silently becoming a “yes” for editing.

I would record the application identifier and technical target as well as the tile title. I would distinguish standard behavior from a local adaptation, and active data from a draft or governance workflow where that distinction matters. Missing details should be visible assumptions, not reasons to stop every useful part of the investigation.

The first output can be short: a decision sentence, essential requirements and explicit exclusions. If the request is still vague, use the [requirements elicitation workflow](/skill-hub/business-analysis/requirements-elicitation-working-skill/) to turn it into observable acceptance criteria. The detailed matrix comes after that.

## Check the mapping in both directions

For each important requirement, I want to trace five things:

1. **User action:** what must the person accomplish?
2. **Data meaning:** which objects, subtypes and records are needed?
3. **Service exposure:** what supplies the application, and with which restrictions?
4. **Screen behavior:** where does the information appear, and what can the user do?
5. **Runtime conditions:** which role, configuration, variant and data state were checked?

This is a chain of questions. It is not an assumption that every requirement has a neat one-to-one mapping to a table, API and screen.

### First pass: from the requirement and data to the screen

Take the requirement for a non-contact BP relationship. Identify the expected relationship and related partner, then investigate how the application could expose them. Find the relevant service, binding or documented behavior where access permits. Finally, locate the user interaction.

At each step, record the evidence or the missing link. If the service returns the record but the screen does not show it, that narrows the investigation. If the service does not return it, inspect its scope, filters and authorization before drawing a conclusion about the UI.

The researcher should be able to point at a row and say: “This requirement reaches this screen under these conditions,” or “This is the point where the evidence stops.”

### Second pass: from the screen back to the requirement

Now put the first inventory aside and inspect the relevant sections and actions in each application. Start from the actual screens or their release-specific documentation. For each section, ask what records it represents, which filters it applies, and which requirement it satisfies.

This reverse pass can discover a section that the initial data inventory missed. It can also reveal that a familiar label means something narrower than expected. A Contacts section may satisfy the contact requirement while leaving the general relationship requirement open.

Reconcile both passes. Investigate requirements with no proven screen, sections with no explained business meaning, and mappings that depend on an untested assumption. Keep useful out-of-scope findings in a separate list instead of quietly expanding the decision forever.

This borrows an established engineering idea. NASA's [guidance on bidirectional traceability](https://swehb.nasa.gov/spaces/7150/pages/16449675/SWE-059%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BRequirements%2Band%2BSoftware%2BDesign) explains tracing requirements and design in both directions, including the investigation of elements without a corresponding requirement. My adaptation here applies that discipline to a software comparison. It is a research method, not a NASA requirement for SAP projects.

## Keep capability and evidence in different columns

There are two separate questions: what can the application do, and how do we know?

I would avoid a single green “supported” cell. These example rows show why. They are illustrative entries, not test results for F3163 or F0850A.

<div class="table-scroll study-table" role="region" aria-label="Illustrative capability and evidence states" tabindex="0" markdown="1">

| Requirement | Capability finding | Evidence | Effect on the decision |
|---|---|---|---|
| Display one contact relationship | Supported under stated conditions | Observed with the intended role and test record | Closes this specific requirement |
| Display a required non-contact category | Unresolved | Only contact documentation has been found | Blocks an unqualified recommendation |
| Show relationship validity | Not observed in the tested setup | Recorded screen path and expected data | Investigate the cause; do not generalize absence |
| Maintain a category | Unsupported in a stated release | An applicable explicit product restriction | Accept the gap or choose another route |
| Edit data in a display scenario | Outside scope | No edit test performed | Makes no claim about write protection |

</div>

“Not found in search,” “not visible in this test” and “explicitly unsupported” must remain different findings. The source also needs a boundary: product edition, release, relevant configuration and what was actually readable. A public KBA preview can establish a symptom; it cannot establish a resolution hidden behind sign-in.

I also want contradictory evidence in the same record as the claim it challenges. KBA 3555604 belongs next to any broad claim about F0850A relationships. Hiding it in a long source list would make the comparison harder to trust.

## A small test that challenges a broad claim

Here is a synthetic display test I would prepare in an authorized test environment. It has not been executed for this article.

Use one organization, labelled **BP-A**, with a valid contact-person relationship to **BP-B** and a valid, required non-contact relationship to **BP-C**. These are explanatory labels, not real partner numbers. Establish the expected records and identity mappings through an approved reference view or read service.

Then open the same business object in both applications using the intended user role. For each relationship, capture the category, related partner, direction, validity and screen path. Repeat the relevant check from the other partner's perspective if the requirement includes that direction. Keep an expired relationship as a separate test when validity filtering matters.

The useful result is specific:

> The contact relationship is visible. The required non-contact relationship is not visible through the inspected path. The expected record has been confirmed. Service exposure and UI filtering still need to be distinguished.

That finding is already enough to prevent a confident “both apps cover the requirement.” It is not yet enough to explain the cause.

There are several possible next checks: a filtered service response, a category restriction, an identity mismatch, a different application variant, authorization, or a screen that simply does not expose the data. Choose the smallest check that separates the remaining explanations.

For a display-only design, keep security as a separate acceptance requirement. Seeing no Edit button proves a fact about that screen. Evidence that the intended identity cannot perform an unauthorized write must come from the relevant authorization and service behavior. Any such test needs explicit authorization and an appropriate environment; a display comparison does not itself authorize write attempts.

## Decide when the research is sufficient

The uncomfortable question is whether we can ever know that the inventory contains everything.

For an open-ended product, I would not promise that. I can make a narrower, useful claim: the analysis covers a named set of requirements, at a stated level of detail, using identified sources and tests. New evidence can still add a requirement or change a finding.

To make that boundary credible, I would cross-check the inventory against several starting points: business scenarios, product and data-model documentation, and application sections. I would review neighboring data families that are easy to confuse. I would keep exclusions and record what the reverse pass added.

A hypothetical result might read:

> Twelve requirements are in scope. All twelve have been investigated. Eight are confirmed in the target environment, two have applicable documentation only, one is unsupported within the stated scope, and one is unresolved. The unresolved requirement is essential, so the selection recommendation remains conditional.

This is more useful than “100% researched.” Investigation coverage, verified capability and completeness of the initial inventory are different things. A percentage based on twelve known requirements says nothing about an important thirteenth requirement that nobody listed.

My stopping rule would be practical: every essential requirement has an evidence-backed disposition; every important contradiction has been resolved or exposed; and every remaining unknown has a concrete effect on the decision and a next check. Research can finish with unknowns. An unconditional equivalence claim cannot ignore them.

When the evidence supports a choice, carry its conditions and accepted gaps into an [architecture decision record](/skill-hub/architecture/architecture-decision-record-working-skill/). Otherwise, a careful comparison can lose its qualifications as soon as somebody summarizes the decision.

## Give the second reviewer different work

There is a useful role for more than one AI agent, but I would separate their inputs and questions.

One agent can build the inventory from the domain and data model. Another can inspect application scope, screens and restrictions. A reviewer can then try to disprove the proposed recommendation using the source material and acceptance criteria.

If the second agent only reads the first agent's polished summary, it may inherit the same omission. I would ask it to identify a required scenario that the evidence does not close, a source that has been generalized too far, or a condition under which the recommendation changes.

Agreement between agents is not independent proof. Their value here is in finding missing questions and checking the trace, while the evidence still comes from documents and observed behavior.

## A skill and a prompt to reuse

I turned this workflow into **Research with Coverage**, a [portable agent skill](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills/skills/research-with-coverage). It includes a scope record, a capability matrix, an evidence ledger and a generalized SAP example. The package is designed to make gaps visible before the final recommendation is written.

The same approach applies beyond SAP. For a CRM comparison, inventory the relevant objects and operations. For an API migration, inventory endpoints, consumers and behavior. For a reporting tool, inventory measures, filters, permissions and expected decisions. The underlying question remains: which necessary capability still lacks evidence?

This is the prompt I would use to start:

```text
Use Research with Coverage to compare [applications or approaches]
for [specific decision].

Fix the product editions, releases, user roles, operations and
important exclusions. State reasonable assumptions explicitly.

Build separate inventories from:
1. business scenarios and acceptance criteria;
2. semantic objects, data structures and identity mappings;
3. documented or observed application sections and actions.

Trace essential requirements through data, service exposure,
screen behavior and runtime conditions. Check the mapping in
both directions and reconcile gaps, subtypes and unexplained items.

Search for restrictions and evidence that could overturn the
initial recommendation. Keep capability separate from evidence.
Do not treat missing search results as proof of absence, or table
and API availability as proof of a user-interface capability.

Return a concise decision, the coverage matrix, source boundaries,
contradictions and the smallest remaining checks. State the scope
of completeness. Do not recommend a candidate that fails an
essential requirement. Keep the recommendation conditional when
unresolved evidence could change the selection.
```

The skill cannot guarantee that nothing will be missed. It can make a particular failure much harder to hide: an important requirement reaching the conclusion without an adequate check.

I still want AI to do the heavy searching, organize evidence and challenge my assumptions. Before using its comparison to make a decision, I want to see the list it worked against, how that list was assembled, and the rows it could not close.

## Sources and their limits

Public sources consulted on **9 December 2026**. The SAP KBA previews below were read for their visible symptoms and product scope; no inaccessible resolution is implied. The case is generalized, and all proposed system tests are illustrative.

- [SAP KBA 3523614](https://userapps.support.sap.com/sap/support/knowledge/en/3523614): contact relationship presentation in F3163; preview, with S/4HANA 2023 in scope.
- [SAP KBA 3428341](https://userapps.support.sap.com/sap/support/knowledge/en/3428341): missing relationship categories in F3163 value help; preview, not a complete category inventory.
- [SAP KBA 3555604](https://userapps.support.sap.com/sap/support/knowledge/en/3555604): relationship dropdown symptom naming F0850A, F3163 and F1053A; useful counterevidence to a universal absence claim.
- [SAP Library: BP Relationships](https://help.sap.com/saphelp_snc70/helpdata/EN/c6/8d80fc1597417787cf548d04216881/content.htm?no_cache=true): historical extractor mappings; used as discovery anchors, not a current Fiori specification.
- [SAP KBA 3761387](https://userapps.support.sap.com/sap/support/knowledge/en/3761387): a relationship can be present while associated customer contact entries are missing; preview for S/4HANA and Private Edition.
- [SAP KBA 2904323](https://userapps.support.sap.com/sap/support/knowledge/en/2904323): customer partner assignments and sales-area scope; Public Edition context.
- [NASA Software Engineering Handbook, SWE-059](https://swehb.nasa.gov/spaces/7150/pages/16449675/SWE-059%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BRequirements%2Band%2BSoftware%2BDesign): bidirectional requirements/design traceability; the linked guidance was updated in 2017 and is used for its method, not as a current SAP compliance requirement.
