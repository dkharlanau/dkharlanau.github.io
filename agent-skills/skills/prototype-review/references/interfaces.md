# Does the cable reach the assigned contact?

Use this for a board with multiple signals, a carrier, a remote module or a routed drawing. A useful conclusion is often “the peripheral assignment is possible, but the route has to be redrawn.” Keep power disconnected during the review.

## Trace one conductor all the way through

1. Read the exact board marking and firmware target. List each signal from reset through normal use, including the console, onboard indicators, control lines and shared buses. Record the software symbol, native GPIO, physical contact, connector face, remote pad, idle level, power domain and return. Mark a missing contact as unknown.
2. Check the module's actual mode and the controller's function table. For SPI, distinguish controller TX and clock from receive, chip select, data/command and reset. Check which controls are ordinary digital outputs. A matching pair cannot establish driver configuration, breakout straps or voltage compatibility.
3. **Overlay the plan on the drawing.** Establish units, origin, component side, pin 1, USB end and mating face. Check each bundle on both ends against the intended pad centres. Report at least one limiting displacement in mm if coordinates exist. A line ending near a pad can stand for a whole bundle. Flag the missing fan-out and invalidate any dependent clearance or lead length. Never infer a connection from proximity. If the board is rotated, transform the coordinates first.
4. Include supply, returns, enable lines and unused inputs. A logic buffer does not supply its load. Check either supply absent, reset and unplugging order. Keep USB, logic and external load budgets distinct. Include simultaneous loads at the source with conversion losses and duration. Leave total current unresolved when a peak is missing.

## Resolve pin numbers

**Arduino Nano ESP32 ABX00083.** Check [Arduino's numbering table](https://support.arduino.cc/hc/en-us/articles/10483225565980-Select-pin-numbering-for-Nano-ESP32-in-Arduino-IDE), [pinout](https://docs.arduino.cc/resources/pinouts/ABX00083-full-pinout.pdf) and the installed core's variant and remapping code. Report what a numeric literal does under each setting. For instance `D3` targets GPIO6. Arduino API argument `3` selects D3 in Arduino mode and GPIO3 (A2) in GPIO mode. A low-level library may always take native numbers. Check which API receives the value. D13, the built-in LED and default SPI clock share GPIO48. Never transfer DevKit reservations by chip family.

**First-generation Pico or Pico W.** See figures 2–4 of the [Pico](https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf) or [Pico W](https://pip-assets.raspberrypi.com/categories/686-raspberry-pi-pico-w/documents/RP-008312-DS-3-pico-w-datasheet.pdf) datasheet, plus [RP2040 Table 2](https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008371-DS-3-rp2040-datasheet.pdf). With USB up and components facing you, number the left row 1 to 20 downwards and the right row 21 to 40 upwards. GP19 is position 25. Position 19 is GP14. The [offline pin tables](../scripts/pins.mjs) include reserved positions. This mapping excludes Pico 2 and Raspberry Pi Linux boards.

## Check the drawing offline

Use `node scripts/run.mjs --harness references/harness.json --json`. This [invented example](harness.json) has two independent errors. The display data contact is mislabelled and a button claims the clock. Correcting the physical label leaves the other conflict intact. Review all assignments together before recommending a substitute.

For a project use `--harness FILE` or `--harness -` for standard input. Build a local file with `board` (`pico`, `pico-w` or `nano-esp32`) and `nets` (1–40 rows). Use short anonymous IDs. Include separate rows for the control lines. Represent a shared bus once and check every device on it separately.

| Field | Meaning |
| --- | --- |
| `id` | Unique, up to 32 letters, digits or hyphens. Start with a letter. |
| `pinUse`, `pin` | `input`, `output` or `adc`, with a GP number on Pico or a string such as `"D5"`, `"A3"` or `"GPIO8"` on Nano ESP32. |
| `pinUse`, `pin`, `clockPin` | `bus` for SDA and SCL, or `spi` for Pico hardware TX and SCK. Supply both. |
| `headerPin`, `clockHeaderPin` | Optional **drawn** physical positions 1–40 on Pico. Omit when all you have is a line in a model. |
| `tipMm`, `clockTipMm` | Optional Pico drawing endpoints as `[x, y]` in mm, relative to PCB centre, x right and y toward USB. Use a separate tip for each line you can locate. |

On the centred Rev3 model the rows are at x = ±8.89 mm. The first hole is at y = 24.13 mm in either row. Subtract 2.54 mm per step away from USB. Check the distance to the intended hole using both axes. If a different pad is equally close or nearer, the report calls for a route review. The offset does not establish cable length, tolerance or continuity. Check the actual board, vertical stack, exit, bends, strain relief and slack before choosing a cable. The software checks only the supplied signals. It cannot prove a populated assembly or an unpowered continuity test.

## Challenge a clearance result

Read the source of each dimension. A point named “centre” may locate the parent of an offset part. Compare the finished surfaces, including liners, adhesive, plugs, collars and moving leads, with the objects the check actually measured. Recalculate above and below after moving a board. If a layer could be decorative, report both cases and the observation that settles it. For a push control check travel and release before a fixed collar bottoms out.

For a symmetric opening, subtract the largest part and the total access allowance, halve the remainder, then subtract the **full** absolute centre error. Try the smallest shift that exhausts one side. Use separate limits for unequal sides. Check actual mating depth with a disconnected coupon. Test motion and service removal as separate paths, including what must be detached first. Keep powered mechanisms out of the test.
