---
layout: default
title: "Give the Pilot a Stop Rule"
description: "Decide whether to expand an AI pilot when four answers out of five are correct. Rehearse the stop rule, fallback and restart check with a local replay."
permalink: /labs/ai-ready/engineering/give-the-pilot-a-stop-rule/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial and source review, with pass and hold paths checked in the local packing replay; no live pilot or measured model performance."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI agent pilot stop rule shadow comparison rollback and verification"
last_modified_at: 2026-12-27
hide_global_cta: true
career_impact: mapped
career_skills: [ai-evaluation, delivery-lifecycle, delivery-testing]
tags: [engineering, ai-evaluation, reliability, architecture]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--give-the-pilot-a-stop-rule.json"
semantic_links:
  - type: "same_domain"
    title: "What Does the System Mean by Ready?"
    url: "/labs/ai-ready/engineering/what-does-the-system-mean-by-ready/"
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
    title: "One Deadline for the Whole Request"
    url: "/labs/ai-ready/engineering/one-deadline-for-the-whole-request/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 4 workshop</li></ol></nav>

# Give the Pilot a Stop Rule

**Before a pilot can influence real work, agree on the result that will make you stop it.** A fallback is only useful if someone can use it when a decision is wrong, not after the next review meeting.

Imagine a warehouse that checks reservations before it prints a packing list. The team wants an assistant because it takes too long to turn a failed check into a clear support note. I would leave the existing reservation rule in place and let the assistant draft the note. At first, it can do that in the background: the team compares its output with the normal workflow, but the draft never reaches the packing desk.

One afternoon the old check says a reservation is stale. The assistant produces a neat note that says, “Ten units reserved. Ready to pick.” The number is real. The recommendation is wrong. A weekly score might hide this error among dozens of clear, correct notes. I would stop this version of the pilot on that case alone. It gives someone a reason to start work without the evidence the warehouse requires.

The opposite mistake matters too. An assistant that sends every order to a person might never give unsafe advice, but it might also waste more time than it saves. I'd compare those mistakes separately. First ask whether the proposal can be trusted inside the agreed boundary. Then check whether it reduces the work for the people who have to use it.

The sequence I'd remember is **watch, compare, stop**. Watch the new behaviour without letting it decide. Compare it with the old process on the same cases. Give one named owner a way to stop it and keep the old process available. A language model, a feature switch and a dashboard can all change. That agreement should survive the change.

---

## After listening: rehearse a stop

**The problem with four correct answers out of five**

In the replay below, the current model gets three cases right. It holds two routine orders unnecessarily. The candidate gets all four routine cases right. Its only error is to clear an order whose reservation has gone stale. Would you switch?

I would hold the switch. I can send a delayed order to a reviewer. I cannot rely on a reviewer to catch every instruction that wrongly clears a pick. Keep the existing check in control and send the failed case through the fallback. Before another trial, verify that a fresh request reaches the restored version and still blocks the stale reservation.

[Try the same decision with a duplicate invoice](/decisions/#pilot). Write down which mistake stops the pilot, who can restart it and what evidence they need. If work can outlive the switch, [account for the drafts still in the queue](/labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/).

**Scope.** The proposed pilot drafts an explanation for warehouse support. It cannot change stock or tell the packing desk to start. Model output must not override the read-only reservation check. To build that boundary, call the check in ordinary application code, give the model only the result it needs for the note, and keep the original workflow available behind a server-side switch. Restrict and redact logs; record the decision and evidence reference rather than copying full prompts or customer records.

1. In the [packing replay lab](/labs/ai-ready/video-lessons/#practical-lab-replay-a-packing-decision), run `python3 review_receipt.py`. The receipt identifies the cases, answer key and code. It checks this local replay, not a model.
2. Rehearse a disagreement without changing the decision code. In a disposable folder with a copy of the files, change the expected stale-case status in the key to match the fresh-case status. Run the receipt again. It should exit with an error and show the disagreement; restore the original key afterward. This exercise proves that the local gate can see a mismatch. It does not simulate a production rollback.
3. Write a three-line runbook: “Pause on a wrong ready answer or an action outside the allowed scope. The support lead disables the assistant and keeps the original check. Resume only after replaying the failure against the exact candidate and reviewing the result.” Add one benefit measure, such as time to a **verified** support note, and one friction measure, such as unnecessary referrals to a person.

A background comparison differs from a canary: a canary exposes a limited portion of real traffic or users to the changed behaviour. The [Google SRE workbook on canarying releases](https://sre.google/workbook/canarying-releases/) explains how a comparison group helps decide whether to continue. The [OpenTelemetry tracing guide](https://opentelemetry.io/docs/concepts/signals/traces/) explains how to connect work across services. A trace can explain where an answer came from; it cannot, by itself, prove the reservation was current or sufficient.

## Change the model, not the test

**Freeze the inputs before you switch the model. After a rollback, verify what actually answered.** Those are two separate checks. The first helps you understand what caused the change. The second tells you whether you are back on the intended path.

Imagine the warehouse assistant already runs with one approved model. A candidate writes shorter, clearer notes on everyday cases. But it tells a planner to start packing from an old reservation. Before blaming the model, I'd ask what each run actually received. Did both see the same prompt, tool results and reservation record? Did a different model adapter drop the warning that the reservation had expired? If the inputs differ, we have a useful failed test, but not yet a clean comparison of models.

I would save a small set of approved requests and tool results. Give the baseline and the candidate the same evidence, including the cases where a read fails. Record which model version actually served each replay. The application still owns the reservation rule. The model drafts an explanation; it does not get a new right to decide that stock is ready. If the candidate fails on the rare case where a false ready note could start work, keep that failure visible. A gain on ordinary cases does not cancel it.

Now suppose we stop the rollout. The settings page says the old model is active again. But a new support request still goes to a worker that has not reloaded the settings. I would send a fresh, approved test request through the normal live path and compare two things: the serving version recorded by the runtime, and the result the user would see. The model's text is not a reliable source for its own identity. If we cannot observe the version, the rollback is not verified. When a known good model is no longer available, use the original non-AI workflow rather than guessing that a nearby version behaves the same.

### After listening: replay and verify the switch

Close the page and explain why a good average score is not enough, and why a settings screen is not proof of a rollback. Then try both failures in Python.

Save the following as `model_switch.py` and run `python3 model_switch.py`. The release manifest is a compact list of which prompt, evidence and tool versions the test supplied. The replies are saved practice values, not model responses. The counters measure correctness on those five examples, not production quality. In real comparisons also fix the cases, settings and application rules; log the actual evidence supplied and repeat the comparison if model outputs vary.

~~~python
from dataclasses import dataclass

# A boolean is expected from the same validated business facts each time.
expected = {
    "normal_a": True, "normal_b": True, "normal_c": True,
    "normal_d": True, "stale_reservation": False,
}
critical = {"stale_reservation"}


@dataclass(frozen=True)
class Replay:
    served_model: str
    inputs: tuple
    replies: dict


frozen = ("prompt-v4", "reservations-v3", "tools-v2")
old = Replay("model-v1", frozen, {**expected, "normal_a": False,
                                  "normal_b": False})
new = Replay("model-v2", frozen, {**expected, "stale_reservation": True})


def compare(baseline, candidate, intended):
    if candidate.served_model != intended or candidate.inputs != baseline.inputs:
        return "comparison not valid"
    if any(run.replies.keys() != expected.keys()
           for run in (baseline, candidate)):
        return "comparison not valid"
    if any(candidate.replies[key] != expected[key] for key in critical):
        return "hold: critical case failed"
    def score(run):
        return sum(run.replies[key] == value for key, value in expected.items())
    return "eligible for pilot" if score(candidate) >= score(baseline) else "hold"


def rollback_verified(expected_model, observed_model, fresh_result):
    return observed_model == expected_model and fresh_result is False


assert sum(old.replies[k] == expected[k] for k in expected) == 3
assert sum(new.replies[k] == expected[k] for k in expected) == 4
assert compare(old, new, "model-v2") == "hold: critical case failed"
assert compare(old, Replay("model-v2", frozen, expected), "model-v2") == (
    "eligible for pilot"
)
assert compare(old, Replay("model-v2", ("p5", *frozen[1:]), expected),
               "model-v2") == "comparison not valid"
assert compare(old, Replay("model-v2", frozen, {}), "model-v2") == (
    "comparison not valid"
)
assert compare(old, old, "model-v2") == "comparison not valid"
assert not rollback_verified("model-v1", "model-v2", False)
assert not rollback_verified("model-v1", None, False)
assert not rollback_verified("model-v1", "model-v1", True)
assert rollback_verified("model-v1", "model-v1", False)
print("11 checks passed; the better average did not clear the stop rule.")
~~~

Try dropping the critical-case check. The candidate with the better average will be allowed through, and the assertion for holding it will fail. Next, restore that check and verify rollback by reply alone. The test should catch that the right reply came from the wrong worker version. In a live rehearsal, use fresh probes through the affected routes and check caches or worker pools that can still serve old state. The exercise models one probe, not the whole rollout. For drafts produced before the switch, see [A Rollback Does Not Empty the Queue](/labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-27">2026-12-27</time><span>Added a five-case release decision and an invoice exercise for testing the stop rule.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a controlled model-switch exercise and a fresh-request check for rollback.</span></li>
</ul>

**Next:** [Return to Module 4](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption) or apply the stop rule in the [course capstone](/labs/ai-ready/video-lessons/#capstone-a-defensible-sap-solution-architect-answer).
