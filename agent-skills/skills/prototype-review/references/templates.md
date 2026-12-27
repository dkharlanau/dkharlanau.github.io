# Project brief and evidence record

## A small reproducible check

With Node.js 20 or later, run from the skill folder. The tool reads one local input plus its board reference and writes the review to standard output. It has no device, network or account access. The exit status indicates whether a report was produced. Inspect `stops` and `checks` for design issues.

~~~sh
node scripts/run.mjs --list
node scripts/run.mjs --case counter
node scripts/run.mjs project.json --json
~~~

A minimal example of `project.json` follows.

~~~json
{
  "goal": "network",
  "board": "esp32",
  "kit": ["esp32", "pico-w", "uno-r3"],
  "context": "bench",
  "supply": "usb",
  "signal": "analog33",
  "load": "logic",
  "pinUse": "adc",
  "pin": 25
}
~~~

Use the exact IDs in [boards.json](boards.json) and [brief.mjs](../scripts/brief.mjs). `goal` is required. `compare` requests a shortlist. `unknown` withholds a board-specific recommendation. An empty kit searches all listed alternatives and never asserts ownership. A selected board is reviewed even if the kit contains only spares.

The tool screens one board, one signal, one optional pin or pair, one load class, one isolated rail and one dimensional stack at a time. Split complex projects into separate reviews, then check interactions manually. The pin role can describe another net. Never infer that it is the only signal. For UNO use the number after A for an ADC or D for digital, for Pico use GP numbers, for ESP DevKits and Pi use logical GPIO numbers. For `nano-esp32` enter a quoted board label or GPIO such as `"D4"` or `"GPIO7"`. For a hardware I²C pair set `pinUse` to `bus` with SDA in `pin` and SCL in `clockPin`. On UNO enter the A numbers. Check pull-ups and the actual controller assignment separately. On Pico, `spi` uses TX in `pin` and SCK in `clockPin`. Add `headerPin` and `clockHeaderPin` for known physical positions on the drawing. Check multiple signals together with the [harness review](interfaces.md). Use `remote` for a wireless status light. Inputs express volts at the board interface, including I²C pull-ups. The USB choice represents a single isolated low-voltage source. Leave undocumented fields out.

Use mA for `pinMa`, `sourceMa`, `pathMa`, `boardMa` and `extraMa`. The last two are simultaneous peaks at the same voltage. Enter a known zero for no additional load. Per-pin current is a separate ceiling check, so include its contribution in the appropriate power subtotal exactly once. Use mm for `openingMm` (smallest), `partMm` (largest) and `accessMm` (total extra space). For equal access on both sides, add `offsetMm` for the worst absolute centre displacement, including zero if justified. The tighter side loses the full offset. Omitting it leaves only the total calculation. The tool accepts up to three decimal places. Its entry limits are software bounds.

For a claim of one acknowledgement per arrival, use the [trace contract](firmware.md) separately. It compares timestamped labels and observed events. A board brief alone contains no firmware or test evidence.

## Records to reuse when relevant

- **Decision** — user, action, success criterion, unacceptable failure, simpler option, observation that reverses the choice.
- **Parts** — item, exact number and revision, quantity, owned or proposed, alternative, changed interface, source and date.
- **Rail** — source, voltage range, weakest path, return, protection, simultaneous current, window, loss, known subtotal, gap, evidence.
- **Net** — endpoint and pin scheme on both sides, direction, voltage limits, pulls, idle and reset, partial power, conflicting functions.
- **Mechanical section** — datum, critical axis, worst dimensions, allowances, margin, insertion path, service tool and unchecked conditions.
- **Test** — case ID, revision, setup, stimulus, independent reference, expected result, stop rule, actual result or untested, evidence path, next decision.
- **Change** — old and new assumption, claims invalidated, tests to repeat and unresolved failure owner.

Keep each value labelled as required, declared, sourced, assumed, calculated, simulated, measured or observed by a person. Include the applicable conditions and units.
