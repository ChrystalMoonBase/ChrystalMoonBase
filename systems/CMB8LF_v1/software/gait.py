# CMB8LF v1 — gait.py
# Gait controller with thermally aware speed control
# MicroPython · Proprietary, all rights reserved

import time
from config import TRIPOD_A, TRIPOD_B, GAIT_CYCLE_MS, GAIT_STEP_HEIGHT, GAIT_STEP_LENGTH

class GaitController:
    """
    Gait controller for CMB8LF v1.
    Supports tripod, wave, and degraded mode (leg failed).
    Thermally aware via speed_factor from ThermalManager.
    """

    GAITS = ['tripod', 'wave', 'slow', 'stop']

    def __init__(self, legs: dict):
        self.legs          = legs
        self._speed_factor = 1.0   # 1.0 = normal, 0.0 = standstill
        self._gait         = 'tripod'
        self._running      = False
        self._disabled_legs = set()   # for degraded mode (leg failed)
        self.movement_manager = None  # optional: MovementManager from safety.py

    # ── Public API ─────────────────────────────────────────────────────────

    def set_speed_factor(self, factor: float):
        """
        Called by ThermalManager on zone change.
        0.0 = standstill, 1.0 = fully normal.
        """
        self._speed_factor = max(0.0, min(1.0, factor))
        if self._speed_factor == 0.0:
            print("[GAIT] Standstill — thermal emergency measure")
        else:
            print(f"[GAIT] Speed: {self._speed_factor:.0%}")

    def disable_leg(self, leg_name: str):
        """Switch to degraded mode on leg failure."""
        self._disabled_legs.add(leg_name)
        count = len(self.legs) - len(self._disabled_legs)
        print(f"[GAIT] Degraded mode: {count} legs active "
              f"(failed: {self._disabled_legs})")

    def enable_leg(self, leg_name: str):
        self._disabled_legs.discard(leg_name)

    def stand(self):
        """Stable standing position."""
        for name, leg in self.legs.items():
            if name not in self._disabled_legs:
                leg.center()
        time.sleep_ms(300)

    def relax_all(self):
        """Relax all servos — holding torque zero."""
        for leg in self.legs.values():
            leg.relax()

    # ── Gait step ────────────────────────────────────────────────────────────

    def _cycle_ms(self) -> int:
        """Gait cycle time corrected for thermal speed."""
        if self._speed_factor <= 0:
            return 0
        return int(GAIT_CYCLE_MS / self._speed_factor)

    def _active_legs(self, group: list) -> list:
        """Filter failed legs out of a group."""
        return [l for l in group if l not in self._disabled_legs]

    def _step_group(self, group: list, direction: float = 1.0):
        """
        Lift a group of legs, move them forward, plant them down.
        direction: 1.0 = forward, -1.0 = backward.
        """
        active = self._active_legs(group)
        if not active:
            return

        half = self._cycle_ms() // 2

        # Lift
        for name in active:
            leg = self.legs[name]
            x, z = leg.target
            leg.move_to(x + direction * GAIT_STEP_LENGTH * 0.5,
                        z + GAIT_STEP_HEIGHT)
        time.sleep_ms(half // 2)

        # Place down
        for name in active:
            leg = self.legs[name]
            x, z = leg.target
            leg.move_to(x, z - GAIT_STEP_HEIGHT)
        time.sleep_ms(half // 2)

    # ── Loopstijlen ──────────────────────────────────────────────────────────

    def tripod_step(self, direction: float = 1.0):
        """
        Tripod gait: 2 groups of 4 legs alternate.
        Fastest stable gait, used at normal temperature.
        """
        if self._speed_factor <= 0:
            return

        self._step_group(TRIPOD_A, direction)
        self._step_group(TRIPOD_B, direction)

    def wave_step(self, direction: float = 1.0):
        """
        Wave gait: one leg at a time.
        Slower, more stable, less thermal peak consumption.
        Used in WARM zone.
        """
        if self._speed_factor <= 0:
            return

        all_legs = TRIPOD_A + TRIPOD_B
        for name in all_legs:
            if name not in self._disabled_legs:
                self._step_group([name], direction)

    def thermal_step(self, direction: float = 1.0):
        """
        Thermally aware gait selection based on speed_factor.
        Called by main loop — automatically selects the right style.
        """
        if self._speed_factor >= 0.7:
            self.tripod_step(direction)
        elif self._speed_factor >= 0.3:
            self.wave_step(direction)
        else:
            # Almost standing still — only small correction movements
            time.sleep_ms(self._cycle_ms())

    # ── Special postures ─────────────────────────────────────────────────────

    def sinter_pose(self):
        """Left arm (AR) down for sinter-laser operation."""
        if 'AR' in self.legs and 'AR' not in self._disabled_legs:
            self.legs['AR'].set_angles(rot=0, pitch=60, knee=80, ankle=0)

    def blade_pose(self):
        """Both front arms down for pushing regolith."""
        for arm in ['AR', 'AL']:
            if arm in self.legs and arm not in self._disabled_legs:
                self.legs[arm].set_angles(rot=0, pitch=45, knee=60, ankle=0)

    def demo_sequence(self, thermal_manager=None):
        """
        Demo sequence: stand → tripod → wave → sinter → blade → stand.
        Checks thermal zone before every step.
        """
        print("[DEMO] Start demo sequence")

        self.stand(); time.sleep_ms(1000)

        if thermal_manager and thermal_manager.zone() == 'CRITICAL':
            print("[DEMO] Aborted — critical temperature")
            return

        print("[DEMO] Tripod 3 steps")
        for _ in range(3):
            self.tripod_step()

        if thermal_manager and thermal_manager.gait_speed_factor() < 0.3:
            print("[DEMO] Skipped — thermally limited")
        else:
            print("[DEMO] Wave 2 cycles")
            for _ in range(2):
                self.wave_step()

        print("[DEMO] Sinter pose")
        self.sinter_pose(); time.sleep_ms(1500)

        print("[DEMO] Blade pose")
        self.blade_pose(); time.sleep_ms(1500)

        print("[DEMO] Back to stance")
        self.stand()
        print("[DEMO] Done")
