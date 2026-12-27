// ABX00083. Arduino pin numbering table, excluding the internal RGB LED and boot pads.
const nanoGPIO = { D0: 44, D1: 43, D2: 5, D3: 6, D4: 7, D5: 8, D6: 9, D7: 10,
  D8: 17, D9: 18, D10: 21, D11: 38, D12: 47, D13: 48,
  A0: 1, A1: 2, A2: 3, A3: 4, A4: 11, A5: 12, A6: 13, A7: 14 };

// RP-008307 and RP-008312, figures 2–4. One-based positions, USB up, component side.
const picoHeader = [null,
  0, 1, 'GND', 2, 3, 4, 5, 'GND', 6, 7, 8, 9, 'GND', 10, 11, 12, 13, 'GND', 14, 15,
  16, 17, 'GND', 18, 19, 20, 21, 'GND', 22, 'RUN', 26, 27, 'AGND', 28, 'ADC_VREF',
  '3V3 OUT', '3V3_EN', 'GND', 'VSYS', 'VBUS'];
export const positionName = n => typeof picoHeader[n] === 'number' ? 'GP' + picoHeader[n] : picoHeader[n];

export function endpoint(board, pin) {
  if (board === 'nano-esp32') {
    const label = Object.keys(nanoGPIO).find(k => pin === k || pin === 'GPIO' + nanoGPIO[k]);
    if (label) return { key: 'GPIO' + nanoGPIO[label], label, gpio: nanoGPIO[label] };
  }
  if (board === 'pico' || board === 'pico-w') {
    const header = picoHeader.indexOf(pin);
    if (typeof pin === 'number' && header > 0) return { key: 'GP' + pin, header };
  }
}

function nanoLine(brief, stop, hold) {
  const match = endpoint(brief.board, brief.pin);
  if (!match) return stop('pin-header', 'This is outside the supported Nano ESP32 signal headers. Check the ABX00083 pinout.');
  const { label, gpio, key } = match;
  hold('pin-map', label + ' maps to ' + key + '. Confirm the core, numbering mode and library API. Use the symbolic label with the Arduino API. A numeric literal can select a different pad.');
  if (gpio === 3) hold('pin-boot', 'A2 is GPIO3, a strapping pin. Check external bias at reset.');
  if (gpio === 48) hold('pin-led', 'D13 shares the built-in LED and the default SPI clock. Check ownership, polarity and visibility through the case.');
  if (gpio === 43 || gpio === 44) hold('pin-serial', 'Check hardware serial activity and startup on D0 and D1.');
  if (brief.pinUse === 'adc') {
    if (gpio > 20) stop('pin-header', 'No direct S3 ADC channel on this pad.');
    else {
      if (label.startsWith('D')) hold('pin-adc', 'Confirm analogue support on this digital header in the exact board core.');
      if (gpio >= 11) hold('s3-adc2', 'Check S3 ADC2 arbitration with Wi-Fi and the sampling mode before relying on this channel.');
    }
  }
}

function picoLine({ pin, board, headerPin }, stop, hold) {
  const mapped = endpoint(board, pin);
  if (!mapped) return;
  const target = mapped.key + ' is header position ' + mapped.header;
  if (headerPin != null && headerPin !== mapped.header) {
    stop('pin-position', target + '. Position ' + headerPin + ' is ' + positionName(headerPin) + '. Reconcile the drawing with both connector views before making a cable.');
  } else {
    hold('pin-map', target + '. Check the USB end, pin 1 and mating face against the physical assembly.');
  }
}

// These conservative conflict checks never allocate a pin or approve a connection.
export function checkPin(brief, stop, hold) {
  const { board, pin, pinUse, clockPin } = brief;
  const spi = pinUse === 'spi';
  if (pinUse !== 'bus' && !spi) return checkLine(brief, stop, hold);
  if (pin === clockPin) stop('bus-shared', spi ? 'TX and SCK need distinct lines.' : 'SDA and SCL need distinct lines.');
  if (board === 'nano-esp32') {
    const data = endpoint(board, pin)?.gpio;
    const clock = endpoint(board, clockPin)?.gpio;
    if (data != null && data === clock && pin !== clockPin) stop('bus-shared', 'These labels refer to the same pad. SDA and SCL need distinct lines.');
    if (data !== 11 || clock !== 12) hold('bus-nano', 'Default I²C uses A4 and A5. Check the remap and pin ownership in this build.');
  }
  if (board.startsWith('uno-')) {
    if (pin !== 4 || clockPin !== 5) stop('bus-uno', 'The dedicated UNO bus shares A4 for SDA and A5 for SCL. Check both functions.');
    return;
  }
  if (spi) {
    // RP2040 datasheet Table 2. Check the two driven hardware lines only.
    const controller = gp => Math.floor(gp / 8) % 2;
    if (pin % 4 !== 3 || clockPin % 4 !== 2 || controller(pin) !== controller(clockPin)) {
      stop('bus-spi', 'These lines cannot provide hardware TX and SCK on the same RP2040 SPI controller. Check the function table and actual bus selection.');
    } else if (endpoint(board, pin) && endpoint(board, clockPin)) {
      hold('bus-spi-config', 'Check SPI' + controller(pin) + ' selection and mode. Review RX if used, select, reset and other control lines separately. Verify startup states and the module straps.');
    }
  } else if (board.startsWith('pico') && (pin % 2 || clockPin % 4 !== pin % 4 + 1)) {
    stop('bus-pico', 'These pins do not form an SDA and SCL pair on the same RP2040 hardware I²C controller. Check the function table.');
  }
  if (board === 'pi5' && (pin !== 2 || clockPin !== 3)) {
    hold('bus-pi', 'This is outside the usual GPIO2 and GPIO3 bus. Verify the operating system configuration and pin multiplexing.');
  }
  for (const [line, value, headerPin] of [[spi ? 'TX' : 'SDA', pin, brief.headerPin],
    [spi ? 'SCK' : 'SCL', clockPin, brief.clockHeaderPin]]) {
    const label = emit => (id, msg) => emit(id, line + (id === 'pin-map' || id === 'pin-position' ? '' : ' ' + value) + ' · ' + msg);
    checkLine({ ...brief, pin: value, pinUse: 'output', headerPin }, label(stop), label(hold));
  }
}

function checkLine(brief, stop, hold) {
  const { board, pin, pinUse, goal } = brief;
  if (pin == null) return;
  if (board === 'nano-esp32') return nanoLine(brief, stop, hold);
  const adc = pinUse === 'adc';
  const output = pinUse === 'output';
  const on = (...values) => values.includes(pin);
  const outside = () => stop('pin-header', 'This number is outside the supported header for that role. Check the exact board pinout.');
  const boot = () => hold('pin-boot', 'This pin affects boot configuration. Check the external bias and reset timing, or choose an unshared pin.');
  const serial = () => hold('pin-serial', 'Check the serial console and upload path before assigning this pin.');

  if (board.startsWith('uno-')) {
    // UNO numbers are A0–A5 for ADC, D0–D13 for digital roles.
    if (pin > (adc ? 5 : 13)) outside();
    else if (!adc && on(0, 1)) serial();
  } else if (board === 'esp32') {
    if (pin >= 6 && pin <= 11) return stop('pin-flash', 'GPIO6–11 serve the flash. Leave the flash bus alone.');
    if (!on(0, 1, 2, 3, 4, 5, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 25, 26, 27, 32, 33, 34, 35, 36, 39)) return outside();
    if (on(34, 35, 36, 39)) {
      if (output) stop('pin-input', 'This exposed pin is input only. A software setting cannot make it an output.');
      if (pinUse === 'input') hold('pin-bias', 'These input-only pins have no internal pull resistors. Check the external bias and open-circuit state.');
    }
    if (on(0, 2, 5, 12, 15)) boot();
    if (on(1, 3)) serial();
    if (adc && pin < 32) {
      if (!on(0, 2, 4, 12, 13, 14, 15, 25, 26, 27)) outside();
      else if (goal === 'network' || goal === 'remote') stop('adc2-radio', 'GPIO' + pin + ' uses ADC2 on this ESP32. Wi-Fi competes for ADC2. Compare a documented ADC1 input or a separate converter, then repeat the range check.');
      else hold('adc2', 'This is an ADC2 input on the classic ESP32. Check whether any firmware path enables Wi-Fi.');
    }
  } else if (board === 's3') {
    if (on(35, 36, 37)) return stop('pin-memory', 'GPIO35–37 carry octal memory traffic on the N8R8. Choose another function path.');
    if ((pin > 21 && pin < 35) || pin > 48) return outside();
    if (on(0, 3, 45, 46)) boot();
    if (on(19, 20)) hold('pin-usb', 'The native USB interface shares GPIO19 and 20. Check both programming and runtime USB use.');
    if (on(43, 44)) serial();
    if (pin === 38) hold('pin-led', 'The v1.1 RGB LED shares GPIO38. Verify the revision and choose an unshared pin.');
    if (adc && (pin < 1 || pin > 20)) outside();
    else if (adc && pin >= 11) {
      hold('s3-adc2', 'This S3 input uses ADC2. Check Wi-Fi arbitration for one-shot reads. ESP-IDF does not support ADC2 DMA for reliable continuous capture on this chip.');
    }
  } else if (board === 'pico' || board === 'pico-w') {
    if (pin > 28 || on(23, 24, 25) || (adc && pin < 26)) outside();
    picoLine(brief, stop, hold);
  } else if (board === 'pi5') {
    if (adc) stop('pin-analog', 'There is no direct analogue input on the Pi 5 GPIO header. Review an external converter.');
    if (pin > 27) outside();
    if (on(0, 1)) stop('pin-id', 'GPIO0 and GPIO1 are reserved for identification. Leave them free.');
    if (on(2, 3)) hold('pin-pull', 'GPIO2 and GPIO3 have fixed pull-ups. Check other pull-ups and any I²C use.');
  }
}
