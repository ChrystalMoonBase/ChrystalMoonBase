# ============================================================
# CMB8LF v1 — pi5_main.py
# Pi5 — Strategic AI · Navigation · CAN Bridge
# Runs on Raspberry Pi 5 (Python 3.11+)
# Requirements: pip install python-can asyncio
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================

import asyncio
import serial
import json
import time
from can_bus     import CMBCANBus
from moteus_ctrl import LegController, HeadController

# ── HARDWARE INIT ────────────────────────────────────────────
print("[PI5] CMB8LF v1 — Pi5 Strategic AI")
print("[PI5] Initialising...")

# CAN bus via Canable USB adapter
can_bus = CMBCANBus()
if not can_bus.connect():
    print("[PI5] CAN not available — check adapter")

# UART to Pico W #1 (gait coordination)
pico1_uart = serial.Serial("/dev/ttyAMA0", 115200, timeout=0.1)
# UART to Pico W #2 (safety)
pico2_uart = serial.Serial("/dev/ttyAMA2", 115200, timeout=0.1)

# Leg controllers
legs = {i: LegController(i, can_bus) for i in range(1, 9)}
head = HeadController(can_bus)

# ── STATUS ───────────────────────────────────────────────────
robot_state = {
    "mode":      "idle",      # idle/walk/work/sinter/emergency
    "legs":      {},
    "head":      {},
    "laser":     {"l1": False, "l2": 0.0},
    "battery":   {},
    "timestamp": 0.0,
}

# ── PICO W COMMUNICATION ──────────────────────────────────────

def send_to_pico1(cmd: str):
    """Send command to Pico W #1 (gait master)."""
    pico1_uart.write(f"{cmd}\n".encode())

def send_to_pico2(cmd: str):
    """Send command to Pico W #2 (safety)."""
    pico2_uart.write(f"{cmd}\n".encode())

def read_pico(uart, timeout=0.05) -> str:
    """Read response from Pico W."""
    deadline = time.time() + timeout
    buf = ""
    while time.time() < deadline:
        if uart.in_waiting:
            buf += uart.read(uart.in_waiting).decode("utf-8", "ignore")
            if "\n" in buf:
                return buf.split("\n")[0].strip()
    return ""

# ── MODI ─────────────────────────────────────────────────────

async def mode_walk(direction: float = 1.0):
    """Activate wave gait walking."""
    if robot_state["mode"] == "work":
        await mode_idle()
    robot_state["mode"] = "walk"
    send_to_pico1(f"WALK:dir={direction:.1f}")
    print(f"[PI5] Walking · direction={direction:.1f}")

async def mode_work():
    """Activate work mode — robot locked."""
    send_to_pico1("WORK")
    resp = read_pico(pico1_uart)
    if "OK" in resp:
        robot_state["mode"] = "work"
        print("[PI5] Work mode ACTIVE")
        return True
    return False

async def mode_idle():
    """Stop and go to rest."""
    send_to_pico1("STOP")
    robot_state["mode"] = "idle"
    print("[PI5] Rest")

async def mode_sinter(n_layers: int = 1, palm: int = 1):
    """Activate sinter sequence."""
    if robot_state["mode"] != "work":
        print("[PI5] Activate work mode first")
        return False
    robot_state["mode"] = "sinter"
    send_to_pico1(f"SINTER:n={n_layers},palm={palm}")
    print(f"[PI5] Sintering · {n_layers} layer(s) · palm {palm}")
    return True

async def emergency_stop():
    """Emergency stop — everything off."""
    robot_state["mode"] = "emergency"
    send_to_pico1("ESTOP:all")
    send_to_pico2("ESTOP:all")
    can_bus.estop_all()
    print("[PI5] ⚠ EMERGENCY STOP")

# ── STATUS COLLECTION ────────────────────────────────────────

async def update_status():
    """Collect status of all subsystems."""
    robot_state["timestamp"] = time.time()
    # Leg status via CAN
    for leg_id, leg in legs.items():
        robot_state["legs"][leg_id] = leg.status()
    # Head status
    robot_state["head"] = {
        "pan":  head.pan.status(),
        "tilt": head.tilt.status(),
    }

# ── COMMAND RECEIVING (from laptop or autonomous) ──────────────

def parse_laptop_command(raw: str) -> dict:
    """Parse JSON command from laptop dashboard."""
    try:
        return json.loads(raw)
    except:
        return {}

async def handle_command(cmd: dict):
    """Process incoming command."""
    action = cmd.get("action", "").upper()

    if action == "WALK":
        await mode_walk(float(cmd.get("dir", 1.0)))
    elif action == "STOP":
        await mode_idle()
    elif action == "WORK":
        await mode_work()
    elif action == "SINTER":
        await mode_sinter(
            int(cmd.get("layers", 1)),
            int(cmd.get("palm", 1)))
    elif action == "ESTOP":
        await emergency_stop()
    elif action == "LOOK":
        head.look_at(
            float(cmd.get("pan", 0)),
            float(cmd.get("tilt", 0)))
    elif action == "STATUS":
        await update_status()
        print(json.dumps(robot_state, indent=2))

# ── HOOFDLUS ─────────────────────────────────────────────────

async def main():
    print("[PI5] Starting up...")
    # Wait for CAN bus
    await asyncio.sleep(1)
    online = can_bus.scan_nodes(timeout=3.0)
    print(f"[PI5] {len(online)} CAN nodes online: {online}")

    # Head to center
    head.center()
    await asyncio.sleep(0.5)

    print("[PI5] ✓ Ready")

    # Hoofdlus
    while True:
        await update_status()
        await asyncio.sleep(0.05)  # 20 Hz status update

try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("\n[PI5] Stopped")
    asyncio.run(emergency_stop())
