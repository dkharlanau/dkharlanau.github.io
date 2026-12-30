---
layout: solution-study
breadcrumb_label: Meeting notes on a laptop
study_sections:
- id: problem
  label: Review criteria
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Play the correction
  exercise: true
- id: pilot-test
  label: Compare the baseline
- id: study-title
  label: Practice questions
title: Local meeting notes with whisper.cpp and Ollama
description: Turn a recording into a reviewable action list on one laptop. Compare local speech recognition,
  structured extraction and human approval against manual notes.
permalink: /labs/solution-architecture-bytes/meeting-actions/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-30'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed.
search_intent: Local meeting notes with whisper.cpp and Ollama architecture, alternatives, failure tests and
  pilot size
career_impact: mapped
career_skills:
- ai-evaluation
- ai-data-governance
tags:
- enterprise-architecture
- solution-design
- ai
- business-ai
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2025-05-23'
  organisation: UK government
  kind: Public service trial
  finding: The UK government reported using Minute to take notes during a meeting chaired by the Prime Minister.
  question: Could a project office review commitments on a laptop without sending recordings to a hosted service?
source_links:
- title: GOV.UK · Minute in a government meeting
  url: https://www.gov.uk/government/news/ai-experiments-see-humphrey-help-townhalls-cut-costs-and-improve-services
- title: whisper.cpp · Local speech recognition
  url: https://github.com/ggml-org/whisper.cpp
- title: Ollama · Structured outputs
  url: https://docs.ollama.com/capabilities/structured-outputs
related:
- /labs/solution-architecture-bytes/ticket-routing/
- /labs/solution-architecture-bytes/visual-inspection/
# ai-discovery-managed:start
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--meeting-actions.json"
entity_mentions:
  - "business-ai"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Routing multilingual support tickets with SetFit and Jira"
    url: "/labs/solution-architecture-bytes/ticket-routing/"
  - type: "related_topic"
    title: "Visual inspection on an industrial PC with Anomalib and OpenVINO"
    url: "/labs/solution-architecture-bytes/visual-inspection/"
# ai-discovery-managed:end
---
# Local meeting notes with whisper.cpp and Ollama

{% include labs/solution-byline.html %}

**Principle: separate what was said, what the AI proposes and what the organisation actually agrees to.** A meeting assistant should turn speech into reviewable evidence before it turns it into work. This separation determines how we design the models, the storage and the approval process.
{: .journal-lead}

Start with the basic components. A microphone converts sound into a recording. Automatic speech recognition, often called ASR, estimates which words were spoken. It can produce a transcript with time intervals so that a person can return to the sound. The transcript is an interpretation of the recording, not a definitive account of who accepted an obligation.

A large language model, or LLM, has a different job. It can read that transcript and suggest a short list of decisions, actions and open questions. It does not need access to the project management system to do this. The application around the model selects the material, checks the response, stores versions and presents the evidence. That surrounding application, not the model, controls what the user can approve or export.

Picture a review of a data migration. Early in the meeting a colleague suggests that the business analyst could run the migration. Two minutes later the analyst offers to review the plan and explains that the migration itself belongs to the integration team. Nobody from that team confirms the assignment. After the meeting an assistant produces an action list saying that the analyst will run the migration next Friday.

The error is not just the wrong name. There are two distinct pieces of work, and a suggestion was transformed into a commitment. Even a perfect transcript would not be enough if the extraction step misunderstands the conversation. If the output goes directly into a task system, the organisation could begin planning around an obligation that has never been accepted.

The [UK government's account of Minute]({{ page.source_links[0].url }}) describes using AI to take meeting notes in public service contexts. Our proposal concerns a considerably smaller tool for a project team: an authorised recording, a laptop, an offline speech-recognition model and a local language model. The purpose of the example is to explore the process from recording to reviewed action list. We are not claiming that this tool has been deployed or that the government's results apply to it.

## Start with the minutes people would dispute
{: #problem}

I would define the output with the person who is responsible for the minutes. A summary of topics discussed is not the same as a list of agreed decisions. A decision is not always an action, and an action is not necessarily assigned to a person. An unresolved question should remain unresolved rather than being converted into a confident instruction.

Use a short, prepared meeting in which the participants make several types of statement: a proposal, a clear commitment, a correction, a cancelled commitment and a question with no answer. Have two people independently prepare the expected notes. Where they disagree, listen to the relevant segment and agree how the uncertainty should be reflected. It is fine to record that a proposed owner is not confirmed. The assistant should not be rewarded for filling every field.

For example, the words “next Friday” do not establish a calendar date on their own. The meeting's date, timezone and the speaker's intended convention matter. Save the original phrase with its source location, and keep the resolved date empty when there is ambiguity. Likewise, a name that the recognition model heard is not automatically a unique employee identifier. If two people have similar names, ask the reviewer rather than creating a task for the wrong person.

These distinctions define our structured output. For each candidate action, we need a description, its state, a proposed or confirmed owner if supported, the deadline if clearly agreed, and references to the relevant transcript or audio segments. A suggestion should never receive the same state as an accepted commitment. A later correction should supersede an earlier proposal without erasing the original context.

## A recording, two models and one local file
{: #architecture}

The first decision is whether the recordings can be made and processed at all. Use meetings in which recording and the chosen processing method are authorised, with participants informed according to the applicable policy and legal requirements. A local application does not make an unauthorised recording acceptable. For the first demonstration I would use a prepared recording, not confidential customer meetings.

The architecture has three components. First is a transcription process that turns audio into text with timestamps. Second is an extraction process that identifies possible decisions and actions from that text. The third is the review application that presents the proposed result and lets the chair confirm, correct or reject it.

[whisper.cpp]({{ page.source_links[1].url }}) is an implementation of the Whisper speech-recognition model that can run locally. Its job is to produce the transcript, not to decide who owns a project task. The model choice depends on the languages spoken, microphone quality, available memory and acceptable processing time. Compare several supported model sizes on the actual laptop before settling on one. Faster recognition may be useful, but a model that misses names and negations could create more review work.

{% include labs/solution-architecture.html %}

I would preserve the original time intervals, give transcript segments stable identities and keep a version of the transcript used for each extraction. A speech recognition model can make an error even when its output looks natural. Speaker attribution is a separate challenge, especially when people interrupt one another. Do not treat a transcription or guessed speaker label as definitive proof of identity. The reviewer must be able to listen to the relevant passage.

The second model receives selected transcript segments and proposes a structured list. [Ollama's structured outputs]({{ page.source_links[2].url }}) lets a local model respond using a specified JSON schema. This helps the application know which fields to expect. Suppose the result includes a segment ID that does not exist, or sets an assigned owner without a supported basis. The application can reject the invalid reference or keep the item unconfirmed. Valid JSON does not establish that the proposed owner is correct.

For a longer recording, we may divide the transcript into chunks so the model can process manageable sections. A correction can occur far from the original proposal, however. The extraction workflow needs a second pass that links related actions and revisions across sections. Preserve the relevant evidence and show the reviewer the earlier and later passages together. If the connection is uncertain, leave it open. A longer context window is useful, but it does not remove the need to resolve conflicting statements.

Local processing is an architectural choice, not a complete privacy guarantee. Preload the selected models from verified sources, test that the application runs with the network disconnected, and keep working data under the user's permitted account. Consider temporary files, crash recovery, backups and any optional telemetry. If the chair deletes working audio under the approved retention policy, the application should explain what was removed and which authorised records remain. A managed shared system may provide stronger organizational retention and access controls than a badly configured laptop. The decision depends on the actual environment and policy.

## What happens when responsibility changes?
{: #walkthrough}

Return to the migration discussion. The initial suggestion appears in segment twelve. It should be recorded as a proposal rather than an assigned obligation. The correction in segment nineteen identifies two different pieces of work: the analyst offers to review the plan, while responsibility for running the migration is attributed to the integration team.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Two statements about the same migration</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Segment 12</strong><span>A suggestion</span><small>Keep the exact words about the suggested owner. An assigned owner would be premature.</small></li>
    <li><strong>Segment 19</strong><span>A correction</span><small>Retrieve both spans. Record plan review and migration as separate proposed actions.</small></li>
    <li><strong>Chair</strong><span>Check acceptance</span><small>Ask whether an authorised integration-team representative accepted. Keep ownership unresolved if nobody can show the commitment.</small></li>
    <li><strong>Export</strong><span>Reviewed minutes</span><small>Save the plan review if confirmed. Leave a visible question about the migration. No ticket is created.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The application should show both passages so the chair can verify the distinction. The integration team is mentioned, but we have not yet heard whether its representative accepted responsibility or whether the chair authorised the assignment under the meeting's rules. The minutes can preserve the question rather than making an unsupported claim. If the chair confirms the analyst's plan review and leaves the migration assignment unresolved, those decisions should remain visible in the resulting notes.

The important technical question is how to connect a correction to an earlier action. Two actions may use almost identical words. Reviewing a migration plan, approving that plan and performing the migration are different commitments. A system that groups every sentence containing the word migration may lose one of them. A model can suggest which pieces of evidence belong together, but only a confirmed relationship may revise an accepted record.

I would give each meeting a stable identifier. Each candidate action also needs its own identifier, and the accepted record needs a revision. Those identifiers are owned by the application. They are not generated anew from the latest wording on each run. A transcript segment reference should include the meeting and transcript revision, not just the number nineteen. A segment can change when the recogniser splits the audio differently. Without the revision, a reviewer might open an unrelated passage even though the segment number still exists.

Now follow the review of the migration plan. The chair listens to the evidence and accepts the analyst's offer. The application saves revision one of that action. The other action, running the migration, remains a separate unresolved candidate. A later transcription pass discovers a wrongly recognised word. It creates a new transcript version and a new extraction proposal. The previously accepted review still exists, linked to the earlier evidence. The new proposal is not yet an approved correction.

This is why I prefer two records rather than one editable summary. The first is a history of generated proposals with references to the transcript version. The second is the accepted action with its own revision and evidence references. The chair can confirm a new version, but only after seeing what it changes. When the evidence changes, the interface can indicate that a fresh review is needed. It should not silently mark the old approval as approval of the new words.

There is a simple way to build that boundary on a laptop. A SQLite database can store both records. The application validates the proposed changes and opens a transaction for the approval. Its update requires the exact meeting, action identifier and accepted revision shown to the reviewer. If another reviewer has already changed the action, the condition fails. The first reviewer must read the new version rather than overwrite it. This is a form of optimistic concurrency control. The [SQLite transaction documentation](https://sqlite.org/lang_transaction.html) explains the underlying transaction behaviour; SQLite does not supply the business approval rule for us.

The same distinction applies to exporting. An approved version of the plan review permits precisely that record to enter a proposed export, not every later extraction about the migration. If the exported action already exists and the chair changes it, the system must reconcile that change with the existing external task. It must not treat each revision as a completely new obligation. For the local prototype I would stop before that integration and keep the evidence visible.

If the organisation later wants to export approved minutes into a shared task system, create a separate integration boundary. It must know which actions are approved, the intended recipient, the action identity and the version of the accepted task. If the task export succeeds but the reply is lost, retrying should not create a second task where the target contract allows reliable reconciliation. Until that design has been verified, produce a reviewable local action list rather than automatically creating tickets or notifying people.

## When I would remove the second model
{: #pilot-test}

The most useful baseline is a searchable transcript and a person preparing notes manually. Adding a model can save time, but it may also introduce false action items that require correction. Compare both approaches on the same kind of prepared meeting, with reference decisions agreed before the trial. Vary the task order and recordings so a reviewer does not simply remember the answers from the previous condition.

Measure missed commitments, invented owners, ambiguous dates that became falsely specific, and time spent validating or correcting the output. Count the review time, not only model inference. Test interruptions, overlapping speech and a correction made much later in the meeting. Interrupt the extraction process and check that approved edits survive. Reopen the project under another local account and verify that it cannot read data outside the agreed boundary.

If most of the benefit comes from searchable timestamps and accurate speech recognition, use those features without automatic structured extraction. If the model consistently helps a reviewer locate real commitments and reject wrong assignments more quickly, then it has earned its place. That is a practical engineering choice, not an argument for using more models.

Remember the sequence: speech, evidence, agreement. Recognition tells us what was probably said. Evidence lets a reviewer return to the source. Agreement determines whether it belongs in the official record. The value of the assistant is making that last decision easier for the human, not making it on their behalf.

**After listening: Keep the correction and the approval.** Review the two statements about the migration, then decide which candidate can be confirmed and which one needs further evidence. Try a regenerated action that would overwrite an earlier approved correction, and an export without authorization. Ten local prepared evidence and export-authority checks passed. No audio was generated or recorded, no transcription or LLM inference was run, and no ticket was created.

## Check the exact approval boundary

This local Python example checks a simplified approval predicate, not the speech models, SQLite implementation or task export. Each proposal carries its meeting, action, transcript revision and segment. The reviewer must approve the exact proposal and current accepted revision. The application, not the model, supplies the trusted approval and current record. An unmatched reference or stale revision means hold.

~~~python
def can_accept(current, proposal, approval, evidence):
    meeting, action, revision = current
    pm, pa, transcript, segment, candidate = proposal
    return (
        (pm, pa) == (meeting, action)
        and (pm, transcript, segment) in evidence
        and approval == (
            meeting, action, revision, transcript, segment, candidate
        )
    )


current = ("M1", "review", 1)
evidence = {("M1", "T1", 19), ("M1", "T2", 19)}
proposal = ("M1", "review", "T1", 19, "P1")
approval = ("M1", "review", 1, "T1", 19, "P1")
assert can_accept(current, proposal, approval, evidence)
assert not can_accept(("M1", "run", 1), proposal, approval, evidence)
assert not can_accept(("M2", "review", 1), proposal, approval, evidence)
assert not can_accept(("M1", "review", 2), proposal, approval, evidence)
assert not can_accept(current, ("M1", "review", "T2", 19, "P1"), approval, evidence)
assert not can_accept(current, ("M1", "review", "T1", 19, "P2"), approval, evidence)
assert not can_accept(current, proposal, None, evidence)
assert not can_accept(current, proposal, approval, set())
assert not can_accept(current, proposal, approval, {("M2", "T1", 19)})
assert not can_accept(current, proposal, approval, {("M1", "T1", 12)})
print("10 exact approval checks passed")
~~~

The candidate identifier represents an immutable proposal whose full content the reviewer has seen. In a real application, verify that immutability, reviewer authority, source availability and the conditional database write in the same controlled approval operation. If evidence becomes unavailable, the approved record and its provenance do not become proof that the audio can still be replayed. Test those boundaries separately.

## Update log

- **30 December 2026:** Clarified ASR, LLM and application responsibilities before the example; separated action identity, transcript revisions and exact approval, added a local acceptance predicate.
- **24 December 2026:** Expanded narrated local transcription, evidence and correction workflow, privacy boundary and approved export.
