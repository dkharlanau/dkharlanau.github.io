---
layout: default
title: "Make Motion Earn Its Place"
description: "Compare a fixed card with a moving pointer on a tabletop parking guide. Test whether motion adds useful information, and what the user sees if the pointer jams."
permalink: "/labs/from-electronics-to-product/make-motion-earn-its-place/"
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-19
last_modified_at: 2026-12-19
evidence_review_mode: selective_or_heuristic
review_method: "Editorial and offline diagram review. Paper exercise not physically performed; no hardware or participant result claimed."
search_intent: "how to decide whether a moving cue improves a product and test a jam with paper"
hide_global_cta: true
tags: [electronics, embedded-systems, industrial-design, product-engineering]
career_impact: mapped
career_skills: [delivery-testing]
related:
  - /labs/from-electronics-to-product/
  - /labs/from-electronics-to-product/shape-is-part-of-the-interface/
  - /labs/from-electronics-to-product/timing-without-freezing-the-device/
source_links:
  - title: "Timing Without Freezing the Device"
    url: https://dkharlanau.github.io/labs/from-electronics-to-product/timing-without-freezing-the-device/
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "physical-product-engineering"
ai_sidecar: "/ai/pages/labs--from-electronics-to-product--make-motion-earn-its-place.json"
semantic_links:
  - type: "related_topic"
    title: "From Electronics to Product"
    url: "/labs/from-electronics-to-product/"
  - type: "related_topic"
    title: "Shape Is Part of the Interface"
    url: "/labs/from-electronics-to-product/shape-is-part-of-the-interface/"
  - type: "related_topic"
    title: "Timing Without Freezing the Device"
    url: "/labs/from-electronics-to-product/timing-without-freezing-the-device/"
# ai-discovery-managed:end
---
# Make Motion Earn Its Place

**From Electronics to Product · Module 03 · Lesson 08**

**Principle: use movement to reveal a change that a static cue cannot show as clearly.** Then ask a second question: if the part stops moving, what will the person believe? A moving part that can confidently tell the wrong story is worse than a clear card that stays still.

## The problem: the guide says one thing and shows another

Here is the context for the test. The tabletop guide sits at the far edge of a desk, and you are moving a box toward a marked spot. Your attention should stay on the box, not on deciphering the guide. From where you stand, a card that reads “MOVE SLOWLY” tells you what to do. A separate card that reads “PAUSE” tells you when to stop. Neither tells you how much space remains. A paper pointer sliding across a short scale could show that the remaining space is getting smaller between two readings. You don't have to read a number at each step. You can see the direction of the change.

That is a reason to try a pointer. It isn't yet a reason to build a motor into the guide. A static display with a few labeled steps could show the same change. If people only need the next action, the simpler cue might already do the job. For this example, the question is narrow: does seeing the gap close help someone move the box more carefully from the normal viewing position? Don't make the moving version look better by giving it a bigger label or moving it nearer the viewer.

## Separate the reading, the command and the result

Imagine that the box reaches the stop mark but the pointer catches on a folded edge. The sensor can still report the new distance. The firmware, which is the program on the board, can still ask the pointer to move. But the person can still see the old “MORE SPACE” position. The distance reading, the command sent to the mechanism and the position the person can see are three different things. A log that shows “sent” does not prove that the part moved.

In a powered design, an end switch can tell you that the pointer reached one end of its travel. It cannot tell you where the pointer is between the ends. If positions in the middle matter, you'd need a way to observe those positions, not just a switch at the stop. If displaying the next action matters more than showing exact travel, I'd leave the mechanism out of the decision path: the reading drives the action cue, and the pointer is extra information only while its position is known to agree.

The [timing lesson](/labs/from-electronics-to-product/timing-without-freezing-the-device/) separates a fresh reading from an old one. The same question matters here. When a device goes quiet, a pointer can remain wherever it was. A stop instruction shown by active electronics can also disappear when power goes out. For the paper prototype, add a permanent instruction next to the window: “No current cue? Pause and check the bay.” That instruction makes sense even when the pointer or screen cannot update. It is a proposed cue for this desk exercise, not a safety system for a real vehicle.

<figure>
  <img src="/assets/img/from-electronics-to-product/lesson-08-motion-comparison.svg" width="480" height="340" loading="lazy" decoding="async" alt="Three sketches compare a fixed PAUSE card, a pointer that reached PAUSE, and a jammed pointer still at MORE SPACE while the fixed instruction says to pause and check the bay.">
  <figcaption>The paper pointer can show progress between positions. If it sticks, it can show the wrong position. Keep the fallback independent of the moving part.</figcaption>
</figure>

## After listening: compare a card and a tab

The constraint for this test is simple: the two versions must fit on the same patch of desk and be visible from the same spot. You need paper or spare cardboard, a pencil and a small box. Nothing is powered. Use a folded piece of paper to make a loose guide for the tab, or slide it by hand along a pencil line. Keep your hands clear of any real mechanisms; this test uses paper only.

1. **Set two marks.** Put the box at a start mark and then at a stop mark. Pick the point where you'd look at the tabletop guide. Write “MORE SPACE” and “PAUSE” in the same size for both designs.
2. **Try the fixed cue first.** Show “MORE SPACE” at the first mark and swap it for “PAUSE” at the second. Halfway through, what can't you tell from the card? If there is no missing information that affects your next move, the card may be enough.
3. **Try the tab.** Slide a paper arrow toward “PAUSE” as the box moves. Keep the labels and viewing point unchanged. Can you see the gap closing without leaning over the desk? Check whether your hand hides the arrow, or whether the tab needs space that the case does not have. If you hear rubbing or feel resistance, note where it happens rather than assuming it will disappear with a motor.
4. **Make it stop halfway.** Hold the tab while moving the box to the stop mark. On paper, write both the requested position and the observed position. Cover the active cue for a separate test to represent power loss. In both cases, check whether the permanent fallback is readable and tells you what to do.
5. **Decide what to keep.** Pick movement only if you can name what it communicates better and show what the person does when it fails. If the advantage is mainly that it looks more interesting, keep the simpler design.

**Worked example:** the card makes “PAUSE” clear, but you cannot see whether the gap is getting smaller. A scale with a moving pointer makes that change easy to follow. Then the pointer sticks in the middle as the box reaches the stop mark. If “PAUSE” is still visible on a separate cue, use it. If all current cues disappear, don't treat the pointer's last position as permission to move.

**Speak it through:** An engineer says the guide sent the right command, so the pointer must be right. Explain what you'd need to see to verify the position, and what the user should do if the device goes dark.

<details>
<summary>Check your explanation</summary>
<p>A command tells us where the pointer should go. Look at the real pointer, or get feedback about where it is. A switch at one end proves only that end position when it is observed. If current cues disappear, pause and check the bay rather than trusting where the pointer was last seen.</p>
</details>

**Remember: ask, observe, fall back.** Ask the part to move, observe what actually happened, and give the person a clear next step when you no longer know.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Added a paper comparison for fixed and moving cues, with separate tests for a jam and loss of the active cue.</span></li>
</ul>

[Back to the programme](/labs/from-electronics-to-product/#lesson-08)
