---
layout: solution-study
breadcrumb_label: Business partner onboarding
study_sections:
  - id: one-supplier-or-two-legal-entities
    label: Identity policy
  - id: architecture
    label: Systems and ownership
  - id: where-the-request-can-stop
    label: Approval flow
    exercise: true
  - id: what-if-approval-succeeds-only-at-the-hub
    label: Distribution risk
  - id: study-title
    label: Practice questions
title: Business partner onboarding with SAP MDG and S/4HANA
description: Decide when to create or extend a business partner across company codes. Design an SAP MDG approval,
  distribution and duplicate-review pilot.
permalink: /labs/solution-architecture-bytes/partner-onboarding/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-26'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed. Added local SQLite intake-claim checks with two connections.
search_intent: Business partner onboarding with SAP MDG and S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-mdg
  - integration-ownership
  - lead-stakeholders
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Creating a Business Partner
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/1b769cd8013643adac309014c812427e/0883ee50b351bb7ee10000000a445394.html?locale=en-US&state=PRODUCTION&version=MDG70.latest
  - title: Duplicate Check
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/1b769cd8013643adac309014c812427e/4d523f354bf74b049cfd5f59aa56aac4.html?locale=en-US&state=PRODUCTION&version=MDG70.latest
  - title: Changing a Business Partner
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/1b769cd8013643adac309014c812427e/9bd6ed5024226766e10000000a445394.html
  - title: National Wealth Fund, due diligence RFI
    url: https://www.find-tender.service.gov.uk/Notice/021149-2026/PDF#page=2
  - title: Duplicate Check — SAP S/4HANA
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/4d523f354bf74b049cfd5f59aa56aac4.html
  - title: Creating Supplier Master Data — Company Code Data
    url: https://help.sap.com/docs/s4hana-best-practices/create-supplier-master-bne-63f3073d55790e5a9d678e741df6bcda/creating-supplier-master-data-company-code-data
  - title: Creating Supplier Master Data — Purchasing Organization Data
    url: https://help.sap.com/docs/s4hana-best-practices/create-supplier-master-bne-63f3073d55790e5a9d678e741df6bcda/creating-supplier-master-data-purchasing-organization-data
  - title: Key Mapping SOAP Services
    url: https://help.sap.com/docs/PRODUCT_ID/d761beaeedd949c18213f449f4617250/3e3474defe12486a990eeeec8e2dab3f.html
related:
  - /labs/solution-architecture-bytes/selective-bp-replication/
  - /labs/solution-architecture-bytes/approval-routing-and-identity/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--partner-onboarding.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
  - type: "related_topic"
    title: "SAP invoice approval: routing, identity and four-eyes control"
    url: "/labs/solution-architecture-bytes/approval-routing-and-identity/"
# ai-discovery-managed:end
---
# Business partner onboarding with SAP MDG and S/4HANA

{% include labs/solution-byline.html %}

The principle for business partner onboarding is to identify the organisation before granting it a new business relationship. A company can already be known to us as a customer and become a supplier tomorrow. That does not automatically mean it needs a second identity. Nor does recognising the legal entity prove that every purchasing organisation should be able to place an order with it.
{: .journal-lead}

Consider a manufacturer that sells components to a local engineering company. Sales knows the company as a customer. One day the procurement team discovers that the same company repairs equipment and wants to purchase its services. The buyer submits an onboarding request. A search in SAP returns two similar names at the same business address. One of them is the existing customer, and the other appears to be a subsidiary. How many business partners should we create? What should the people approving the request see?

The supplier creation screen may seem like the natural starting point. First establish the entity and the exact business relationship the buyer needs. This changes the architecture. We need an identity decision, a scoped business decision and a way to show that the correct relationship is actually usable in the receiving system. If those are separate responsibilities, it becomes possible to explain why a request has stopped instead of sending the buyer another form.

The [National Wealth Fund's request for information]({{ page.source_links[3].url }}) includes due diligence for supplier onboarding and customer screening. That is a useful reminder that onboarding is not just data entry. The architecture below addresses a narrower question: once the responsible owners have established the identity and the applicable business eligibility, how should that decision lead to a controlled SAP master data extension? It does not describe the buyer's actual implementation, a particular legal screening result or a verified compliance method.

## One supplier or two legal entities?
{: #one-supplier-or-two-legal-entities}

Let's separate some facts which are commonly mixed together. A business partner represents a person, organisation or group in the supported SAP model. A legal identifier may help establish which organisation we mean. A customer or supplier role describes a relationship in which we transact with that partner. The company code, sales area and purchasing organisation describe the relevant organisational context of that relationship. A single role label does not automatically make every organisational view available.

The steward finds business partner 72, already an existing customer. The buyer's request uses a different spelling of the same name. The registered identifier on an appropriate trusted document matches the identifier already established for BP 72. Under our example policy a steward confirms that these observations relate to the same organisation. Reusing that identity and adding the intended supplier scope avoids creating two independent records for the same partner. But the similar subsidiary has a different registered identity. It may share an address, receptionist and website. Those facts are useful candidates for a search, not sufficient reasons to merge the entities.

A registration or tax identifier must also be interpreted in its own scheme and jurisdiction, including the kind of identifier involved. The same numeric string in another identification scheme or another country cannot be treated as the same identifier without a documented basis. An identifier may represent a tax registration rather than a unique legal entity in the particular circumstance, so ownership of the matching policy belongs with the responsible domain specialists. If relevant evidence is contradictory, the result should be an identity review, not an apparently precise match percentage.

This distinction matters when choosing a matching tool. SAP MDG has configured duplicate checks and may use matching profiles and fuzzy search depending on the selected technology and governance mode. SAP's [duplicate check documentation]({{ page.source_links[1].url }}) explains the use of existing records during creation, and the [current S/4HANA duplicate check documentation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/4d523f354bf74b049cfd5f59aa56aac4.html) describes configurable matching. A fuzzy search can find spelling variants or approximate addresses that a simple exact name comparison would miss. Its candidates still require interpretation.

An architecture with a low threshold for candidate selection may help stewards discover more possible duplicates, at the cost of reviewing more unrelated results. A higher threshold can reduce workload but hide a spelling variant. Keep the candidate search threshold separate from the decision to reuse an identity. Measure both missed duplicates and incorrect matches on independently reviewed pairs. A large number of automatically matched records is not a success metric if some of those records belong to different legal entities.

For the first pilot, use a small prepared set of duplicate candidates that includes spelling variants, separate subsidiaries, missing identifiers and conflicting evidence. Require an explainable outcome for each: reuse an established identity, proceed with a controlled request to create a new one, or send the case to a steward for more evidence. Missing identification is not confirmation that a new entity exists. And a high similarity score alone is not confirmation that two records represent the same entity.

## What survives the approval in MDG?
{: #architecture}

Now consider the exact relationship requested. The organisation needs the supplier's purchasing data for one purchasing organisation, and an accounting relationship for the company code that will receive invoices and make payments. Those are related but distinct organisational scopes. SAP's standard BP role categories for suppliers include FLVN00 for financial accounting and FLVN01 for purchasing. The [supplier company-code data](https://help.sap.com/docs/s4hana-best-practices/create-supplier-master-bne-63f3073d55790e5a9d678e741df6bcda/creating-supplier-master-data-company-code-data) and [purchasing-organisation data](https://help.sap.com/docs/s4hana-best-practices/create-supplier-master-bne-63f3073d55790e5a9d678e741df6bcda/creating-supplier-master-data-purchasing-organization-data) examples illustrate this separation. Verify role configuration, organisational assignments, required fields and the supported process in the actual release.

There is a simple mistake to avoid in the request definition. A company code and a purchasing organisation are not alternative names for the same key. Purchasing organisations can have their own assignments and scope. If a buyer asks for an extension to company B, investigate which purchasing organisation and company code are actually needed. Payment terms may exist in more than one business context; do not copy arbitrary values from an existing sales area. Reuse the relevant general partner identity and create only approved, appropriate supplier-role and organisational data. Those values need their own ownership, derivation, validation and review policies.

{% include labs/solution-architecture.html %}

In the shared governance process, the steward supplies the resolved identity and the evidence behind it. Procurement supplies the buying purpose and the requested purchasing scope. The accounting owner approves the applicable financial data under the required controls. If the supplier needs a bank account change, that change is not silently included in the purchasing approval. It must follow the applicable separate bank-account policy. We do not need real bank details in the test cases; use a placeholder showing that a protected field was not permitted to change.

SAP documents [creating a business partner]({{ page.source_links[0].url }}) and [changing a business partner]({{ page.source_links[2].url }}) through governance requests. The supported MDG process keeps proposed changes under governance before activation. We should review the actual configured request type, staging model, role-specific authorisations and workflow steps for this implementation. If an existing BP has both customer and supplier data in the integrated S/4HANA model, confirm that the intended customer or supplier representation is maintained through the supported integration mechanism. Do not update the underlying tables independently as if a BP identifier and a supplier identifier were always identical.

Take approved request R16. It refers to BP 72, the target system that serves purchasing in company B, the approved accounting and purchasing organisation scopes, and the precise proposed data. A change request approval needs to apply to those particular terms. If the requester later adds another company code or purchasing organisation, the earlier approval cannot be used to grant that additional relationship. The additional scope needs its own applicable decision. Otherwise, reuse of an identity becomes a mechanism for expanding access without review.

### Two buyers, one identity

There is a subtle timing problem here that a duplicate search by itself may not solve. Two buyers can both see an empty search result before either has submitted a record. Both can be right about what they saw and wrong about what they decide next. A query that finds no active record is an observation at one moment in time. It is not an exclusive right to create a new one.

Consider a different repair company that is genuinely new to our example hub. Its registry identifier has been verified under the policy we agreed. Buyer A needs a purchasing relationship in company A, and buyer B needs one in company B. Neither buyer has the right to approve the other's relationship. But both requests concern the same legal entity.

One approach is to write each request independently and ask the steward to discover the duplicates during approval. That can be reasonable where requests arrive infrequently and the review queue is easy to inspect. Under heavier intake, the second buyer might wait days for a new identity that the first buyer is already arranging. More important, a downstream automation might mistake the absence of an active record for a reason to start another creation.

Before building additional software, investigate what the configured SAP MDG process already provides. The standard search and duplicate-check facilities can consider different sets of records, including data in change requests depending on the selected search configuration. The behaviour of simultaneous change requests also depends on the model, request type and release. SAP describes parallel change requests with their own entity scopes. That is a different capability from making two independent decisions to create the same legal entity. I want to know which controls the actual intake path uses, rather than assume that every user interface or integration invokes them in the same way.

If those controls cannot coordinate the separate intake channels, an architecture may need one durable place to register a pending identity decision. Only apply an exact uniqueness rule when the relevant identification scheme supports it and the evidence has been verified. An intake record is not an actual business partner and does not authorise creation. It tells the next request that there is already something to investigate.

Here is the important boundary. Buyer B can refer to the same pending identity claim without receiving approval for company B. The application preserves both request references and both sets of organisational requirements. A data steward resolves the one identity question; the responsible owners decide the individual business relationships. When the first buyer's request completes, the second buyer still needs the approval that applies to its own scope.

There is a recovery benefit too. If a response is lost after the first intake request was stored, the requester can repeat the same operation with its stable reference. The application returns the same pending claim instead of opening another. If that reference arrives with a different company scope, we have a conflict rather than an ordinary retry. There should be a new decision for the changed request.

A more difficult situation occurs after the hub activates a business partner but before a local intake ledger records which partner it became. We do not assume that a missing response means activation failed. Reconcile the existing governance request and approved identity first, then record the observed outcome. An intake claim cannot safely be reused after an arbitrary time limit if the status at the hub is unknown. Put that case on a steward's worklist rather than make a second master record.

The example after listening uses an SQLite database to show how two independent application connections can agree on one pending claim while preserving separate business requests. The registry scheme and all observations are prepared for the exercise. This is not SAP MDG functionality implemented in Python; the database is just a small way to rehearse the coordination decision. In production we must use the supported governance interfaces and controls, consider all paths that create records, and reconcile the local registry with the governed data.


## Where the request can stop
{: #where-the-request-can-stop}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Trace the request for a purchasing role in company B</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Procurement</strong><span>Request R16</span><small>The requester supplies evidence of the entity and the purchasing relationship. Bank changes follow another workflow.</small></li>
    <li><strong>Data steward</strong><span>Existing BP 72</span><small>Check the candidates and document why BP 72 belongs to the same entity.</small></li>
    <li><strong>Company owner</strong><span>Extend BP 72</span><small>Approve the supplier role and the permitted organisational data. Retain the request reference.</small></li>
    <li><strong>Target system</strong><span>Ready to order</span><small>Validate the receiving record and purchasing view before advising the buyer that the supplier is usable.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

In this example, the hub approves and activates R16. A target system rejects one purchasing organisation mapping. The central BP number exists and the request is marked complete in its governance process. The buyer cannot create the intended purchasing document in the target. Those observations point to a distribution problem, not a reason to ask the buyer to create another supplier.

One design choice is to provide a single central status called approved, with a separate support process for replication. That is cheaper to implement and may be sufficient for users who understand the system boundaries. It is misleading if the buyer reads approved as ready to order. Another option is a readiness view showing activation and target evidence separately for the requested scope. That requires additional mapping and monitoring, but gives the buyer a much clearer next action. For a multi-system pilot, I would choose the second approach if broken handoffs are a recurring problem. The view can initially be a small operational worklist rather than a new portal.

What information should the receiving system prove? A target business partner or supplier reference must match the governed identity through the approved key mapping. The required purchasing organisation and company-code associations must exist with the expected relevant data, the applicable blocks must permit the planned business operation, and the user must have appropriate permissions. The target may use a different key from the hub. SAP documentation on [key mapping services](https://help.sap.com/docs/PRODUCT_ID/d761beaeedd949c18213f449f4617250/3e3474defe12486a990eeeec8e2dab3f.html) describes why identifiers can differ across systems. The relevant integration needs verified mapping and a documented result for the particular request or revision, not merely a matching name.

Use a controlled test to validate the planned business action. For this pilot, confirm the purchasing view in the target with the responsible business owner, then validate creation of a prepared test purchasing document under the agreed test scope. In production, a readiness view must not create actual purchasing commitments merely to check whether a partner is usable. It can use approved read-only business state or an available, separately validated simulation. It should be clear which condition it has actually verified.

## What if approval succeeds only at the hub?
{: #what-if-approval-succeeds-only-at-the-hub}

The recovery procedure follows the original requested operation. In our case the buyer should be able to see that identity resolution and governance activation succeeded, but the requested target scope is pending. When an integration specialist discovers that an external organisation code has no valid mapping, the relevant owner can correct the mapping through the appropriate change process. Replay the intended extension against the existing identity using the supported mechanism. Reconcile uncertain responses before creating another target record.

An earlier request may already have created BP 72's expected purchasing organisation in the target. The replication succeeds today, but failover sends the wrong company code. If the readiness check looks only for the purchasing organisation, it may display a successful result despite the missing accounting extension. Equally, if the target has the right organisation attached to a different supplier identity, that is not success. We need both the correct mapping and evidence for every required scope at the expected revision or verified current state. When the target has unrelated authorised organisational views, preserve them. Adding one approved relationship does not imply deleting all other target relationships.

Finally, consider who can investigate the problem. A user responsible for a purchasing organisation mapping does not necessarily need to see bank details, tax documents or complete customer histories. Separate the reference and error classification used in support from the underlying sensitive evidence. The role that decides identity may need more evidence than a queue operator, but it should still receive only the necessary data under the appropriate permissions. Check actual screens, logs and error payloads for unauthorised exposure. The [selective replication study](/labs/solution-architecture-bytes/selective-bp-replication/) explores the question of which master data can safely leave the hub; it is a separate decision from whether the target has become ready.

Start the pilot with one target ERP, two organisational extensions of an existing partner, and one legitimate new legal entity. Agree the exact identity evidence, duplicate outcomes, authorised roles, field ownership, activation and target-readiness conditions. Then test a same-address subsidiary, an incomplete identity, an additional unapproved scope, a mapping rejection and an otherwise successful replication with the wrong target identity. Record the time spent waiting for identity review, approvals and distribution separately. Those measurements reveal different problems; shortening the approval workflow will not fix a missing target key mapping.

The memory cue is identify, extend, prove. Identify the partner using the applicable evidence, extend only the approved relationship, and prove readiness in the intended system. When these three decisions are independent and traceable, the buyer knows what they can do and the data steward can explain why.

## After listening: prove the intended relationship

This small Python model uses prepared identity evidence and scoped approval, activation and target observations. The example assumes its verified registry scheme uniquely identifies an entity and the provided candidate list was independently reviewed. An unmatched identifier is only a request to consider creation; it is not authorisation to create a partner. The model assumes two required organisation views for the selected process and represents target conditions by a supplied observation. No real identity verification, duplicate search, bank or compliance review, SAP posting, concurrency or purchasing authorisation is implemented.

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Identity:
    scheme: str
    jurisdiction: str
    identifier: str

@dataclass(frozen=True)
class Finding:
    partner: str
    identity: Identity

def decide_identity(observed, candidates, evidence_verified):
    if not evidence_verified or observed is None:
        return "review", None
    matches = {c.partner for c in candidates if c.identity == observed}
    if len(matches) > 1:
        return "review", None
    if matches:
        return "reuse", next(iter(matches))
    return "new request", None

@dataclass(frozen=True)
class Request:
    ref: str
    partner: str
    target: str
    revision: int
    accounting: str
    purchasing: str
    bank_change: bool = False

@dataclass(frozen=True)
class Observation:
    target: str
    local_partner: str
    revision: int
    accounting_views: frozenset
    purchasing_views: frozenset
    purchasing_allowed: bool

key_map = {("BP72", "ERP-B"): "SUP900"}

def readiness(request, approval, activation, observed):
    if request.bank_change:
        return "separate bank decision"
    if approval != request:
        return "approval pending"
    if activation != request:
        return "activation pending"
    expected = key_map.get((request.partner, request.target))
    if expected is None:
        return "mapping pending"
    if observed is None or observed.target != request.target:
        return "target pending"
    if observed.local_partner != expected:
        return "identity conflict"
    if observed.revision != request.revision:
        return "refresh evidence"
    if request.accounting not in observed.accounting_views:
        return "accounting scope missing"
    if request.purchasing not in observed.purchasing_views:
        return "purchasing scope missing"
    if not observed.purchasing_allowed:
        return "purchasing blocked"
    return "ready under example policy"

a = Identity("registry", "country-A", "123")
b = Identity("registry", "country-A", "567")
c = Identity("registry", "country-B", "123")
rows = [Finding("BP72", a), Finding("BP83", b)]
assert decide_identity(a, rows, True) == ("reuse", "BP72")
assert decide_identity(b, rows, True) == ("reuse", "BP83")
assert decide_identity(c, rows, True) == ("new request", None)
assert decide_identity(replace(a, scheme="tax"), rows, True) == ("new request", None)
assert decide_identity(None, rows, True) == ("review", None)
assert decide_identity(a, rows, False) == ("review", None)
assert decide_identity(a, rows + [Finding("BP99", a)], True) == ("review", None)
req = Request("R16", "BP72", "ERP-B", 2, "B100", "P200")
observed = Observation("ERP-B", "SUP900", 2, frozenset({"B100", "B200"}),
                       frozenset({"P200", "P300"}), True)
assert readiness(req, req, req, observed) == "ready under example policy"
assert readiness(req, None, None, None) == "approval pending"
assert readiness(req, req, None, observed) == "activation pending"
edited = replace(req, revision=3, purchasing="P300")
assert readiness(edited, req, req, observed) == "approval pending"
assert readiness(replace(req, bank_change=True), req, req, observed) == "separate bank decision"
assert readiness(req, req, req, None) == "target pending"
assert readiness(req, req, req, replace(observed, target="ERP-A")) == "target pending"
assert readiness(req, req, req, replace(observed, local_partner="SUP901")) == "identity conflict"
assert readiness(req, req, req, replace(observed, revision=1)) == "refresh evidence"
assert readiness(req, req, req, replace(observed, accounting_views=frozenset({"B200"}))) == "accounting scope missing"
assert readiness(req, req, req, replace(observed, purchasing_views=frozenset({"P300"}))) == "purchasing scope missing"
assert readiness(req, req, req, replace(observed, purchasing_allowed=False)) == "purchasing blocked"
other = replace(req, target="ERP-C")
assert readiness(other, other, other, observed) == "mapping pending"
assert observed.accounting_views == frozenset({"B100", "B200"})
assert observed.purchasing_views == frozenset({"P200", "P300"})
print("22 illustrative identity and readiness checks passed")
```

All 22 local assertions should pass. Matching the same identifier text in a different scheme or jurisdiction cannot establish identity. Conflicts go to review, a revised scope requires approval, and a target record for another partner cannot establish readiness. The accounting and purchasing scopes are checked independently and unrelated authorised views are preserved. Five intentionally defective variants that ignore identity scheme, approval, mapped partner, accounting scope or revision were rejected.

### Rehearse simultaneous intake without creating a second partner

![Two purchasing requests with different organisation scopes converge on one pending identity claim, then proceed through separate scoped reviews.](/assets/img/learning/architecture-bytes/pending-identity-two-scopes.svg)

This model assumes one approved legal-registry identifier scheme in the prepared jurisdictions. An existing BP reference must be observed through an independently validated governance outcome. The example ledger preserves requests and coordinates the identity claim; it does not approve company or purchasing scopes, perform duplicate detection, verify legal evidence, connect to SAP or create a BP. It never frees a pending claim merely because it is old. Conflicting observations are sent for reconciliation. Production governance and permissions remain external to this example.

In the prepared two-connection sequence, connection B holds a write transaction while A attempts another intake operation. SQLite's [transaction documentation](https://sqlite.org/lang_transaction.html) describes the write-lock behavior of BEGIN IMMEDIATE and SQLITE_BUSY. Here the busy result requires a later retry of the same request, rather than an independent creation. Compare this with a real multi-service system where a local lock cannot protect a path that bypasses that ledger.

Save as `identity_claim.py` and run `python3 identity_claim.py` with Python 3.11 or newer. The local file is temporary and contains only prepared identifiers.

~~~python
"""Local intake model, not an SAP BP creation or approval tool."""
import sqlite3
import tempfile
from pathlib import Path
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Request:
    ref: str
    scheme: str
    jurisdiction: str
    identifier: str
    company: str
    purchasing: str
    verified: bool = True


def connect(path):
    db = sqlite3.connect(path, timeout=0, isolation_level=None)
    db.execute("PRAGMA foreign_keys=ON")
    return db


def setup(db):
    db.executescript("""
      CREATE TABLE claims(
        id INTEGER PRIMARY KEY,
        scheme TEXT NOT NULL, jurisdiction TEXT NOT NULL, identifier TEXT NOT NULL,
        bp TEXT UNIQUE,
        UNIQUE(scheme, jurisdiction, identifier)
      );
      CREATE TABLE requests(
        ref TEXT PRIMARY KEY, claim INTEGER NOT NULL REFERENCES claims(id),
        company TEXT NOT NULL, purchasing TEXT NOT NULL
      );
    """)


def submit(db, q):
    # Only a prepared, policy-approved uniqueness scheme.
    if (q.verified is not True or q.scheme != "legal-registry"
            or not all(isinstance(v, str) and v.strip() and v == v.strip()
                       for v in (q.ref, q.jurisdiction, q.identifier,
                                 q.company, q.purchasing))):
        return "review", None
    key = q.scheme, q.jurisdiction, q.identifier
    try:
        db.execute("BEGIN IMMEDIATE")
    except sqlite3.OperationalError as exc:
        if exc.sqlite_errorcode == sqlite3.SQLITE_BUSY:
            return "retry intake", None
        raise
    try:
        previous = db.execute("""
          SELECT c.id,c.scheme,c.jurisdiction,c.identifier,r.company,r.purchasing
          FROM requests r JOIN claims c ON c.id=r.claim WHERE r.ref=?
        """, (q.ref,)).fetchone()
        if previous:
            outcome = ("same request", previous[0]) if previous[1:] == (
                *key,q.company,q.purchasing) else ("request conflict", None)
        else:
            row = db.execute("""
              SELECT id,bp FROM claims WHERE scheme=? AND jurisdiction=? AND identifier=?
            """, key).fetchone()
            if row:
                claim, bp = row
                action = "existing identity" if bp else "pending identity"
            else:
                claim = db.execute("""
                  INSERT INTO claims(scheme,jurisdiction,identifier) VALUES(?,?,?)
                """, key).lastrowid
                action = "new pending claim"
            db.execute("INSERT INTO requests VALUES(?,?,?,?)",
                       (q.ref,claim,q.company,q.purchasing))
            outcome = action, claim
        db.commit()
        return outcome
    except Exception:
        db.rollback()
        raise


def observe_bp(db, claim, bp, independently_verified):
    # Prepared observation of activation, not a command to create a BP.
    if independently_verified is not True or not isinstance(bp,str) or not bp.strip():
        return "reconcile"
    db.execute("BEGIN IMMEDIATE")
    try:
        row = db.execute("SELECT bp FROM claims WHERE id=?", (claim,)).fetchone()
        other = db.execute("SELECT id FROM claims WHERE bp=?", (bp,)).fetchone()
        if not row or (row[0] and row[0]!=bp) or (other and other[0]!=claim):
            result = "identity conflict"
        else:
            db.execute("UPDATE claims SET bp=? WHERE id=?", (bp,claim))
            result = "recorded identity"
        db.commit()
        return result
    except Exception:
        db.rollback()
        raise


def checks():
    with tempfile.TemporaryDirectory() as d:
        a=connect(Path(d)/"intake.db")
        b=connect(Path(d)/"intake.db")
        setup(a)
        r=Request("R-A","legal-registry","country-A","00123","A100","P100")
        s=replace(r,ref="R-B",company="B100",purchasing="P200")
        count=0
        def check(actual,expected):
            nonlocal count
            assert actual==expected,(actual,expected)
            count+=1
        check(submit(a,replace(r,verified=False)),("review",None))
        check(submit(a,replace(r,scheme="tax")),("review",None))
        check(submit(a,replace(r,identifier="")),("review",None))
        check(submit(a,replace(r,identifier=" 00123")),("review",None))
        check(submit(a,r),("new pending claim",1))
        check(submit(b,s),("pending identity",1))
        check(submit(a,r),("same request",1))
        check(submit(a,replace(r,company="B100")),("request conflict",None))
        check(submit(a,replace(r,identifier="00999")),("request conflict",None))
        check(a.execute("SELECT count(*) FROM claims").fetchone(),(1,))
        check(a.execute("SELECT ref,company,purchasing FROM requests ORDER BY ref").fetchall(),
              [("R-A","A100","P100"),("R-B","B100","P200")])
        check(observe_bp(a,1,"BP72",False),"reconcile")
        check(a.execute("SELECT bp FROM claims WHERE id=1").fetchone(),(None,))
        check(observe_bp(a,1,"BP72",True),"recorded identity")
        check(observe_bp(b,1,"BP72",True),"recorded identity")
        check(observe_bp(b,1,"BP99",True),"identity conflict")
        check(a.execute("SELECT bp FROM claims WHERE id=1").fetchone(),("BP72",))
        check(submit(a,replace(r,ref="R-C")),("existing identity",1))
        t=replace(r,ref="R-D",jurisdiction="country-B")
        check(submit(a,t),("new pending claim",2))
        check(observe_bp(a,2,"BP72",True),"identity conflict")
        check(observe_bp(a,99,"BP80",True),"identity conflict")
        # Rehearse concurrent intake: writer B holds the database.
        b.execute("BEGIN IMMEDIATE")
        b.execute("INSERT INTO claims(scheme,jurisdiction,identifier) VALUES(?,?,?)",
                  ("legal-registry","country-C","00123"))
        u=replace(r,ref="R-E",jurisdiction="country-C")
        check(submit(a,u),("retry intake",None))
        b.commit()
        check(submit(a,u),("pending identity",3))
        check(submit(b,u),("same request",3))
        check(a.execute("SELECT count(*) FROM claims").fetchone(),(3,))
        check(a.execute("SELECT count(*) FROM requests").fetchone(),(5,))
        try:
            a.execute("INSERT INTO claims(scheme,jurisdiction,identifier) VALUES(?,?,?)",
                      ("legal-registry","country-C","00123"))
        except sqlite3.IntegrityError:
            check(True,True)
        else:
            raise AssertionError("duplicate identity constraint missing")
        check(a.execute("SELECT count(*) FROM claims").fetchone(),(3,))
        a.close();b.close()
    print(f"{count} local identity-claim checks passed")


if __name__=="__main__":
    checks()
~~~

Expected: `28 local identity-claim checks passed`. The exercise uses an actual local competing SQLite write transaction, checks one pending claim for the two requests, rejects a changed request reference and conflicting BP observation, and retains each company/purchasing scope separately. The direct insert of a duplicate identity fails on the configured uniqueness constraint. Thirteen deliberately incorrect implementations were rejected. It does not implement distributed locking, external permissions or SAP concurrency.

For the implementation decision, review SAP's [Search and Duplicate Check](https://help.sap.com/docs/SAP_ERP/ea97d89e4b3e433aa24b94a9b77d0775/ea11845270a9836ae10000a423f68.html) and [Parallel Change Requests](https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/47290796a40442b7b93576c41b134a4c/de7afe51e1959b60e10000000a44176d.html) documentation. Confirm what the actual MDG deployment supports, including pending record search and permitted entity scopes for the configured process. The teaching ledger is an example of intake coordination only if those existing controls are insufficient for the integration path.

**Explain it aloud:** If two requests share the same resolved legal identity but require different purchasing organisations, why do they still need separately applicable approval? If the first action's result is unknown, what evidence do you need before starting a second one?


## Update log

- 26 December 2026: Added an explanation and local exercise for simultaneous business-partner intake, pending identity coordination and independent organisational requests. Ran 28 SQLite checks including a competing connection and rejected thirteen deliberately incorrect variants. No SAP tenant or production record accessed.

- 25 December 2026: Expanded the spoken study on identity resolution, duplicate candidates, organisational supplier scope, scoped approval, and target readiness. Added 22 locally executed evidence checks.
