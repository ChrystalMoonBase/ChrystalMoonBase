# ============================================================
# CMB8LF v1 — wave_gait_v6.py
# Wave Gait Controller — 1 leg at a time · 7 always on the ground
# Maximum stability · Spider pattern
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================

import asyncio
import time
from config_v6 import (WAVE_ORDER, WORK_POSITIONS, LIFT_HEIGHT,
                        STEP_LENGTH, STEP_TIME_MS, JOINT_LIMITS,
                        TORQUE_LIMITS)

class WaveGait:
    """
    Wave Gait controller for CMB8LF v1.
    
    Drives Pi5 via UART with motion commands.
    Pi5 translates to moteus CAN commands.
    
    Always 7 legs on the ground — 1 at a time in the air.
    Never walk while lasers are active.
    """

    def __init__(self, pi5_uart, nodes, wave_order,
                 lift_mm=35, step_mm=40):
        self.uart       = pi5_uart
        self.nodes      = nodes
        self.order      = wave_order
        self.lift_mm    = lift_mm
        self.step_mm    = step_mm
        self._running   = False
        self._in_work   = False
        self._disabled  = set()   # failed legs

    # ── INTERNAL COMMUNICATION WITH PI5 ─────────────────────────

    def _send(self, cmd: str):
        """Send command to Pi5 (which sends it to moteus)."""
        self.uart.write(f"{cmd}\n")

    def _move_joint(self, leg: int, joint: str, degrees: float,
                    torque_nm: float = None):
        """Send one joint to an angle."""
        if torque_nm is None:
            torque_nm = TORQUE_LIMITS.get(joint, 1.0)
        # Check limits
        lo, hi = JOINT_LIMITS.get(joint, (-90, 90))
        degrees = max(lo, min(hi, degrees))
        node_id = leg * 10 + ["coxa","femur","tibia"].index(joint) + 1
        self._send(f"MOTEUS:node={node_id},pos={degrees:.1f},tor={torque_nm:.2f}")

    def _lock_joint(self, leg: int, joint: str):
        """Lock joint (bistable magnet pulse)."""
        node_id = leg * 10 + ["coxa","femur","tibia"].index(joint) + 1
        self._send(f"LOCK:node={node_id}")

    def _relax_joint(self, leg: int, joint: str):
        """Relax joint after locking (servo unpowered)."""
        node_id = leg * 10 + ["coxa","femur","tibia"].index(joint) + 1
        self._send(f"RELAX:node={node_id}")

    # ── BASISPOSITIES ────────────────────────────────────────

    async def stand(self):
        """
        Stable standing position.
        All legs in standard spider posture.
        """
        print("[GAIT] Stand...")
        for leg, pos in WORK_POSITIONS.items():
            leg_nr = int(leg.replace("leg", ""))
            if leg_nr not in self._disabled:
                self._move_joint(leg_nr, "coxa",  pos["coxa"])
                self._move_joint(leg_nr, "femur", pos["femur"])
                self._move_joint(leg_nr, "tibia", pos["tibia"])
        await asyncio.sleep_ms(500)
        print("[GAIT] Stand OK")

    async def work_stance(self) -> bool:
        """
        Work mode: all joints locked.
        Robot stands like a tripod — maximum stability.
        Servos can relax after locking.
        """
        print("[GAIT] Activating work mode...")
        await self.stand()
        await asyncio.sleep_ms(300)

        # Lock all joints
        for leg in range(1, 9):
            if leg not in self._disabled:
                for joint in ["coxa", "femur", "tibia"]:
                    self._lock_joint(leg, joint)

        await asyncio.sleep_ms(200)

        # Relax servos — magnet holds position
        for leg in range(1, 9):
            if leg not in self._disabled:
                for joint in ["coxa", "femur", "tibia"]:
                    self._relax_joint(leg, joint)

        self._in_work = True
        print("[GAIT] Work mode ACTIVE — robot locked")
        return True

    async def leave_work_stance(self):
        """Leave work mode — legs active again."""
        # Activate servos before we unlock the magnet
        for leg in range(1, 9):
            if leg not in self._disabled:
                for joint in ["coxa", "femur", "tibia"]:
                    pos = WORK_POSITIONS[f"leg{leg}"]
                    self._move_joint(leg, joint, pos[joint])
        await asyncio.sleep_ms(200)
        self._send("UNLOCK:all")
        self._in_work = False
        print("[GAIT] Leaving work mode")

    # ── WAVE GAIT ────────────────────────────────────────────

    async def walk(self, direction: float = 1.0):
        """
        Walk with wave gait.
        direction: 1.0=forward, -1.0=backward, 0.5=half speed
        
        Order: WAVE_ORDER — always 7 on the ground, 1 in the air.
        Never active in work mode or with lasers on.
        """
        if self._in_work:
            print("[GAIT] ERROR: work mode active — leave it first")
            return

        self._running = True
        print(f"[GAIT] Wave gait start · direction={direction:.1f}")

        while self._running:
            for leg in self.order:
                if not self._running:
                    break
                if leg in self._disabled:
                    continue

                # 1. Lift leg
                await self._lift_leg(leg)

                # 2. Move forward
                await self._swing_leg(leg, direction)

                # 3. Plant leg down
                await self._plant_leg(leg)

                # 4. Wait (also sets the ground phase)
                await asyncio.sleep_ms(STEP_TIME_MS)

    async def _lift_leg(self, leg: int):
        """Lift one leg."""
        pos = WORK_POSITIONS[f"leg{leg}"]
        # Femur up for lift
        lift_angle = pos["femur"] - 35  # 35° up
        self._move_joint(leg, "femur", lift_angle, 1.5)
        await asyncio.sleep_ms(80)

    async def _swing_leg(self, leg: int, direction: float):
        """Swing leg forward."""
        pos = WORK_POSITIONS[f"leg{leg}"]
        swing = self.step_mm * direction * 0.3  # mm to degrees (approximation)
        new_coxa = pos["coxa"] + swing
        self._move_joint(leg, "coxa", new_coxa, 2.0)
        await asyncio.sleep_ms(100)

    async def _plant_leg(self, leg: int):
        """Plant leg down on the ground."""
        pos = WORK_POSITIONS[f"leg{leg}"]
        self._move_joint(leg, "femur", pos["femur"], 2.5)
        self._move_joint(leg, "tibia", pos["tibia"], 1.5)
        await asyncio.sleep_ms(80)

    # ── STOPPING ──────────────────────────────────────────────

    async def stop(self):
        """Stop gait after the current step."""
        self._running = False
        await asyncio.sleep_ms(STEP_TIME_MS)
        await self.stand()
        print("[GAIT] Stopped")

    def emergency_stop_sync(self):
        """Immediate emergency stop — no await needed."""
        self._running = False
        self._send("ESTOP:all")
        print("[GAIT] EMERGENCY STOP")

    # ── DEGRADED MODE ────────────────────────────────────────

    def disable_leg(self, leg: int):
        """Disable leg (damaged or removed)."""
        self._disabled.add(leg)
        active = 8 - len(self._disabled)
        print(f"[GAIT] Leg {leg} disabled · {active}/8 active")
        if active < 5:
            print("[GAIT] WARNING: fewer than 5 legs — standing still only")

    def enable_leg(self, leg: int):
        """Enable leg (new leg coupled)."""
        self._disabled.discard(leg)
        print(f"[GAIT] Leg {leg} enabled")
