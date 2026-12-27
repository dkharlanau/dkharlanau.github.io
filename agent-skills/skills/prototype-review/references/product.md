# Product, behaviour and verification

## Design for the person and the repair

1. Draw the use sequence with the object in place. Mark approach, grip, reach, viewing angle, light, sound and what a person sees when power is absent. Use a word or shape alongside colour. Avoid relying on an idle or dark indicator to mean that everything is safe.
2. Build a full-size paper or card section at the tightest interface. Mark one datum. Include edge treatments, screw heads, standoffs, cable strain relief, connector latch, plug overmould, bend, tool sweep and the order of assembly. Check the removal path as well as insertion.
3. Start with worst-case dimensions. The minimum opening minus the maximum part minus the required total access gives a one-axis bound. Include tolerance once. A nominal CAD fit leaves manufacturing variation open. Check process limits from the actual supplier and make a small coupon before a complete enclosure.
4. Mark vent paths, antenna keep-outs, service clearances, hot surfaces, sharp edges and pinch zones. Consider fluids, dust, cleaning, access by children, dropped parts and foreseeable misuse. A decorative grille can obstruct airflow or weaken a guard. Check the closed geometry separately.
5. Compare a fixed indicator with a manual moving pointer carrying the same information. Identify the indication when the pointer sticks. A motor command does not prove an observed position. Keep the test unpowered.

For motion concepts, draw the load path. Static moment is perpendicular force times lever arm in consistent units. Include gravity orientation, end stops, eccentricity, inertia, friction, backlash, duty cycle, peak and continuous ratings. A stall specification cannot establish an allowable holding duty. Missing limits require a qualified mechanical review.

## Make behaviour testable without hardware

For embedded controls, check [startup, timing and trace evidence](firmware.md) against the exact build. Compare what a person can see with what the controller recorded.

Separate sensing, validation, state transition, output and acknowledgement. Give every sample a time and validity. Use an explicit unknown state for missing, impossible or stale observations. Check both sides of each threshold and the exact boundary. Debounce prevents repeated transitions. Hysteresis separates entry and exit thresholds. Neither can restore missing data. Use a monotonic time base, test rollover, and keep long tasks out of the capture path.

For the [course station](https://dkharlanau.github.io/labs/from-electronics-to-product/#capstone), start unarmed. A fresh clear arms the next offer. A held box keeps that identity. Loss of evidence or a restart invalidates the offer. Require a new clear before a new arrival. Count only a deliberate confirmation against the active ID. Reject late confirmations. Keep a repeated delivery idempotent and conflicting payloads visible.

Test lost power, stuck input, noisy edge, sensor removal, blocked cue, late message and restart one at a time using synthetic traces. For networked devices define configuration access, update recovery, retention, deletion and the local function when disconnected. Start camera work with synthetic frames. Check permission and necessity before considering capture. Use [NISTIR 8259A](https://csrc.nist.gov/pubs/ir/8259/a/final) to organise the security questions.

## What the evidence can support

A drawing supports a spatial hypothesis. A coupon supports the tested interface in that material and process. A replay supports logic for the chosen inputs. A bench observation supports one build under recorded conditions. A person's unaided response supports that interaction under those conditions. Keep the next claim open.

Ask someone who has not read the instructions to describe the next action from the normal position. Record the first response before giving hints. If the logic passes and the cue is missed, change the sight line or wording first. Retest under the same conditions and record the difference. No participant result exists until a person actually tries it.
