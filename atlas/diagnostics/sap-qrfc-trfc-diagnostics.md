---
layout: default
title: "SAP qRFC and tRFC Troubleshooting: SMQ1, SMQ2 and SM58"
breadcrumb_label: SAP qRFC and tRFC Diagnostics
source_links:
  - title: SAP SMQ1 and SMQ2
    url: https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true
  - title: SAP ALE troubleshooting
    url: https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html
  - title: SAP inbound qRFC API documentation
    url: https://help.sap.com/saphelp_em92/helpdata/en/48/9c44d02ab0062fe10000000a42189d/content.htm?no_cache=true
  - title: SAP queue-status definitions
    url: https://help.sap.com/saphelp_snc70/helpdata/en/ad/7b623c6374a865e10000000a11402f/content.htm?no_cache=true
description: "Choose SMQ1, SMQ2 or SM58 for an SAP RFC delay. Check the first blocked unit, WAITUPDA, SYSFAIL and CPICERR before replaying work."
permalink: /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
last_modified_at: 2026-12-29
content_updated_at: 2026-12-28
schema_updated_at: 2026-11-21
primary_entity: sap-rfc-monitoring
entity_mentions:
  - sap-integration
  - sap-idoc
semantic_links:
  - type: parent_context
    title: SAP Integration Operations and Recovery
    url: /labs/enterprise-context/integration-operations/
  - type: diagnose_with
    title: Interpret SAP IDoc status records
    url: /atlas/diagnostics/sap-idoc-status-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Integration and interfaces
concept_type: diagnostic guide
sap_area: RFC / ALE / integration
business_process: Integration
status: reviewed
verified: true
last_reviewed: '2026-06-13'
author: Dzmitryi Kharlanau
article_visual: qrfc-serialized-backlog
og_image: /assets/img/articles/qrfc-serialized-backlog.webp
og_image_width: 1536
og_image_height: 1024
og_image_alt: "One blocked unit holds three subsequent units in an assumed serialized queue; investigation starts with the blocking error and recovery preserves the sequence."
tags:
- integration
- sap-ale
- diagnostics
- rfc
related:
- /atlas/diagnostics/idoc-aif-integration-diagnostics/
- /atlas/diagnostics/sap-idoc-status-diagnostics/
- /atlas/diagnostics/sap-interface-monitoring-diagnostics/
robots: index,follow,max-image-preview:large
sitemap: true
level: 2
study_example:
  comparison: true
  anchor: queue-blockers
  name: How many qRFC failures are behind twelve stalled units?
  description: The inbound qRFC monitor shows twelve stalled units. In this example each independent queue has one failed
    head. Every later unit in that queue is waiting its turn. The same backlog can call for very different investigations
    depending on how the units are distributed.
  citation: https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true
  reference: SAP inbound and outbound queue monitors in SMQ1 and SMQ2
  prompt: How many independent queues are blocked?
  mode: measure
  maximum: 12
  unit: failed
  remainder: waiting
  cases:
  - label: One
    value: 1
    finding: One failed unit holds up eleven others.
    summary: Which unit should the owner inspect?
    detail: Read the first unit’s error and business key. The eleven waiting units have yet to run. Their eventual outcomes
      remain unknown.
  - label: Three
    value: 3
    finding: Three failed units hold up nine others.
    summary: Do three failures imply three causes?
    detail: Compare the errors and affected keys. Three independent queues can encounter the same missing master data. Keep
      each queue’s evidence even if one owner handles the correction.
  - label: Twelve
    value: 12
    finding: All twelve units failed at the head of separate queues.
    summary: What would disprove this count?
    detail: A queue waiting on another queue breaks the independence assumption. Follow that dependency and identify the
      failure it leads to before counting another incident.
  related_example: /atlas/diagnostics/sap-idoc-status-diagnostics/#idoc-direction
  related_label: Distinguish a sender handoff from a receiver failure
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP qRFC and tRFC Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP qRFC and tRFC troubleshooting</h1>
    <p class="note-subtitle">Read the first blocked unit in each queue. A long waiting list can follow a single error.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#queue-blockers">Count the failed units in a backlog</a></p>
    {% include article-visual.html %}
    <h2>What does qRFC add to tRFC?</h2>
    <p>Transactional RFC (tRFC) and queued RFC (qRFC) carry many ALE, IDoc, and custom integration calls. qRFC adds queue-based serialization, so an earlier failed unit can hold later work in the same queue. The diagnostic task is to identify the direction, the first blocking unit, and whether the failure belongs to connectivity, authorization, scheduling, serialization, or the target application.</p>
    <p>Use SM59 when an outbound destination or connection is involved, but do not treat a successful destination test as proof that the queued function will execute successfully. Application data, authorization, locks, and queue state can still block the call.</p>

    <h2>Choose the monitor by processing path</h2>
    <p>In an ABAP system with these monitors, start with <code>SM58</code> for transactional RFC, <code>SMQ1</code> for an outbound queue or <code>SMQ2</code> for an inbound queue. Record the system, client, direction and queue name together. Identical names in two clients can lead you to different work.</p>
    <table>
      <thead>
        <tr><th>Evidence location</th><th>What it tells you</th><th>First diagnostic question</th></tr>
      </thead>
      <tbody>
        <tr><td>SM58</td><td>Transactional RFC units waiting or in error.</td><td>What does the exact error text say, and is the destination currently reachable?</td></tr>
        <tr><td>SMQ1</td><td>Outbound qRFC queues in the sending system.</td><td>Which first unit is blocking the queue, and which destination owns the next step?</td></tr>
        <tr><td>SMQ2</td><td>Inbound qRFC queues in the receiving system.</td><td>Did the called application fail, or is processing deliberately stopped or waiting?</td></tr>
        <tr><td>SM59</td><td>RFC destination definition and technical tests.</td><td>Does connection and logon work with the configured destination and user?</td></tr>
        <tr><td>Queue scheduler</td><td>Whether eligible queues are registered and processed automatically.</td><td>Is the queue registered, active, and within the intended scheduling scope?</td></tr>
      </tbody>
    </table>

    <h2>What if a process is awaiting an RFC response?</h2>
    <p>Record which screen shows the wait, the caller, the destination and when the call started. The wording alone cannot tell you whether the caller made a synchronous request, sent a transactional unit or used a queue. A synchronous call can be waiting while SM58 and both queue monitors are empty.</p>
    <p>For a synchronous request, ask the receiving team to match the function, user and time to the executing work and check for a <a href="/atlas/diagnostics/sap-lock-enqueue-diagnostics/">lock on the requested object</a> or a <a href="/atlas/diagnostics/sap-short-dump-diagnostics/">runtime error</a>. For a transactional call, trace the transaction ID. For qRFC, identify the queue and its first unfinished unit. If the destination itself fails, collect the <a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">SM59 test details</a>.</p>

    <h3>Would a second request help?</h3>
    <p>Suppose the receiving team finds a saved order at 10:02 while the caller still shows a wait. Ask for the order reference and match it to the original request. If they match, investigate the missing reply. If the receiver can only say “we have an order for that customer”, the outcome is still open.</p>
    <p>Try recovering the order without its SAP number. For a queued change, add a second test. Can the <a href="/labs/solution-architecture-bytes/idoc-reprocessing/">earlier message overwrite a later correction</a> if someone sends it again outside the queue?</p>

    <h2>Where to check in SAP</h2>
    <ul>
      <li>SM59 — RFC destination configuration and connection test.</li>
      <li>SM58 — tRFC monitor and error log.</li>
      <li>SMQ1 — outbound qRFC queue status.</li>
      <li>SMQ2 — inbound qRFC queue status.</li>
      <li>SM50 / SM66 — work-process evidence when the investigation points to an executing task or resource constraint.</li>
    </ul>

    <h2>Key tables / transactions / objects</h2>
    <ul>
      <li><strong>ARFCSDATA / ARFCSSTATE</strong> — tRFC data and status.</li>
      <li><strong>TRFCQOUT / TRFCQIN</strong> — qRFC queue tables.</li>
      <li><strong>RFCDES</strong> — RFC destination definitions.</li>
    </ul>

    <h2>Diagnostic workflow</h2>
    <ol>
      <li>Identify whether the evidence belongs to tRFC, outbound qRFC, or inbound qRFC. Capture the destination, function module, queue name, timestamps, and business key.</li>
      <li>For an outbound path, test the RFC destination in SM59 to separate basic connection and logon problems from queue or application failures.</li>
      <li>Check SM58 for tRFC errors and read the exact message on the oldest relevant failed entry.</li>
      <li>Check SMQ1 or SMQ2 according to direction. Inspect the first failed unit in the queue rather than a later symptom.</li>
      <li>Verify the RFC user authorization in the target system if the error is authorization-related.</li>
      <li>Check if the queue scheduler is running and if the queue is registered for scheduling.</li>
      <li>Confirm whether the target application already committed a business result before repeating the call.</li>
    </ol>

    <h2>Typical fixes or next actions</h2>
    <ul>
      <li>Repeat the failed tRFC unit only after connectivity, authorization, or application data has been corrected and duplicate-processing risk is understood.</li>
      <li>For qRFC, fix the first failed unit and use the release-appropriate repeat or activation action with the application owner.</li>
      <li>Do not delete or move a queue entry as a routine unblock step. That can break sequence, lose the only recoverable unit, or make later business state inconsistent.</li>
      <li>Use the exact SM59 failure to distinguish destination settings, network availability and logon problems before proposing a configuration change.</li>
      <li>Request a scoped authorization correction only when target-side evidence establishes the missing permission.</li>
      <li>Establish whether the scheduler or queue was intentionally stopped and resolve its ownership and prerequisites before activation.</li>
    </ul>

    <h2>What to capture first</h2>
    <p>Capture the RFC destination, sending and receiving systems, function module, queue name, first failing unit, exact error text, timestamps, business key, and whether other queues or interfaces are affected. For serialized flows, note the oldest blocked unit and queue depth; for authorization errors, record the target-side evidence without exposing credentials.</p>

    <h2>Waiting, application error, or communication error?</h2>
    <p>A long queue is a consequence to explain. Read the state and the first relevant unit before treating every delay as a failed connection. SAP's queue-status documentation distinguishes application failures, dependencies and communication-related states; the exact recovery action depends on direction and release.</p>
    <ul>
      <li><strong>WAITING:</strong> inspect dependencies on other queues. Waiting does not by itself identify a defective payload or failed scheduler.</li>
      <li><strong>WAITUPDA in SMQ1.</strong> The outbound unit depends on an update in the originating transaction. <a href="/atlas/diagnostics/sap-update-termination-diagnostics/">Check that update in SM13</a> before treating the wait as a connection failure. See <a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">SAP’s queue status definitions</a>.</li>
      <li><strong>SYSFAIL:</strong> read the error associated with the failed unit and involve the application owner. If a dump exists, match it to the failed unit by time and execution context.</li>
      <li><strong>CPICERR:</strong> read the long text. SAP also documents application-triggered retries that use this state, so the label alone does not prove a network fault.</li>
    </ul>
    <p>These distinctions follow <a href="https://help.sap.com/saphelp_autoid2007/helpdata/EN/d9/b9f2407b937e7fe10000000a1550b0/content.htm?no_cache=true">SAP's inbound queue-status documentation</a>. This is legacy documentation; confirm the behavior in the active release. This targeted source check on 12 September 2026 does not replace the page's recorded human review.</p>

    <h2>Interview exercise: one blocked unit, many waiting updates</h2>
    <p><strong>Synthetic case:</strong> four updates belong to one serialized queue. The first has an application error; the next three have not executed. The destination connection test succeeds. Explain why neither the successful test nor the queue length identifies the correction.</p>
    <details class="study-review">
      <summary>Review the diagnostic reasoning</summary>
      <p>The connection test answers a narrower technical question than execution of this business update. Read the first unit's error and business key, then establish whether data, application logic, a lock or another prerequisite explains it. The waiting units are consequences of the assumed order in this example, not three independently diagnosed failures.</p>
      <p>Before controlled recovery, establish the original outcome, the correction, dependencies and owner. Verify both queue progress and the intended business state afterwards. Deleting the first unit to shorten the queue would not prove successful processing.</p>
      <p><strong>Change the condition:</strong> the first unit has no application error and the queue is waiting on another queue. Follow that dependency before proposing a payload correction or scheduler restart.</p>
    </details>


{% include study-comparison.html %}

    <h2 id="queue-check-payback">When does a read-only qRFC queue check pay for itself?</h2>
    <p>Suppose a support engineer opens SMQ2 and finds one inbound unit in SYSFAIL with three updates waiting behind it. Today the engineer records the first error, finds the application owner and opens a ticket. Which part would you automate?</p>
    <p><strong>Automate observation and routing.</strong> A read-only monitor can record the queue, first blocked unit, age and error status. Send one ticket to the assigned team when its agreed alert threshold is met. If the same unit is still blocking on the next check, update that ticket. Three waiting updates behind one blocker call for one investigation.</p>
    <p><strong>Keep recovery with the owner.</strong> The application owner reads the error, checks the business document and decides whether a correction and controlled replay are safe. A quiet monitor is insufficient to close the incident. Verify queue progress and the intended business result. The example assigns no automatic restart or deletion rights.</p>

    <h3>Price one scheduled check</h3>
    <p>These are illustrative USD inputs. Count one queue checked at one scheduled interval, including healthy checks. Assume 2,400 checks a year, six minutes per manual check and $60 per engineer-hour. The monitor costs $4,500 to set up, $1,800 a year to run and $0.25 per check. One in four checks still takes eight minutes of human triage. Subsequent repair work is the same in both paths and is excluded.</p>
    <table class="study-table">
      <thead><tr><th scope="col">Year one</th><th scope="col">Calculation</th><th scope="col">Cost</th></tr></thead>
      <tbody>
        <tr><th scope="row">Manual checks</th><td>2,400 × 6 minutes × $1/minute</td><td>$14,400</td></tr>
        <tr><th scope="row">Read-only monitor</th><td>$4,500 setup + $1,800 running cost + $600 usage + $4,800 triage</td><td>$11,700</td></tr>
      </tbody>
    </table>
    <p>The modeled first-year saving is <strong>$2,700</strong>. Each check frees $3.75 of capacity after usage and average triage ($6 − $0.25 − $2). Covering $6,300 in first-year fixed costs takes <strong>1,680 checks a year</strong>. At 200 checks every month, the recurring benefit after running costs is $600 per month. That recovers the $4,500 setup cost in <strong>7.5 months</strong>, assuming steady volume from launch. Realizing a cash saving also depends on how the team uses the released time.</p>
    <p><strong>What changes the decision?</strong> If half the checks need eight minutes of triage, year-one automation costs $16,500, which is $2,100 more than the manual process. Before buying tooling, sample actual check time and the share needing review. Load this example in the <a href="/atlas/concepts/sap-ams-cost-reduction-framework/#queue-example">SAP support automation cost calculator</a> to find your threshold.</p>

    <h2>Safe recovery boundary</h2>
    <p>A restart is justified only when the failure cause is corrected, the original execution outcome is known, and the relevant application owner agrees with the replay path. Deletion requires an explicit recovery and reconciliation decision; it is not a diagnostic shortcut.</p>

    <h2 id="listen-follow-the-wait">Listen: follow the wait before fixing the error</h2>
    <p>When several parts of an integration stop making progress, start by finding the work they depend on. A queue that is waiting for another queue may have nothing wrong with its own message. That distinction determines whether we investigate one cause, ten symptoms, or ten genuinely different failures.</p>
    <p>Consider a distribution centre with a separate application for processing deliveries. It receives work from an ERP system. One morning a delivery update gets stuck. Shortly afterwards, the support monitor shows three queues that are not progressing. A colleague suggests putting all three on a list for reprocessing. Before we agree, I want to know what each queue is waiting for.</p>
    <p>We will follow one delivery through this situation and use the observations to design a useful read-only monitoring tool. The goal is to narrow the investigation while keeping the business decision with the team that owns the transaction. This is a practice case, not a description of a specific warehouse implementation.</p>
    <h3>Why a queue can stop on purpose</h3>
    <p>Start with the reason queues exist. In an ordinary conversation between systems, one program calls a function in another system. A synchronous remote function call waits for a reply before continuing. A transactional remote function call, or tRFC, records work for transactional delivery instead. SAP uses transaction identifiers to recognise this kind of work. The caller and receiver have their own evidence about what happened.</p>
    <p>Queued RFC adds another concern. Sometimes we need related work to be carried out in a particular order. An update to a delivery may depend on the original delivery being established first. If those operations arrive in the wrong order, the second instruction might be impossible to apply or might create an incorrect result. A queue can preserve the required order for the work assigned to it. Different queues need not share one universal order.</p>
    <p>SAP uses the term logical unit of work, often shortened to L U W, for a unit of processing that belongs together. For our investigation, think of this as a package of related function calls. We need to find which package is at the head of a particular queue. We also need to know whether its progress depends on another queue. Looking only at the total number of waiting packages misses both questions.</p>
    <p>The monitor we open depends on where we are investigating. In a classic SAP system, SM58 is the familiar monitor for transactional RFC. For queued RFC, SMQ1 shows outbound queues and SMQ2 shows inbound queues. Outbound means work waiting to leave the sending system. Inbound means work received for processing in the receiving system. The same business request can have evidence on both sides, but those are different observations. We should not call a row in one monitor the same row in another just because its name looks familiar.</p>
    <p>Today our example starts in SMQ2 on one receiving system, in one client. We already know that this particular interface uses inbound queued RFC. That removes one unknown from the exercise. On a real incident, establish the integration path first. If the caller is waiting for a synchronous response, it may be perfectly normal to find nothing in the queue monitors.</p>
    <h3>Follow the chain of waiting work</h3>
    <p>Our delivery update is in queue A. It shows a waiting status. The current dependency information says that its first unit must wait for queue B. Queue B is also waiting. Its first unit depends on queue C. Queue C shows a system failure on its first unit. We now have a more useful picture than three red rows.</p>
    <p>Read the arrows as a sentence: A waits for B, and B waits for C. The arrow points towards the work that must progress. It does not point in the direction in which messages physically travelled. That distinction is important when we draw the dependency graph. A graph is simply a collection of things and the relationships between them. Here the things are observed queue heads, and the relationship is a reported wait.</p>
    <p>SAP documents waiting states for queued RFC. The status called WAITING can describe a dependency on higher-priority work in another queue. WAITSTOP can describe a dependency on a queue that has been stopped. SAP also documents inbound queue status information that can include the name of the queue being waited for. Check the functions and monitor information available in the installed release. We are not inventing the relationship from two similar delivery numbers or two rows with close timestamps.</p>
    <p>In queue C, the system failure tells us that the current unit encountered a serious error while processing. It does not tell us why. We need the actual message, the function being executed, the context of the receiving system, and the business reference. If there is a matching runtime error, the receiving developer can inspect it. If the application rejects a required value, the functional team can investigate that value and the governing rule.</p>
    <p>Perhaps the original delivery cannot be established because a required piece of master data is absent. That is one explanation, not a diagnosis based on the status alone. We would confirm it using the error text and the application data. At this point we have a place to start: C. A and B remain part of the operational impact. They are not automatically two additional faulty messages.</p>
    <p>Notice what changes if C is ready or running instead of showing an error. Now we have a chain leading to work that might simply be progressing. We can observe its age and compare that with the expected processing window. If we see a persistent stall, investigate the scheduler, resources or the next available evidence. The graph cannot manufacture a failure from an otherwise healthy status.</p>
    <h3>Keep the queue state separate from its explanation</h3>
    <p>A fourth queue, D, has a communication-related error status and there is no observed dependency connecting it to the first three. A quick dashboard might show four unhealthy queues and propose four restarts. Our evidence supports a different worklist. Inspect the execution error in C and separately inspect the error text in D. Keep the three affected queues visible under the first investigation. We still do not know whether C and D share an underlying infrastructure problem.</p>
    <p>There is a reason not to turn the status in D into a network diagnosis. SAP’s general queue-status guidance describes cases in which CPICERR can also appear during application-triggered retry handling. The documented inbound status API gives a narrower description of this error. Verify the direction, monitor and release before interpreting it. Conversely, a destination test that succeeds now does not prove that a previous call executed successfully. Connectivity, application execution and business completion need their own evidence.</p>
    <p>On the outbound side there is another useful distinction. WAITUPDA can indicate that the queue depends on an update belonging to the originating transaction. SAP points to the update request if such a wait persists. A useful question is whether the source transaction completed the update that the queued work depends on. Forcing a queue to progress without resolving that question can make the two systems disagree. The source-side update needs its own investigation rather than a generic network repair.</p>
    <p>This gives us a principle that survives the particular SAP transaction names. A monitor gives us a state. The state suggests a question. The answer to that question requires evidence from the component or business process that owns it. We should not skip directly from a state to a corrective action.</p>
    <h3>What belongs in a dependency observation?</h3>
    <p>Now consider building the read-only service. Start with the smallest useful view of the queue. Keep the system, client, queue direction, queue name and reference to the current unit of work. Include the observed state, the relevant waiting relationship and when the information was obtained. Outbound routes can require additional destination context. Use whatever full identity the actual monitor needs rather than treating a queue name as a globally unique identifier.</p>
    <p>Two SAP clients might each contain a queue called C. One has failed and the other is running. If the monitor joins the two records using the name alone, the graph can direct us towards a completely unrelated incident. The example will restrict the path to the same receiving system and client. A real cross-system investigation needs explicitly correlated evidence from both systems.</p>
    <p>Time matters too. The monitor might read A at ten o'clock. When it reads C thirty seconds later, the failed unit has been processed and a different unit is at the head. We should not pretend that these records necessarily describe one consistent instant. In practice, take a bounded collection window, retain the timestamps and recheck a changing head or dependency before relying on the result. A collection number helps organise the reads; it does not make them atomic.</p>
    <p>For the small practice exercise, each record belongs to a prepared observation sample. We remove records from older samples and hold contradictory views of the same queue for inspection. Exact repeated observations within the sample need not become new cases. If the dependency points to a queue we did not read, the path is incomplete. A loop in the reported relationships means we cannot identify a reliable endpoint using those observations. It does not establish a deadlock in SAP.</p>
    <p>We also stop after a limited number of steps. There may be a very long dependency chain, or the service may have reached a boundary where another team must provide the evidence. A bounded investigation can return a partial result and explain what is missing. That is more useful than a confident summary based on the first few queue names.</p>
    <h3>Design the agent's responsibility</h3>
    <p>How much of this needs an LLM? The service that collects the data and follows a reported dependency is a good candidate for deterministic code. Its rules have clear inputs and outputs. We can run the same example in different input orders and expect the same result. It should not need a language model to decide whether a queue is missing from the sample.</p>
    <p>An LLM can help later, once the evidence is structured. Give it the relevant error texts, linked observations and a small set of approved runbooks. Ask for a concise incident explanation and the next read-only check. The model can help the engineer understand an unfamiliar application message. The service must preserve the original error text and references independently of the model's summary. Any lookup remains scoped to the receiver and incident.</p>
    <p>For example, a report could say that A and B depend on the failed unit currently observed in C. It could add that the error text suggests checking a missing field with the delivery team. That suggestion is a hypothesis until the owning team verifies it. For D, the report would preserve the separate error and ask for its exact context. It would not silently decide that D has the same cause as C.</p>
    <p>If the same unit in C is still blocking the same queues on the next collection, we can update an existing investigation rather than sending three new alerts. The observed head is part of the grouping key. When the head changes, we need another check. A shared unit of work can also appear in multiple queues. A grouped worklist is not proof of how many unique transactions failed, much less how many deliveries were lost.</p>
    <p>Do not give this monitoring service an activation or deletion capability. A responsible operator needs the corrected cause, the original business outcome and the appropriate recovery procedure. The failed work may concern a delivery already saved before an interruption. Repeating a business action incorrectly could create another result. We investigate the original reference and the current receiving document before the owner chooses recovery.</p>
    <p>The last step is important. After an authorized correction, we expect the affected queues to progress. But the business acceptance condition is separate. Did the delivery reach the right state? Did any subsequent updates arrive? Can the warehouse continue without using inconsistent data? An empty queue is a good operational observation. It does not on its own answer those questions.</p>
    <p>When reviewing the next stalled integration, begin with three questions. Which work is at the head? What does that work depend on? Which observation would establish that the intended business change actually happened? If you can answer them, you have made the support incident smaller without pretending it is already solved.</p>
    <h2 id="after-listening-queue-path">After listening: follow the reported queue dependencies</h2>
    <p>Explain aloud why the four observed queues do not justify four automatic recovery operations. Name the first two inspections and the business evidence needed before closure. What changes if C is running, unreadable, or waiting for A?</p>
    <figure>
      <img src="/assets/img/articles/qrfc-dependency-path.svg" alt="Scoped inbound queue heads A and B wait along a path ending at C with SYSFAIL; a separate queue D has CPICERR and needs its own error context. The graph does not establish a cause or authorization to replay." width="960" height="540" loading="lazy" decoding="async">
      <figcaption>Reported dependencies in the prepared exercise, not a real SAP incident.</figcaption>
    </figure>
    <h3>Run the normalized observation exercise</h3>
    <p>Save the code as <code>queue_path.py</code> and run <code>python3 queue_path.py</code>. The records represent already collected, normalized observations in one receiving SAP system and client. The same head can be observed in repeated rows; contradictory records in a sample require investigation. The iteration follows one documented waiting-queue reference per observation. It makes no SAP calls, reads no credentials, performs no activation and cannot establish that a live sample was coherent. Missing observations, cycles, out-of-scope dependencies and traversal limits remain visible. The model groups inspection endpoints by scoped queue, current head and type of investigation, not by guessed root cause or unique business transaction.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace
from itertools import permutations
from collections import defaultdict

@dataclass(frozen=True, order=True)
class Queue:
    system: str
    client: str
    name: str

@dataclass(frozen=True)
class Observation:
    queue: Queue
    head: str
    state: str
    sample: str
    waiting_for: Queue | None = None

def inspect(rows, starts, sample, limit=12):
    # Each row is normalized, from an authorized inbound monitor.
    # A sample label alone is not proof of a coherent live capture.
    current = defaultdict(set)
    for row in rows:
        if row.sample == sample:
            current[row.queue].add(row)

    def follow(start):
        seen = set()
        queue = start
        for _ in range(limit):
            if queue in seen:
                return ("cycle: inspect dependency evidence", queue, None)
            seen.add(queue)
            records = current.get(queue, set())
            if not records:
                return ("missing current observation", queue, None)
            if len(records) != 1:
                return ("conflicting observations", queue, None)
            row = next(iter(records))
            if not row.head:
                return ("missing head reference", queue, None)
            if row.state in {"WAITING", "WAITSTOP"}:
                target = row.waiting_for
                if not target:
                    return ("missing dependency", queue, row.head)
                if (target.system, target.client) != (
                    queue.system, queue.client
                ):
                    return ("dependency outside sample scope", queue, row.head)
                queue = target
                continue
            if row.waiting_for is not None:
                return ("inconsistent dependency evidence", queue, row.head)
            if row.state == "SYSFAIL":
                return ("inspect execution error", queue, row.head)
            if row.state == "CPICERR":
                return ("inspect exact error text", queue, row.head)
            if row.state == "STOP":
                return ("establish stop ownership", queue, row.head)
            if row.state in {"READY", "RUNNING"}:
                return ("observe progress; no error established", queue, row.head)
            return ("seek release-specific evidence", queue, row.head)
        return ("dependency limit reached", queue, None)

    return {start: follow(start) for start in sorted(set(starts))}

def review_groups(results):
    # Group observed endpoints, not inferred unique causes or replay authority.
    groups = defaultdict(list)
    for start, result in results.items():
        label, queue, head = result
        if label in {
            "inspect execution error", "inspect exact error text",
            "establish stop ownership"
        }:
            groups[(label, queue, head)].append(start)
    return {k: tuple(sorted(v)) for k, v in groups.items()}

a, b, c, d = (Queue("R", "100", n) for n in "ABCD")
elsewhere = Queue("R", "200", "C")
sample = "review-1"
rows = [
    Observation(a, "u1", "WAITING", sample, b),
    Observation(b, "u2", "WAITING", sample, c),
    Observation(c, "u3", "SYSFAIL", sample),
    Observation(d, "u4", "CPICERR", sample),
]
def run(changes, starts=(a, b, c, d), mark=sample, limit=12):
    return inspect(changes, starts, mark, limit)

expected = {
    a: ("inspect execution error", c, "u3"),
    b: ("inspect execution error", c, "u3"),
    c: ("inspect execution error", c, "u3"),
    d: ("inspect exact error text", d, "u4"),
}
checks = 0
def check(actual, wanted):
    global checks
    assert actual == wanted, (actual, wanted)
    checks += 1

for order in permutations(rows):
    check(run(order), expected)
check(review_groups(expected), {
    ("inspect execution error", c, "u3"): (a,b,c),
    ("inspect exact error text", d, "u4"): (d,),
})
check(run(rows + [rows[2]]), expected)
check(run(rows + [replace(rows[2], sample="review-0", state="READY")]), expected)
check(run(rows[:2]+rows[3:])[a], ("missing current observation",c,None))
check(run(rows[:2]+[replace(rows[2], sample="review-0")]+rows[3:])[a],
      ("missing current observation",c,None))
check(run(rows+[replace(rows[2],head="u9")])[a], ("conflicting observations",c,None))
check(run(rows+[replace(rows[2],state="READY")])[b], ("conflicting observations",c,None))
check(run([replace(rows[0], waiting_for=None)]+rows[1:])[a],
      ("missing dependency",a,"u1"))
check(run([replace(rows[0], waiting_for=elsewhere)]+rows[1:]+[
    Observation(elsewhere,"x","SYSFAIL",sample)])[a],
      ("dependency outside sample scope",a,"u1"))
check(run([rows[0],replace(rows[1], waiting_for=a),*rows[2:]])[a],
      ("cycle: inspect dependency evidence",a,None))
check(run([replace(rows[0], waiting_for=a),*rows[1:]])[a],
      ("cycle: inspect dependency evidence",a,None))
check(run(rows,limit=1)[a], ("dependency limit reached",b,None))
check(run(rows,limit=2)[a], ("dependency limit reached",c,None))
for state, label in [
    ("STOP", "establish stop ownership"),
    ("READY", "observe progress; no error established"),
    ("RUNNING", "observe progress; no error established"),
    ("OTHER", "seek release-specific evidence"),
]:
    check(run([*rows[:2],replace(rows[2],state=state),rows[3]])[a],
          (label,c,"u3"))
check(run([*rows[:2],replace(rows[2],head=""),rows[3]])[a],
      ("missing head reference",c,None))
check(run([*rows[:2],replace(rows[2],waiting_for=d),rows[3]])[a],
      ("inconsistent dependency evidence",c,"u3"))
check(run([replace(rows[0],state="WAITSTOP"), rows[1],
           replace(rows[2],state="STOP"),rows[3]])[a],
      ("establish stop ownership",c,"u3"))
check(run([*rows[:2],replace(rows[2],head="u9"),rows[3]])[a],
      ("inspect execution error",c,"u9"))
check(run(rows,starts=(a,a,b)),{a:expected[a],b:expected[b]})
check(review_groups(run(rows[:2],starts=(a,b))),{})
check(review_groups(run([*rows[:2],replace(rows[2],state="READY"),rows[3]])),
      {("inspect exact error text",d,"u4"):(d,)})
check(run(rows,mark="review-2")[a],("missing current observation",a,None))
print(f"{checks} queue path checks passed")</code></pre>
    <p>Expected: <code>49 queue path checks passed</code>. All 24 input orders produce the same worklist. Two waiting queues and the failed head lead to one observed execution-error inspection. The separate CPICERR requires its own exact error text. Old-sample, missing and contradictory rows do not become healthy results; a changed head receives a distinct inspection reference. Twelve deliberately faulty local variants were rejected. This is a bounded exercise, not an implementation of qRFC, an SAP scheduler, an atomic observation collector, a production incident deduplicator or a replay tool.</p>
    <p><strong>Technical references:</strong> SAP's <a href="{{ page.source_links[2].url }}">inbound qRFC API documentation</a> describes TRFC_QIN_STATE and its WQNAME waiting-queue reference for WAITSTOP or WAITING. The prepared monitor examples do not claim that every state is returned by that specific function. <a href="{{ page.source_links[3].url }}">SAP's queue-status guide</a> distinguishes waiting, communication-related and update-related states. Some status documentation concerns older releases; verify your deployed release, integration route, access rights and procedure. The function and status evidence here are used for analysis only, never to justify a state-changing call.</p>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true">SAP: SMQ1 and SMQ2</a></li>
      <li><a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">SAP: queue status in SMQ1</a></li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html">SAP: ALE troubleshooting guide</a></li>
    </ul>

    <h2>Boundaries and non-goals</h2>
    <p>This page is a diagnostic frame, not an RFC configuration guide. It does not cover RFC destination setup, SNC configuration, or load balancing. It does not replace SAP's RFC documentation.</p>

    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>

    <h2>Update log</h2>
    <ul><li>28 December 2026: Added a read-aloud queue-dependency lesson, one diagram and 49 local observation checks. The diagnostic reference and original human review record remain unchanged.</li></ul>

    <h2>Next diagnostic steps</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">SAP RFC Destination Diagnostics</a> — test connectivity and authorization for the RFC destination.</li>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">IDoc and AIF Integration Diagnostics</a> — go here when RFC errors appear together with IDoc failures.</li>
      <li><a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">SAP Interface Monitoring Diagnostics</a> — use this when multiple interfaces are affected at the same time.</li>
    </ul>

    <h2>Practical checklist</h2>
    <div markdown="1">
- [ ] Collect RFC destination, function module, queue name, and SM58/SMQ1/SMQ2 status. **Synthetic example:** destination TEST_DEST_01, queue Q_1234567890.

- [ ] Test the RFC destination in SM59 and capture the connection or authorization error.

- [ ] Check SM58 for failed tRFC entries and read the error text before restarting.

- [ ] Check SMQ1/SMQ2 for a persistent error, waiting, or manually stopped state and identify the first blocking unit.

- [ ] Verify the RFC user authorization in the target system if authorization is suspected.

- [ ] Confirm the queue scheduler is running and the queue is registered for scheduling.

- [ ] Safety limit: do not repeat, delete, or move a failed unit until the underlying cause, original outcome, and recovery owner are documented.
</div>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Integration</dd></div>
      <div><dt>SAP area</dt><dd>RFC / ALE / integration</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/saphelp_snc70/helpdata/EN/76/e12041c877f623e10000000a155106/content.htm?no_cache=true">SAP guidance for SMQ1 and SMQ2</a>, <a href="https://help.sap.com/docs/SAP_NETWEAVER_700/109c9fd96c53101484f0ceb38844e91e/48c1642f425831ebe10000000a42189b.html">SAP qRFC queue status guidance</a>, and the <a href="https://help.sap.com/docs/SUPPORT_CONTENT/techtsg/3362710617.html">SAP ALE troubleshooting guide</a>.</p>
    <p><strong>Date checked.</strong> 2026-08-11</p>
    <p><strong>Confidence.</strong> high for monitor purpose and recovery boundaries; medium for status handling that depends on the application and release.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">sap rfc destination diagnostics</a></p>
    <p><strong>Practical implication.</strong> Identify direction and the first blocking unit before restarting anything; a healthy destination does not rule out an application or serialization failure.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Practise with an incident</h2>
    <p>A team wants a blocked queue cleared immediately. Read the <a href="/datasets/incident-lab/#qrfc-queue">synthetic case</a>, identify the first failed unit and explain which later changes could be affected. Check your reasoning in the <a href="/agent-tools/incident-lab/#qrfc-queue-blocked">draft browser exercise</a>.</p>

    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">Idoc Aif Integration Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">SAP Interface Monitoring Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-rfc-destination-diagnostics/">SAP RFC Destination Diagnostics</a></li>
    </ul>
    <p>For recurring queue stalls, start by recording the queue age and the first blocking unit. The application owner can use those details to check whether replay is safe. Use the <a href="/atlas/concepts/sap-ams-cost-reduction-framework/#first-year-cost">SAP support automation cost calculator</a> to compare the cost of monitoring and human review with the time spent checking queues manually.</p>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>

{% include resource-measurement.html %}
