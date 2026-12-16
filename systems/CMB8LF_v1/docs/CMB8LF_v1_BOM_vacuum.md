# CMB8LF Prototype — Bill of Materials v6
## Chrystal Moon Base · 8 Legged Freaks · Full Revision
**Brushless · 24V Distributed · CAN Bus · Vacuum-Proof**
**CC BY-NC 4.0 · Berechja Kerkdijk · 2026**

---

## What v6 changes compared to v5

| Change | Reason |
|---|---|
| All hobby servos → brushless BLDC + moteus | Precision · torque control · 24V native |
| PCA9685 → CAN bus (USB-CAN adapter) | One bus for all 26 motors |
| Central battery → 25 distributed nodes | Fault tolerant · weight distribution |
| PC Space Grade → PEEK-CF | Higher temperature · better vacuum outgassing |
| Laser 650nm symbolic → 808nm/976nm real | Actually melt glass powder |
| Tripod gait → Wave gait | Maximum stability |
| Standard bearings → Si₃N₄ ceramic | Vacuum-proof · lubricant-free |

---

## COST STRUCTURE PER MODULE

```
MODULE               COST        PRIORITY
─────────────────────────────────────────────
1 standard leg       ~€365       Build first
1 gripper leg        ~€520       Second leg
Head                 ~€310       Third
Body + compute       ~€480       Last
Printer (one-off)   ~€700-4500  See section 10
─────────────────────────────────────────────
TOTAL ROBOT         ~€3,800     excl. printer
Per month (1 leg)    ~€365-520
```

---

## 1. COMPUTE & AI — €285

| Component | Qty | Unit price | Total | Function |
|---|---|---|---|---|
| Raspberry Pi 5 8GB | 1 | €90 | €90 | Head AI · navigation |
| Raspberry Pi Pico W | 2 | €10 | €20 | CAN master · safety |
| RP2350 module | 26 | €4 | €104 | Mini AI per segment + head |
| MicroSD 64GB | 1 | €10 | €10 | Pi5 storage |
| USB-CAN adapter (Canable) | 1 | €25 | €25 | Pi5 → CAN bus |
| USB hub 4-port (Pi5) | 1 | €15 | €15 | USB devices Pi5 |
| Small breadboard PCBs | 10 | €2 | €20 | Connections compute bay |
| **Subtotal** | | | **€284** | |

---

## 2. MOTORS & CONTROLLERS — €2,180

### 2A. moteus r4.11 CAN Controllers

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| mjbots moteus r4.11 | 26 | €85 | €2,210 | 24 leg + 2 head |

> **BUILD TIP**: Order moteus controllers in phases — 3 per leg × 8 legs.
> First order: 3 units for leg 1. This spreads the cost.

### 2B. BLDC Motors

| Component | Qty | Unit price | Total | Position |
|---|---|---|---|---|
| iPower GM5208-150T | 8 | €28 | €224 | Hip (coxa) — highest torque |
| iPower GM4108H-120T | 10 | €22 | €220 | Knee (femur) + head pan |
| iPower GM3506-2 | 8 | €18 | €144 | Ankle (tibia) + head tilt |
| **Subtotal motors** | | | **€588** | |

### 2C. Encoder (built into moteus — no extra needed)
*The moteus r4.11 has the AS5047P encoder interface built in.*
*Encoders are included in the moteus price.*

### 2D. Gripper Finger Servos (small — brushless too large)

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| MG90S mini servo | 8 | €4 | €32 | 4 fingers × 2 gripper legs |
| Servo driver PCA9685 | 2 | €6 | €12 | 1 per gripper leg |
| **Subtotal grippers** | | | **€44** | |

---

## 3. BATTERIES & POWER — €480

### 3A. Segment Batteries (25 nodes)

> **Why 25 nodes?** Design principle: **every moving segment has its own small
> battery** instead of one central battery. If one node fails, the robot loses
> only that segment — the rest keeps working (fault tolerance + weight distribution). The
> number follows from the segment count (~8 legs with their leg segments + body), not from
> the number of legs. **25 is a scalable working value**: the final number depends on
> the final number of independent segments and is determined by engineering/
> professionals. The principle (one node per segment) is fixed; the exact
> number is not.

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| 16340 Li-Ion 700mAh (loose cell) | 150 | €2.50 | €375 | 6 per segment × 25 |
| 6S mini BMS 5A | 24 | €6 | €144 | 1 per leg segment |
| Nickel strip 0.15mm × 8mm | 5m | €8 | €40 | Cell connections |
| **Subtotal segment power** | | | **€559** | |

### 3B. Body Battery

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| LiPo 4S 5000mAh XT60 | 1 | €45 | €45 | Body electronics |
| 4S 30A BMS | 1 | €10 | €10 | Body battery |
| Buck 5V/10A | 2 | €10 | €20 | Pi5 + Pico W power |
| Buck 3.3V/3A | 6 | €5 | €30 | RP2350 per segment |
| E-stop button NC 22mm red | 1 | €5 | €5 | Hardware emergency stop |
| Relay module 30A | 1 | €8 | €8 | E-stop circuit |
| XT60 connectors | 20 | €0.80 | €16 | Power connections |
| Anti-spark XT60 | 2 | €4 | €8 | Safe connection |
| Charger 4S balance (ISDT Q6) | 1 | €45 | €45 | Body charger |
| Charger 6S balance | 1 | €55 | €55 | Segment charger |
| **Subtotal body power** | | | **€242** | |

---

## 4. CAN BUS & WIRING — €95

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| Twisted pair CAN cable 26AWG | 20m | €3/m | €60 | H+L through all bones |
| 120Ω CAN termination resistor | 20 | €0.30 | €6 | 2 per CAN line |
| JST-GH 4-pin (CAN + power through coupling) | 30 | €1 | €30 | Per coupling interface |
| Cable channels PEEK-CF snap | printed | — | — | Design in CAD |
| **Subtotal CAN** | | | **€96** | |

---

## 5. KOPPELINGSSYSTEEM — €320

### Bistable Magnetic Coupling × 9 (8 legs + head)

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| NdFeB N52 magnet ring ⌀40mm | 9 | €12 | €108 | Permanent locking |
| Release coil (custom winding) | 9 | €8 | €72 | 50ms pulse release |
| Si₃N₄ ceramic ball bearing ⌀30mm | 18 | €15 | €270 | 2 per coupling |
| Gold-plated pogo pin set 5-pin | 9 | €8 | €72 | Power + CAN contact |
| Hall sensor A3144 | 9 | €1 | €9 | Locked/unlocked detection |
| PEEK-CF guide nose (printed) | 9 | — | — | CAD design |
| MoS₂ dry film spray 400ml | 2 | €25 | €50 | ALL moving surfaces |
| **Subtotal coupling** | | | **€581** | |

---

## 6. SENSOREN — €375

| Component | Qty | Unit price | Total | Bus | Position |
|---|---|---|---|---|---|
| RPLIDAR A1M8 | 1 | €90 | €90 | UART → Pi5 | Head |
| Pi Camera 3 NoIR | 1 | €28 | €28 | CSI → Pi5 | Head |
| FLIR Lepton 3.5 | 1 | €180 | €180 | SPI → Pi5 | Head |
| BNO055 IMU | 1 | €8 | €8 | I2C → Pi5 | Head |
| VL53L1X ToF | 2 | €5 | €10 | I2C → Pi5 | Head left+right |
| MLX90614ESF | 2 | €8 | €16 | I2C → RP2350 | Palm ×2 |
| TMP117 precision temp | 26 | €4 | €104 | I2C → RP2350 | Per segment |
| INA226 current monitor | 10 | €4 | €40 | I2C → Pico W | Power rails |
| **Subtotal sensors** | | | **€476** | | |

---

## 7. LASER PALM SYSTEM — €180 (×2 palms)

| Component | Qty | Unit price | Total | Note |
|---|---|---|---|---|
| Laser diode 808nm 2W TO-56 | 2 | €35 | €70 | L1 sinter (1 per palm) |
| Laser diode 976nm 1W TO-56 | 2 | €25 | €50 | L2 anneal (1 per palm) |
| Aspheric collimator lens 4.51mm EFL | 2 | €18 | €36 | L1 focus |
| Defocus barrel optics | 2 | €12 | €24 | L2 wide spot |
| Brass lens barrel M5 | 4 | €6 | €24 | Holder per lens |
| CC laser driver switching 2A | 2 | €15 | €30 | L1 driver |
| CC laser driver PWM 1A | 2 | €12 | €24 | L2 driver |
| AL6061 palm core 65×50×40mm | 2 | €25 | €50 | CNC or print service |
| OD4+ laser goggles 808+976nm | 1 | €45 | €45 | MANDATORY · shared |
| **Subtotal laser** | | | **€353** | |

---

## 8. MECHANISCH — €175

| Component | Price | Note |
|---|---|---|
| M3 stainless bolts assortment 300 pcs | €14 | All assemblies |
| M2 stainless bolts assortment 150 pcs | €9 | Small components |
| M3 brass heat-set 100 pcs | €8 | PEEK-CF connections |
| M2 brass heat-set 60 pcs | €6 | Small prints |
| M3 nyloc nuts 100 pcs | €6 | Vibration-proof |
| Si₃N₄ ceramic bearings F688 ×40 | €80 | Hip + knee joints |
| Titanium M3 bolts 50 pcs | €25 | Exterior (non-magnetic) |
| Heat-shrink tubing assortment | €8 | All connections |
| Isopropanol 99% 500ml | €10 | Cleaning before assembly |
| Thermal paste vacuum-grade | €12 | Motor → structure |
| **Subtotal** | **€178** | |

---

## 9. THERMISCH & VACUUM COATING — €145

| Component | Price | ASTM E595 | Note |
|---|---|---|---|
| Bergquist GAP PAD HC5.0 200×200mm | €60 | TML 0.05% ✅ | Motor → core |
| Silica aerogel blanket 300×300×6mm | €40 | ✅ | Thermal insulation |
| Aeroglaze Z306 matt black spray can | €50 | ✅ | Outer coating |
| MasterSil 323AO-LO 50g | €40 | ✅ | Vacuum adhesive |
| **Subtotal** | **€190** | | |

---

## 10. LIGHTING — €65

| Component | Qty | Price | Total |
|---|---|---|---|
| WS2812B LED strip 60LED/m | 2m | €12 | €24 |
| 850nm IR LED 1W | 6 | €4 | €24 |
| 10W LED spotlight module | 1 | €8 | €8 |
| IR LED driver MOSFET | 3 | €3 | €9 |
| **Subtotal** | | | **€65** | |

---

## 11. TOOLS (one-off) — €185

| Component | Price |
|---|---|
| Soldering iron 65W temperature-controlled | €50 |
| Fine solder 60/40 0.6mm | €10 |
| Digital caliper 0.01mm | €20 |
| Heat-set tool M2+M3 | €12 |
| Multimeter Fluke or equivalent | €30 |
| Oscilloscope USB 50MHz | €35 |
| Precision screwdriver set | €15 |
| Anti-static mat + wrist strap | €13 |
| **Subtotal** | **€185** | |

---

## 12. FILAMENT — €485

| Material | Quantity | Price | Use | Vacuum |
|---|---|---|---|---|
| PEEK-CF (Kimya of 3DXTech) | 8 × 500g | €55/roll | Everything structural | ✅ TML <0.1% |
| PA12-CF | 2 × 500g | €45/rolll | Coupling nose · sliding surfaces | ✅ |
| Natural PEEK (test print) | 1 × 500g | €55 | Dimension check before CF print | ✅ |
| **Subtotal** | | **€595** | | |

---

## 13. 3D PRINTER

### PRIMARY (selected) — CreatBot PEEK-300 (~€14,999)
**CreatBot PEEK-300** — dedicated high-temperature PEEK printer
- Prints PEEK-CF directly (high stable chamber temperature, high-temp hotend, reliable thermal control)
- **Built-in annealing — no separate oven needed.** The heated chamber holds the part at temperature during and immediately after printing, performing in-situ annealing. PEEK must be cooled slowly and held at the right temperature to reach correct crystallinity (hence strength and dimensional stability) — normally a separate post-print oven step. Building it in removes that whole step: less equipment, less handling, no distortion risk from moving the part to an oven. (Note: the most demanding crystallinity requirements may still use a longer dedicated anneal cycle; for the prototype and most Nexus Ignis parts the built-in annealing is sufficient.)
- Purpose-built for PEEK — not a marginal/budget machine pushed to its limits
- **Dual-purpose rationale:** also the Nexus Ignis B.V. production printer. One investment serves two functions — revenue as the Nexus Ignis PEEK/polymer printing service, *and* printing the CMB8LF prototype robot. No separate oven also means a simpler, cheaper production workflow (better margins) and prototype parts that come out usable without post-processing.

**Why not a cheaper printer:** budget machines can technically attempt PEEK-CF, but it is not wise — PEEK-CF demands high stable chamber temperatures, a true high-temp hotend, and reliable thermal control. A failed PEEK print on a borderline machine costs more in time and material than the reliability of a machine built for it.

---

**DIY ALTERNATIVES (for contributors without a CreatBot):**

### Alt 1 — Intamsys FUNMAT HT Enhanced (€3,500-4,500)
- Real PEEK printer; chamber to 90°C; nozzle 450°C; ready out of the box (separate annealing oven may be needed)

### Alt 2 — Voron 2.4 self-build + Phaetus Rapido HF 2 UHF (€1,800-2,500)
- Self-build; chamber heater mod 80-100°C; can print PEEK after calibration; large community support (separate annealing oven may be needed)

### Alt 3 — Budget non-PEEK (€699, e.g. QIDI Q1 Pro / Bambu P1S)
- Cannot print PEEK-CF; only PA12-CF / PC-CF; use a print service for PEEK parts. Non-PEEK prototype start only.

---

## BUDGET TOTAL OVERVIEW

| Module | Cost |
|---|---|
| Compute & AI | €285 |
| Motors + controllers | €2,842 |
| Batteries + power | €801 |
| CAN bus + wiring | €96 |
| Coupling system | €581 |
| Sensors | €476 |
| Laser palm system | €353 |
| Mechanical | €178 |
| Thermal + coating | €190 |
| Lighting | €65 |
| Tools (one-off) | €185 |
| Filament | €595 |
| **ROBOT TOTAL** | **~€6,647** |
| Buffer 10% | €665 |
| **FINAL TOTAL excl. printer** | **~€7,312** |

---

## BUILD-PER-LEG STRATEGY

```
MONTH 1       Tools + printer
              Compute (Pi5 + Pico W + RP2350)
              CAN adapter + test setup
              Cost: ~€500-1,000

MONTH 2       First standard leg
              3× moteus + motors + battery
              PEEK-CF filament (or print service)
              Test: CAN node active
              Cost: ~€365

MONTH 3       First gripper leg
              Laser palm system
              OD4+ laser goggles (mandatory)
              Cost: ~€520

MONTH 4-8     Remaining 6 legs
              ~€365 per standard leg

MONTH 9       Head + sensors
              FLIR Lepton + LIDAR + cameras
              Cost: ~€470

MONTH 10      Body + couplings
              Bistable magnets + pogo pins
              Cost: ~€600

MONTH 11-12   Calibration + software
              Wave gait tuning
              Laser sinter test
              First demo
```

---

## VACUUM READINESS CHECKLIST

| Component | Earth demo | Vacuum test | Fix |
|---|---|---|---|
| PEEK-CF | ✅ | ✅ TML <0.1% | — |
| PA12-CF | ✅ | ✅ | — |
| Si₃N₄ lagers | ✅ | ✅ | — |
| MoS₂ coating | ✅ | ✅ | — |
| Moteus r4.11 | ✅ | ⚠️ | Aeroglaze coating on PCB |
| 16340 Li-Ion | ✅ | ⚠️ | Seal in PEEK housing |
| Silicone cable | ✅ | ✅ | — |
| NdFeB magnets | ✅ | ✅ | — |
| Bergquist pads | ✅ | ✅ | — |
| Aeroglaze Z306 | ✅ | ✅ | — |
| MasterSil 323AO-LO | ✅ | ✅ | — |
| MG90S servo (fingers) | ✅ | ⚠️ | Replace with mini brushless for flight version |

---

*CMB8LF Prototype · BOM v6 · Full Revision*
*Multi-AI: Claude · ChatGPT · Gemini · DeepSeek · Meta*
*Human decisions: Berechja Kerkdijk*
*CC BY-NC 4.0 · 2026 — Chrystal Moon Base — Attribution required · non-commercial*
*No flags. No patents. For all humanity. 🌙*
