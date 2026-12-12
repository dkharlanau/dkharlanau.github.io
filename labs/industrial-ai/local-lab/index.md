---
layout: default
title: "When a button lies — Your first virtual factory station"
description: "Set up a small Python laboratory, investigate signal bounce, compare detection rules and prepare a first ESP32 station."
permalink: /labs/industrial-ai/local-lab/
study_course: industrial
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
review_method: "Agent editorial review of the signal model and reproduction of eight assertions from the inline Python fixture; physical board and SAP integration remain untested."
search_intent: "ESP32 button debounce and synthetic factory station event counting"
last_modified_at: 2026-12-05
hide_global_cta: true
tags: [esp32, signal-processing, manufacturing]
career_impact: mapped
career_skills:
  - integration-recovery
  - logistics-production-quality
  - delivery-testing
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "sap-production"
ai_sidecar: "/ai/pages/labs--industrial-ai--local-lab.json"
semantic_links:
  - type: "parent_context"
    title: "From Sensor to Enterprise — SAP, ESP32 and the Shop Floor"
    url: "/labs/industrial-ai/"
  - type: "same_domain"
    title: "Production planning and execution in SAP S/4HANA"
    url: "/labs/enterprise-context/production/"
  - type: "same_domain"
    title: "When a machine sends the same event twice"
    url: "/labs/industrial-ai/event-replay/"
  - type: "same_domain"
    title: "Which order owns the last part?"
    url: "/labs/industrial-ai/order-handover/"
  - type: "same_domain"
    title: "Who owns the production truth? — From Sensor to Enterprise"
    url: "/labs/industrial-ai/production-truth/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
# ai-discovery-managed:end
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

## Skill gate

You can move on when you can explain the state transition and the timing trade-off without reading the code; reproduce all five tests; design one additional failure test; and explain to a business user why a more aggressive filter can reduce the count. Record your own results rather than treating the reference run as your completion.

Take the next case, [Which order owns the last part?](/labs/industrial-ai/order-handover/). You have four observations and two production orders. Decide what the supervisor can report before the shift ends.

## Sources

Checked 2026-12-05:

- [Python virtual environments](https://docs.python.org/3/library/venv.html) — interpreter isolation and activation.
- [Espressif Arduino-ESP32 installation](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html) — supported installation path.
- [ESP32 development boards](https://docs.espressif.com/projects/arduino-esp32/en/latest/boards/boards.html) — board selection and differences.
- [Espressif basic tutorial](https://docs.espressif.com/projects/arduino-esp32/en/latest/tutorials/basic.html) — initial compile/flash exercise.

The simulation, algorithm and test fixtures are original educational examples, not measurements from actual equipment.
