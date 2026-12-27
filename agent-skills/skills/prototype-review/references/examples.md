# Worked counterexamples

All values below are synthetic. No device was powered.

## The same LED sketch on a different UNO

Run `node scripts/run.mjs --case swap`. Suppose one LED branch could draw 12 mA at its worst corner. The [R3 pinout](https://docs.arduino.cc/resources/pinouts/A000066-full-pinout.pdf) lists 20 mA per pin. The [R4 Minima pinout](https://docs.arduino.cc/resources/pinouts/ABX00080-full-pinout.pdf) lists 8 mA per pin and 60 mA overall. The R4 branch exceeds its individual ceiling by 4 mA. The R3 still needs resistor, LED, group and rail checks. Reducing an average with PWM leaves the on-state peak open. Compare a lower-current indicator with a suitable driver.

## The sensor that fails during transmission

Run `node scripts/run.mjs --case counter`. On an ESP32-DevKitC V4 with WROOM-32E, GPIO25 uses ADC2. The [ESP-IDF restrictions](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html) identify a Wi-Fi conflict. Compare an exposed ADC1 input with an external converter. The [Arduino-ESP32 range table](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/adc.html) shows an upper measurable value of 3.1 V at the widest setting on this chip. A sensor reaching 3.3 V can still clip on ADC1. Check reference and attenuation before choosing either. A synthetic replay should invalidate old samples when readings disappear. The replay cannot establish sensor accuracy.

## Two pull-ups on an apparently compatible sensor

Run `node scripts/run.mjs --case bus`. GP4 and GP5 form a hardware I²C pair on the original Pico W. The proposed pull-ups still take the lines to 5 V. Stop. Identify the pull-up rails on the actual module and compare a compatible breakout with a properly specified bidirectional interface. A correct pin assignment alone says nothing about line voltage. See [RP2040 GPIO functions](https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008371-DS-3-rp2040-datasheet.pdf) and [the Pico W pinout](https://pip-assets.raspberrypi.com/categories/686-raspberry-pi-pico-w/documents/RP-008312-DS-3-pico-w-datasheet.pdf).

## A servo resets the controller

Run `node scripts/run.mjs --case servo`. A 1,000 mA source passes through a 500 mA path. A 90 mA board peak and 780 mA accessory peak would total 870 mA. The deficit is 370 mA. Reversing the calculation gives only 410 mA after the board, which is 370 mA short of the accessory. This could explain a reset. It cannot distinguish supply collapse from firmware failure. Keep the servo disconnected and review the reset log, rated stall data, path and mechanical hazards. Do not deliberately stall a motor.

## The case closes but the plug cannot leave

Run `node scripts/run.mjs --case case`. A 14.2 mm minimum opening and a 13.6 mm maximum plug leave 0.6 mm. Required total access is 1.5 mm. The deficit is 0.9 mm. The minimum envelope including access is 15.1 mm before any additional reserve. Try a removable tray and repeat with the largest disconnected plug outline. Keep cable bending and tool access open.

## Three boards already in the kit

Run `node scripts/run.mjs --case kit`. Consider a 3.3 V pulse train and a timing requirement. The original Pico is a starting point because it provides hardware timing functions and programmable I/O. Define the pulse width and error budget before choosing. Compare the expected and observed edge counts for the same prepared trace. An independent instrument is still needed to establish physical timing.

## A nearby question that changes the answer

A Linux image-processing package points to a Pi 5. If the actual decision only needs to distinguish present from clear, try a local switch and a small controller. Compare false triggers, missed objects, privacy cost and recovery after an obstruction under the same test conditions. If the device protects a person, stop at a simulation and obtain a qualified safety assessment.
