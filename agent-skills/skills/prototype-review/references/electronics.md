# From a part number to an electrical decision

## Identify the assembly

Start at the connector. Read the board revision, module suffix, carrier markings and regulator or translator part number. Match the schematic to the populated parts. Retrieve the linked sources in [boards.json](boards.json) and locate the matching row or table before giving pin-specific advice. Treat the board snapshot as a starting point. Check for errata, add-on boards and clone differences.

Include [startup and library effects](firmware.md) in the pin list. Label both the device and the numbering system. A breadboard coordinate, connector contact and controller pin can share a printed name. A mode switch may change the harness, while a linked driver can still touch an output on boot. Check the active build before declaring a conflict or a spare pin.

Separate the USB input, regulator output, logic supply, ADC reference and allowable input range. They answer different questions. A 5 V connector can supply a board whose inputs operate at 3.3 V. Never treat a damage limit as an operating target. Keep polarity, common reference or isolation boundary and connector orientation explicit.

## Trace power in both directions

Draw source → protection → connector → converter → branch → load → return. Follow the return all the way back. Add every other source, including USB during debugging. Repeat with each source absent to find unintended paths through signal protection, pull-ups or parallel feeds. Stop if selection or isolation is unresolved.

For one rail and one time window, compare the sum of simultaneous loads with the smallest applicable source, protection, wire, connector, regulator and thermal limit. Record steady state, startup, radio bursts and faults separately. Include tolerance, temperature, voltage sag and the time each rating is valid. An average from a meter can miss a short drop. A reset might also come from a watchdog or software fault. Compare the reset cause and timestamp with a known event before choosing a fix.

Across converters, refer power to a common side. For a regulated load estimate `Iin = Vout × Iout / (Vin × efficiency)` at the worst credible input voltage and efficiency, then include the converter's own draw as its specification requires. For a linear regulator, estimate the main loss as `(Vin − Vout) × Iout`. Check the actual package, board and enclosure heat path. Do not add currents from different voltage rails.

## Check each interface

- **Digital.** Compare the driver's guaranteed minimum HIGH and maximum LOW with the receiver's limits at the actual current and supply corners. Check both directions, default states, input tolerance and behaviour when one side is off. A floating input needs an intentional bias.
- **Analogue.** Check reference, attenuation, usable range, source impedance, settling time and noise. Trace the raw count to units. Compare against independent known points at both ends and around the decision threshold. Check disconnects, clipping and stale samples separately.
- **I²C.** Locate every pull-up on every breakout and identify its rail. Parallel pull-ups lower effective resistance. Check the weakest sink at LOW and the rise time at the stated bus capacitance and clock. Resolve duplicate addresses. A bidirectional bus needs compatible translation and defined behaviour during partial power. See [NXP UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf), sections 3.1 and 7.
- **UART, SPI and PWM.** Compare logic levels and direction first. Distinguish logic UART from other electrical standards. Then verify framing, clock mode, chip selects, bus release and shared pins. A duty cycle describes time. It does not establish motor current or position.
- **LED.** Estimate maximum current with `(Vdrive,max − Vf,min) / Rmin`. Check brightness at the opposite corner, resistor dissipation `I²R`, output voltage under load, package and group limits. Use a suitable driver when direct drive is unsuitable.
- **Motion.** Separate the command path from actuator energy. Consider stall, startup, inductive transients, mechanical limits and recovery. A hobby servo has internal control electronics. A bare motor requires a suitable driver. Leave powered motion to qualified review. [Arduino servo guide](https://docs.arduino.cc/learn/electronics/servo-motors/) and [Raspberry Pi GPIO](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#40-pin-gpio-header) cover the distinction.

## Select the tool by the uncertainty

Use drawings and a magnifier for markings, a disconnected mock-up for alignment, and the meter manufacturer's instructions for range, lead jacks and ratings. Continuity or resistance checks require an isolated, de-energised and discharged circuit. Voltage is measured across two points. Never put a meter in current mode across a supply. The [Keysight meter guide](https://www.keysight.com/blogs/en/tech/bench/2022/06/14/how-to-use-a-digital-multimeter) explains the different measurement paths.

A logic analyser can show a missing edge while a scope can reveal a short voltage drop. Neither is appropriate until probe limits, grounding, reference and isolation have been reviewed. Escalate unknown or hazardous circuits. A current limit cannot correct a wrong voltage domain.
