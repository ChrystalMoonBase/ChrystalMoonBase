# ============================================================
# CMB8LF v1 — rp2350_segment.py
# RP2350 Mini AI — Per Segment Controller
# Runs on every RP2350 in every bone segment (×24 + head)
# MicroPython
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================
# Functions:
#   - Local sensor fusion (temp · voltage · strain)
#   - BMS cell monitoring via I2C
#   - Local safety decisions (independent of body)
#   - CAN bus monitoring for own nodes
#   - TinyML: detect abnormal load
# ============================================================

import time
from machine import Pin, I2C, ADC

# ── CONFIG (adjust per segment) ──────────────────────────
SEGMENT_ID   = 11   # E.g.: 11=leg1_coxa, 12=leg1_femur, etc.
SEGMENT_TYPE = "coxa"  # coxa / femur / tibia / palm / head

I2C_SDA = 4
I2C_SCL = 5
LED_PIN = 25

VOLT_WARN  = 20.0   # 6S warning (V)
VOLT_MIN   = 18.0   # 6S minimum (V)
TEMP_WARN  = 55.0   # motor temp warning (°C)
TEMP_CUTOFF = 70.0  # hard stop (°C)

# ── HARDWARE ─────────────────────────────────────────────────
led = Pin(LED_PIN, Pin.OUT)
i2c = I2C(0, sda=Pin(I2C_SDA), scl=Pin(I2C_SCL), freq=400_000)

def blink(n=1):
    for _ in range(n):
        led.on(); time.sleep_ms(100)
        led.off(); time.sleep_ms(100)

blink(2)
print(f"[SEG-{SEGMENT_ID}] RP2350 segment AI boot · {SEGMENT_TYPE}")

# ── BMS MONITORING (simplified) ──────────────────────────

class SegmentBMS:
    """
    Minimal 6S cell monitoring.
    Real BMS chip (e.g. BQ76920) for production.
    Prototype: analog voltage measurement via ADC.
    """
    def __init__(self, adc_pin: int = 26):
        self.adc = ADC(Pin(adc_pin))

    def voltage(self) -> float:
        """Read pack voltage (simplified via voltage divider)."""
        raw = self.adc.read_u16()
        # Assumption: voltage divider 22V → 3.3V
        # Factor: 22.2 / 3.3 = 6.73
        return (raw / 65535) * 3.3 * 6.73

    def state(self) -> str:
        v = self.voltage()
        if v > 24.0:   return "FULL"
        if v > 21.6:   return "OK"
        if v > 20.0:   return "LOW"
        if v > 18.0:   return "CRITICAL"
        return "EMPTY"

bms = SegmentBMS()

# ── TEMPERATURE ──────────────────────────────────────────────

class SegmentTemp:
    """TMP117 via I2C."""
    ADDR = 0x48

    def __init__(self, i2c):
        self.i2c = i2c

    def read(self) -> float:
        try:
            data = self.i2c.readfrom_mem(self.ADDR, 0x00, 2)
            raw = (data[0] << 8) | data[1]
            if raw > 32767:
                raw -= 65536
            return raw * 0.0078125
        except:
            return -999.0

temp_sensor = SegmentTemp(i2c)

# ── STATUS REPORTING ─────────────────────────────────────────

def report_status():
    """Send status to body via UART."""
    v    = bms.voltage()
    t    = temp_sensor.read()
    stat = bms.state()
    print(f"SEG:{SEGMENT_ID}:V={v:.2f}:T={t:.1f}:S={stat}")

# ── LOCAL SAFETY ─────────────────────────────────────────

def local_safety_check() -> bool:
    """
    Local safety check — independent of body AI.
    Return False = local emergency stop.
    """
    v = bms.voltage()
    t = temp_sensor.read()

    if v < VOLT_MIN and v > 5.0:  # 5V = sensor fault
        print(f"[SEG-{SEGMENT_ID}] CRITICAL: voltage {v:.1f}V")
        return False

    if t > TEMP_CUTOFF and t != -999.0:
        print(f"[SEG-{SEGMENT_ID}] OVERTEMPERATURE: temp {t:.1f}°C")
        return False

    return True

# ── HOOFDLUS ─────────────────────────────────────────────────

tick = 0
while True:
    # Report status every 5 seconds
    tick += 1
    if tick >= 250:  # 250 × 20ms = 5 seconds
        tick = 0
        if not local_safety_check():
            # Local emergency stop signal
            print(f"[SEG-{SEGMENT_ID}] LOCAL EMERGENCY STOP")
            blink(10)
        else:
            report_status()
            led.on() if bms.state() != "LOW" else blink(1)

    time.sleep_ms(20)
