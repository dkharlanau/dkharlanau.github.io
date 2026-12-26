---
layout: solution-study
breadcrumb_label: Shop floor execution
study_sections:
  - id: who-can-release-the-next-operation
    label: Line authority
  - id: architecture
    label: Systems and ownership
  - id: follow-a-shift-of-100-pieces
    label: Production flow
    exercise: true
  - id: the-last-confirmation-is-missing
    label: Shift recovery
  - id: study-title
    label: Practice questions
title: Shop floor execution with SAP Digital Manufacturing
description: Plan a one-line MES pilot with SAP Digital Manufacturing and S/4HANA. Test production confirmations,
  scrap, shift handover and recovery after an outage.
permalink: /labs/solution-architecture-bytes/production-execution/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-26'
last_reviewed: '2026-12-16'
review_method: "Editorial review of linked product scope and illustrative decisions, including 31 local rework-ledger checks. No customer deployment, delivery metrics or tenant tests are claimed."
search_intent: Shop floor execution with SAP Digital Manufacturing architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-production-quality
  - integration-recovery
  - integration-observability
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Integration of Transaction Data
    url: https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/integration-of-transaction-data
  - title: Monitoring Integration Messages
    url: https://help.sap.com/docs/sap-digital-manufacturing/execution/monitoring-integration-messages
  - title: Digital Manufacturing procurement, section II
    url: https://www.find-tender.service.gov.uk/Notice/033232-2023/PDF#page=3
related:
  - /labs/solution-architecture-bytes/idoc-reprocessing/
  - /labs/solution-architecture-bytes/offline-mobile-operations/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--production-execution.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "SAP IDoc status 51 after a resend. Is it safe to reprocess?"
    url: "/labs/solution-architecture-bytes/idoc-reprocessing/"
  - type: "related_topic"
    title: "Offline mobile operations around SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/offline-mobile-operations/"
# ai-discovery-managed:end
---
# Shop floor execution with SAP Digital Manufacturing

{% include labs/solution-byline.html %}

The first principle of shop floor integration is to distinguish what has physically happened from what the enterprise systems have acknowledged. Machines can produce parts while the network is down. Production accounting must eventually represent that work without inventing a second shift's worth of consumption. The difficult part of the architecture is making both records agree without confusing them.
{: .journal-lead}

Consider a line producing one hundred housings. At the end of the first shift, the supervisor can account for ninety-four good pieces and six rejects. The enterprise resource planning system, or ERP, shows eighty good pieces. The next shift has arrived. Should the supervisor report eighty, ninety-four or one hundred? Each number answers a different question. The solution needs to preserve that distinction before trying to synchronise anything.

A public [Digital Manufacturing procurement]({{ page.source_links[2].url }}) included replacement of an existing manufacturing execution system. It illustrates why this is a real category of investment, not evidence of a particular SAP implementation. Our line is a design exercise. The first question in a replacement workshop is what the plant can currently finish during a loss of connection, and which decisions need an answer before anyone continues.

## Who can release the next operation?
{: #who-can-release-the-next-operation}

A manufacturing execution system, or MES, coordinates the work on the shop floor. It helps people follow a released worklist, report quantities, and retain evidence of operations. ERP handles a broader business view: production orders, materials, inventory movements and costs. Close to the machine we may also have a programmable logic controller, a PLC, which operates equipment according to its approved control design. The MES is not a substitute for the machine controller or for independent safety controls.

Consider the difference between planning an order, releasing it for execution and recording that an operator completed a step. Planning establishes what the business intends to produce. Release grants permission to proceed under a defined routing, quantity and resource. A confirmation records work that has already been carried out. A machine may be ready to move while an operation is not authorised. Software must not turn physical readiness into business permission.

Agree the boundary with production and quality before choosing a technical framework. If the enterprise connection fails halfway through a released operation, is the line allowed to finish the current batch? Can the team begin another batch? What about changing the material lot or accepting a quality exception? Each decision has a different operational consequence. Our assumption is that the plant permits a limited continuation of already authorised work, under a documented procedure. If the plant requires online approval or the required safety or quality condition cannot be established, the approved procedure determines when work must stop. The integration design cannot override it.

A useful technical example is SAP Digital Manufacturing. SAP's [transaction data integration guide]({{ page.source_links[0].url }}) covers exchanging orders and confirmations with ERP. The [Order POD documentation](https://help.sap.com/docs/sap-digital-manufacturing/execution/order-pod) describes the production operator dashboard used to execute orders and report quantities. These features are relevant to the normal connected process. They do not by themselves prove that our particular deployment can complete any operation offline. The pilot needs to validate the supported fallback with the selected software version, network architecture and plant process rather than promise offline capability on the basis of a product name.

One alternative is to keep an existing local MES and integrate its validated results with ERP. Another is a supported enterprise MES deployment with a local continuity procedure. The choice is not about which interface looks newer. It depends on how much authority needs to remain available at the line and how many different processes we are prepared to operate and support.

## Which record lets a supervisor close the shift?
{: #architecture}

{% include labs/solution-architecture.html %}

Draw four responsibility areas. The first is the physical line, including its approved controls and local observations. The second is the execution record, which represents the order, the operation, the valid instruction version and the work reported. The third is integration, which transfers messages and retains evidence of the transfer. The fourth is the ERP record, including confirmations and the relevant inventory documents. A fifth consideration, across all four, is quality: a produced item is not necessarily a released item.

An operator completes a step and enters eighty good pieces. The execution record should retain an observation containing the production order, operation, local run identifier, quantity, unit and instruction version. The run identifier distinguishes the observed work from its transmission attempts. A retry should carry the same observation identity. A correction should refer to the original observation, identify the reason, and follow the approved reversal or adjustment procedure. It must not silently replace history.

The actual way to represent this depends on the supported interfaces. For example, SAP's [production yield mapping](https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/mapping-production-yield-confirmation) documents the fields transferred for the production confirmation. Ask the integration team to identify which identifiers can be preserved and reliably searched end to end. A message identifier in integration middleware is not automatically a business idempotency key. We need evidence that retries resolve the same operation, or an explicit investigation when they cannot.

Keep three records distinct. The line records what occurred. The integration layer records an attempt to deliver this information. ERP provides evidence of the business posting. A success label beside an integration message is not the physical observation or the resulting material document. Likewise, an ERP count might include previous work that a new local shift cannot see. That is why the key for reconciliation includes the order, operation and relevant business scope. Comparing totals from different scopes tells us almost nothing.

## Follow a shift of 100 pieces
{: #follow-a-shift-of-100-pieces}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Reconcile production order P44 before closing the shift</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Production planning</strong><span>Order for 100</span><small>Release the correct routing version and unit. The line acknowledges its worklist.</small></li>
    <li><strong>First run</strong><span>80 good</span><small>The supervisor matches the first operation confirmation with its ERP reference.</small></li>
    <li><strong>Connection loss</strong><span>14 good and 6 scrap</span><small>The line records the remaining counts under the approved fallback. Mark the posting outcome as unknown.</small></li>
    <li><strong>Shift handover</strong><span>100 accounted for</span><small>Compare the local log, messages and ERP confirmations. Close only after yield, scrap and consumption reconcile.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

At the beginning of the shift, order P44 requests one hundred pieces. For this simple example, count finished pieces in one operation, with no rework and no unit conversion. The first eighty good pieces have a confirmed ERP reference. Then the connection fails. The local fallback record contains fourteen further good pieces and six rejects. The physical account is now ninety-four good and six rejected.

This is a useful moment to think about the business quantities rather than the status colour. The planned quantity is one hundred. The total physically processed is one hundred. The good quantity is ninety-four. The quantity that quality has actually released for use may be lower still. Even a perfectly reconciled record is not permission to ship rejected or unreleased material. The production order may have a remaining quantity, require more work or need a deliberate completion decision. The meaning depends on the business rule and configured completion process, not simply on the sum.

Now think about material consumption. Assume our example requires one blank per finished attempt, whether the result is good or rejected. In the idealised exercise we consumed one hundred blanks. Actual plants can also have different component quantities, scrap reasons, rework, substitutions or material movements that require separate evidence. SAP documents [scrap confirmation](https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/scrap-confirmation-for-production-order) and [quantity confirmation](https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/quantity-confirmation-21f05979f9464e8e89bd0c9dbda2b149) with specific configuration conditions. We must check the selected flow, control keys and whether consumption is automatic or separate. A count of finished parts is not proof of an actual inventory posting.

For our pilot, I want a reconciliation view that can show eighty good confirmed, fourteen good waiting for evidence, and six scrap waiting for evidence. A separate view records expected and actual component movements. If ERP later confirms the fourteen good pieces but not the six rejects, the discrepancy belongs to the scrap category. The local total and ERP total might both look plausible, but posting the whole twenty again would be wrong. Compare each category and its reference instead of trying to repair by subtraction at the total level.

The [Integration Message Dashboard]({{ page.source_links[1].url }}) is a useful place to investigate message delivery. Give support access appropriate to the plant, and ask them to distinguish a technical delivery failure, a business rejection and an uncertain result after a timeout. A person who can inspect a message should not automatically be able to reverse a confirmation or change inventory. The business owner must decide on a correction, supported by records from the applicable systems.

## The last confirmation is missing
{: #the-last-confirmation-is-missing}

The connection returns, the fourteen good pieces reach ERP, and ERP commits the confirmation. The reply is lost. The local integration record appears unfinished. There are two plausible events now: the request failed before posting, or the request posted successfully and only the response failed.

If the system cannot distinguish those events, mark the result uncertain and hold automatic repetition. Search for the original business operation using the supported references. When the evidence proves the fourteen pieces were already posted, link the ERP confirmation to the local record without making another posting. If the evidence proves the operation did not post, follow the controlled retry process. If it remains ambiguous, route it to investigation. The absence of a reply is not enough evidence for any of those conclusions.

A repeated confirmation can have side effects in addition to its quantity. In a configured process it might affect components, activities or inventory movements. A reversal also has consequences and may require related actions. This is why the correction procedure must be tested across the business documents, not merely by changing the local message status from red to green.

There is another recovery case that a quantity-based test will not catch. While the line was disconnected, planning changed the routing version. Some pieces were produced under the previous approved instructions. A supervisor should be able to see which units were produced under each valid instruction, whether the older version was still authorised, and whether quality needs to investigate. The system must not rewrite the previous observation as if it had followed the new version. This is an important distinction between a current master record and historical execution evidence.

Keep the first pilot small: one line, one material, one reporting operation and a documented set of decisions. Simulate the missing response in a test environment, perform a controlled reversal, reconcile a mixed yield and scrap batch, and demonstrate that an unauthorised support user cannot close an exception. Add another rehearsal with the changed routing and a realistic shift handover. Measure the time required to establish an outcome, the number of unresolved operations and the discrepancy by quantity category. Do not claim that a zero discrepancy proves success if records are still missing or their scope is unknown.

## When a rejected piece comes back to the line

Change one assumption in the hundred-piece case. Previously we treated the six rejects as final scrap, and every piece made only one trip through the reporting operation. Now the first inspection produces ninety-four passes and six failures. Four of the failed pieces are suitable for an approved rework process. The other two are confirmed as scrap. After the four pieces are repaired and inspected again, they all pass.

How many housings has the plant produced? There are still one hundred distinct pieces to account for. Of those, ninety-eight have now passed the test and two have been scrapped. But the testing operation has had one hundred and four attempts. Four housings went through it twice. The first-pass yield, under the definition used in this example, was ninety-four out of one hundred. The final physical pass count is ninety-eight. Each of these figures is useful, and none can replace the others.

<figure>
  <img src="/assets/img/learning/architecture-bytes/rework-unit-attempt.svg" width="480" height="400" loading="lazy" decoding="async" alt="One hundred distinct units, ninety-four first-pass and six failures. Four reworked housings pass and two are scrapped: 104 attempts, 98 passing units, two scrap; quality releases 90 and eight await release.">
  <figcaption>Rework adds attempts, not new housings. A quality release remains a separate business fact in the prepared example.</figcaption>
</figure>

An interface that reports those results needs to keep the two counts separate. If it adds every operation attempt to the number of finished pieces, it might claim that the line produced one hundred and four. If the first six failures were already reported as final scrap, it might also keep six scrap pieces in the total while reporting four of them as finished. In both situations the calculation mistakes a new observation of the same object for a new physical object.

That suggests two identities. The first belongs to the unit being produced, such as a serial number or a supported shop floor control identifier. The second belongs to a particular execution attempt for that unit at the relevant operation. The failed first attempt should remain in the history. The later rework attempt is another fact about the same unit. A repeat of the first attempt's confirmation is neither a new part nor genuine rework.

In SAP Digital Manufacturing, a shop floor control number, or SFC, identifies work in execution. SAP documents rework loops within a production routing, including test, analysis and repair activities. The exact identification and confirmation behaviour depends on how the selected process has been implemented. A quantity-managed batch is not automatically a set of one hundred serialised objects. If we do not track individual units, we can still design a reconciliation around identified quantities or cohorts, including the split of a failed group into rework and scrap. The design must demonstrate that the same units of quantity cannot be consumed by two different dispositions.

We also have to remember our material balance. In our modified example the plant issues one hundred blanks for the first production attempts. Each of the four reworked housings needs one repair kit, but not another blank. The repair consumes additional material and labour even though it produces no additional housing. A report which simply multiplies every attempt by the original bill of materials will overstate the number of blanks consumed. The actual SAP confirmation and whether components are backflushed or separately posted depend on the supported routing, control keys, material assignment and configuration. Compare the actual consumption documents with the validated operations rather than inventing an adjustment from the production count.

There is one more boundary. Assume quality has accepted the records of ninety of the ninety-eight physically passing units. The other eight are waiting for the relevant disposition. The execution record now establishes the ninety-eight passes, but release for use has been recorded for only ninety. In SAP Quality Management, the usage decision can express acceptance or rejection for an inspection lot, and stock postings follow the applicable configuration and procedure. We cannot assume that a physical pass has automatically resulted in unrestricted-use stock.

The pilot should therefore establish which information can be matched across the production execution record, the ERP confirmation and quality or material documents. For a rework scenario, check the expected unit or quantity identity, the original and repeated operation attempts, any additional approved consumption, the final disposition and the resulting postings. Preserve the original failed attempt rather than correcting it away. An ambiguous retransmission after a timeout must be reconciled with the resulting business document before posting another confirmation, just as in the first example.

One number may be appropriate for a quality improvement discussion, another for work required at the line, and another for stock that people may use. It is a good test for an architecture workshop to ask the same question three ways: how many distinct units entered, how many attempts occurred, and how many have been released? If the participants cannot distinguish those counts, the integration contract needs more work before anyone builds a dashboard.

The principle to remember is **made, reported, posted, released**. A part can be made but not reported, reported but not posted, and posted but not released for use. The four words give an architect a simple way to ask which authority is responsible at each boundary. An MES pilot is ready to expand when the people who own those boundaries can explain the same batch after both ordinary production and a disrupted shift, without guessing or hiding the unresolved work.

## After listening: reconstruct the shift

Write three separate entries for the first eighty good pieces, the next fourteen good pieces, and six rejects. Assume all three observations are genuine and each consumed one blank; only the first has an ERP confirmation. Then simulate a missing response for the second entry. What evidence permits a safe retry? Which entry remains outstanding if the ERP confirms the fourteen? Can someone release the batch for sale merely because all one hundred pieces have been accounted for? Explain which business authority must decide.

The numerical example and local checks illustrate the reconciliation rule; they do not exercise SAP Digital Manufacturing, an ERP system, a real PLC, or an actual production line.

### Exercise: retain identity through a rework loop

This separate case changes the original assumption of no rework. Save the following program as `rework_ledger.py` and run `python3 rework_ledger.py` with Python 3.10 or newer. The prepared unit identifiers are local example identities, not SAP SFC formats or posting keys. Each first attempt consumes one blank; each subsequent approved repair attempt consumes one kit and no further blank. The unit-level ledger retains the result of each distinct attempt and the final observed disposition. Identical repeats of the same attempt key contribute nothing extra, while conflicting values for that key are rejected. The input quality decisions are assumed to be verified and authorised; the program checks only their relationship to the latest attempt and the simple fixture policy.

~~~python
"""Prepared unit-level production records, not SAP confirmation logic."""
from dataclasses import dataclass, replace

ORDER = "P44"
UNITS = {f"U{i:03}" for i in range(1, 101)}

@dataclass(frozen=True)
class Attempt:
    order: str
    unit: str
    number: int
    result: str
    blanks: int
    kits: int

@dataclass(frozen=True)
class Decision:
    order: str
    unit: str
    attempt: int
    action: str

def key(a):
    return (a.order, a.unit, a.number)

def reconcile(attempts, decisions):
    seen = {}
    for a in attempts:
        if (a.order != ORDER or a.unit not in UNITS
                or type(a.number) is not int or a.number < 1
                or a.result not in {"PASS", "FAIL"}
                or type(a.blanks) is not int or type(a.kits) is not int):
            raise ValueError("invalid attempt or scope")
        # Prepared example recipe: first attempt consumes one blank;
        # a repair attempt consumes one kit instead. Not an ERP BOM.
        required = (1, 0) if a.number == 1 else (0, 1)
        if (a.blanks, a.kits) != required:
            raise ValueError("unexpected material in this fixture")
        k = key(a)
        if k in seen and seen[k] != a:
            raise ValueError("conflicting attempt identity")
        seen[k] = a   # Identical retry contributes no additional attempt.

    histories = {}
    for a in seen.values():
        histories.setdefault(a.unit, []).append(a)
    if set(histories) != UNITS:
        raise ValueError("missing units")
    latest = {}
    first_pass = 0
    for u, h in histories.items():
        h.sort(key=lambda a:a.number)
        if [a.number for a in h] != list(range(1, len(h)+1)):
            raise ValueError("missing attempt")
        if any(a.result == "PASS" for a in h[:-1]):
            raise ValueError("rework after passing not authorised in this fixture")
        first_pass += h[0].result == "PASS"
        latest[u] = h[-1]

    disposed = {}
    for d in decisions:
        if (d.order != ORDER or d.unit not in latest
                or type(d.attempt) is not int or d.attempt != latest[d.unit].number):
            raise ValueError("quality decision does not refer to latest attempt")
        expected = "release" if latest[d.unit].result=="PASS" else "scrap"
        if d.action != expected:
            raise ValueError("unsupported disposition in this fixture")
        if d.unit in disposed and disposed[d.unit] != d:
            raise ValueError("conflicting disposition")
        disposed[d.unit] = d

    physical_pass = sum(a.result=="PASS" for a in latest.values())
    released = sum(d.action=="release" for d in disposed.values())
    scrap = sum(d.action=="scrap" for d in disposed.values())
    return {
        "units":len(histories), "attempts":len(seen), "first_pass":first_pass,
        "physical_pass":physical_pass, "released":released, "scrap":scrap,
        "awaiting_release":physical_pass-released,
        "failed_undisposed":len(histories)-physical_pass-scrap,
        "blanks":sum(a.blanks for a in seen.values()),
        "kits":sum(a.kits for a in seen.values()),
    }

def fixtures():
    first = [Attempt(ORDER,f"U{i:03}",1,"PASS" if i<=94 else "FAIL",1,0)
             for i in range(1,101)]
    repairs = [Attempt(ORDER,f"U{i:03}",2,"PASS",0,1) for i in range(95,99)]
    # Ninety release records and two scrap records. The rest have not yet
    # received a release decision; no inference from physical pass alone.
    quality = [Decision(ORDER,f"U{i:03}",1,"release") for i in range(1,91)]
    quality += [Decision(ORDER,f"U{i:03}",1,"scrap") for i in (99,100)]
    return first,repairs,quality

def verify():
    first,repairs,quality=fixtures()
    checks=0
    def eq(a,b):
        nonlocal checks
        assert a==b,(a,b)
        checks+=1
    def rejected(a,d):
        nonlocal checks
        try:reconcile(a,d)
        except ValueError:checks+=1
        else:raise AssertionError("unexpected acceptance")
    start=reconcile(first,[])
    eq(start["units"],100)
    eq(start["attempts"],100)
    eq(start["first_pass"],94)
    eq(start["physical_pass"],94)
    eq(start["released"],0)
    eq(start["failed_undisposed"],6)
    end=reconcile(first+repairs,quality)
    eq(end,{"units":100,"attempts":104,"first_pass":94,"physical_pass":98,
            "released":90,"scrap":2,"awaiting_release":8,"failed_undisposed":0,
            "blanks":100,"kits":4})
    eq(end["released"]+end["awaiting_release"]+end["scrap"]+end["failed_undisposed"],100)
    eq(reconcile(first+repairs+[repairs[0]],quality),end)
    eq(reconcile(first+repairs,quality+[quality[0]]),end)
    eq(reconcile(list(reversed(first+repairs)),quality),end)
    rejected(first+repairs+[replace(repairs[0],result="FAIL")],quality)
    rejected(first+repairs+[replace(repairs[0],order="P45")],quality)
    rejected(first+[replace(repairs[0],order="P45")]+repairs[1:],quality)
    rejected(first[1:]+repairs,quality)
    rejected([a for a in first if a.unit!="U091"]+repairs,quality)
    rejected(first+[replace(repairs[0],number=3)]+repairs[1:],quality)
    rejected(first+repairs+[Attempt(ORDER,"U001",2,"PASS",0,1)],quality)
    rejected(first+repairs+[Attempt(ORDER,"U091",2,"PASS",0,1)],quality)
    rejected(first+repairs+[Attempt(ORDER,"U101",1,"PASS",1,0)],quality)
    rejected(first+[replace(repairs[0],blanks=1)]+repairs[1:],quality)
    rejected(first+[replace(repairs[0],kits=0)]+repairs[1:],quality)
    rejected(first+[replace(repairs[0],number=True)]+repairs[1:],quality)
    rejected(first+repairs,quality+[Decision(ORDER,"U095",1,"release")])
    rejected(first+repairs,quality+[Decision(ORDER,"U099",1,"release")])
    rejected(first+repairs,quality+[Decision(ORDER,"U095",2,"scrap")])
    rejected(first+repairs,quality+[Decision("P45","U095",2,"release")])
    released=reconcile(first+repairs,quality+
        [Decision(ORDER,f"U{i:03}",1 if i<=94 else 2,"release") for i in range(91,99)])
    eq(released["released"],98)
    eq(released["awaiting_release"],0)
    eq(released["first_pass"],94)
    eq(released["attempts"],104)
    print(f"{checks} local rework-ledger checks passed.")

if __name__ == "__main__":
    verify()
~~~

**Expected result:** 31 local checks pass. At first inspection, 100 distinct units and 100 attempts produce 94 passes, six failures and no releases. After the four repair attempts, the report has 100 units, 104 attempts, 94 first passes, 98 physical passes, two scrapped units, 90 releases and eight passing units awaiting release. The prepared consumption is 100 blanks and four kits. Repeating an identical attempt does not add another kit or another unit. A missing first attempt, an out-of-scope record, conflicting duplicate or unsupported disposition cannot silently change those counts.

**Challenge:** count unit quantity by the total attempted operations instead of distinct units. That produces 104 rather than 100. Now remove the quality decision check and incorrectly mark every passing unit as released. The report loses the eight awaiting disposition. Remove the attempt identity or stale-quality-decision check and repeat the checks. Discuss which business document references and correction procedures must exist in the selected ERP/MES implementation to make these distinctions operational.

**Boundary:** the exercise assumes one operation, unit identities, a complete history, comparable attempt numbers, and a deliberately simple rule allowing rework only after failure. It does not model partial quantities, genealogy splits, reverse postings, more complex rework or stock statuses, actual material movements or costs. No SAP tenant, MES, PLC, equipment or actual quality decision was exercised. SAP's [Rework Loop](https://help.sap.com/docs/sap-digital-manufacturing/execution/rework-loop) and [In-Routing Rework Loops](https://help.sap.com/docs/sap-digital-manufacturing/execution/in-routing-rework-loop) describe supported approaches to routing rework; [Usage Decision for Inspection Lot](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2bc3ee8d1c83404e8cf62418640004f2/3a7fb6535fe6b74ce10000000a174cb4.html) describes the separate inspection decision. Verify the supported confirmation and consumption semantics for the actual deployment.

## Update log

- **26 December 2026:** Added a distinct rework case, first-pass yield versus physical pass count and quality release, a visual and a 31-check local unit/attempt ledger. Preserved the original shift interruption and recovery exercise.

- **24 December 2026:** Expanded the architecture study into a spoken lesson covering release authority, local observations, posting evidence, consumption reconciliation, recovery, routing changes and shift acceptance.
