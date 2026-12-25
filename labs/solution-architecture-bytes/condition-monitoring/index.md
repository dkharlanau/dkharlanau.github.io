---
layout: solution-study
breadcrumb_label: Condition-based maintenance
study_sections:
  - id: time-series
    label: Equipment history
  - id: architecture
    label: Systems and ownership
  - id: notification
    label: Alert flow
    exercise: true
  - id: feedback
    label: Maintenance feedback
  - id: study-title
    label: Practice questions
title: "From a sensor alert to an SAP maintenance decision"
description: "Design a condition monitoring pilot with SAP Asset Performance Management and S/4HANA. Test equipment swaps, delayed readings and maintenance follow-up."
permalink: /labs/solution-architecture-bytes/condition-monitoring/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "From a sensor alert to an SAP maintenance decision architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - logistics-master-data
  - integration-observability
  - integration-recovery
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-02-04"
  organisation: "Sellafield Ltd"
  kind: "Prior information notice"
  finding: "The organisation announced an intended procurement of condition monitoring services. The notice leaves the technology choice open."
  question: "If an old reading arrives after a machine swap, which equipment record should receive it?"
source_links:
  - title: "Sellafield Ltd · Condition Monitoring prior information notice"
    url: https://www.find-tender.service.gov.uk/Notice/010075-2026
  - title: "SAP Asset Performance Management · Indicator monitoring"
    url: https://help.sap.com/docs/SAP_APM/8c95dca44fda4d56a17f6494f421758d/99f729b0b8af46cf93b7af817f734076.html?locale=en-US&version=Cloud
  - title: "SAP Asset Performance Management · Create a maintenance notification from an alert"
    url: https://help.sap.com/docs/SAP_APM/8c95dca44fda4d56a17f6494f421758d/b99cf82efca846b2ae27aa22d2b823a4.html
related:
  - /labs/solution-architecture-bytes/engineering-drawings/
  - /labs/solution-architecture-bytes/production-execution/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--condition-monitoring.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Which drawing belongs on an SAP maintenance order?"
    url: "/labs/solution-architecture-bytes/engineering-drawings/"
  - type: "related_topic"
    title: "Shop floor execution with SAP Digital Manufacturing"
    url: "/labs/solution-architecture-bytes/production-execution/"
# ai-discovery-managed:end
---
# From a sensor alert to an SAP maintenance decision

{% include labs/solution-byline.html %}

Assign every measurement to the asset that was present when the measurement was taken. That is the principle I would start with in a condition monitoring project. A temperature reading can be technically correct and still support the wrong maintenance decision. The problem is not always with the sensor. It can be with the identity and the timing of the measured object.
{: .journal-lead}

Imagine a packaging line with several stations. At one of them, a fixed sensor observes the temperature of a motor at a consistent position. The sensor is attached to the station rather than permanently to the motor. One morning the maintenance team removes an old motor, E seventeen, and fits a replacement, E twenty-two. The replacement is installed at nine o'clock. The sensor remains in place.

Ten minutes later the monitoring service receives a delayed batch of eight readings from the old motor. They were taken during the final minutes before the replacement. Some of them look unusually warm. The dashboard uses the currently installed equipment number, so it displays them against the new motor. The equipment number exists, the timestamps exist, the temperature values exist, and the application shows a perfectly reasonable chart. But its conclusion is wrong.

The [condition monitoring notice from Sellafield Ltd]({{ page.source_links[0].url }}) motivates the need to use measured condition in maintenance decisions. It is a prior information notice, not evidence of a deployed SAP solution. Our packaging example is separate from that procurement, and it is deliberately small enough to reason through.

## The sensor stays. The motor moves.
{: #time-series}

To understand the failure, we need to distinguish three objects. First, the sensor has an identity, calibration history and a measured quantity. Second, the station is a place in the production line where equipment operates. In an SAP maintenance design, a functional location may represent that position. Third, each motor is an individual equipment object with its own history. The exact master-data structure is a design choice, but it must allow us to distinguish the position from the installed asset.

When the motor is replaced, the location remains. The old motor may go to a repair bench, and the new motor starts its own operating history. If we store the time series only against the station, it is easy to show its past temperatures. If we store it against the motor without a record of its installation period, it is easy to tell the wrong story about that motor. The question to ask of the integration is: which equipment was at this location at that particular measurement time?

Think of a boarding pass. The seat number on an aircraft does not identify the person who has sat there all year. We need the flight and the assigned passenger for that flight. The same idea applies here. Station P four and sensor S one describe a measurement position. The installation record connects that position with a motor for a defined period of time. A sensor identifier alone is insufficient when the equipment can move.

In the case, the asset register contains two installation periods. E seventeen is installed up to, but not including, nine o'clock. E twenty-two is installed from nine o'clock onward. We use that boundary convention in the design so a measurement at exactly nine belongs to only one period. That convention is useful only if the recorded swap time reflects the real, approved event. If the team can record only a date, we do not magically obtain the missing minutes by choosing midnight. We must resolve the uncertainty before the affected readings can be assigned.

There are also two relevant times in each message. Measurement time tells us when the sensor observed the condition. Arrival time tells us when the system received the observation. Both matter. Measurement time determines the equipment and the historical sequence. Arrival time tells us how old the information is when someone is asked to act. A measurement taken before the swap does not turn into a measurement of the new motor just because it arrives later.

The producer's clock needs a defined convention, preferably a timestamp with an unambiguous offset and an agreed precision. We would verify synchronization between the gateway and the source of installation records, including clock resets and daylight saving changes. A sensor time that is only approximately correct near the swap boundary may not support automatic assignment even if the timestamp technically falls inside one period. The correct response may be an unresolved observation. Timing accuracy itself is a property of the evidence.

## Which motor generated the readings?
{: #architecture}

Before adding a new platform, I would identify which service already owns each piece of information. The gateway collects the measurements and attaches their timestamp, sensor identity, measurement type, unit and quality information. The historian records the time series and its raw evidence. The approved asset register records installation history, including replacements and corrections. An integration or processing service joins the reading to that history using the measurement time. The monitoring application evaluates the resulting indicator against an appropriate rule. Finally, the maintenance system manages the actual investigation and the work that follows.

{% include labs/solution-architecture.html %}

I would keep the historian as the origin of the raw measurements in this case rather than copy every sensor value into an ERP transaction. The processing service stores a reading reference, the chosen installation, and the version of the mapping record. It retains the original timestamp and the observed quality rather than replacing them with the values displayed on a dashboard. If the asset register is corrected later, an engineer can identify affected observations and examine why the association changed. Do not silently rewrite a previously approved maintenance decision when historical master data changes.

SAP Asset Performance Management, or APM, provides asset health and indicator monitoring capabilities. We can use its [indicator monitoring]({{ page.source_links[1].url }}) to examine values and alerts in the supported configuration. An indicator is a measured or derived property of a technical object. A temperature reading is one possible input; a calculated trend could be another. SAP's indicator documentation describes local indicators and the use of replicated measuring points. We need to confirm the actual ingestion mechanism, the object and indicator mapping, units, quality semantics and historical update behaviour in the intended tenant. The mapping rule just discussed is our proposed design, not a claim that APM automatically reconstructs equipment history for every delayed event.

Would I always introduce APM for this problem? No. Imagine one existing historian that already provides good event review, and a reliability engineer who works directly with the SAP maintenance team. A controlled review of the historian's episodes and manual maintenance notifications may cover the business need with fewer components. The choice changes when several sites need a consistent way to combine indicators, asset records, alerts and maintenance follow-up. Then the benefits of a common platform can justify integration and operational costs. I would compare the effort of reviewing the same number of meaningful episodes in both options before buying anything.

One question belongs outside this analytics architecture: what happens if the temperature reaches an unsafe level right now? That belongs to the approved local equipment protection and plant operating procedures. A cloud alert service or a language model must not be depended on as an emergency control path. The maintenance pilot works alongside those mechanisms; it does not replace them and does not control machinery.

## Eight readings can describe one event
{: #notification}

Now let us imagine that the eight readings from the old motor indicate a sustained deviation. Is that eight maintenance problems? Often it is one investigation with eight pieces of supporting evidence. Equally, two similar readings separated by an equipment change may belong to different investigations. The grouping must follow the engineering meaning of the data, not simply how many messages the broker received.

For the example, use a fixed ten-minute review window with a simple illustrative rule: at least three valid, distinct-time measurements of sixty degrees Celsius or more in the same installation and indicator window create a review candidate. This threshold belongs only to our example; it is not a recommended motor limit. In a real plant an engineer must define the valid operating conditions, sensor placement, measurement units, threshold, duration and response policy. A loaded motor and a motor that has just started may have different normal behaviour.

The eight readings belong to E seventeen. When the data is replayed at nine ten, the same observation identifiers and the same installation period should lead to the same episode identity. We can preserve one investigation candidate without discarding the underlying measurements. If an identical observation arrives again, it adds no new evidence. If the same identity arrives with a different value or a different measurement time, that is a source conflict. Investigate it rather than quietly accepting whichever version happens to reach us last.

There is another small detail. If we count three messages taken at exactly the same instant, we have not demonstrated three distinct measurement times. One burst of duplicated data could create a false episode. In the exercise we count unique measurement times, after rejecting conflicting identities and invalid evidence. In production, a rule may need a sampling interval, expected completeness, a sustained-duration test or an agreed definition of outliers. A fixed window can also split a continuous episode at its edge. The pilot deliberately uses a simple review candidate key; a human can link adjacent candidates to the same investigation. We would test tighter episode rules if this produces too much reviewing work.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Assign a delayed observation to the motor installed when it was measured</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Historian</strong><span>08:55 · P4</span><small>Keep the original time and quality flag for each of eight readings.</small></li>
    <li><strong>Asset register</strong><span>09:00 · swap</span><small>End the installation of E17 at P4. Record the start of E22 with the same clock convention.</small></li>
    <li><strong>Monitoring</strong><span>09:10 · late batch</span><small>Resolve the earlier readings to E17 and group the related observations for review.</small></li>
    <li><strong>Maintenance</strong><span>One investigation</span><small>Check for existing work on E17. Attach the accepted SAP notification number and record the finding.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

Let us follow the candidate into maintenance. The first question is whether there is already an investigation for E seventeen with the same observed condition. The reliability engineer needs to see the measurement evidence, the resolved installation and the reason the episode was selected. If the episode was delayed, the age of the evidence should be visible. E seventeen may already be on a repair bench while E twenty-two is running at the station. A valid historical warning does not necessarily imply that anyone should visit the original station now.

SAP documents a [manual notification route from an alert]({{ page.source_links[2].url }}) in which a suitably authorised user creates a notification and the associated S/4HANA reference can be displayed. We need to confirm the connected system, relevant notification configuration and roles. I would begin with review-only candidates and use the existing maintenance owner's approval path. The notification records a concern that deserves investigation or follow-up. The maintenance planner decides about work, resources, location and priority. Neither the alert nor the notification is proof of a confirmed equipment failure.

A timeout can complicate this flow. Suppose the engineer approved creation and a notification was created in S/4HANA, but the confirmation did not return to the calling service. Creating another notification immediately could produce duplicate work. Store the stable episode reference and intended operation with a deliberate recovery state. On an uncertain response, use a supported target search or reconciliation route to establish whether the work already exists. If we cannot determine the outcome, keep it unresolved for the maintenance owner. The local grouping exercise only demonstrates candidate identity; it cannot establish idempotency of a remote SAP write.

## What did the inspection find?
{: #feedback}

Condition monitoring needs a feedback loop. When an engineer completes an investigation, the result should be connected to the original episode rather than simply closing a dashboard alert. The engineer may find evidence of a fault, discover that the sensor was loose, determine that the operating condition was normal, or leave the diagnosis inconclusive. These are different outcomes. They should not all become a generic successful alert.

I would also inspect the maintenance jobs that did not begin with a monitoring alert. Consider a month with twenty reviewed episodes, six confirmed findings and four other relevant issues discovered in routine inspection. Those are example numbers. If we only look at alerts, six findings sound promising. Yet the four other issues tell us something about the coverage of the monitoring system. The comparison needs a defined population and comparable evidence; we cannot calculate a reliable detection rate if only the alerted equipment was inspected. A missing outcome should remain unknown, not become a negative training label.

Before deciding whether we need machine learning, I would first reproduce the existing threshold rule with historical data and measure the number of review candidates, the number of confirmed findings and the amount of review effort. A model may be useful for ranking complex patterns under different operating conditions, especially where a simple threshold generates too many alerts. It needs trustworthy equipment identity and meaningful labels, and it must be compared with the simple rule at the same review capacity. A model that produces more alerts can find more faults simply because it asks engineers to do more work. That is not necessarily an improvement.

A language model could help a planner summarize three inspection notes or retrieve the appropriate approved maintenance documentation. It should cite the underlying evidence and retain the distinction between observations, technician findings and speculation. The rule that assigns a reading to an installation and the rule that checks measurement units do not need a model. They are explicit relationships and validations. If we train a classifier on observations assigned to the wrong equipment, even a very accurate model score can conceal a bad dataset.

The requirements for this pilot would be concrete: each accepted observation must have exactly one supported installation association at measurement time, an unresolved association must stay out of the automatic candidate path, and a replay must not multiply investigations. A reviewer must be able to trace the selected candidate to the original measurements and final inspection finding. These are acceptance conditions for the monitoring workflow, not claims about predicted machine failures.

The pilot is small: one packaging line, an agreed indicator family, replayable history, a maintenance planner and a responsible reliability engineer. We would measure data arrival delays, unassigned measurements, conflicting identities, repeated candidate episodes and the time from review to recorded findings. We would compare the cost of collecting and storing large volumes of raw data with the cost of keeping summaries and references. A summary must still preserve the evidence needed to investigate unusually short or delayed changes. Test those cases before reducing retention.

The mental model I want to retain is measurement, installation, episode and finding. What did the sensor observe, and when? Which asset was actually present? Which observations justify a single investigation? What did the engineer discover? If we cannot answer one of those questions, the next action is not necessarily to buy a more advanced predictive platform. It may be to improve the evidence that connects the sensor to the maintenance decision.


## After listening: replay a batch across an equipment swap
{: #verify-condition-episode}

This local example uses seconds from 08:00 in one agreed clock convention. A reading's trusted-time flag is supplied by an upstream quality check; this exercise does not validate actual clock synchronisation. The old installation ends at 3,600 seconds (09:00), and the new installation begins at that instant. The eight original readings start at 08:55 and arrive at 09:10. A fixed review window is ten minutes; three distinct accepted measurement times at or above 60 degrees Celsius qualify for a review candidate. These illustrative thresholds are not equipment operating or safety limits. Candidate identity includes the installation and mapping version. In a real implementation persist and reconcile approved investigation references when mapping records are revised; do not automatically open a new notification because an association changed. Data are valid typed fixtures; authentication, raw ingestion, timestamp uncertainty estimation, sampling sufficiency, durable state, concurrent writes and real notification creation are outside the exercise.

Save as `monitor.py` and run `python3 monitor.py` with Python 3.10 or newer.

```python
from dataclasses import dataclass, replace
from collections import defaultdict

@dataclass(frozen=True)
class Installation:
    source: str
    station: str
    sensor: str
    equipment: str
    install_id: str
    version: int
    start: int
    end: int | None  # exclusive

@dataclass(frozen=True)
class Reading:
    source: str
    event: str
    station: str
    sensor: str
    measured: int
    arrived: int
    indicator: str
    unit: str
    value: int
    good: bool = True
    trusted_time: bool = True

def payload(r):
    # Arrival time is transport evidence, not the measurement identity.
    return replace(r, arrived=0)

def assess(readings, installations):
    occurrences = defaultdict(list)
    for r in readings:
        occurrences[(r.source, r.event)].append(r)
    rejected, episodes, assignments = {}, defaultdict(set), {}
    for identity, copies in occurrences.items():
        if len({payload(r) for r in copies}) != 1:
            rejected[identity] = "conflicting occurrence"
            continue
        r = min(copies, key=lambda x: x.arrived)
        if not r.trusted_time or r.measured > r.arrived:
            rejected[identity] = "uncertain clock"
            continue
        if not r.good or r.indicator != "temperature" or r.unit != "C":
            rejected[identity] = "invalid indicator evidence"
            continue
        matches = [i for i in installations
                   if (i.source, i.station, i.sensor) ==
                      (r.source, r.station, r.sensor)
                   and i.start <= r.measured
                   and (i.end is None or r.measured < i.end)]
        if len(matches) != 1:
            rejected[identity] = "unresolved installation"
            continue
        i = matches[0]
        assignments[identity] = (i.equipment, i.install_id, i.version)
        if r.value >= 60:
            key = (r.source, r.station, r.sensor, i.equipment,
                   i.install_id, i.version, r.indicator, r.measured // 600)
            episodes[key].add(r.measured)
    return assignments, rejected, {
        k: tuple(sorted(times)) for k, times in episodes.items() if len(times) >= 3
    }

def run_checks():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    old = Installation("plant", "P4", "S1", "E17", "I1", 1, 0, 3600)
    new = Installation("plant", "P4", "S1", "E22", "I2", 1, 3600, None)
    history = [old, new]
    batch = [Reading("plant", f"r{i}", "P4", "S1", 3300 + 10*i,
                     4200, "temperature", "C", 61+i) for i in range(8)]
    assigned, rejected, candidates = assess(batch, history)
    old_key = ("plant", "P4", "S1", "E17", "I1", 1, "temperature", 5)
    new_key = ("plant", "P4", "S1", "E22", "I2", 1, "temperature", 6)
    check(len(assigned), 8)
    check(set(assigned.values()), {("E17", "I1", 1)})
    check(rejected, {})
    check(candidates, {old_key: tuple(range(3300, 3380, 10))})
    # Transport duplicates and arrival permutation must not add episodes.
    replay = [replace(r, arrived=4300) for r in reversed(batch)]
    check(assess(batch + replay, history), (assigned, rejected, candidates))
    # Current installation alone cannot explain the past.
    check(len(assess(batch, [new])[1]), 8)
    check(assess(batch, [new])[2], {})
    # Exactly nine o'clock belongs to the new installation.
    boundary = replace(batch[0], event="boundary", measured=3600)
    check(assess([boundary], history)[0][("plant", "boundary")], ("E22", "I2", 1))
    later = [replace(boundary, event=f"new{i}", measured=3600+i*10) for i in range(3)]
    check(set(assess(batch + later, history)[2]), {old_key, new_key})
    # Even an overlapping window cannot join different installation periods.
    shifted = [replace(old, end=3350), replace(new, start=3350)]
    check(len(assess(batch, shifted)[2]), 2)
    # No best guess when overlapping or missing.
    check(assess(batch, [old, replace(new, start=3200)])[0], {})
    check(len(assess(batch, [old, replace(new, start=3200)])[1]), 8)
    check(assess(batch, [replace(old, end=3200), new])[2], {})
    # Scope the sensor and location, not just a plausible equipment number.
    check(assess(batch, [replace(old, sensor="S2"), new])[0], {})
    check(assess(batch, [replace(old, station="P5"), new])[0], {})
    check(assess(batch, [replace(old, source="other"), new])[0], {})
    # Conflicting repeat excludes the identity from the candidate evidence.
    bad_copy = replace(batch[0], value=99)
    a, bad, episodes = assess(batch + [bad_copy], history)
    check(bad[("plant", "r0")], "conflicting occurrence")
    check(len(a), 7)
    check(episodes[old_key], tuple(range(3310, 3380, 10)))
    check(assess(batch + [bad_copy], history), assess([bad_copy] + batch, history))
    check(assess(batch[:3] + [bad_copy], history)[2], {})
    for invalid, reason in [
        (replace(batch[0], trusted_time=False), "uncertain clock"),
        (replace(batch[0], arrived=3299), "uncertain clock"),
        (replace(batch[0], good=False), "invalid indicator evidence"),
        (replace(batch[0], unit="F"), "invalid indicator evidence"),
        (replace(batch[0], indicator="vibration"), "invalid indicator evidence"),
    ]:
        a, bad, episodes = assess([invalid] + batch[1:3], history)
        check(bad[("plant", "r0")], reason)
        check(episodes, {})
    # Distinct IDs do not establish distinct measurement times.
    same_time = [replace(batch[0], event=f"x{i}") for i in range(3)]
    check(assess(same_time, history)[2], {})
    check(assess([replace(r, value=59) for r in batch], history)[2], {})
    check(assess([replace(r, value=60) for r in batch[:3]], history)[2],
          {old_key: (3300, 3310, 3320)})
    # Keep revision evidence; changes require a reviewed reconciliation.
    revised = replace(old, version=2)
    check(set(assess(batch, [revised, new])[0].values()), {("E17", "I1", 2)})
    check(assess(batch, [revised, new])[2].keys() == candidates.keys(), False)
    print(f"{count} checks passed")

if __name__ == "__main__":
    run_checks()
```

Expected: `36 checks passed`. All eight delayed observations belong to E17 and form one candidate. Replaying them in reverse arrival order leaves the result unchanged. The nine-o'clock boundary belongs to E22. Missing or overlapping installations, conflicting occurrence identities, bad units and uncertain timestamps do not justify automatic assignment. Twelve deliberately faulty variants were rejected in local checks. This is an in-memory replay of prepared data, not a measured plant result, SAP tenant test or equipment control system.

For a follow-up design discussion, change the approved swap time so it falls within the first batch. Which existing candidate needs review? What record would establish the correct installation time? Explain why a maintenance investigation must not be silently duplicated or reassigned when historical mapping is corrected.

## Update log

- 25 December 2026: expanded the spoken architecture walkthrough, explained sensor, position, equipment and event time, compared the historian-only and APM options, clarified candidate grouping and maintenance authority, and added a local replay with failure checks. Verified the public notice and SAP indicator and notification documentation; no actual equipment, historian, SAP tenant, model or notification operation was tested.
