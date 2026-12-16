# ============================================================
# CMB8LF v1 — config_v6.py
# Central configuration for brushless CAN architecture
# Proprietary · All rights reserved · Chrystal Moon Base · 2026
# ============================================================

# ── GPIO PINS (Pico W #1 — CAN Master) ──────────────────────
LED_PIN       = 25
PI5_UART_TX   = 0    # GPIO 0 → Pi5 RX
PI5_UART_RX   = 1    # GPIO 1 → Pi5 TX
ESTOP_IN      = 14   # From Pico W #2 (safety pico) via GPIO

# ── MOTEUS NODE IDs ───────────────────────────────────────────
# Scheme: XY — X=leg(1-8)/head(9), Y=segment(1=coxa,2=femur,3=tibia,4=palm)
NODE_IDS = {
    # Leg 1 — Gripper Left
    "leg1_coxa":  11, "leg1_femur": 12, "leg1_tibia": 13, "leg1_palm": 14,
    # Leg 2 — Gripper Right
    "leg2_coxa":  21, "leg2_femur": 22, "leg2_tibia": 23, "leg2_palm": 24,
    # Legs 3-8 — Standard
    "leg3_coxa":  31, "leg3_femur": 32, "leg3_tibia": 33,
    "leg4_coxa":  41, "leg4_femur": 42, "leg4_tibia": 43,
    "leg5_coxa":  51, "leg5_femur": 52, "leg5_tibia": 53,
    "leg6_coxa":  61, "leg6_femur": 62, "leg6_tibia": 63,
    "leg7_coxa":  71, "leg7_femur": 72, "leg7_tibia": 73,
    "leg8_coxa":  81, "leg8_femur": 82, "leg8_tibia": 83,
    # Head
    "head_pan":    91, "head_tilt":   92,
}

# ── WAVE GAIT ORDER ────────────────────────────────────────
# Spider pattern: outside → inside, diagonally alternating
# Maximum stability on uneven terrain
WAVE_ORDER = [1, 5, 3, 7, 2, 6, 4, 8]
# Leg 1+2 = grippers (front)
# Leg 3+4 = front-middle
# Leg 5+6 = rear-middle
# Leg 7+8 = rear

# ── GAIT PARAMETERS ───────────────────────────────────────────
LIFT_HEIGHT     = 35    # mm — ophefhoogte
STEP_LENGTH     = 40    # mm — staplengte
STEP_TIME_MS    = 380   # ms per step (wave gait)
GAIT_SPEED      = 1.0   # 0.0-1.0 schaalfactor

# ── WORK-MODE POSITIONS (degrees from zero point) ──────────────────
# Spider stance: spread wide, low centre of gravity
WORK_POSITIONS = {
    "leg1": {"coxa": +35, "femur": -25, "tibia": +60},  # gripper front-left
    "leg2": {"coxa": -35, "femur": -25, "tibia": +60},  # gripper front-right
    "leg3": {"coxa": +55, "femur": +15, "tibia": +65},
    "leg4": {"coxa": -55, "femur": +15, "tibia": +65},
    "leg5": {"coxa": +55, "femur": +15, "tibia": +65},
    "leg6": {"coxa": -55, "femur": +15, "tibia": +65},
    "leg7": {"coxa": +35, "femur": +15, "tibia": +65},
    "leg8": {"coxa": -35, "femur": +15, "tibia": +65},
}

# ── MOTEUS LIMITS (degrees) ───────────────────────────────────
JOINT_LIMITS = {
    "coxa":  (-75, +75),   # hip rotation
    "femur": (-50, +70),   # knee/lift angle
    "tibia": (-15, +95),   # ankle
    "pan":   (-95, +95),   # head left-right
    "tilt":  (-45, +90),   # head up-down
}

# ── MOTOR TORQUE LIMITS (Nm) ───────────────────────────────
TORQUE_LIMITS = {
    "coxa":  3.0,   # GM5208-150T max cont. 3.5Nm
    "femur": 1.8,   # GM4108H-120T max cont. 2.0Nm
    "tibia": 0.7,   # GM3506-2 max cont. 0.8Nm
    "pan":   1.8,   # GM4108H
    "tilt":  0.7,   # GM3506-2
}

# ── THERMAL LIMITS ───────────────────────────────────────
TEMP_WARN_C   = 55    # warning
TEMP_CUTOFF_C = 70    # emergency stop
PALM_TEMP_MAX = 65    # laserpalm max

# ── VOLTAGE LIMITS ─────────────────────────────────────────
SEGMENT_VOLT_MIN  = 18.0   # 6S empty cell (3.0V/cell)
SEGMENT_VOLT_WARN = 20.0   # 6S warning (3.33V/cell)
SEGMENT_VOLT_FULL = 25.2   # 6S full (4.2V/cell)
BODY_VOLT_MIN     = 12.0   # 4S empty
BODY_VOLT_FULL    = 16.8   # 4S vol

# ── WIFI ─────────────────────────────────────────────────────
WIFI_SSID     = "CMB8LF-v1"
WIFI_PASSWORD = "moonbase2026"
AP_MODE       = True
WEB_PORT      = 80
