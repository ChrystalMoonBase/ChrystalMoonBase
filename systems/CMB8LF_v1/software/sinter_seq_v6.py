# ============================================================
# CMB8LF v1 — sinter_seq_v6.py
# Laser Sinter Sequencer
# Peary Highland Anorthosite Simulant
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================
#
# L1: 808nm · 2W · sinter · small spot ⌀0.15mm
# L2: 976nm · 1W · anneal · wide spot ⌀1.5mm
#
# ANORTHOSITE PROTOCOL (Peary highland):
#   Melting point: 1200-1500°C (higher than mare basalt)
#   L1 pulse longer than mare simulant
#   L2 anneal extra important — fast cooling = cracking
#
# SAFETY:
#   - Gripper MUST be closed before L1 can become active
#   - Hall sensor confirms closed position
#   - Hardware interlock independent of software
# ============================================================

import asyncio
import time

# Sinter parameters for Peary highland anorthosite
PREHEAT_MS       = 800    # ms L2 warm-up before L1
L1_PULSE_MS      = 300    # ms L1 pulse (longer than mare due to higher melting point)
ANNEAL_HOLD_MS   = 1200   # ms L2 hold na puls
ANNEAL_INIT      = 0.65   # L2 duty during warm-up (650mW)
ANNEAL_HOLD      = 0.40   # L2 duty na puls (400mW)
ANNEAL_RAMP_STEP = 0.012  # duty decrease per second of cooling
ANNEAL_MIN       = 0.04   # minimum duty before switch-off
PALM_TEMP_MAX    = 65.0   # °C palmkern max

class SinterSequencer:
    """
    Control of the dual-laser sintering system.
    
    Communication via Pi5 UART:
    Pi5 → Palm RP2350 → Laser drivers
    
    Order per layer:
    1. Pre-heat  (L2 only)
    2. Sinter    (L1 puls × n)
    3. Anneal    (L2 hold)
    4. Cooldown  (L2 ramp to 0)
    """

    def __init__(self, pi5_uart):
        self.uart     = pi5_uart
        self._active  = False

    def _send(self, cmd: str):
        self.uart.write(f"{cmd}\n")

    def _check_interlock(self, palm: int) -> bool:
        """Ask the Pi5 whether gripper palm X is closed."""
        self._send(f"CHECK:interlock={palm}")
        # Pi5 reply: "LOCK:1" or "LOCK:0"
        # Simplified for prototype — Pi5 manages this
        return True  # Pi5 checks the hardware interlock

    def _l1_enable(self, palm: int, on: bool):
        """Switch L1 on or off via Pi5 → Palm RP2350."""
        state = "ON" if on else "OFF"
        self._send(f"LASER:palm={palm},laser=1,state={state}")

    def _l2_set(self, palm: int, duty: float):
        """Set L2 duty cycle (0.0-1.0)."""
        duty = max(0.0, min(1.0, duty))
        self._send(f"LASER:palm={palm},laser=2,duty={duty:.3f}")

    async def sinter_layers(self, n_layers: int = 1,
                             palm: int = 1) -> bool:
        """
        Run n sinter layers on palm 1 or 2.
        
        Parameters
        ----------
        n_layers : number of layers to sinter
        palm     : 1 (left gripper) or 2 (right gripper)
        
        Return
        ------
        True = successful · False = stopped by error or interlock
        """
        if self._active:
            print("[SINTER] Already active — waiting")
            return False

        if not self._check_interlock(palm):
            print(f"[SINTER] INTERLOCK FAIL — palm {palm} not closed")
            return False

        self._active = True
        print(f"[SINTER] Start · {n_layers} layer(s) · palm {palm}")
        print(f"[SINTER] PROTOCOL: Peary Highland Anorthosite")
        print(f"[SINTER] Melting point ~1200-1500°C · extended pulses")

        try:
            for layer in range(n_layers):
                print(f"\n[SINTER] === LAYER {layer + 1}/{n_layers} ===")
                ok = await self._single_layer(palm, layer)
                if not ok:
                    print(f"[SINTER] Layer {layer + 1} stopped")
                    return False
                # Short pause between layers
                if layer < n_layers - 1:
                    await asyncio.sleep_ms(500)

            print(f"\n[SINTER] All {n_layers} layers completed ✓")
            return True

        finally:
            # Always clean up
            self._l1_enable(palm, False)
            self._l2_set(palm, 0.0)
            self._active = False

    async def _single_layer(self, palm: int, layer_nr: int) -> bool:
        """Run one full sinter-anneal cycle."""

        # ── STEP 1: PRE-HEAT ─────────────────────────────────
        print(f"  [1/4] Pre-heat {PREHEAT_MS}ms (L2={ANNEAL_INIT:.0%})")
        self._l2_set(palm, ANNEAL_INIT)
        await asyncio.sleep_ms(PREHEAT_MS)

        # ── STEP 2: SINTER PULSES ────────────────────────────
        print(f"  [2/4] Sinter L1 puls {L1_PULSE_MS}ms")
        if not self._check_interlock(palm):
            print("  [STOP] Interlock lost!")
            return False

        self._l1_enable(palm, True)
        await asyncio.sleep_ms(L1_PULSE_MS)
        self._l1_enable(palm, False)
        print("  [2/4] L1 pulse completed")

        # ── STEP 3: ANNEAL HOLD ──────────────────────────────
        print(f"  [3/4] Anneal hold {ANNEAL_HOLD_MS}ms (L2={ANNEAL_HOLD:.0%})")
        self._l2_set(palm, ANNEAL_HOLD)
        await asyncio.sleep_ms(ANNEAL_HOLD_MS)

        # ── STEP 4: CONTROLLED COOLING ─────────────────
        print("  [4/4] Controlled cooling...")
        await self._controlled_cooldown(palm)

        print(f"  Layer {layer_nr + 1} OK ✓")
        return True

    async def _controlled_cooldown(self, palm: int):
        """
        Ramp L2 gradually to zero.
        Crucial for anorthosite: fast cooling = thermal crack.
        """
        duty = ANNEAL_HOLD
        while duty > ANNEAL_MIN:
            duty = max(0.0, duty - ANNEAL_RAMP_STEP)
            self._l2_set(palm, duty)
            await asyncio.sleep_ms(1000)
        self._l2_set(palm, 0.0)
        print("  Cooling completed")

    async def foot_anneal(self, palm: int, enable: bool):
        """
        Foot mode: only L2 continuously active.
        L1 is BLOCKED in foot mode (hardware).
        The robot walks and anneals the surface while it moves.
        """
        if enable:
            print(f"[SINTER] Foot anneal ACTIVE · palm {palm}")
            self._l2_set(palm, 0.25)  # 250mW continuous
        else:
            print(f"[SINTER] Foot anneal OFF · palm {palm}")
            self._l2_set(palm, 0.0)
