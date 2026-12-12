---
layout: default
title: "When a button lies — Your first virtual factory station"
description: "Set up a small Python laboratory, investigate signal bounce, compare detection rules and prepare a first ESP32 station."
permalink: /labs/industrial-ai/local-lab/
status: draft
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-08
hide_global_cta: true
tags: [esp32, signal-processing, manufacturing]
career_impact: mapped
career_skills:
  - integration-recovery
  - logistics-production-quality
  - delivery-testing
---

# When a button lies

[From Sensor to Enterprise](/labs/industrial-ai/) · [Previous lesson: production truth](/labs/industrial-ai/production-truth/)

A factory wants to count finished items at a small workstation. The first prototype uses a button instead of a sensor. Press it twice and the software may report five events. Add a filter and it may report zero. Both results can come from the same input.

This is our first engineering problem: how do we turn an imperfect physical signal into a useful observation without losing real events? It also gives us a small laboratory that we can use before buying equipment or connecting SAP.

## 1. Prepare the laboratory

Use a Mac, Linux or Windows computer with Python 3.11 or newer. The example uses only the standard library. We do not need Docker, a database server, an AI account or an SAP tenant yet.

On macOS or Linux, open a terminal:

```sh
python3 --version
mkdir -p ~/sensor-to-enterprise
cd ~/sensor-to-enterprise
python3 -m venv .venv
source .venv/bin/activate
python --version
```

If Python is missing, install a supported version from [python.org](https://www.python.org/downloads/). On Windows use a normal PowerShell session, create the directory and run `py -3 -m venv .venv`; then use `.\.venv\Scripts\python.exe station.py` after saving the example. Activation is optional. Do not bypass organizational software policies. The virtual environment is local and disposable; do not commit it.

Create a file named `station.py` in the lab directory. The full example below is intentionally small enough to inspect and change. Keep an experiment journal with the interpreter version, fixture, hypothesis, command, expected result and observed result.

## 2. Understand the signal before writing the rule

Imagine a digital input sampled once per millisecond. A sample of 0 means inactive and a sample of 1 means active. Mechanical contacts can briefly alternate between states when pressed or released. A naive rising-edge counter treats every change from 0 to 1 as another item.

One possible solution is to accept a new state only after several consecutive samples agree. This is a simple debounce rule. It does not magically identify an item or distinguish all kinds of noise. It depends on assumptions about the minimum duration of a real event, the sampling interval and the maximum duration of unwanted transitions.

| Design | Why use it? | What can go wrong? |
|---|---|---|
| Count every rising edge | Minimum filtering delay | Multiple counts from bounce |
| Require consecutive stable samples | Reject short transitions; simple state machine | Miss short real pulses or merge nearby events |
| Use hardware conditioning or a more suitable sensor | Improve signal quality closer to the source | Extra hardware, installation and calibration |
| Identify each unit explicitly | Stronger business correlation | Requires a real identifier and process discipline |

We will implement only the second option and compare it against the first. This is not a universal recommendation for a real production line.

## 3. Run the experiment

Our synthetic fixture contains two intended button presses. The first one bounces on both press and release. We control the input, so we know the ground truth. We will compare one, three and nine consecutive samples as acceptance thresholds.

```python
import platform
import unittest


def count_edges(samples):
    previous = 0
    rising = 0
    for level in samples:
        rising += previous == 0 and level == 1
        previous = level
    return rising


def observations(samples, stable_ticks):
    if stable_ticks < 1:
        raise ValueError('stable_ticks must be positive')
    stable = candidate = run = 0
    events = []
    for tick, level in enumerate(samples):
        if level not in (0, 1):
            raise ValueError('expected binary input')
        if level != candidate:
            candidate, run = level, 1
        else:
            run += 1
        if run >= stable_ticks and candidate != stable:
            stable = candidate
            if stable == 1:
                events.append(tick)
    return events


TRACE = [0]*5 + [1, 0, 1, 0] + [1]*8 + [0, 1, 0] + [0]*8 + [1]*8 + [0]*8


class StationTests(unittest.TestCase):
    def test_bounce(self):
        self.assertEqual(count_edges(TRACE), 5)
        self.assertEqual(observations(TRACE, 3), [11, 30])

    def test_short_pulse_is_lost(self):
        self.assertEqual(observations([0, 1, 1, 0, 0], 3), [])

    def test_stuck_high_counts_once(self):
        self.assertEqual(observations([0] + [1]*100, 3), [3])

    def test_two_close_presses_merge(self):
        self.assertEqual(observations([0]*3 + [1]*4 + [0]*2 + [1]*4, 3), [5])

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            observations([0, 2, 1], 3)
        with self.assertRaises(ValueError):
            observations([0, 1], 0)


if __name__ == '__main__':
    print('Python', platform.python_version(), platform.system())
    print('Naive rising edges:', count_edges(TRACE))
    for ticks in (1, 3, 9):
        print(f'Stable ticks {ticks}: {observations(TRACE, ticks)}')
    unittest.main(verbosity=2)
```

Run:

```sh
python station.py
```

### Observed reference result

The code was executed on Linux with Python 3.13.5 on 2026-12-05. The macOS setup steps are documented but have not been executed on a Mac in this review.

| Acceptance threshold | Detected events | Sample indexes |
|---|---:|---|
| 1 sample | 5 | 5, 7, 9, 18, 28 |
| 3 samples | 2 | 11, 30 |
| 9 samples | 0 | none |

All five unit tests passed, including intentional missed short pulses, merged close presses, a stuck input and invalid values. Passing tests show that the implementation behaves as specified on these fixtures; they do not establish that it is suitable for a real machine.

### What did we learn?

Three consecutive samples span two sample intervals. The first stable rising state in this fixture begins at tick 9, but the algorithm accepts it at tick 11. It trades detection delay for stability. With nine samples, neither intended eight-sample active period lasts long enough to be accepted.

A short pulse can represent noise or a valid fast-moving part. A stuck input is not necessarily a successful detection, even if the counter reports one event. The system needs a separate health or timeout signal. Choosing the threshold requires information about the sensor and physical process, not just the result of a convenient simulation.

## 4. From a sample to an SAP process

The local detector owns the interpretation of a signal. It should emit an observation with a station identity, an event identity and an appropriate timestamp or sequence. The manufacturing execution layer must decide whether that observation is relevant to a unit, an operation or an order. A separate confirmation workflow owns the business posting and its recovery.

If a device produces too many observations, do not fix the count by changing the production order quantity. First establish which layer introduced the discrepancy. Preserve raw evidence where appropriate, compare the independent count and reconcile the execution and posting records.

For a real SAP DM implementation, confirm the documented integration contract and tenant capabilities before selecting an adapter. This Python model is not an SAP API or an SAP-certified device.

## 5. Try the counter on an ESP32

If I tell a shift lead that the station counted ten parts, they can ask a fair question. Did ten parts pass the station, or did the software accept ten changes on a wire? A button gives me a way to test that difference at my desk.

Use a **classic ESP32-DevKitC V4**, a USB data cable, a normally open push-button and two jumper wires. With USB unplugged, connect one side of the switch to **IO27** and the other side to **GND**. Use contacts that close when you press the button. The sketch enables the internal pull-up. A released button reads HIGH and a pressed button reads LOW. The software converts LOW to “pressed”, so the results read the same way as the Python exercise. Use only the USB-powered bench circuit for this test. [DevKitC V4 pin table](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) · [Arduino-ESP32 GPIO modes](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/gpio.html)

1. [Download station_counter.ino](/labs/industrial-ai/local-lab/station_counter.ino) and open it in the Arduino IDE. If the IDE offers to create a folder named `station_counter`, accept it. Connect USB, select your classic ESP32 board and port, and upload the sketch. Record the board and Arduino-ESP32 core version. [Arduino-ESP32 installation guide](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html)
2. Open Serial Monitor at **115200 baud**. Release the button and wait for `armed=1 raw=0 accepted=0`. Once armed, `raw` counts every sampled transition to pressed. `accepted` counts a new press after the input stays steady for 20 ms. It needs a stable release before it can accept another press.
3. Predict the totals for ten slow presses. Mark each deliberate press on paper. Press and release ten times, with about half a second between changes. Compare your paper tally with the last serial line. Equal counts are a valid result. Bounce shorter than the polling interval can be invisible.
4. Hold the button down and press the board’s reset button (EN). Wait for a report. Expect `armed=0 raw=0 accepted=0`. Release the button, wait for `armed=1`, then press once. This tests whether a restart can invent an observation.
5. Change `DEBOUNCE_MS` from 20 to 100, upload again and try five quick taps. Write down which taps you saw the counter accept. A short press can disappear. A short release can also make two real presses look like one. What is the shortest time a real part blocks the sensor, and how much space is there between parts?

The sketch samples when at least one millisecond has passed. Each serial line shows totals about once a second. These totals cannot tell you the exact length of a bounce. On a Linux host, the sketch logic passed five synthetic checks covering two presses with bounce, a button held at startup, a short pulse, a short release and a timer rollover. The ESP32 build, upload and physical measurements are still open bench work. In your experiment log, record the threshold, hand tally, raw count and accepted count together.

## 6. Engineering challenge

Change one assumption at a time. Make a real press last two samples; shorten the inactive period between presses; introduce a long stuck state; change the sampling interval in the model. Predict the result first, run the code and explain any mismatch.

Now imagine the factory doubles the conveyor speed. A manager asks you to increase the debounce threshold because the count is unstable. What evidence would you request before agreeing? What alternative could improve reliability without losing high-speed events?

Write a short architecture decision with the assumptions, options, measured or expected impact, and acceptance test. Distinguish a signal, observation, execution event and business confirmation.

## 7. Can the station keep up with a faster conveyor?

I would like to know the limits of my counter before using its results in a production report. A successful test with a slow button does not establish that it will work at the speed of a conveyor.

Imagine a narrow optical sensor and a part that blocks its beam over a travel distance of 4 mm. At a constant speed of 1 m/s, the signal stays active for about 4 ms. At 2 m/s, it stays active for only 2 ms. The simple model is:

`pulse width (ms) = effective travel distance (mm) / speed (m/s)`

The distance is the actual length of travel during which the beam is blocked, not necessarily the full physical length of the part. This calculation neglects sensor response time, geometry and variations in speed. It gives us a starting hypothesis to test, not a sensor specification.

### Predict, then measure in software

In the earlier experiment, the trace was already a series of samples. Here I start with continuous-time rectangular pulses and choose when the software samples them. A 1 ms sampling period means 1,000 samples per second. The **phase** is the position of the sampling clock relative to the pulse. I vary that phase from 0 to 999 microseconds, keeping everything else fixed. The simulated receiver starts in a known inactive state.

Before running, predict whether a pulse lasting 0.4 ms is always visible to a 1 ms polling loop. Then predict whether a 2.5 ms pulse always produces three consecutive active samples.

Download [sampling_window.py](/labs/industrial-ai/local-lab/sampling_window.py) to the lab directory. No packages are needed; use the same Python environment as before.

```sh
python3 sampling_window.py
```

The script prints the pulse width in microseconds followed by the number of phases that report exactly one event using one and three consecutive active samples respectively. The second experiment checks whether two separate pulses remain distinct after filtering. Six unit tests run at the end.

Observed reference run, Linux / Python 3.13.5, 2026-12-08:

| Pulse width | Correct phases, one sample | Correct phases, three samples |
|---|---:|---:|
| 0.4 ms | 400 / 1,000 | 0 / 1,000 |
| 1.5 ms | 1,000 / 1,000 | 0 / 1,000 |
| 2.5 ms | 1,000 / 1,000 | 500 / 1,000 |
| 3.0 ms | 1,000 / 1,000 | 1,000 / 1,000 |
| 4.0 ms | 1,000 / 1,000 | 1,000 / 1,000 |

With ideal periodic sampling and a rectangular pulse, three consecutive samples cover two intervals between their sample times. A pulse just longer than two intervals may pass the rule in some phases, but not in all. A pulse at least three full intervals long passes in all phases in this model. This does not include clock jitter or missed polling cycles.

Now take two pulses, each 4 ms wide. With a three-sample filter, a 2 ms inactive gap gives the correct total of two in **zero** of the 1,000 phases. Increasing the gap to 2.5 ms gives 500 correct phases; at 3 ms all 1,000 phases report two. The first pulse is not necessarily the problem: the counter may never recognise a stable release between two real parts.

All six tests passed. These are exact counts over the selected deterministic phase grid, **not measured detection probabilities** for actual production. Real phase distributions, speed variation, sampling delays and electrical noise have not been modelled. More repetitions of the same phase would not fix that gap in the experiment.

### What would I change in the design?

I would first request the minimum active and inactive intervals at maximum line speed, a reference count and a trace of real transitions. A sensor's stated response time and its electrical interface also matter. Verify the actual polling intervals under normal load and under the worst expected logging or communication load.

- Faster polling can reveal shorter pulses, but it needs a bound on actual sampling delays.
- Edge capture or a hardware counter can reduce dependence on a software polling loop. On the classic ESP32, the ESP-IDF 5.4 [pulse counter (PCNT) driver](https://docs.espressif.com/projects/esp-idf/en/v5.4/esp32/api-reference/peripherals/pcnt.html) provides hardware counting and a configurable short-glitch filter. That filter has clock-related constraints. It is not a guarantee of correct physical counting or product identification.
- A different sensor, mounting position, or greater separation between parts may solve the physical ambiguity rather than increase software complexity.

The existing Arduino sketch is intentionally different from this ideal model. It checks elapsed milliseconds since a sampled transition, and its loop is not guaranteed to run once per millisecond. Do not translate three samples directly into a 3 ms value for `DEBOUNCE_MS`. The board, core version and timing behaviour need their own bench test. No firmware change is included in this extension.

For an actual measurement, compare indicated pulse widths with a trusted reference and record the differences across the operating range. Check repeatability at fixed conditions and vary speed separately. Calibration requires a known reference; agreement between the two counters in our software is not calibration.

### A new requirement for the workshop

The shift lead wants to double the line speed. Our sensor gives a 4 mm effective blocked distance, and the smallest inactive gap also corresponds to 4 mm of travel. Calculate both intervals at the new speed. Before you run the script again, predict whether the three-sample filter at 1 ms can reliably separate the parts.

Change the simulated active widths and gap accordingly. Compare with a 500 microsecond sampling period, keeping the three-sample rule. Then add a short synthetic noise pulse and check whether the new design rejects it. Write an acceptance criterion that covers both missed parts and extra observations. A faster counter that counts noise is not a successful change.

A design decision for the supervisor should identify the minimum tested pulse and gap, measured or assumed sampling limits, a reference count, and the conditions under which the chosen detector must be replaced. If the counts disagree, keep the production report open until the physical and execution records can be reconciled. A better sampling rule alone does not establish yield, scrap or an SAP confirmation.

**Evidence boundaries:** the software experiment is tested locally; a real ESP32 build, oscilloscope trace and calibration remain open. SAP Digital Manufacturing is not connected. SAP S/4HANA Cloud Public Edition is not connected and no business transactions have been created. Neither product can reconstruct a part that was never observed solely from this counter.

## Skill gate

You can move on when you can explain the state transition and the timing trade-off without reading the code; reproduce all five tests; design one additional failure test; and explain to a business user why a more aggressive filter can reduce the count. For the sampling extension, explain why a short inactive gap can merge two pulses, reproduce the six new tests, and propose a measurement that would establish a safe operating speed. Record your own results rather than treating the reference run as your completion.

Take the next case, [Which order owns the last part?](/labs/industrial-ai/order-handover/). You have four observations and two production orders. Decide what the supervisor can report before the shift ends.

## Sources

Checked 2026-12-05:

- [Python virtual environments](https://docs.python.org/3/library/venv.html) — interpreter isolation and activation.
- [Espressif Arduino-ESP32 installation](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html) — supported installation path.
- [ESP32 development boards](https://docs.espressif.com/projects/arduino-esp32/en/latest/boards/boards.html) — board selection and differences.
- [Espressif basic tutorial](https://docs.espressif.com/projects/arduino-esp32/en/latest/tutorials/basic.html) — initial compile/flash exercise.

The simulation, algorithm and test fixtures are original educational examples, not measurements from actual equipment.
