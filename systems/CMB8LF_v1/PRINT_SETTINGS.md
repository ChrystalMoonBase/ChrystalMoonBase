# CMB8LF Prototype — Print Settings v6
## PEEK-CF · CreatBot PEEK-300 (primary) · Voron 2.4 / Intamsys FUNMAT HT (DIY alternatives)
**CC BY-NC 4.0 · Chrystal Moon Base · 2026**

> **Primary printer: CreatBot PEEK-300.** The settings below are starting points. Calibration values must be **re-validated on the CreatBot PEEK-300** before relied upon — earlier QIDI/Voron-specific calibration has been removed. DIY contributors using a Voron 2.4 or Intamsys FUNMAT HT should re-tune for their own machine.

---

## ⚠ SAFETY FIRST

PEEK fumes are harmful with long-term exposure.
- Ensure good ventilation (extraction or outdoors)
- Do not leave the room unattended during a PEEK print
- Nozzle 400°C+ = fire hazard — keep fire extinguishers at hand

---

## Printer Requirements

| Parameter | Minimum | Recommended |
|---|---|---|
| Hotend temperature | 380°C | 400-420°C |
| Bed temperature | 100°C | 110°C |
| Chamber temperature | 45°C | 80-100°C |
| Hotend type | All-metal | Phaetus Rapido HF 2 UHF |
| Nozzle | Hardened steel 0.4mm | Hardened steel 0.4mm |
| Firmware | Klipper recommended | Klipper + Rapido macros |

---

## Material

**Primary: PEEK-CF (carbon-fibre filled)**
- Brand: Kimya PEEK-CF or 3DXTech CarbonX PEEK+CF
- TML: < 0.1% (vacuum certified)
- Diameter: 1.75mm
- Store in a drying cabinet (< 20% RH) after opening

**Alternative for non-critical parts:**
- PA12-CF for hinged parts
- Natural PEEK for first test prints (cheaper)

---

## Slicer Settings

| Parameter | Structural (bones) | Detail (couplings) |
|---|---|---|
| Layer height | 0.20mm | 0.15mm |
| Infill % | 40% | 60% |
| Infill type | Gyroid | Gyroid |
| Walls | 4 | 5 |
| Top/bottom layers | 5 | 6 |
| Print speed | 35mm/s | 25mm/s |
| Fan | OFF | OFF |
| Pressure advance | ~0.030 | ~0.025 |

---

## Print Order (per segment, recommended)

1. Natural PEEK test print (dimension check)
2. Size correction: PEEK shrinks ~1.2% — scale ×1.012 in CAD
3. PEEK-CF production print
4. Cool for at least 2 hours inside the closed printer
5. Remove ONLY when part is < 40°C
6. 48 h stabilization before vacuum test

---

## Adhesion

- PEI build plate + Magigoo PC
- Bed 110°C before placing the part
- First layer 0.25mm (slightly thicker for adhesion)
- Edge: 5mm brim for large flat parts

---

## Troubleshooting

| Problem | Cause | Solution |
|---|---|---|
| Poor adhesion | Bed too cold / dirty | 110°C + Magigoo PC |
| Layer separation | Chamber too cold | At least 55°C chamber |
| Nozzle clogged | PEEK carbonised | 450°C purge + cold pull |
| Cracks after print | Cooled too fast | Cool slower in the printer |
| Stringing | Temperature too high / retraction | Lower by 5°C or increase retraction |
