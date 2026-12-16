# CMB8LF v1 — thermal.py
# Thermal management: monitoring, duty-cycle limiting, cooldown posture
# Raspberry Pi Pico W · MicroPython · Proprietary, all rights reserved
#
# Idea: ChatGPT (vacuum thermal analysis)
# Implementation: adapted to existing CMB8LF v1 architecture
#
# Works together with:
#   safety.py   — Failsafe, VoltageWatcher
#   servo.py    — Servo type-aware class
#   gait.py     — GaitController

import time
import machine

# ── DREMPELWAARDEN ────────────────────────────────────────────────────────────
TEMP_NOMINAL_C   = 35.0   # °C — normal operation
TEMP_WARM_C      = 45.0   # °C — gait slowdown active
TEMP_HOT_C       = 55.0   # °C — cooldown posture + duty-cycle cap
TEMP_CRITICAL_C  = 65.0   # °C — emergency stop all movement

# Servo duty-cycle cap per thermal zone (% of normal range)
DUTY_NOMINAL  = 1.00   # 100% — full range
DUTY_WARM     = 0.80   # 80%  — light limiting
DUTY_HOT      = 0.60   # 60%  — strong limiting
DUTY_CRITICAL = 0.00   # 0%   — everything stopped

# Gait slowdown per zone (factor on cycle time)
GAIT_SPEED_NOMINAL  = 1.00
GAIT_SPEED_WARM     = 0.70   # 30% slower
GAIT_SPEED_HOT      = 0.40   # 60% slower
GAIT_SPEED_CRITICAL = 0.00   # standstill

# Holding torque rest phase (in vacuum: servo relaxes when position is stable)
REST_PHASE_INTERVAL_MS = 2000   # a rest phase possible every 2 sec
REST_PHASE_DURATION_MS  = 200   # 200ms servo relaxed (position held by friction)

# DS18B20 1-Wire pin (Pico W GPIO)
TEMP_SENSOR_PIN = 22

# INA226 I2C address (current monitoring)
INA226_ADDR_7V4 = 0x40   # 7.4V rail (DS3240 + DS3225)
INA226_ADDR_6V0 = 0x41   # 6.0V rail (DS3218)


# ── THERMAL ZONES ──────────────────────────────────────────────────────────

class ThermalZone:
    NOMINAL  = "NOMINAL"
    WARM     = "WARM"
    HOT      = "HOT"
    CRITICAL = "CRITICAL"

    @staticmethod
    def from_temp(temp_c: float) -> str:
        if temp_c >= TEMP_CRITICAL_C: return ThermalZone.CRITICAL
        if temp_c >= TEMP_HOT_C:      return ThermalZone.HOT
        if temp_c >= TEMP_WARM_C:     return ThermalZone.WARM
        return ThermalZone.NOMINAL

    @staticmethod
    def duty_cap(zone: str) -> float:
        return {
            ThermalZone.NOMINAL:  DUTY_NOMINAL,
            ThermalZone.WARM:     DUTY_WARM,
            ThermalZone.HOT:      DUTY_HOT,
            ThermalZone.CRITICAL: DUTY_CRITICAL,
        }[zone]

    @staticmethod
    def gait_speed(zone: str) -> float:
        return {
            ThermalZone.NOMINAL:  GAIT_SPEED_NOMINAL,
            ThermalZone.WARM:     GAIT_SPEED_WARM,
            ThermalZone.HOT:      GAIT_SPEED_HOT,
            ThermalZone.CRITICAL: GAIT_SPEED_CRITICAL,
        }[zone]


# ── DS18B20 DRIVER (1-Wire) ───────────────────────────────────────────────────

class DS18B20:
    """
    Minimal 1-Wire DS18B20 driver for Pico W.
    Multiple sensors on one bus are averaged.
    """
    def __init__(self, pin_num: int = TEMP_SENSOR_PIN):
        try:
            import onewire, ds18x20
            ow  = onewire.OneWire(machine.Pin(pin_num))
            self.ds  = ds18x20.DS18X20(ow)
            self.roms = self.ds.scan()
            self._ok  = len(self.roms) > 0
            print(f"[TEMP] {len(self.roms)} DS18B20 sensor(s) found")
        except Exception as e:
            self._ok = False
            print(f"[TEMP] DS18B20 not available: {e}")

    def read(self) -> float:
        """Read average temperature of all sensors. Returns -1.0 on error."""
        if not self._ok:
            return -1.0
        try:
            self.ds.convert_temp()
            time.sleep_ms(750)   # conversietijd DS18B20
            temps = [self.ds.read_temp(r) for r in self.roms]
            return sum(temps) / len(temps)
        except Exception:
            return -1.0


# ── INA226 CURRENT MONITOR ─────────────────────────────────────────────────────

class INA226:
    """
    INA226 current and power measurement via I2C.
    Shunt: 0.1Ω (standard module value).
    """
    _REG_CONFIG      = 0x00
    _REG_SHUNT       = 0x01
    _REG_BUS         = 0x02
    _REG_POWER       = 0x03
    _REG_CURRENT     = 0x04
    _REG_CALIB       = 0x05

    def __init__(self, i2c, addr: int, shunt_ohm: float = 0.1):
        self.i2c   = i2c
        self.addr  = addr
        self.shunt = shunt_ohm
        self._ok   = False
        self._calibrate()

    def _write(self, reg, val):
        self.i2c.writeto_mem(self.addr, reg, bytes([(val >> 8) & 0xFF, val & 0xFF]))

    def _read(self, reg) -> int:
        d = self.i2c.readfrom_mem(self.addr, reg, 2)
        return (d[0] << 8) | d[1]

    def _calibrate(self):
        try:
            # 4096 samples avg, 1.1ms conversietijd
            self._write(self._REG_CONFIG, 0x4527)
            # Calibration: Cal = 0.00512 / (shunt × current_lsb)
            # current_lsb = 1mA → Cal = 0.00512 / (0.1 × 0.001) = 512
            self._write(self._REG_CALIB, 512)
            self._ok = True
        except Exception as e:
            print(f"[INA226 0x{self.addr:02X}] Init error: {e}")

    def current_a(self) -> float:
        """Current in Amperes."""
        if not self._ok: return 0.0
        try:
            raw = self._read(self._REG_CURRENT)
            if raw > 32767: raw -= 65536
            return raw * 0.001   # 1mA LSB
        except Exception:
            return 0.0

    def voltage_v(self) -> float:
        """Bus voltage in Volts."""
        if not self._ok: return 0.0
        try:
            raw = self._read(self._REG_BUS)
            return raw * 1.25e-3   # 1.25mV LSB
        except Exception:
            return 0.0

    def power_w(self) -> float:
        """Power in watts."""
        return self.current_a() * self.voltage_v()


# ── THERMAL MANAGEMENT ─────────────────────────────────────────────────────────

class ThermalManager:
    """
    Monitors temperature and servo current.
    Adjusts duty-cycle and gait speed per thermal zone.
    Activates cooldown posture and emergency stop if needed.

    Use in the main loop:
        tm = ThermalManager(i2c, temp_sensor, gait_controller, failsafe)
        tm.start()
        # In main loop:
        tm.tick()
    """

    def __init__(self, i2c, temp_sensor: DS18B20,
                 gait=None, failsafe=None,
                 legs: dict = None):
        self.temp      = temp_sensor
        self.gait      = gait
        self.failsafe  = failsafe
        self.legs      = legs or {}

        # Current monitors
        self.ina_7v4 = INA226(i2c, INA226_ADDR_7V4)
        self.ina_6v0 = INA226(i2c, INA226_ADDR_6V0)

        self._zone         = ThermalZone.NOMINAL
        self._last_temp    = 0.0
        self._check_tick   = 0
        self._rest_tick    = 0
        self._in_rest      = False
        self._cooldown_active = False
        self._running      = False

        # Log buffer (last 10 measurements)
        self._log = []

    # ── Public API ─────────────────────────────────────────────────────────

    def start(self):
        self._running = True
        print("[THERMAL] Thermal management active")
        self._check()   # immediate first measurement

    def tick(self):
        """Call in main loop — every ~20ms."""
        if not self._running:
            return

        self._check_tick += 1
        self._rest_tick  += 1

        # Temperature check every ~5 seconds (250 ticks × 20ms)
        if self._check_tick >= 250:
            self._check_tick = 0
            self._check()

        # Rest-phase check (hold position without current)
        if self._rest_tick >= (REST_PHASE_INTERVAL_MS // 20):
            self._rest_tick = 0
            if self._zone in (ThermalZone.HOT, ThermalZone.CRITICAL):
                self._rest_phase()

    def zone(self) -> str:
        return self._zone

    def duty_cap(self) -> float:
        return ThermalZone.duty_cap(self._zone)

    def gait_speed_factor(self) -> float:
        return ThermalZone.gait_speed(self._zone)

    def status(self) -> dict:
        return {
            "temp_c":       self._last_temp,
            "zone":         self._zone,
            "duty_cap":     self.duty_cap(),
            "gait_speed":   self.gait_speed_factor(),
            "current_7v4":  self.ina_7v4.current_a(),
            "current_6v0":  self.ina_6v0.current_a(),
            "power_7v4_w":  self.ina_7v4.power_w(),
            "power_6v0_w":  self.ina_6v0.power_w(),
            "cooldown":     self._cooldown_active,
        }

    def log(self):
        s = self.status()
        entry = (f"[THERMAL] {s['temp_c']:.1f}°C | zone={s['zone']} | "
                 f"duty={s['duty_cap']:.0%} | speed={s['gait_speed']:.0%} | "
                 f"7V4={s['current_7v4']:.2f}A {s['power_7v4_w']:.1f}W | "
                 f"6V0={s['current_6v0']:.2f}A {s['power_6v0_w']:.1f}W")
        print(entry)
        self._log.append(entry)
        if len(self._log) > 10:
            self._log.pop(0)

    # ── Internal methods ─────────────────────────────────────────────────────

    def _check(self):
        """Read sensors and adjust zone."""
        t = self.temp.read()
        if t < 0:
            return   # sensor error — keep current zone

        self._last_temp = t
        old_zone = self._zone
        self._zone = ThermalZone.from_temp(t)

        if self._zone != old_zone:
            self._zone_changed(old_zone, self._zone)

        if self._zone == ThermalZone.CRITICAL:
            self._emergency()
        elif self._zone == ThermalZone.HOT and not self._cooldown_active:
            self._activate_cooldown_posture()

        self.log()

    def _zone_changed(self, old: str, new: str):
        print(f"\n[THERMAL] Zone: {old} → {new} ({self._last_temp:.1f}°C)")
        if self.gait:
            self.gait.set_speed_factor(ThermalZone.gait_speed(new))
            print(f"[THERMAL] Gait speed: {ThermalZone.gait_speed(new):.0%}")

        # Deactivate cooldown when cooling down
        if new in (ThermalZone.NOMINAL, ThermalZone.WARM):
            self._cooldown_active = False

    def _activate_cooldown_posture(self):
        """
        Cooldown posture: spread legs for maximum radiative cooling.
        In vacuum this is the only active cooling path besides conduction.

        Legs spread symmetrically = maximum surface area outward.
        Robot stands still but cools down faster.
        """
        if not self.legs:
            return
        print("[THERMAL] Cooldown posture active — spreading legs")
        self._cooldown_active = True

        try:
            for name, leg in self.legs.items():
                side = 1 if 'R' in name else -1
                # Hip outward, knee slightly bent, ankle straight
                leg.set_angles(
                    rot   = side * 45,   # hip 45° outward
                    pitch = 15,          # slightly down
                    knee  = 30,          # knee slightly bent
                    ankle = 0
                )
            time.sleep_ms(500)
            # Now relax the servos — position held by friction and gravity
            for leg in self.legs.values():
                leg.relax()
            print("[THERMAL] Servos relaxed in cooldown posture")
        except Exception as e:
            print(f"[THERMAL] Cooldown posture error: {e}")

    def _rest_phase(self):
        """
        Micro-rest: briefly relax the servos while the position is stable.
        Reduces holding-torque heat by 30-60%.
        Only in HOT or CRITICAL zone.
        """
        if self._in_rest:
            return
        self._in_rest = True
        try:
            for leg in self.legs.values():
                leg.relax()
            time.sleep_ms(REST_PHASE_DURATION_MS)
            # Servos are driven automatically at the next gait step
        except Exception as e:
            print(f"[THERMAL] Rest-phase error: {e}")
        finally:
            self._in_rest = False

    def _emergency(self):
        """Critical temperature — stop everything."""
        if self.failsafe and not self.failsafe.active:
            self.failsafe.trigger(
                f"Critical temperature: {self._last_temp:.1f}°C "
                f"≥ {TEMP_CRITICAL_C}°C"
            )


# ── VACUUM TEST PROTOCOL ──────────────────────────────────────────────────────

class VacuumTestProtocol:
    """
    Structured test protocol for the vacuum chamber session.
    Logs all thermal data per phase.

    Usage:
        vtp = VacuumTestProtocol(thermal_manager)
        vtp.phase("Inpompen", duration_s=300)
        vtp.phase("Standstill 10 min", duration_s=600)
        vtp.phase("Tripod walk 1 min", duration_s=60)
        vtp.report()
    """

    def __init__(self, tm: ThermalManager):
        self.tm     = tm
        self._data  = []
        self._phase = "init"

    def phase(self, name: str, duration_s: int):
        print(f"\n[VACTEST] Phase: {name} ({duration_s}s)")
        self._phase = name
        samples = []
        interval = 10   # measurement every 10 seconds
        steps = duration_s // interval

        for i in range(steps):
            time.sleep_ms(interval * 1000)
            s = self.tm.status()
            s['phase'] = name
            s['t_s']   = i * interval
            samples.append(s)
            print(f"  t={i*interval:4d}s | "
                  f"{s['temp_c']:.1f}°C | "
                  f"zone={s['zone']} | "
                  f"P_total={s['power_7v4_w']+s['power_6v0_w']:.1f}W")

        self._data.extend(samples)

    def report(self):
        if not self._data:
            print("[VACTEST] No data")
            return

        print("\n" + "="*60)
        print("VACUUM TEST REPORT — CMB8LF v1")
        print("="*60)

        # Per-phase summary
        phases = {}
        for s in self._data:
            p = s['phase']
            if p not in phases:
                phases[p] = []
            phases[p].append(s)

        for phase, samples in phases.items():
            temps  = [s['temp_c'] for s in samples if s['temp_c'] > 0]
            powers = [s['power_7v4_w'] + s['power_6v0_w'] for s in samples]
            zones  = [s['zone'] for s in samples]

            if temps:
                print(f"\nPhase: {phase}")
                print(f"  Temp:     {min(temps):.1f}°C → {max(temps):.1f}°C "
                      f"(avg {sum(temps)/len(temps):.1f}°C)")
                print(f"  Power:    avg {sum(powers)/len(powers):.1f}W")
                print(f"  Zones:    {set(zones)}")

        peak_temp = max((s['temp_c'] for s in self._data if s['temp_c'] > 0),
                        default=0)
        print(f"\nPeak temperature: {peak_temp:.1f}°C")
        if peak_temp < TEMP_HOT_C:
            print("✅ Thermal: GOOD — below HOT threshold")
        elif peak_temp < TEMP_CRITICAL_C:
            print("⚠️  Thermal: WARM — cooldown posture was active")
        else:
            print("❌ Thermal: CRITICAL — emergency stop activated")
        print("="*60)
