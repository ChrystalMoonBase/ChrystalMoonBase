# CMB8LF Prototype — Chrystal Moon Base 8 Legged Freaks (head-less)
## Scale 1:3.5 · Vacuum-Rated · Brushless · CAN Bus · Full Revision v6

**Status:** Active development — build one leg at a time
**Author:** Berechja Kerkdijk
**Licence:** Designs and docs: CC BY-NC 4.0 · Software: Proprietary (separate private repo)

> **The prototype is the door.** Without a working robot, no door opens.
> Build it one leg per month. Two years if needed. But build it.

> **Head-less (decision 6 Dec 2026).** The CMB8LF Prototype has **no head**. All sensing and cameras
> are integrated into the body (work-sensing between the front legs, a 360° sensor ring and
> override cameras). The earlier detachable-head variant is archived in `archive-head-variant/`.
> The headless sensing layer is in the files named `*_HL_*` (HL = head-less); they replace the
> head module. Everything else (legs, laser palms, brain, power) is the same design.

---

## What This Robot Does

- Walks on 8 legs using wave gait (7 always grounded — maximum stability)
- Sinters real glass powder / regolith simulant using dual lasers (808nm + 976nm); in the full-size CMB8LF the two lasers are a sinter laser and a slow-cooling anneal laser (one per palm)
- Grips objects in 3 modes: box grip · pincer · foot pad (the full-size CMB8LF uses a four-finger hand, N/E/S/W; to be reflected in the prototype gripper later)
- Operates in vacuum (MoS₂ dry film · ceramic bearings · no lubricants)
- Swaps its own legs with help from a second robot
- Communicates via laser (FSO) externally · CAN bus internally
- Runs 3-layer AI: Jetson Orin Nano strategic · Pico W coordination · RP2350 reflexes

---

## Specifications

| Parameter | Value |
|---|---|
| Scale | 1:3.5 |
| Legs | 8 (octopod) |
| Gripper legs | 2 (leg 1 + leg 2, front) |
| Joints | 24 (leg joints; no head joints) |
| Motors | 24× BLDC brushless (was 26 with the head pan/tilt; check against BOM) |
| Motor controllers | 24× mjbots moteus r4.11 (was 26 with head) |
| System voltage | 22.2V (6S Li-Ion) |
| Battery nodes | 25 (distributed — one per segment) |
| Body battery | 4S 5000mAh LiPo |
| CAN bus speed | 1 Mbit/s |
| Gait | Wave gait (1 leg at a time) |
| Material structure | PEEK-CF |
| Bearing type | Si₃N₄ ceramic (vacuum-proof) |
| Lubrication | MoS₂ dry film only |
| Printer required | CreatBot PEEK-300 (primary) · Voron 2.4 + Rapido UHF or Intamsys FUNMAT HT (DIY alternatives) |
| Total cost estimate | ≈ €6,700, ≈ €8,000 incl. 20 % margin, excl. printer (price level 6 Dec 2026, see `CMB8LF_v1_BUDGET.md`) |
| Build time | 10–14 months (one leg/month) |

---

## Build Order (one leg per month)

```
Month 1     Tools + printer + compute hardware
Month 2     Leg 3 (first standard leg — learn the system)
Month 3     Leg 1 (first gripper leg — laser palm)
Month 4     Leg 4
Month 5     Leg 2 (second gripper leg)
Month 6     Leg 5
Month 7     Leg 6
Month 8     Leg 7
Month 9     Leg 8
Month 10    Body-integrated sensor layer (cameras, LiDAR, IMU, thermal)
Month 11    Body + 8 leg coupling interfaces
Month 12+   Calibration · wave gait tuning · laser test · demo
```

---

## File Structure

```
CMB8LF_v1/
├── README.md               ← You are here
├── BOM_v6.md               ← Complete bill of materials
├── PRINT_SETTINGS.md       ← PEEK-CF print settings
├── VACUUM_PREP.md          ← Vacuum chamber preparation guide
├── SUPPLIER_MAILS_v6.md    ← Supplier contact templates
│
├── software/
│   ├── README.md
│   ├── sensors_headless.py ← body-integrated sensor manager + override feed
│   ├── config_headless.py  ← pin map / sensor addresses (head-less)
│   ├── main_v6.py          ← Pico W #1 — CAN master (start here)
│   ├── safety_pico.py      ← Pico W #2 — safety + web
│   ├── config_v6.py        ← All parameters and node IDs
│   ├── wave_gait_v6.py     ← Wave gait controller
│   ├── sinter_seq_v6.py    ← Laser sinter sequencer
│   ├── can_bus.py          ← CAN bus communication layer
│   ├── moteus_ctrl.py      ← moteus r4.11 controller interface
│   ├── rp2350_segment.py   ← Per-segment mini AI (runs on RP2350)
│   ├── laser_palm_v6.py    ← Laser palm driver (runs on palm RP2350)
│   ├── jetson_main.py      ← Jetson Orin Nano — strategic AI + navigation
│   └── web_v6.py           ← Web dashboard (runs on Pico W #2)
│
├── cad/
│   ├── CMB8LF_v1_vacuum_config.scad      ← Central dimensions (include first)
│   ├── CMB8LF_v1_leg_standard.scad       ← Standard leg (×6)
│   ├── CMB8LF_v1_leg_gripper.scad        ← Gripper leg (×2)
│   ├── CMB8LF_v1_palm_laser.scad         ← Laser palm assembly
│   ├── CMB8LF_v1_coupling_interface.scad ← Bistable magnetic coupling
│   ├── CMB8LF_v1_HL_sensor_mounts.scad   ← Body-integrated sensors (replaces head)
│   ├── CMB8LF_v1_HL_body_chassis.scad    ← Head-less body shell (8 couplings)
│   ├── CMB8LF_v1_HL_config.scad          ← Head-less dimension overrides
│   ├── CMB8LF_v1_body_chassis.scad       ← Spider body
│   └── CMB8LF_v1_klipper_config.cfg      ← Printer config (Voron 2.4 DIY alt; CreatBot PEEK-300 uses its own slicer)
│
├── CMB8LF_v1_BUDGET.md     ← cost estimate with margin (6 Dec 2026)
├── CMB8LF_v1_HL_BOM.md     ← head-less changes to BOM v6 (remove head parts, add sensor layer)
├── docs/
│   ├── HEADLESS_DESIGN.md  ← where every sensor sits and how it is protected
│   ├── DIMENSIONS_HL.md
│   ├── CMB8LF_v1_BOM_vacuum.md
│   └── CMB8LF_v1_shopping_list.md
│
└── diagrams/
    ├── CMB8LF_v1_Wiring_Diagram.svg
    ├── CMB8LF_v1_Graphical_Overview.svg
    ├── CMB8LF_v1_Lighting_Overview.svg
    ├── CMB8LF_v1_HL_Wiring_Diagram.svg
    └── CMB8LF_v1_HL_Sensor_Layout.svg

archive-head-variant/       ← superseded head module (kept for reference)
```

---

## I2C / CAN Bus Address Map

| Bus | Device | Address / Node ID | Notes |
|---|---|---|---|
| Jetson I2C | BNO055 IMU | 0x28 | Body |
| Jetson I2C | VL53L1X left | 0x29 | Body |
| Jetson I2C | VL53L1X right | 0x2A | Body |
| Jetson SPI | FLIR Lepton 3.5 | SPI0 | Body |
| Jetson UART | RPLIDAR A1M8 | UART | Body |
| Jetson CSI | Pi Camera 3 NoIR | CSI | Body |
| Jetson USB | USB-CAN (Canable) | — | CAN master |
| CAN | Leg 1 coxa moteus | Node 11 | Gripper leg L |
| CAN | Leg 1 femur moteus | Node 12 | Gripper leg L |
| CAN | Leg 1 tibia moteus | Node 13 | Gripper leg L |
| CAN | Leg 2 coxa moteus | Node 21 | Gripper leg R |
| CAN | Legs 3-8 | Node 3X-8X | Standard legs |
| Pico W #2 I2C | INA226 ×4 | 0x44-0x47 | Power monitoring |
| Pico W #2 I2C | TMP117 body | 0x48 | Body temp |
| Pico W #2 GPIO | Hall sensors ×8 | GPIO 0-7 | Leg coupling status (9th coupling removed) |

---

## Safety Rules — Always

1. **OD4+ laser goggles** rated for 808nm AND 976nm — always when lasers could activate
2. **E-stop button** within reach at all times during operation
3. **Never power lasers** unless gripper closed (intended hardware interlock; currently software-read — see BOM electronics review)
4. **Never walk and sinter** simultaneously — these are separate modes
5. **MoS₂ only** — never oil, grease, or wet lubricant anywhere on the robot

---

## License

- Hardware designs and documentation: CC BY-NC 4.0 (attribution required; commercial use by written licence, see `COMMERCIAL-LICENCE.md`)
- Software: Proprietary — kept in a separate private repository (see `LEGAL-STRUCTURE.md` and `software/README.md`)

*CMB8LF Prototype · CC BY-NC 4.0 · 2026 · Chrystal Moon Base · Attribution required*
*Multi-AI: Claude · ChatGPT · Meta · DeepSeek · Gemini · Human decisions: Berechja Kerkdijk*

---

## Known inconsistencies still to resolve

- The full-size CMB8LF design standard is a melt temperature of 1,800 °C (13 Dec 2026). Whether the prototype's 2 W class diode lasers can reach that on a test sample is untested; no CO₂ laser is used.

- `software/config_v6.py`, `safety_pico.py`, `moteus_ctrl.py`, `rp2350_segment.py`, `pi5_main.py`, `web.py` and `CMB8LF_v1_BOM_v6.md` still contain head pan/tilt (nodes 91/92) and 9-coupling references; `config_headless.py` is the head-less override. These need a consolidating pass.
- The prototype lasers (808 nm + 976 nm) are a prototype choice; the full-size wavelength decision (diode ~808–860 nm vs fibre ~1064–1070 nm) is in `systems/pod/laser-system.md`.
- BOM v6 review done 6 Dec 2026 (module headers corrected; electronics findings at the end of the BOM). Open design points: E-stop must reach all segment packs, laser interlock must be hardware-in-series, BMS/cell current rating vs motor peaks, MOSFET type.
