---
layout: solution-study
breadcrumb_label: Engineering drawing control
study_sections:
  - id: two-identities
    label: Version ownership
  - id: architecture
    label: Systems and ownership
  - id: issue-log
    label: Document flow
    exercise: true
  - id: coverage
    label: Quality measures
  - id: study-title
    label: Practice questions
title: "Which drawing belongs on an SAP maintenance order?"
description: "Design a controlled engineering repository around SAP S/4HANA Document Management. Trace equipment links, drawing revisions and work already in progress."
permalink: /labs/solution-architecture-bytes/engineering-drawings/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Engineering document control with SAP S/4HANA maintenance orders and drawing revision history"
career_impact: mapped
career_skills:
  - logistics-master-data
  - integration-ownership
  - delivery-release
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-03-02"
  organisation: "Cadent"
  kind: "Tender notice"
  finding: "The buyer asks for metadata on asset drawings, workflow automation and more reliable reporting on document quality."
  question: "A new drawing was released at noon. Which revision did the morning crew receive?"
source_links:
  - title: "Cadent · Statutory Technical Asset Repository tender"
    url: https://www.find-tender.service.gov.uk/Notice/018626-2026
  - title: "SAP S/4HANA Document Management · Status and history"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/212a1f53cd069354e10000000a4450e5.html
  - title: "SAP S/4HANA Document Management · Object links and new versions"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5b34dd52fd04bf66e10000000a441470.html
related:
  - /labs/solution-architecture-bytes/condition-monitoring/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--engineering-drawings.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From a sensor alert to an SAP maintenance decision"
    url: "/labs/solution-architecture-bytes/condition-monitoring/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# Which drawing belongs on an SAP maintenance order?

{% include labs/solution-byline.html %}

For engineering documents, the latest approved version is not necessarily the correct version for a particular job. I would build the solution around the relationship between the actual equipment, the approved document and the version that was issued to the person doing the work. A link to a file is useful, but a link alone does not establish that relationship.
{: .journal-lead}

Imagine a manufacturer with two identical-looking machines on a packaging line. Both originally used the same drawing, D fourteen, revision C. The first machine is retrofitted with a different assembly. Engineering approves revision D for the modified assembly. The second machine is still built to the old design, and a maintenance order has already been issued for it.

A technician opens the order on a tablet and finds the newest revision of D fourteen. Should the technician use it? The obvious answer would be yes, because it is newer and approved. But the new version describes a different physical assembly. If the document search simply chooses the most recent version, it may direct the technician to a drawing that is correct for another machine. This is a problem with applicability rather than a problem with the PDF viewer.

The [Cadent repository tender]({{ page.source_links[0].url }}) describes a need to improve drawing metadata and document workflows. That public requirement motivates this separate packaging-line example. It does not establish the buyer's chosen implementation. We are designing a controlled way to associate the right document with the right work, and to reconstruct what happened when a revision changes.

## What does “latest” mean on a work order?
{: #two-identities}

Let us separate the identity of a document from the identity of a physical object. Drawing D fourteen is the family of drawings for an assembly. C and D are approved revisions of that family. Equipment E seventeen is an individual machine with its own installation and modification history. A functional location identifies a position or part of the plant according to the maintained technical-object structure. The location may remain unchanged while a different equipment object or assembly is installed there.

That distinction explains why the old drawing can still be correct. Revision C might be approved for the original configuration and revision D for the retrofit. We are not dealing with the same applicability scope simply because both revisions belong to D fourteen. One drawing might cease to apply to all future work after a withdrawal. Another might remain valid for machines that have not yet been converted. The decision must follow the approved engineering change and the recorded equipment configuration.

Imagine two orders. M sixty-two concerns equipment E seventeen, which still has the original assembly. M sixty-three concerns equipment E twenty-two, which is about to receive the retrofit. At eight in the morning both orders receive revision C. At ten, the second machine has its configuration changed in accordance with the approved process. At noon, revision D is available for the retrofitted assembly. The engineering change might require the second order to be placed under review. It does not automatically make C invalid for the first order.

The useful design question is therefore not which version has the highest number. It is which approved version is applicable to the relevant technical object and task at a stated time. If both versions appear applicable and the rules do not identify a unique choice, a document system should surface the ambiguity. A search result might still show both documents, but the work instruction selection cannot silently choose one. The responsible engineering team must resolve the applicability.

Another distinction is the date of approval and the date of applicability. A file may be released before a modification is installed. Engineering may deliberately introduce a revision on a future effective date. The equipment record also needs a reliable history of the actual installed configuration. If the relevant change time is missing, a later observation of the machine cannot prove which configuration existed in the morning.

## Which revision left the document system?
{: #architecture}

A document repository needs to answer more than one question. When was the drawing approved? Which equipment and configuration was it approved for? Which exact file was issued to the maintenance order? And was there a later change that affected work in progress? Each question has a different source of evidence.

In this example, an existing engineering vault owns the approved drawing and the engineering decision about where it applies. A vault is a controlled repository, often connected to the engineering tools that manage design changes and original files. SAP S/4HANA Maintenance owns the maintenance order, technical-object identity, execution context and relevant work follow-up. SAP Document Management can represent a document through a document info record, commonly called a DIR, with its document identity, version, status, originals and object links. The exact document types, version rules, original storage and relationship behaviour depend on the implemented configuration.

{% include labs/solution-architecture.html %}

SAP's [status documentation]({{ page.source_links[1].url }}) describes current status and status history. The [object links documentation]({{ page.source_links[2].url }}) explains that configuration determines the allowable links and how they are handled for new versions. Those capabilities are useful foundations for document control. But a status history cannot, by itself, establish which assembly was installed when a job started. And copying the links from C to D does not prove D is applicable to every object previously associated with C.

I would first inspect whether the existing work package already retains the document key and issued version. Where standard document links and a controlled issue process provide enough reliable evidence, there may be little reason to build another document service. In a plant with an established engineering vault, I would avoid creating a second place where drawing content can be independently approved. A small integration can expose the approved reference, version and applicable scope while leaving approval with the existing owner. If there is no such vault, a design based on SAP Document Management may be appropriate, provided its lifecycle and storage mechanisms meet the requirements. Compare those options against the actual document approval and issue process rather than against a list of platform features.

For the integration, the approved document needs a key that identifies a particular version, not a link with the word latest in it. When the work package is issued, retain its order, operation if relevant, equipment identity, configuration reference, drawing identity, exact version, issue time and recipient or accountable role. Record the file digest if the approved process supports it. A digest is a short value calculated from the bytes of a file. It helps establish whether a retrieved copy matches the recorded content. It does not prove who approved it or whether it fits the equipment. The trusted approval record and applicability rule supply those facts.

A work package may contain several drawings or work instructions. We would store the identities of all required entries, not merely one attachment count. For this lesson we follow one drawing. The same reasoning applies to the complete package: each required document should be issued in the right version under the agreed process, and missing entries must be visible rather than treated as complete.

## What changed between 08:00 and noon?
{: #issue-log}

Let us walk through both orders. At eight, E seventeen and E twenty-two have their original assemblies. The responsible team issues the approved C drawing to each, and the issue log receives two separate entries. At ten, the second assembly changes. At noon, D is released and is effective for the modified configuration. The process should identify open work packages that may be affected by that change.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Order M62 and the moment a revision becomes relevant</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Engineering vault</strong><span>Revision C</span><small>Release the approved drawing for the original assembly and identify the applicable equipment.</small></li>
    <li><strong>Maintenance</strong><span>08:00 · M62</span><small>Issue C for equipment E17. Retain the order, recipient and revision reference.</small></li>
    <li><strong>Engineering change</strong><span>12:00 · D released</span><small>D covers retrofitted units. Find open packages and compare the installed variant with the change.</small></li>
    <li><strong>Work coordinator</strong><span>Review M62</span><small>Record whether to reissue or retain C under the approved procedure. Keep the original issue history.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The original issue to M sixty-two remains a historical fact. The approved applicability still points to C for the unchanged E seventeen under our assumptions. The work coordinator can submit that evidence to the responsible owner for any required review; the application must not imply an independent authorisation to continue work. The original issue to M sixty-three is also a historical fact, even though the second machine has changed. Its current applicability now points to D. A work coordinator needs to review the affected package, follow the approved change procedure and record the decision and acknowledgement. The system should never overwrite the old issue entry so that it appears D was sent at eight.

This is a simple but important distinction between a current view and an audit view. A current view asks what approved reference applies now. An audit view asks what was selected, issued and acknowledged at that earlier moment. If the application only stores a mutable document link, the two views can become indistinguishable. In a later investigation it may show the right drawing for today without telling anyone which one the crew actually received.

Now suppose the issue message is repeated because a worker did not receive a reply. A duplicate issue identifier with identical contents should not create another issuance record in our design. If that identifier arrives with a different version, recipient or file identity, treat it as a conflict. A deliberate reissue after approval is a new recorded operation linked to the prior issue, not an accidental retry with a new identifier. In a real integration, protect document issue identity and coordinate the record with any separate side effects, such as a delivery notification. The local practice only checks prepared issue records; it does not demonstrate safe delivery to a remote document system.

I would also ask about access during a network outage. A technician may need to open a work package in a part of the site where the vault is temporarily unavailable. One option is a controlled local copy containing the exact approved file, its applicability evidence, issue reference and a validity limit defined by the owner. The benefit is that the crew does not depend on continuous connectivity for every read. The risk is that a later withdrawal or access change might not reach the device in time. If the site's work procedure requires an online verification of release status, no cached copy can replace that verification.

For our demonstration, assume the current applicability check needs a reachable authoritative record. If the record is not available, the application returns unknown and escalates to the work owner; it does not approve a revision from an offline guess. The real decision about whether a permitted offline work package can be used belongs to the accountable engineering and site owners. This article and its code must not be used as physical safety instructions or authorisation to operate equipment.

## A perfect tagging score can hide the wrong drawing
{: #coverage}

When selecting a document management solution, it is easy to focus on metadata completeness. A report can show that every drawing is tagged with an equipment number, a document type and a revision. That may be a useful measure of administrative quality, but it does not establish that the associations are correct. An incorrect equipment number can be just as complete as a correct one. And a valid equipment link that remains after a retrofit may refer to an outdated applicability decision.

A better verification exercise selects a sample of real work-package references within an authorised test scope. Ask an independent reviewer to reconstruct which approved revision was issued, retrieve the exact content and explain why it applied to that particular equipment configuration at that moment. Then ask what happened after engineering released a change. Missing links, ambiguous applicability, stale approvals and mismatched copies need separate classifications. A hundred percent field-completeness score cannot distinguish them.

There is also a practical search design choice. An engineer may want to search for all drawings at a functional location to understand its history. That search can return several documents and versions. The issue process has a narrower task: select the exact authorised file that is applicable to a given equipment and work context. We can reuse the same underlying catalogue, but we must not reuse a broad search ranking as an approval rule. This is particularly important when an AI model helps people find documents.

A language model or visual recognition system may help classify older drawings, suggest metadata or extract a document number from a title block. These are useful ways to reduce manual indexing effort, especially when a large archive contains inconsistent filenames. The suggested association must be checked against approved records. An extraction error must not silently change the scope of an issued document. I would use deterministic identity, validity and approval checks to reject ambiguous results, with an engineer resolving exceptions. If the model produces a believable explanation without evidence of the installed configuration, it cannot be trusted to select a work instruction.

The pilot should include version C and D, an unchanged machine, a modified machine, a missing installation record and a delayed release or withdrawal. It should demonstrate how an earlier issued file can be retrieved unchanged and how a new approved version creates a review requirement only where it applies. Test duplicate and conflicting issue references, a corrupted copy, and an unavailable authority. Measure both how many packages contain complete references and how many can actually be reconstructed by an independent reviewer.

My mental model is identity, applicability, issue and change. Identity says which exact document we mean. Applicability says why it belongs to this equipment and work context. Issue says which approved content was actually provided, and change says what needs review when the situation evolves. A well-designed repository answers all four. That is more valuable than a perfect-looking list of links that nobody can trust when the work is already in progress.


## After listening: reconstruct the issued drawing and review a change
{: #verify-drawing-issue}

Run a local replay of one document family and two equipment configurations. Minutes are measured from midnight on one agreed day. C is approved and applicable to the original variant; D is effective and approved at noon for the retrofit. The old installation on E22 ends at 10:00. The provided installation and document histories are assumed to be complete and authoritative only when the input says so. The bytes are invented strings, not engineering drawings. A digest checks byte identity against the trusted issue and approval references, not approval, identity of a recipient or physical applicability by itself. This model does not grant permission to continue work, validate actual safety, check access, distribute a document, perform a SAP transaction or implement durable concurrent issue logging. Save as `drawing.py` and run `python3 drawing.py` (Python 3.10+).

```python
from dataclasses import dataclass, replace
from hashlib import sha256

def digest(data):
    return sha256(data).hexdigest()

@dataclass(frozen=True)
class Configuration:
    equipment: str
    variant: str
    start: int
    end: int | None

@dataclass(frozen=True)
class Drawing:
    family: str
    revision: str
    variant: str
    effective: int
    approved: int | None
    withdrawn: int | None
    fingerprint: str

@dataclass(frozen=True)
class Issue:
    key: str
    order: str
    equipment: str
    family: str
    revision: str
    minute: int
    recipient: str
    fingerprint: str

def choose(configurations, drawings, equipment, family, minute, complete):
    if complete is not True:
        return "authority unresolved", None
    variants = [c for c in configurations if c.equipment == equipment
                and c.start <= minute and (c.end is None or minute < c.end)]
    if len(variants) != 1:
        return "configuration unresolved", None
    available = [d for d in drawings if d.family == family
                 and d.variant == variants[0].variant
                 and d.approved is not None and d.approved <= minute
                 and d.effective <= minute
                 and (d.withdrawn is None or minute < d.withdrawn)]
    if len(available) != 1:
        return "drawing unresolved", None
    return "candidate", available[0]

class IssueLog:
    def __init__(self):
        self.entries = {}

    def add(self, issue):
        if issue.key in self.entries:
            return "duplicate" if self.entries[issue.key] == issue else "issue conflict"
        self.entries[issue.key] = issue
        return "recorded"

def verify_issue(issue, observed_bytes, configurations, drawings, complete):
    state, drawing = choose(configurations, drawings, issue.equipment,
                            issue.family, issue.minute, complete)
    if drawing is None:
        return state
    if drawing.revision != issue.revision:
        return "wrong historical revision"
    if drawing.fingerprint != issue.fingerprint or digest(observed_bytes) != issue.fingerprint:
        return "content mismatch"
    return "historical reference verified"

def review(issue, configurations, drawings, now, complete):
    state, drawing = choose(configurations, drawings, issue.equipment,
                            issue.family, now, complete)
    if drawing is None:
        return state
    if (drawing.revision, drawing.fingerprint) != (issue.revision, issue.fingerprint):
        return "changed reference; owner review"
    return "same reference; owner decides"

def run_checks():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    cfg = [Configuration("E17", "original", 0, None),
           Configuration("E22", "original", 0, 600),
           Configuration("E22", "retrofit", 600, None)]
    # Prepared bytes, not actual engineering drawings.
    c = Drawing("D14", "C", "original", 0, 0, None, digest(b"original C"))
    d = Drawing("D14", "D", "retrofit", 720, 720, None, digest(b"retrofit D"))
    docs = [c, d]
    m62 = Issue("issue-62", "M62", "E17", "D14", "C", 480, "team1", c.fingerprint)
    m63 = replace(m62, key="issue-63", order="M63", equipment="E22", recipient="team2")
    log = IssueLog()
    check(log.add(m62), "recorded")
    check(log.add(m63), "recorded")
    check(log.add(m63), "duplicate")
    check(log.add(replace(m63, revision="D")), "issue conflict")
    check(log.add(replace(m63, recipient="team3")), "issue conflict")
    check(len(log.entries), 2)
    check(choose(cfg, docs, "E17", "D14", 720, True), ("candidate", c))
    check(choose(cfg, docs, "E22", "D14", 480, True), ("candidate", c))
    check(choose(cfg, docs, "E22", "D14", 600, True), ("drawing unresolved", None))
    check(choose(cfg, docs, "E22", "D14", 720, True), ("candidate", d))
    check(choose(cfg, [c,replace(d, approved=721)], "E22", "D14", 720, True),
          ("drawing unresolved", None))
    check(choose(cfg, [c,replace(d, approved=700)], "E22", "D14", 710, True),
          ("drawing unresolved", None))
    check(choose(cfg, [c,replace(d, withdrawn=720)], "E22", "D14", 720, True),
          ("drawing unresolved", None))
    check(choose(cfg, [c,replace(d, approved=None)], "E22", "D14", 720, True),
          ("drawing unresolved", None))
    check(choose(cfg, docs + [replace(d, revision="E")], "E22", "D14", 720, True),
          ("drawing unresolved", None))
    check(choose(cfg, docs, "E22", "D99", 720, True), ("drawing unresolved", None))
    check(choose(cfg, docs, "E99", "D14", 720, True), ("configuration unresolved", None))
    check(choose(cfg + [Configuration("E22", "original", 610, None)],
                 docs, "E22", "D14", 720, True), ("configuration unresolved", None))
    check(choose(cfg, docs, "E22", "D14", 720, False), ("authority unresolved", None))
    check(verify_issue(m62, b"original C", cfg, docs, True), "historical reference verified")
    check(verify_issue(m63, b"original C", cfg, docs, True), "historical reference verified")
    check(verify_issue(m63, b"retrofit D", cfg, docs, True), "content mismatch")
    check(verify_issue(replace(m63, fingerprint="other"), b"original C", cfg, docs, True),
          "content mismatch")
    check(verify_issue(replace(m63, revision="D"), b"original C", cfg, docs, True),
          "wrong historical revision")
    check(review(m62, cfg, docs, 720, True), "same reference; owner decides")
    check(review(m63, cfg, docs, 720, True), "changed reference; owner review")
    check(review(m63, cfg, docs, 720, False), "authority unresolved")
    check(review(m62, cfg, [replace(c, withdrawn=720),d], 720, True), "drawing unresolved")
    check(review(m62, cfg, [replace(c, fingerprint="changed"),d], 720, True),
          "changed reference; owner review")
    check(log.entries["issue-63"], m63)
    print(f"{count} checks passed")

if __name__ == "__main__":
    run_checks()
```

Expected: `30 checks passed`. Both 08:00 issue references remain C. At noon the current candidate for E17 remains C and E22 requires review of its changed reference to D. Missing or ambiguous configurations, unreleased or withdrawn drawing candidates, unavailable authority, conflicting issue identity and mismatched bytes are separately detected. Twelve deliberately faulty variants were rejected in local checks.

Try an approved withdrawal of C at noon while E17 remains unchanged. Explain why the original 08:00 issue remains a historical reference and why current work needs the owner's decision. What additional evidence establishes that a recipient actually received the issued bytes and acknowledged the superseding instruction?

## Update log

- 25 December 2026: expanded the spoken walkthrough around document versus equipment identity, effective and approval times, scope, issue evidence, version changes, outage policy and reviewer metrics. Checked the Cadent tender notice and SAP status/object-link documentation. Executed the local replay and deliberately broken variants; no live SAP, actual engineering vault, machine, model, remote write, access or concurrent operation was tested.
