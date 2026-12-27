// These conservative conflict checks never allocate a pin or approve a connection.
export function checkPin(brief, stop, hold) {
  const { board, pin, pinUse, clockPin } = brief;
  if (pinUse !== 'bus') return checkLine(brief, stop, hold);
  if (pin === clockPin) stop('bus-shared', 'SDA and SCL need distinct lines.');
  if (board.startsWith('uno-')) {
    if (pin !== 4 || clockPin !== 5) stop('bus-uno', 'The dedicated UNO bus shares A4 for SDA and A5 for SCL. Check both functions.');
    return;
  }
  if (board.startsWith('pico') && (pin % 2 || clockPin % 4 !== pin % 4 + 1)) {
    stop('bus-pico', 'These pins do not form an SDA and SCL pair on the same RP2040 hardware I²C controller. Check the function table.');
  }
  if (board === 'pi5' && (pin !== 2 || clockPin !== 3)) {
    hold('bus-pi', 'This is outside the usual GPIO2 and GPIO3 bus. Verify the operating system configuration and pin multiplexing.');
  }
  for (const [line, value] of [['SDA', pin], ['SCL', clockPin]]) {
    const label = emit => (id, msg) => emit(id, line + ' ' + value + ' · ' + msg);
    checkLine({ ...brief, pin: value, pinUse: 'output' }, label(stop), label(hold));
  }
}

function checkLine({ board, pin, pinUse, goal }, stop, hold) {
  if (pin == null) return;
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
      else if (goal === 'network') stop('adc2-radio', 'GPIO' + pin + ' uses ADC2 on this ESP32. Wi-Fi competes for ADC2. Compare a documented ADC1 input or a separate converter, then repeat the range check.');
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
  } else if (board === 'pi5') {
    if (adc) stop('pin-analog', 'There is no direct analogue input on the Pi 5 GPIO header. Review an external converter.');
    if (pin > 27) outside();
    if (on(0, 1)) stop('pin-id', 'GPIO0 and GPIO1 are reserved for identification. Leave them free.');
    if (on(2, 3)) hold('pin-pull', 'GPIO2 and GPIO3 have fixed pull-ups. Check other pull-ups and any I²C use.');
  }
}
