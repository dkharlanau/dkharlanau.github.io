---
layout: default
title: "Build for the Day It Fails"
description: "Rehearse a power cut, a lost acknowledgement and a changed sensor on a tabletop guide. Learn what to check before cues and counting resume."
permalink: "/labs/from-electronics-to-product/build-for-the-day-it-fails/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and source review, offline recovery checks executed with prepared observations and diagram inspected. No real hardware, power-cut or restart test."
search_intent: "how to design a beginner connected device for power loss restart and repair"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
primary_topic: "physical-product-engineering"
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/from-a-signal-to-a-business-event/
  - /labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/
source_links:
  - title: "NIST IR 8259A: IoT Device Cybersecurity Capability Core Baseline"
    url: https://csrc.nist.gov/pubs/ir/8259/a/final
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--build-for-the-day-it-fails.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "From a Signal to a Business Event"
    url: "/labs/from-electronics-to-product/from-a-signal-to-a-business-event/"
  - type: "related_topic"
    title: "Compare the Rule Before Choosing AI"
    url: "/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/"
# ai-discovery-managed:end
---
# Build for the Day It Fails

**From Electronics to Product · Module 04 · Lesson 12**

**Principle: after a restart, resume only what you can verify.** A board may be powered again before the guide can trust its sensor, and a sensor reading cannot tell you what a different system already counted.

## The problem: a tray is still at the mark when power returns

The [tabletop sorting guide](/labs/from-electronics-to-product/compare-the-rule-before-choosing-ai/) tells an operator when the right tray reaches the mark. The receiver counts that arrival. Now the receiver saves the arrival, but the guide loses power before the acknowledgement arrives. When the guide starts again, the same tray is still in place. If the firmware starts by assuming the mark was clear, the next present reading can look like a second arrival. The new count looks tidy, and it is wrong.

I would make the first visible state “checking,” not “ready.” The light can stay neutral while a written label or the receiver's screen tells the operator why. An unlit cue is not a message that the mark is clear. For this guide, the board should see a fresh valid **clear** reading before it arms itself for the next arrival. If it sees an occupied mark, wait for the operator to review that tray and restore the clear mark. Otherwise the device is guessing about a transition that happened while it was away.

That is only half of the recovery. The board has learned what is at the mark **now**. It still cannot tell whether the receiver counted the event **before** the interruption. Ask the receiver for its record of the original event. If the receiver already recorded it, keep the count and close the pending item. If the receiver confirms it did not record it, and the original event survived, resend that same event for the right round. If either side cannot establish what it knows, hold the count for manual review. Do not create a fresh ID for the same tray just to get the bench moving.

## Make a part replaceable without hiding what changed

Think about the sensor mount before gluing the case shut. Give it an accessible opening and a fixed reference mark so it can go back in the same place. Put the sensor type, installed position and settings in a short service note. Label the connector so a repair does not depend on whoever remembers the build. In the course context, continue with the low-voltage USB-powered bench setup; unplug before touching wiring, and use the documentation for the exact board and part. Nothing in this exercise requires an electrical change. The running program is a bench aid, not a safety control; the exercise cannot show what happens to physical outputs as power returns.

After a replacement, check the empty mark and then a tray at a known position. Compare both observations with the reference in the service note. If either check fails, keep the guide out of service and look at alignment, the connector or the settings. Change one thing at a time. If both pass, remove the test tray and confirm the clear baseline again before counting the next real arrival. A spare sensor that gives a number is not automatically a repaired product.

For a larger connected product, [NIST's IoT capability baseline](https://csrc.nist.gov/pubs/ir/8259/a/final) is a starting point for questions such as how to identify a device, who can change its configuration, and how software updates are controlled. A note on the bench and a paper test do not certify a device against that baseline.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-12-recovery.svg" width="480" height="344" loading="lazy" decoding="async" alt="After restart, verify a fresh clear reading before arming the guide, reconcile the original event before changing the count, and check empty and known positions after replacing the sensor.">
  <figcaption>Restore the cue, count and physical reference separately. None of those checks can stand in for the others.</figcaption>
</figure>

## After listening: rehearse a power cut on paper

Use three slips for **guide state**, **pending arrival**, and **receiver record**. A fourth slip says **power cut**. No batteries, board or network are required. Move the cut slip to a different point in each run, rather than changing everything at once:

1. **Before a new arrival, mark empty.** The restart must leave the cue in checking mode until a fresh clear observation arms the guide. Nothing should increase the count.
2. **After the receiver counted, just before the acknowledgement.** Leave the receiver's record intact. Show the tray still in place. Keep the count; the guide waits for a fresh clear mark. It must not issue a new arrival for this tray.
3. **After the event was recorded on the guide, before the receiver counted.** If the receiver can confirm the event is absent and the original event is available, resend it with its existing identity. If the receiver is unreachable, hold. An unreachable receiver is not evidence of an empty record.
4. **After a sensor swap.** Move the reference mark in the paper model. A failed empty-mark or known-tray check should block rearming until alignment and the reference checks pass again.

For a small program version, save the example as <code>recover_guide.py</code> and run <code>python3 recover_guide.py</code>. The inputs describe what the operator and trusted records can already establish. The program gives two decisions; it does not itself read a sensor, replay a message or persist a count. This boundary matters: if the guide loses its recovery record, enter unknown rather than claiming the pending list is empty.

~~~python
def recover(mark, sensor_check, pending, original_saved, receipt):
    # mark: a fresh "clear", "occupied", or "unknown" observation
    # pending: "none", "known", or "unknown" from the recovery record
    # receipt: "applied", "not_applied", or "unknown" for the same event
    if not sensor_check:
        cue = "CHECK_SENSOR"
    elif mark != "clear":
        cue = "WAIT_FOR_CLEAR"
    else:
        cue = "ARM_NEXT_ARRIVAL"

    if pending == "none":
        count = "NO_COUNT_CHANGE"
    elif pending != "known" or receipt == "unknown":
        count = "HOLD_FOR_REVIEW"
    elif receipt == "applied":
        count = "KEEP_EXISTING_COUNT"
    elif receipt == "not_applied" and original_saved:
        count = "REPLAY_ORIGINAL"
    else:
        count = "HOLD_FOR_REVIEW"
    return cue, count


assert recover("clear", True, "none", False, "unknown") == (
    "ARM_NEXT_ARRIVAL", "NO_COUNT_CHANGE")
assert recover("occupied", True, "known", True, "applied") == (
    "WAIT_FOR_CLEAR", "KEEP_EXISTING_COUNT")
assert recover("clear", True, "known", True, "not_applied") == (
    "ARM_NEXT_ARRIVAL", "REPLAY_ORIGINAL")
assert recover("clear", True, "known", True, "unknown") == (
    "ARM_NEXT_ARRIVAL", "HOLD_FOR_REVIEW")
assert recover("clear", False, "none", False, "unknown") == (
    "CHECK_SENSOR", "NO_COUNT_CHANGE")
assert recover("clear", True, "unknown", False, "unknown")[1] == "HOLD_FOR_REVIEW"
assert recover("clear", True, "known", False, "not_applied")[1] == "HOLD_FOR_REVIEW"
assert recover("unknown", True, "none", False, "unknown")[0] == "WAIT_FOR_CLEAR"
print("8 recovery checks passed.")
~~~

**Expected result:** a clear mark can arm the local guide while the receiver's count still needs review. That does not allow the operator to silently start another counted round: resolve the held item before relying on the total. For a failure rehearsal, change the code so an unknown sensor observation can arm the guide. The last assertion should fail. If you later run the physical checks, record separately what the lights showed, whether the reference moved and which record survived. The printed result above is not a power-cycle test.

**Speak it through:** The device restarts and sees a tray at the mark. The receiver says it already counted the original arrival. Which part can you close, and what must still happen before the next tray?

<details>
<summary>Check your explanation</summary>
<p>Close the pending count without increasing it. Review the tray at the mark and obtain a fresh clear reading before arming the guide. If a sensor was moved or replaced, verify the empty and known-position references first.</p>
</details>

**Remember: check the sensor, clear the mark, reconcile the count.**

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a paper failure rehearsal, recovery diagram and eight offline checks for restart, uncertain receipts and replaced sensors.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-12) · [Continue to the capstone](/labs/from-electronics-to-product/#capstone)
