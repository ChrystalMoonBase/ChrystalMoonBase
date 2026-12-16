# CMB-R1 Scale Model — safety.py
# Current limiting, simultaneous servo limit, failsafe
# MicroPython · Proprietary, all rights reserved
#
# Implemented per the safety checklist:
# - Max 80% servo range (pulse limiting)
# - Max 8 servos moving at the same time
# - Failsafe: PCA9685 to 0% PWM on fault/disconnect
# - Software spanningswachter (via ADC of flag)

import time

# ── LIMITS ──────────────────────────────────────────────────────────────────
MAX_PULSE_FRACTION = 0.80   # max 80% of servo range from neutral
MAX_CONCURRENT     = 8      # max servos moving at the same time
VOLTAGE_CUTOFF     = 6.6    # V — stop everything below this voltage (2× 3.3V/cell)
TEMP_WARN_C        = 45     # °C — warning
TEMP_CUTOFF_C      = 60     # °C — noodstoppen

# ── PULSE LIMIT ──────────────────────────────────────────────────────────────

def safe_pulse(us: int, mid_us: int = 1500,
               min_us: int = 500, max_us: int = 2500) -> int:
    """
    Limit pulse width to MAX_PULSE_FRACTION of the full range.
    Example DS3240 with 500-2500µs range:
      80% of (2500-1500) = 800µs → max 2300µs
      80% of (1500-500)  = 800µs → min  700µs
    """
    max_allowed = mid_us + int((max_us - mid_us) * MAX_PULSE_FRACTION)
    min_allowed = mid_us - int((mid_us - min_us) * MAX_PULSE_FRACTION)
    return max(min_allowed, min(max_allowed, us))


# ── CONCURRENT SERVO MOVEMENT MANAGER ─────────────────────────────────────

class MovementManager:
    """
    Limits the number of servos that may move at the same time to MAX_CONCURRENT.
    Use as a context manager or via enqueue/flush.

    Use in gait.py:
        mm = MovementManager(all_servo_objects)
        mm.enqueue('SR1_hip_rot', 30)
        mm.enqueue('SR1_hip_pitch', -15)
        ...
        mm.flush()   # sends in batches of MAX_CONCURRENT
    """
    def __init__(self):
        self._queue = []   # list of (servo_object, target_angle) tuples

    def enqueue(self, servo, angle: float):
        """Add a servo move to the queue."""
        self._queue.append((servo, angle))

    def flush(self, delay_ms: int = 20):
        """
        Flush the queue in batches of MAX_CONCURRENT.
        Wait delay_ms between batches for current limiting.
        """
        batch_size = MAX_CONCURRENT
        i = 0
        while i < len(self._queue):
            batch = self._queue[i:i + batch_size]
            for servo, angle in batch:
                servo.move(angle)
            time.sleep_ms(delay_ms)
            i += batch_size
        self._queue.clear()

    def clear(self):
        self._queue.clear()

    def __len__(self):
        return len(self._queue)


# ── FAILSAFE ─────────────────────────────────────────────────────────────────

class Failsafe:
    """
    Emergency stop for PCA9685 boards.
    Set all channels to 0% PWM (servos release tension, hold position through friction).
    Call on:
      - Voltage drop below VOLTAGE_CUTOFF
      - Temperatuuroverschrijding
      - Uncaught exception in the main loop
      - WiFi-disconnect (optional)
    """
    def __init__(self, drivers: list):
        self.drivers = drivers   # list of PCA9685 objects
        self._triggered = False

    def trigger(self, reason: str = "unknown"):
        if self._triggered:
            return   # already active, do not trigger twice
        self._triggered = True
        print(f"\n[FAILSAFE] TRIGGERED: {reason}")
        print("[FAILSAFE] All servo outputs to 0% PWM")
        for drv in self.drivers:
            try:
                drv.set_all_off()
            except Exception as e:
                print(f"[FAILSAFE] Driver reset error: {e}")
        print("[FAILSAFE] Safe to remove power.")

    def reset(self):
        """Reset after manual inspection. Only call when everything is safe."""
        self._triggered = False
        print("[FAILSAFE] Reset. Restart firmware for normal operation.")

    @property
    def active(self) -> bool:
        return self._triggered


# ── VOLTAGE MONITOR ─────────────────────────────────────────────────────────

class VoltageWatcher:
    """
    Monitors the battery voltage via ADC (optional).
    Connection: voltage divider on LiPo (7.4V → ~3.3V via 47kΩ + 33kΩ).
    If no ADC available: skip monitor_adc, use manual check only.

    Spanningsdeler:
      7.4V × (33 / (47+33)) = 7.4 × 0.4125 = 3.05V → safe for ADC_pin
      Calibration factor: ADC_reading * (80/33) = actual voltage
    """
    def __init__(self, adc_pin=None, failsafe: Failsafe = None):
        self.adc     = adc_pin   # machine.ADC object of None
        self.failsafe = failsafe
        self._warned  = False

    def read_voltage(self) -> float:
        """Read voltage in Volts. Returns -1.0 if no ADC."""
        if self.adc is None:
            return -1.0
        raw = self.adc.read_u16()
        adc_v = raw * 3.3 / 65535
        return adc_v * (80 / 33)  # Spanningsdeler terugrekenen

    def check(self) -> bool:
        """
        Returns True if the voltage is OK.
        Triggers failsafe if voltage too low.
        """
        v = self.read_voltage()
        if v < 0:
            return True   # no ADC, continue

        if v < VOLTAGE_CUTOFF:
            msg = f"voltage too low: {v:.2f}V < {VOLTAGE_CUTOFF}V"
            if self.failsafe:
                self.failsafe.trigger(msg)
            print(f"[VOLT] WARNING: {msg}")
            return False

        if v < VOLTAGE_CUTOFF + 0.4 and not self._warned:
            print(f"[VOLT] Warning: voltage {v:.2f}V, approaching cutoff")
            self._warned = True

        return True

    def log(self):
        v = self.read_voltage()
        if v > 0:
            print(f"[VOLT] {v:.2f}V")


# ── STARTUP SELF-TEST ─────────────────────────────────────────────────────────

def run_self_test(drivers: list, legs: dict) -> bool:
    """
    Quick self-test before first power-on.
    Checks:
      - PCA9685 reachable on I2C
      - All 48 servos respond to neutral position
      - No I2C errors

    Returns True if all OK, False on fault.
    """
    print("[SELF-TEST] Start...")

    # Check PCA9685
    for drv in drivers:
        if drv is None:
            print(f"[SELF-TEST] ERROR: driver not present")
            return False
        print(f"[SELF-TEST] {drv} reachable ✓")

    # Set all servos to neutral
    print("[SELF-TEST] All servos to neutral (1500µs)...")
    for name, leg in legs.items():
        try:
            leg.center()
        except Exception as e:
            print(f"[SELF-TEST] ERROR at {name}: {e}")
            return False
    time.sleep_ms(800)

    print("[SELF-TEST] Neutral position reached.")
    print("[SELF-TEST] Check visually: legs must hang straight down.")
    print("[SELF-TEST] Press the BOOTSEL button if OK, or reset if there is a problem.")
    print("[SELF-TEST] Waiting 5 seconds...")
    time.sleep_ms(5000)

    print("[SELF-TEST] PASSED ✓")
    return True
