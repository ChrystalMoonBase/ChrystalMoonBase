# CMB8LF Prototype — Dimensions Overview v2
## All dimensions calculated from the inside out
**CC BY-NC 4.0 · Chrystal Moon Base · 2026**

---

## Dimension Cascade Principle

```
ELECTRONICS (datasheets)
    ↓ + 2mm clearance
BONE INNER SIZE
    ↓ + 3mm PEEK-CF wall
BONE OUTER SIZE
    ↓ + 10mm aerogel (like muscle around the bone — stays on when swapped)
AEROGEL OUTER SIDE
    ↓ + 3mm shield wall
SHIELD OUTER SIZE (with grip recesses)
    ↓ gripper grabs here
GRIPPER SPAN
```

---

## Segment Dimensions

| Segment | Bone Inner | Bone Outer | Aerogel | Shield Outer | Length |
|---|---|---|---|---|---|
| **Coxa** | 54 × 72mm | 60 × 78mm | 10mm | **86 × 104mm** | 85mm |
| **Femur** | 52 × 70mm | 58 × 76mm | 10mm | **84 × 102mm** | 145mm |
| **Tibia** | 50 × 68mm | 56 × 74mm | 10mm | **82 × 100mm** | 105mm |

---

## Electronics Inner Size Determination

### Coxa (hip) — GM5208-150T motor
```
GM5208 motor:      ⌀50.0 × 20.0mm
moteus r4.11:       46 × 46 × 14mm
6× 16340 battery: 32 × 48 × 34mm (2×3 block)
6S BMS mini:       50 × 30 × 5mm
RP2350:            25 × 25 × 5mm
─────────────────────────────────
Minimum needed:    52 × 70mm
+ 2mm clearance:     54 × 72mm ✓
```

### Femur (upper leg) — GM4108H-120T motor
```
GM4108H motor:     ⌀40.8 × 26.0mm
moteus r4.11:       46 × 46 × 14mm  ← dominant
6× 16340 battery: 32 × 48 × 34mm
─────────────────────────────────
Minimum needed:    50 × 68mm
+ 2mm clearance:     52 × 70mm ✓
```

### Tibia (lower leg) — GM3506-2 motor
```
GM3506 motor:      ⌀35.0 × 20.0mm
moteus r4.11:       46 × 46 × 14mm  ← dominant
6× 16340 battery: 32 × 48 × 34mm
─────────────────────────────────
Minimum needed:    48 × 65mm
+ 2mm clearance:     50 × 68mm ✓
```

---

## Aerogel Thickness Calculation

```
Peary rim outside temperature:    -50°C (worst case)
Electronics target temperature:    +25°C nominal
Temperature difference ΔT:         75°C nominal · 90°C worst case

Aerogel λ:                       0.015 W/m·K
Internal motor heat output:         ~5W per segment
Segment surface area:              ~0.04 m²
Internal heat flux:                125 W/m²

Required thickness:
d = λ × ΔT / flux = 0.015 × 90 / 125 = 0.011m = 11mm

Chosen: 10mm (prototype) · 15mm (flight version)
```

---

## Grip Recess Geometry

```
Goal: gripper grabs shield · quarter turn · shield comes off
Aerogel stays AROUND the bone · shield comes straight off

4 recesses · 90° spacing
Shape: trapezoid (self-centering — finger slides into position)

Dimensions:
  Depth:         8mm   (finger grips securely)
  Width outside: 16mm  (finger 12mm + 2mm clearance)
  Width inside: 12mm  (trapezoid narrows → centering)
  Height:        20mm  (along bone)
  Position:      35% from each end

Bayonet lock:
  4 cams on shield (45° spacing)
  4 L-slots on shield (quarter-turn lock)
  No tools · no glue · gripper does it
```

---

## Gripper Span

```
Largest object to grab: coxa shield = 86 × 104mm
Required span for box grip: 104 + 2 × 3mm clearance = 110mm

Finger length:    55mm
Finger width:   12mm
Palm width:     70mm
Palm depth:      55mm

Box grip (4 fingers close):   110mm span
Tweezer grip (2 fingers):       60mm span
Foot mode (4 open):              spread wide
```

---

## Laser Palm

```
Palm core (AL6061):    70 × 55 × 42mm
Laser bore L1:       ⌀5.7mm · 808nm sinter
Laser bore L2:       ⌀5.7mm · 976nm anneal
Centre-to-centre:     5.0mm
Working distance:     1–3mm
MLX90614 pocket:       ⌀4.8mm · between lasers
```

---

## Body

```
Length:          400mm
Width middle:    300mm (widest · at legs 3-6)
Width front:     200mm (at head)
Width rear:      180mm
Height:          85mm
Shape:           Spider · octagonal elliptical
```

---

## Head

```
Width:    90mm
Depth:    70mm
Height:   60mm
Position: BETWEEN leg 1 and leg 2 (not on top)
Pan:       ±90°
Tilt:      -45° to +90°
```

*DIMENSIONS_v2.md · calculated from datasheets · CC BY-NC 4.0 · 2026*
