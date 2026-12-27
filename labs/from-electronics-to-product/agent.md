---
layout: default
title: "Prototype review agent"
description: "Compare Arduino, ESP32 and Raspberry Pi options. Check pins, peak current and enclosure fit, then take an unpowered test plan to ChatGPT or Codex."
permalink: /labs/from-electronics-to-product/agent/
content_model: landing_page
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-27
primary_topic: physical-product-engineering
hide_global_cta: true
hide_site_share: true
agent_connection: true
career_impact: mapped
career_skills: [delivery-testing, delivery-lifecycle]
tags: [electronics, prototyping, industrial-design, embedded-systems]
---
<link rel="stylesheet" href="/assets/css/documentation-contract-workbench.css">
<link rel="stylesheet" href="/assets/css/prototype-review.css">
<article class="dc-workbench prototype-review">
  <header class="lab-intro">
    <a href="/labs/from-electronics-to-product/">From Electronics to Product</a>
    <h1>Prototype review agent</h1>
    <p>Why does a sensor stop reporting when Wi-Fi starts? Try the counter below or review your own board, power budget and enclosure.</p>
    <p><a href="#cable-check">Check a cable</a> · <a href="#event-check">Test a counter</a> · <a href="#board-guide">Board guide</a> · <a href="#bench-guide">Tools and safety</a> · <a href="#use-the-skill">Use in ChatGPT or Codex</a></p>
  </header>
  <div id="review-loading" role="status">The interactive review needs JavaScript. You can also use the <a href="#bench-guide">manual checks</a> and <a href="#use-the-skill">download the skill</a>.</div>
  <div id="review-workspace" hidden>
    <div class="prototype-start">
      <label for="review-case">Start with</label>
      <select id="review-case"></select>
      <button type="button" id="new-brief" class="btn btn--secondary">New project</button>
    </div>
    <p class="dc-note" id="review-mode"></p>
    <a class="prototype-jump" id="review-jump" href="#review-output">View review</a>
    <div class="prototype-columns">
      <form id="review-form" autocomplete="off" novalidate>
        <h2 id="setup-title">Your setup</h2>
        <div id="setup-fields"></div>
        <details id="kit-details">
          <summary>Boards in your kit</summary>
          <p class="dc-note">Select the boards you have to limit the alternatives. Leave the list empty to compare the full guide. The board above is always reviewed.</p>
          <fieldset id="kit"><legend>Available boards</legend></fieldset>
        </details>
        <details id="pin-details">
          <summary>Pin and current</summary>
          <p class="dc-note">On UNO use the A number for analogue or I²C and D for digital. On Nano ESP32 use a label such as D3 or GPIO6. Use GP numbers on Pico and GPIO numbers on ESP DevKits and Pi. Enter a Pico header position only if the drawing specifies one.</p>
          <div id="pin-fields"></div>
          <p class="dc-note">The current entry is a separate check on one output. Include its contribution once in the power budget.</p>
        </details>
        <details id="rail-details">
          <summary>Power budget</summary>
          <p class="dc-note">Use milliamps on one rail for the same time window. Include simultaneous peaks once. Leave unknown values blank.</p>
          <div id="rail-fields" class="dc-grid"></div>
        </details>
        <details id="fit-details">
          <summary>Enclosure clearance</summary>
          <p class="dc-note">Use worst-case dimensions in millimetres on one axis. Include space on both sides for removal. If the allowances are equal, enter the largest centre offset to check the tighter side. Leave it blank for total clearance only.</p>
          <div id="fit-fields"></div>
        </details>
        <div class="dc-actions">
          <button class="btn btn--primary" type="submit">View review</button>
          <button type="button" class="btn btn--secondary" id="keep-review">Compare a change</button>
        </div>
        <p class="dc-note" id="comparison-status" role="status"></p>
        <details>
          <summary>Reopen a project</summary>
          <label for="review-import">Choose a project JSON file from this tool</label>
          <input type="file" id="review-import" accept=".json,application/json">
          <p role="status" id="import-status"></p>
        </details>
      </form>
      <section class="prototype-answer" aria-labelledby="review-title" id="review-output" tabindex="-1">
        <h2 id="review-title">Review</h2>
        <p id="review-status" role="status"></p>
        <div id="review-body"></div>
        <div id="review-export" hidden>
          <div class="agent-connection__actions">
            <button class="btn btn--secondary" type="button" data-copy-target="review-text" data-copy-status="copy-status" data-copy-success="Review copied. Add the exact part numbers and observations before asking your assistant.">Copy for an agent</button>
            <button class="btn btn--quiet" type="button" id="save-review">Save review</button>
            <button class="btn btn--quiet" type="button" id="save-input">Save project JSON</button>
          </div>
          <p class="dc-note" role="status" id="copy-status"></p>
          <details class="agent-connection__prompt">
            <summary>Inspect the text before copying</summary>
            <pre id="review-text" class="dc-output"></pre>
          </details>
        </div>
      </section>
    </div>
  </div>
  <section class="dc-section" id="cable-check" aria-labelledby="cable-title">
    <h2 id="cable-title">Does GP19 mean pin 19?</h2>
    <p>A display drawing puts the Pico’s GP19 signal at header position 19. A button also uses the display clock line. Change one assumption at a time and see which conflict remains.</p>
    <div id="harness-workspace" hidden>
      <div class="dc-field">
        <label for="harness-rule">Which plan should we check?</label>
        <select id="harness-rule">
          <option value="original">Original drawing</option>
          <option value="label">Correct the contact</option>
          <option value="simplify">Also omit the button</option>
          <option value="file">Check my cable plan</option>
        </select>
      </div>
      <div id="harness-file" class="dc-field" hidden>
        <label for="harness-import">Choose a cable plan JSON file</label>
        <input type="file" id="harness-import" accept=".json,application/json" aria-describedby="harness-hint">
        <p class="dc-note" id="harness-hint">Use anonymous signal names. The file stays in this tab. The check covers Nano ESP32 and first-generation Pico and Pico W boards.</p>
      </div>
      <p id="harness-status" class="dc-result" role="status"></p>
      <div id="harness-result" hidden>
        <details id="harness-details">
          <summary>Inspect the signal list</summary>
          <pre id="harness-output" class="dc-output" tabindex="0"></pre>
        </details>
        <div class="dc-actions">
          <button class="btn btn--secondary" type="button" id="save-harness">Save cable plan JSON</button>
          <button class="btn btn--quiet" type="button" id="save-harness-report">Save findings</button>
        </div>
      </div>
    </div>
    <p>On the <a href="https://pip-assets.raspberrypi.com/categories/610-raspberry-pi-pico/documents/RP-008307-DS-3-pico-datasheet.pdf">original Pico pinout</a>, GP19 is position 25. Correcting the drawing still leaves two uses for GP18. Even with the button omitted, check the mating face, signal levels, supply and return before making a cable.</p>
    <p><a href="/agent-skills/skills/prototype-review/references/interfaces/">Read a connector drawing</a> · <a href="/agent-skills/skills/prototype-review/references/harness.json" download>Example cable plan (JSON)</a></p>
  </section>
  <section class="dc-section" id="event-check" aria-labelledby="event-title">
    <h2 id="event-title">Did the same box get counted twice?</h2>
    <p>Someone confirms a box. The sensor loses sight of it for one reading. When it returns, the person presses again. Should the counter add one?</p>
    <p>In one run the box stayed put. In the other, a second box arrived during the gap. Both runs produced the same sensor and button readings. Try each rule on this invented example.</p>
    <div id="trace-workspace" hidden>
      <div class="dc-field">
        <label for="trace-rule">What happens on the second press?</label>
        <select id="trace-rule">
          <option value="1">Count it</option>
          <option value="0">Ignore it</option>
          <option value="file">Check my trace</option>
        </select>
      </div>
      <div class="dc-field" id="trace-file" hidden>
        <label for="trace-import">Choose a trace JSON file</label>
        <input type="file" id="trace-import" accept=".json,application/json" aria-describedby="trace-hint">
        <p class="dc-note" id="trace-hint">Use anonymous labels. The file stays in this tab. The checker compares the supplied steps without running your firmware.</p>
      </div>
      <p class="dc-result" id="trace-status" role="status"></p>
      <div id="trace-result" hidden>
        <details id="trace-details">
          <summary>Inspect the comparison</summary>
          <pre id="trace-output" class="dc-output" tabindex="0"></pre>
        </details>
        <div class="dc-actions">
          <button class="btn btn--secondary" type="button" id="save-trace">Save trace JSON</button>
          <button class="btn btn--quiet" type="button" id="save-trace-report">Save findings</button>
        </div>
      </div>
    </div>
    <p>Counting again duplicates the first box. Ignoring the press misses the new one. Try a separate handoff mark or a manual tally. A longer timeout alone cannot tell those two stories apart.</p>
    <p><a href="/agent-skills/skills/prototype-review/references/firmware/">How to test your firmware</a> · <a href="/agent-skills/skills/prototype-review/references/trace.json" download>Example trace (JSON)</a></p>
  </section>
  <section class="dc-section" id="board-guide" aria-labelledby="guide-title">
    <h2 id="guide-title">Which board fits the job?</h2>
    <p>A box arrives at an inspection mark. A small controller can show a local cue. Wireless reporting adds a second question. What happens to the count if the message arrives twice? Choose a Linux computer when the work actually needs a camera application or an operating system.</p>
    <p>Match the board <strong>and</strong> module markings before using a limit. A USB supply label tells you very little about the voltage a signal pin can accept.</p>
    <div id="board-matrix" hidden>
      <div class="table-scroll study-table study-table--stacked" tabindex="0" role="region" aria-label="Board families, logic levels and revision checks">
        <table class="study-table__table" role="table">
          <thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Board and logic</th><th scope="col" role="columnheader">Useful for</th><th scope="col" role="columnheader">What to check</th></tr></thead>
          <tbody id="board-rows" role="rowgroup"></tbody>
        </table>
      </div>
    </div>
    <p><a href="/agent-skills/skills/prototype-review/references/boards.json">Board records and manufacturer sources (JSON)</a>. The values are a reference snapshot. Check the latest manual and errata for the unit in front of you.</p>
  </section>
  <section class="dc-section" id="bench-guide" aria-labelledby="bench-title">
    <h2 id="bench-title">What to check before power</h2>
    <p>Write down what a person should do and what could go wrong if the device gives a false answer. Start with a paper model. Keep the hardware disconnected until the unresolved electrical and mechanical risks have had a competent review.</p>
    <details>
      <summary>How to read the board labels</summary>
      <p>A GPIO is a general-purpose digital pin. An ADC converts an analogue voltage into a number. Some pins share a converter with other functions. On the <a href="https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html">original ESP32</a>, Wi-Fi can prevent access to the second converter, ADC2. The example uses GPIO25. Try GPIO32 on the same board and check which warning disappears. You still need to verify the sensor range.</p>
      <p>On an <a href="https://support.arduino.cc/hc/en-us/articles/10483225565980-Select-pin-numbering-for-Nano-ESP32-in-Arduino-IDE">Arduino Nano ESP32</a>, a bare 3 can mean D3 or A2. Check the numbering setting and the library API. The symbolic D3 selects GPIO6 with either Arduino setting.</p>
      <p>I²C lets several devices share a data line (SDA) and a clock line (SCL). Pull-up resistors set the resting voltage. A resistor hidden on a sensor module can pull both lines above the controller’s limit. Trace the whole bus on paper.</p>
    </details>
    <details>
      <summary>What to put in a starter kit</summary>
      <p>Start with one supported board whose markings you can read, its documentation, a matching data cable, a breadboard, jumper wires, labelled resistors, a push-button and an indicator. Use the onboard indicator first in your design. Add a sensor only when you know what reference you will use to judge it.</p>
      <p>Sketch the connected rows and any splits in the breadboard power rails. Trace the return path on a second copy. Mark the polarity of the indicator and the location of any current-limiting resistor. Check the layout against the circuit with power disconnected.</p>
      <p>For the enclosure, start with card, a ruler, the actual plug outline and removable fasteners. Keep motors and chargers outside the starter exercise. See <a href="/labs/from-electronics-to-product/what-the-circuit-is-doing/">how to trace a circuit</a>.</p>
    </details>
    <details>
      <summary>Parts, tools and evidence</summary>
      <p>Record the exact controller, breakout, cable, connectors, driver, supply and enclosure. Mark each part as available, missing or proposed. Check a substitution against the drawing, pinout, firmware and service path.</p>
      <p>Use a ruler or calipers to check a gap, a logic analyser for a missed edge and a scope for a brief supply dip. Check probe ratings, isolation and grounding first. Make continuity checks only on a disconnected, discharged circuit. Never place a meter in current mode across a supply. See <a href="https://www.keysight.com/blogs/en/tech/bench/2022/06/14/how-to-use-a-digital-multimeter">Keysight’s meter guide</a>.</p>
    </details>
    <details>
      <summary>Power, signals and a board swap</summary>
      <p>Follow the source through every connector, regulator and load, then trace the return. Include USB and any path back into an unpowered board. Check peak duration and temperature. Convert power before combining loads from different voltage rails.</p>
      <p>Take an illustrative 12 mA LED branch. The <a href="https://docs.arduino.cc/resources/pinouts/A000066-full-pinout.pdf">UNO R3 pinout</a> lists 20 mA per pin. The <a href="https://docs.arduino.cc/resources/pinouts/ABX00080-full-pinout.pdf">UNO R4 Minima pinout</a> lists 8 mA per pin. The new branch exceeds that limit by 4 mA. Check the LED, resistor, output voltage and total current even on the R3.</p>
      <p>For I²C, trace every pull-up to its rail. A board can accept the supply voltage and still receive an excessive signal. Compare both endpoints with the <a href="https://www.nxp.com/docs/en/user-guide/UM10204.pdf">NXP bus specification</a> and the exact breakout schematic.</p>
    </details>
    <details>
      <summary>Sensing, firmware and recovery</summary>
      <p>Check known positions against an independent reference. Include a missing sample and a stale sample. For the course station, let a fresh clear arm one arrival. Invalidate the offer after a gap or restart. Count a confirmed inspection once, even after replay.</p>
      <p>Run the <a href="/assets/examples/electronics-capstone/inspection_station.py">offline Python exercise</a> and change one assumption. A passing replay covers prepared inputs. Sensor accuracy, network behaviour and the operator’s response still require separate evidence.</p>
    </details>
    <details>
      <summary>Industrial design, motion and repair</summary>
      <p>Cut a full-size section in card. Include the plug body, bend, latch, fasteners, tool path, ventilation and antenna clearance. Check the largest plug against the smallest opening, then reverse the assembly sequence. Can you replace the board without damaging the cable?</p>
      <p>Compare a printed cue with a manual pointer. Cover the cue or leave the pointer stuck. Ask a person to describe the next action before you explain it. Keep power off and review stall demand, guards, pinch points, shutdown and restart with a specialist. See the <a href="https://www.hse.gov.uk/work-equipment-machinery/introduction.htm">HSE machinery guide</a>.</p>
    </details>
    <details>
      <summary>Safety, product standards and markets</summary>
      <p>Keep mains wiring, high energy, battery charging, powered motion and safety functions outside this exercise. Use a drawing or a simulation. Child-accessible, medical and vehicle applications need specialist review. See <a href="https://www.hse.gov.uk/electricity/faq.htm">electrical safety guidance</a> and the <a href="https://www.cpsc.gov/Newsroom/News-Releases/2021/CPSC-Issues-Consumer-Safety-Warning-Serious-Injury-or-Death-Can-Occur-if-Lithium-Ion-Battery-Cells-Are-Separated-from-Battery-Packs-and-Used-to-Power-Devices">CPSC warning about loose cells</a>.</p>
      <p>Start with intended use and market. Investigate <a href="https://webstore.iec.ch/en/publication/69308">IEC 62368-1</a> for information equipment, <a href="https://webstore.iec.ch/en/publication/59769">IEC 61010-1</a> for measurement or control equipment, <a href="https://www.iso.org/standard/12100">ISO 12100</a> for machinery risks and <a href="https://webstore.iec.ch/en/publication/70017">IEC 62133-2</a> for portable sealed lithium systems.</p>
      <p>For radio products, check the relevant jurisdiction, such as the <a href="https://eur-lex.europa.eu/eli/dir/2014/53/oj/eng">EU Radio Equipment Directive</a> or <a href="https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15">US FCC Part 15</a>. Review applicable editions, local rules, electromagnetic compatibility and the final assembly. These links help identify scope. Only a qualified assessment can resolve compliance for a particular product.</p>
    </details>
  </section>
  <section class="agent-connection" id="use-the-skill" aria-labelledby="skill-title">
    <h2 id="skill-title">Use in ChatGPT or Codex</h2>
    <p>The browser runs a fixed set of local checks. It sends no project inputs to an assistant. The skill adds a second review of your exact parts, manuals, alternatives and failure cases. It cannot inspect a physical device on its own.</p>
    <p>Start a review with your goal, parts in hand and one observation. For example, “My sensor reads correctly until upload starts. Compare two explanations and show me the smallest check that could distinguish them.” Include a saved project file when you have one.</p>
    <div class="agent-connection__actions">
      <a href="/assets/downloads/prototype-review.zip" download>Download the skill (ZIP)</a>
      <a href="https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills/skills/prototype-review">Inspect the source</a>
    </div>
    <details>
      <summary>ChatGPT setup</summary>
      <p>If your account supports <a href="https://help.openai.com/en/articles/20001066-skills-in-chatgpt">ChatGPT skills</a>, open <a href="https://chatgpt.com/skills">Skills</a>, choose Add and upload the reviewed ZIP. Otherwise copy the review above into a chat and provide the relevant manuals. Remove private details before sharing.</p>
    </details>
    <details>
      <summary>Codex setup and offline check</summary>
      <p>After reviewing the files, place the extracted <code>prototype-review</code> folder under <code>.agents/skills/</code> in a project. Ask <code>$prototype-review</code> to check a design. See <a href="https://developers.openai.com/codex/skills/">Codex skills</a> for discovery and scope.</p>
      <p>From the extracted skill directory with Node.js 20 or later, run the example or use a saved project JSON file.</p>
      <pre><code>node scripts/run.mjs --case counter
node scripts/run.mjs project.json --json
node scripts/run.mjs --trace references/trace.json</code></pre>
    </details>
    <p><a href="/agent-skills/skills/prototype-review/references/method/">Review method</a> · <a href="/agent-skills/skills/prototype-review/references/electronics/">Electrical checks</a> · <a href="/agent-skills/skills/prototype-review/references/product/">Product design</a> · <a href="/agent-skills/skills/prototype-review/references/safety/">Safety and standards</a> · <a href="/agent-skills/skills/prototype-review/references/examples/">Worked examples</a></p>
    <p><a href="/labs/from-electronics-to-product/#capstone">Return to the inspection station exercise</a></p>
  </section>
</article>
<script type="module" src="/assets/js/prototype-review.mjs"></script>
