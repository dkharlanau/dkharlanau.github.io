# What did the controller actually do?

## Check the build before trusting a test

Identify the selected variant, feature flags, board target, core, library versions and harness. Inspect the build recipe and the test entry point. A passing test may exercise a later variant or even assert the behaviour that violates the user's requirement. Record what each substitute omits. When local execution is available, inspect the harness first, isolate outputs, and use device-free tests. Never run unknown code, upload, record or actuate as part of a review.

Trace each disputed resource from reset through boot, global construction, setup, normal use and fault recovery. Search for pin aliases, initial output levels, pin modes, pull-ups, timer ownership and bus initialisation. Look inside the linked library. An empty mock constructor can hide pin writes before the first test assertion. A declared object alone proves neither a write nor a free pin. If a dependency is unavailable, name the unresolved resource and the file, symbol or test that would settle it. Distinguish a possible conflict from two actual drivers on the same net.

For example, in [Arduino LiquidCrystal 1.0.7](https://github.com/arduino-libraries/LiquidCrystal/blob/1.0.7/src/LiquidCrystal.cpp), follow a constructor into `init` and `begin`. The library configures outputs even if the explicit call in `setup` is conditional. Verify the installed source and selected pins. A host stub can record calls, but it cannot establish the voltages or the timing on a particular board.

## Can this build show the cue?

Compare the actual launchers, build flags, packaging exclusions and defaults. Trace the producer, availability of the required service, relay, receiver and visible output separately. A connected link can carry an inactive state. Distinguish an unconfigured image, a test fixture and the intended deployment. Inspect the physical indicator, its active level and sight line through the assembled case. A status channel may go dark while another power indicator stays lit.

Write a short replay with the exact update order. Keep authentication opaque and use only synthetic state changes. Mark the last eligible observation, request, reply, acceptance, expiry and output update. Time each requirement from its own origin. When a sender stops, a reply may already be in flight. Earlier sensor staleness does not belong in that interval. Test delivery of an explicit off state, silence with the link up, and detected disconnect separately. An expiry check in a blocked loop cannot guarantee an output deadline.

**Hold the same source event through a gap.** First refresh it continuously, then drop enough updates for local expiry and deliver that same still-active cue again. Trace whether the receiver restarts the pattern, how many visible transitions result and whether the opposite issue can merge two cues. Include one timestamped counterexample, or say why you could not establish one. Distinguish a logical dimming value, a digital threshold and the signal a person can actually see.

For example, a synthetic sender reports one active state for 2 s. A receiver pulses on entry, expires after 500 ms and refreshes every 200 ms. Accept at 0 and 200 ms, miss 400 and 600, expire at 700 and accept again at 800. One source event can produce two entries. A state refresh cannot by itself identify a new event. Decide whether to show current status, preserve a distinct event identity or require fresh confirmation.

## Cross-check the sensing geometry

When a drawing is available, reconstruct the expected reading from the physical target as well as from the signal conversion. Use a common datum, include the active surface and thickness, and check the nearest edge of the usable target. Compare against the decision band and name the missing tolerance, alignment or interference measurement. A matching nominal distance can still miss a narrow face. Keep this short calculation in the answer alongside the replay.

## Find a counterexample

1. Name the unit that must be counted. A valid sample, a latched detection, a press, an acknowledgement and a physical arrival can all have different totals. Write the criterion first. Label arrivals independently of the device, using a scripted history or paper tokens.
2. Write the time of each raw transition, sampling interval, validation threshold, debounce window, decision and visible report. Put the start of the press just before, on and after eligibility. Check what happens if the press becomes stable on the same tick as a state change. Include a press during stale evidence and a held button across recovery.
3. Hold the same item through a dropout. Then replace it during the same dropout. Keep the logged inputs identical through the next decision. Sweep one sample below, at and above the reset threshold. Repeat with positive evidence of clearance and with a restart. A timeout is missing evidence. For example, [Arduino AVR 1.8.8 pulseIn](https://github.com/arduino/ArduinoCore-avr/blob/1.8.8/cores/arduino/wiring_pulse.c) can return zero on timeout. Establish separately what an empty position looks like.
4. If the two histories require different answers, no rule using only that recorded prefix can choose correctly in both. Check whether richer raw data actually separates them. Consider a separate handoff mark, manual tally or an explicit unknown state. Requiring clear before rearming reduces duplicates and can miss a fast exchange. Report both consequences.
5. Compare the capture and reporting paths. A periodic display of the latest sample can skip a transient. Try two input streams that produce the same displayed values. Check buffer loss and timestamps before relying on a log. Use the smallest test that could refute the narrower claim. Keep hardware and people outside a software replay.

## Check one deliberate press per arrival

This optional checker compares event rows supplied by the reviewer. It does not execute firmware, infer physical truth or certify hardware. Use it only when a new button press on an active offer should acknowledge an arrival once. For automatic detection, acknowledgements on release or a different policy, test that contract separately.

From the extracted skill folder with Node.js 20 or later, try the [invented two-box example](trace.json).

~~~sh
node scripts/run.mjs --trace references/trace.json
node scripts/run.mjs --trace my-trace.json --json
~~~

Change the final `actual` in both runs from 1 to 0. The duplicate disappears and the second arrival is missed. Keep trace files local. Use anonymous labels and avoid identifiers, free text, recordings and secrets. Exit code 0 means a report was produced. Read the discrepancies and evidence limits. Invalid input exits with 2.

### File format

- `target` and `tested` identify the requested and exercised builds. Use `null` for an unknown tested build. Set `source` to `example`, `plan`, `simulation` or `bench`. Separate unlike sources and builds. These labels are declarations.
- Optional `sampleMs` and `reportMs` are positive integer intervals for sensor acquisition and a periodic latest-value report. Omit the latter for an event buffer. These intervals do not reconstruct missing samples.
- Supply 1–16 `runs` with distinct `name` values and up to 16,384 `steps` across the file. Labels start with a letter or digit and use up to 64 letters, digits, spaces, dots, underscores or hyphens.
- Each step has a strictly increasing nonnegative integer `ms` from an independent clock. Keep it increasing through resets. Set `reset` to true at restart. Preserve delivery labels across that reset. Start a new run for an independent history.
- `ref` is the external arrival label, `"-"` for empty or `null` for unknown. Use a fresh label for a genuine new arrival. `sensor` is `present`, `clear`, `invalid` or `unreported`. A known timeout is invalid. A missing log entry is unreported.
- `down` records the raw button level as true for pressed. Include a released baseline and every edge. `ready` records whether a valid offer exists before processing the button at this step. Both may be `null` when unknown.
- `expect` is 0 or 1 new acknowledgements due on this step. `actual` is the observed number of new acknowledgements (0–10,000). Never feed running totals. Use `null` for unknown values and for every actual value in a plan. Include rows with no action. Do not infer missing events from a final total.

Keep the same timestamps in paired runs, including a row for each expected decision in both histories. Use the raw clock when possible. If a row is missing, mark unreported evidence explicitly. Do not interpolate a clean reading.

The checker compares aligned prefixes by time, sensor category, raw button and reset. It does not compare unrecorded inputs or prove the analogue signals were identical. A reported conflict can mean information is missing from the log. Inspect the first divergent step in the original evidence. Check the per-step issues even when the final totals agree.
