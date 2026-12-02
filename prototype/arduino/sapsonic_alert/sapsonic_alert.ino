// Sapsonic alert node (Arduino Uno / Nano)
// Soil-moisture probe -> local light + beep -> laptop (web demo speaks the alert).
// Wiring: probe AO -> A0, VCC -> 5V, GND -> GND. LED (+220 ohm) -> pin 13 (or onboard LED). Buzzer -> pin 8 (optional).
// Calibrate: open Serial Monitor (9600). Note "raw" with the probe in dry air -> DRY_RAW; in a glass of water -> WET_RAW.

const int PROBE = A0, LED = 13, BUZZ = 8;
int DRY_RAW = 1023;    // reading in dry air      (change after calibration)
int WET_RAW = 300;     // reading in water        (change after calibration)
const int THIRSTY_BELOW = 30;   // % moisture: alert below this
const int FINE_ABOVE    = 40;   // % moisture: clear above this (gap stops flicker)

bool thirsty = false;

int readPercent(int &raw) {
  long sum = 0;
  for (int i = 0; i < 16; i++) { sum += analogRead(PROBE); delay(5); }
  raw = sum / 16;
  long pct = map(raw, DRY_RAW, WET_RAW, 0, 100);   // works whichever way the probe runs
  return constrain(pct, 0, 100);
}

void setup() {
  Serial.begin(9600);
  pinMode(LED, OUTPUT); pinMode(BUZZ, OUTPUT);
}

void loop() {
  int raw; int pct = readPercent(raw);
  bool was = thirsty;
  if (!thirsty && pct < THIRSTY_BELOW) thirsty = true;
  if (thirsty && pct > FINE_ABOVE) thirsty = false;

  digitalWrite(LED, thirsty ? HIGH : LOW);
  if (thirsty && !was) { tone(BUZZ, 2200, 150); delay(200); tone(BUZZ, 2200, 150); }

  // One line per reading, read by the web demo: M,<raw>,<percent>,<THIRSTY|FINE>
  Serial.print("M,"); Serial.print(raw); Serial.print(","); Serial.print(pct);
  Serial.print(","); Serial.println(thirsty ? "THIRSTY" : "FINE");
  delay(500);
}
