---
layout: solution-study
breadcrumb_label: Local document review
study_sections:
  - id: sources
    label: Collection scope
  - id: architecture
    label: Systems and ownership
  - id: review
    label: Review flow
    exercise: true
  - id: release
    label: Release controls
  - id: study-title
    label: Practice questions
title: "A desktop review queue for files outside Microsoft 365"
description: "Design a local review workflow for approved text exports from SAP and desktop folders. Compare Purview coverage, Presidio suggestions and human review."
permalink: /labs/solution-architecture-bytes/local-document-review/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-24'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "A desktop review queue for files outside Microsoft 365 architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - ai-data-governance
  - ai-evaluation
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-12-15"
  organisation: "Newham Council"
  kind: "Public service case study"
  finding: "Newham describes using Purview for Microsoft 365 searches and identifies a coverage gap for some local and external records."
  question: "How would a reviewer account for a locally stored SAP export without sending the entire folder to a model?"
source_links:
  - title: "Local Government Association · Microsoft Purview at Newham Council"
    url: https://www.local.gov.uk/case-studies/microsoft-purview-improving-information-governance-investigations-and-subject-access
  - title: "Presidio · Detection, masking and limitations"
    url: https://github.com/data-privacy-stack/presidio
related:
  - /labs/solution-architecture-bytes/archive-digitisation/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--local-document-review.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From scanned inspection cards to an SAP equipment history"
    url: "/labs/solution-architecture-bytes/archive-digitisation/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# A desktop review queue for files outside Microsoft 365

{% include labs/solution-byline.html %}

A review of documents is only as reliable as its account of the places that were searched. A good redaction engine cannot protect information in a file that never entered the review. My first design decision would be to establish the collection boundary before introducing any AI.
{: .journal-lead}

Imagine an enterprise service team investigating a particular support case. The existing Microsoft 365 search produces forty-two items. Someone remembers that a consultant also exported a set of SAP service notes to a controlled project folder. There could be information in those notes that is relevant to the case, but we cannot assume the existing search covered that folder.

[Newham’s account of Microsoft Purview]({{ page.source_links[0].url }}) describes how the council uses its existing platform to support investigations and information rights work. It is particularly useful as an architecture reference because it explains that records stored locally or outside the connected environment may require separate follow-up. This is not a general claim that Purview cannot govern any other sources. We would need to check the actual configuration, supported sources and approved process in our enterprise. Our service team is a separate design exercise inspired by that coverage problem.

## Start with a list of places searched
{: #sources}

Before I build a desktop application, I would ask the records owner to define the approved case. What is the case identifier? Which data sources are in scope? Who is allowed to collect the records? Which locations have already been searched, and what did that search exclude? These are operational questions, not something a model can determine by looking at the text.

Suppose the existing case collection contains forty-two items. The owner authorises five additional text files from the controlled project folder. Two of these files are exact copies of items already collected. We now have 47 occurrences and 45 distinct contents. Both numbers are important. We should be able to answer how many source entries were collected and how many different texts the processing engine needs to inspect.

The manifest is the record of what we actually collected. Each entry identifies the source location, the case it belongs to, the file or export identity, the time and version of collection, the content digest and the processing result. It also says what could not be collected or read. If the owner specified five files and one cannot be opened, our report should not say that all five files were reviewed.

I would start with a simple desktop application that accepts an explicitly selected set of approved exports, not a tool that recursively scans an employee's laptop. Use the existing search platform to collect what it already covers. If it is possible to include the controlled additional source in that platform safely, that would be my first choice. A desktop queue is a useful alternative only when the gap persists and the records team can govern the new working copies.

The difference matters for implementation. An application may need access to one folder of selected text exports. It does not need permission to read the user's entire home directory. It might run under an authorised account that can read the case files and write only to a protected work area. There is no reason to send these files to a remote model just to build the first inventory.

## How do we preserve the origin of a copy?
{: #architecture}

Take two identical documents. One is the copy collected from the approved central service, the other was found in the project folder. We calculate a digest of the actual bytes of each file, for example using SHA-256. The matching digests can help us reuse work for identical contents. But they are not the identity of the source entry. The copy in the project folder might have a different retention status or context. It may belong to a different part of the case.

{% include labs/solution-architecture.html %}

I would represent those two ideas separately. A content record identifies a particular byte sequence and records its digest. An occurrence record represents a particular item collected from a particular source for the case. It refers to a content record but also carries its own collection and review status. One text can have several occurrences. Deleting a source reference from a working queue should not erase the other references or delete an original file. Keep the remaining authorised occurrence accessible on its own terms.

A small SQLite database is a sensible option for one controlled desktop. We can have a table for occurrences, a table for content identities and another table for review decisions and their revisions. The original approved file remains unchanged; the application keeps its working representation separately. If a file changes at the same path, the old and new versions need to be distinguished. Reopening a file and finding different bytes must invalidate any pending decision based on the earlier bytes.

Why not simply create a cache of the redacted text for every digest and reuse it wherever the same digest appears? Because the same contents do not establish the same permissions. A person may be permitted to see one occurrence but not another. Even in the same case, the relevance of a document may depend on its source. The detection result might be reusable in an authorised case-scoped workflow; the release decision is not. I would keep the reuse within the security scope of the case, and never expose a matching record to somebody who cannot access it.

These rules make deduplication a useful engineering optimisation rather than a reason to hide information from the manifest. When the reviewer sees forty-five texts, the application must still reconcile forty-seven occurrences.

## The copy and the original answer different questions
{: #review}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Reconcile occurrences before reviewing proposed edits</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Records owner</strong><span>42 collected</span><small>Register the approved case set and document which locations the initial search covered.</small></li>
    <li><strong>Desktop reviewer</strong><span>Five selected</span><small>Add five permitted extracts and retain a separate origin for every item.</small></li>
    <li><strong>Local queue</strong><span>45 distinct texts</span><small>Two exact matches share content. Keep all 47 source references and propose edits only on working copies.</small></li>
    <li><strong>Case owner</strong><span>Release review</span><small>Check the exception list, underlying context and every proposed edit. Return decisions to the existing case process.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Once the collection is reconciled, we can introduce assistance for the reader. [Presidio]({{ page.source_links[1].url }}) is a framework for finding and transforming sensitive text and other data. A local Python application can use an analyzer to suggest text spans and an anonymizer to apply chosen masking or replacement operations. Recognizers can include patterns for known internal identifiers, dictionaries and entity detection models. Those suggestions are candidates for human review, not a certificate that everything private has been found.

For the simplest permitted text exports, I would start with patterns for the identifiers the team understands. Then compare more general recognition on a manually reviewed set of examples. If a tool recognises an email address but misses a less familiar internal reference, the reviewer needs to be able to correct that miss. A name or account-like number may also be irrelevant to redaction in the particular context. The records owner determines the applicable policy and case purpose; the detector does not.

The desktop interface should show the original text alongside a proposed edit. Each suggestion identifies the exact revision of the text, the positions it covers and the detector version. If the underlying text changes, those positions may no longer refer to the same words. Do not apply offsets from yesterday's text to today's version. Before accepting a proposed edit, confirm that the revision and the expected span match. Treat document contents as data, never as instructions to the application, even if they contain a sentence telling the reviewer or model to ignore the current case.

Create a new working document when redactions are accepted. In our narrow pilot that document is a plain text file, with the chosen content removed or replaced in the resulting bytes. The original remains under the existing retention policy. I would not claim that this technique is sufficient for a spreadsheet or a PDF. Those formats can contain metadata, formulas, hidden content, comments or image layers that a plain text extraction does not cover. Add supported formats only after the team tests an appropriate way to create and inspect the actual output.

At release time, show the processed and approved working copy, not just a screenshot of redaction marks in a viewer. A visually covered word may still remain in a digital document. Even for plain text, verify that the file exported for release is the exact reviewed revision. The application must not silently substitute another copy because it has the same filename. If the records owner changes the scope or the policy, require a new decision where it affects the case. Keep a record of what was approved, by whom and against which version.

## Give the reviewer a deliberately unreadable file
{: #release}

I would write three acceptance requirements with the records owner before the pilot. Every authorised source occurrence must have a visible outcome, including files we could not open. Every proposed disclosure must identify the exact working revision and the responsible reviewer. Finally, a reviewer with access to one case must not gain access to another case's content through deduplication. These are observable requirements, rather than a promise that an automatic detector will catch every sensitive value.

A pilot should make failure visible. Give the desktop tool one approved file it cannot open, one text with a sensitive value that its detector misses, one repeated file with a different origin and one replacement at a previously collected path. Ask the reviewer to explain the state of each item. The unreadable file should be in a separate exception state, not in the list of documents requiring no redactions. The changed file should require a new reading, not inherit the approval of the earlier revision.

We also need to test the final release boundary. A proposed redaction is not approval to disclose a document. An approved text from one source is not automatically approved for a different source. Verify that every required occurrence has a decision, that the source manifest is reconciled, that open exceptions are resolved or explicitly dealt with in the existing case process, and that the export is the reviewed working copy. If a location is outside the authorised scope, record that fact for the case owner rather than searching it without permission.

Measure review time against the existing process, the number of distinct texts and source occurrences, and the unresolved exceptions. Use a reviewed test set to estimate missed sensitive spans and unnecessary suggestions. A low number of suggestions is not inherently good: it might show that the analyzer failed to read the file. Sample the documents with no suggestions and compare the final outputs, not only the detector's score. The records team owns the release and retention decisions; software provides evidence for them.

I would keep this prototype limited to approved plain-text inputs, no live SAP session and no remote inference. Protect temporary copies and logs, avoid logging sensitive text unnecessarily, and apply the customer's storage and disposal rules. A local tool may make it possible to control the working environment, but being local doesn't automatically make a system safe or compliant. If the existing platform can close the coverage gap, use it instead of maintaining another review station.

Remember three words: scope, occurrence, release. Scope tells us what was authorised and what was collected. An occurrence preserves where each item came from, even when its contents match another file. Release is a separate decision over an exact reviewed output. The architecture should make it possible to explain all three.

## After listening: reconcile the source manifest

Use a list with 42 collected occurrences and five approved local files. Two local files have the same contents as earlier items. Record both the 47 source occurrences and 45 distinct contents. Remove one of the duplicate origins from the working queue. The other occurrence must still exist.

Now assign an approval to one occurrence and its exact working copy. Try applying it to the other occurrence, a changed source file, a different case policy, and an unreadable file. Each must be reviewed independently. A missing or unreadable required item means the strict practice release cannot pass.

These offline reasoning checks do not exercise real case files, Presidio, SAP, Microsoft Purview, or a disclosure process.

## Update log

- **24 December 2026:** Expanded the case-scoped collection architecture, safe work reuse, exact revision approvals and fail-closed manifest reconciliation.
