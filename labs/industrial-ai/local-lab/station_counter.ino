// Classic ESP32-DevKitC V4: a normally open button joins IO27 to GND.
// The internal pull-up holds the released input HIGH.
const uint8_t BUTTON_PIN = 27;
const uint32_t DEBOUNCE_MS = 20;

bool armed = false;
bool rawPressed = false;
bool stablePressed = false;
uint32_t lastChangeAt = 0;
uint32_t lastSampleAt = 0;
uint32_t lastReportAt = 0;
uint32_t rawPresses = 0;
uint32_t acceptedPresses = 0;

void setup() {
  Serial.begin(115200);
  pinMode(BUTTON_PIN, INPUT_PULLUP);
  rawPressed = digitalRead(BUTTON_PIN) == LOW;
  lastChangeAt = lastSampleAt = lastReportAt = millis();
}

void sampleButton(uint32_t now) {
  const bool pressed = digitalRead(BUTTON_PIN) == LOW;
  if (pressed != rawPressed) {
    rawPressed = pressed;
    lastChangeAt = now;
    if (armed && pressed) {
      ++rawPresses;
    }
  }

  if (now - lastChangeAt < DEBOUNCE_MS) {
    return;
  }
  if (!armed) {
    // A button held during reset must be released before the run begins.
    armed = !pressed;
    return;
  }
  if (pressed != stablePressed) {
    stablePressed = pressed;
    if (stablePressed) {
      ++acceptedPresses;
    }
  }
}

void loop() {
  const uint32_t now = millis();
  if (now - lastSampleAt >= 1) {
    lastSampleAt = now;
    sampleButton(now);
  }
  // Skip a report if serial output is busy. Keep sampling the button.
  if (now - lastReportAt >= 1000 && Serial.availableForWrite() >= 52) {
    lastReportAt = now;
    Serial.printf("armed=%u raw=%lu accepted=%lu\n", unsigned(armed),
                  (unsigned long)rawPresses, (unsigned long)acceptedPresses);
  }
}
