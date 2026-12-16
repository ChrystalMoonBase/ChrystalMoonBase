# CMB8LF Prototype — Spectroscopic Sensor Suite
## Layered Material Analysis for ISRU Optimization
**CC BY-NC 4.0 · Chrystal Moon Base · 2026**

---

## Concept

Three complementary spectroscopic sensors on two levels:

```
MACRO (head)      HSI hyperspectral camera → scene scan → SLAM map
                  "Where is interesting material?"

TACTILE (palm)    SWIR spectrometer → pre-sinter check
                  "Is it safe and good to sinter here?"

ATOMIC (palm)      Micro-LIBS → oxide composition
                  "What exactly is in this material?"
                  → adapts sinter protocol in real time
```

---

## Sensor 1 — Macro: Hyperspectral Camera (HSI)

| Parameter | Value |
|---|---|
| Hardware | Ximea xiSpec / Imec mosaic snapshot sensor |
| Spectral range | ~470-900nm (visible + near-IR) |
| Interface | USB3 directly on the Pi5 |
| Mass | <30 grams |
| Position | Head — next to RPLIDAR A1M8 |
| Processing | Pi5 local — spectral unmixing |

**Output to SLAM:**
- Mineralogical map per camera frame
- Ice-detection zones (high ISRU priority)
- Ilmenite zones (oxygen-extraction potential)
- Anorthosite zones (best sintering locations)

---

## Sensor 2 — Tactile: SWIR MEMS-FPI Spectrometer

| Parameter | Value |
|---|---|
| Hardware | Hamamatsu C15713 (MEMS Fabry-Perot + InGaAs) of trinamiX NIR/SWIR |
| Spectral range | 1150-2150nm (adjustable) — use 1500-1850nm |
| Interface | SPI + I2C control to Palm RP2350 |
| Mass | ~20 grams |
| Position | Laser palm — next to the laser bores |

**Detection:**
- H2O molecular water ice (absorption 1490nm + 1820nm)
- OH groups (1380nm + 1410nm)
- Feldspar texture (1550nm + 1750nm)
- Pyroxene (1650nm + 1900nm)

**Pre-sinter decision:**
- Ice present? → Adapted protocol (no direct heat on ice)
- Moist? → Longer pre-heat phase
- Feldspar present? → Standard Peary protocol

---

## Sensor 3 — Atomic: Micro-LIBS Spectrometer

| Parameter | Value |
|---|---|
| Hardware | Hamamatsu C12880MA micro-spectrometer |
| Spectral range | 340-850nm · 288 pixels |
| Mass | 5 grams |
| Interface | SPI + GPIO trigger to Palm RP2350 |
| Position | Laser palm |

**Detected elements → oxides:**

| Element | Emission wavelengths | Oxide |
|---|---|---|
| Si | 251.6, 288.2nm | SiO2 |
| Al | 308.2, 309.3nm | Al2O3 |
| Ca | 393.4, 396.8nm | CaO |
| Fe | 374.5, 438.4nm | FeO |
| Mg | 279.6, 285.2nm | MgO |
| Ti | 334.2, 337.3nm | TiO2 |

**Real-time protocol adaptation:**
```
More Al2O3 → higher melting point → longer L1 pulse
More FeO   → more NIR absorption → shorter L1 pulse
Result     → sinter protocol optimised automatically
```

---

## LIBS Laser Technical Note

⚠ The existing 808nm 2W CW diode laser is NOT directly suitable for LIBS.
LIBS requires high peak powers (>100 kW) in nanosecond pulses.

**Approach for prototype:**
The laser palm driver PCB is extended with a pulse driver
(IXYS IXDD614 or equivalent) that generates short microsecond peaks.
In vacuum the plasma threshold is lower → higher chance of success.

**Status:** Experimental concept — validation required in phase 2.
**Alternative:** Dedicated LIBS laser module (separate budget, separate component).

---

## CAN Bus Architecture

Raw spectral data NEVER goes over the CAN bus.

```
Palm RP2350 internal processing:
  SWIR spectrum (70 points) → ice/moisture decision → 3 booleans
  LIBS spectrum (288 points) → oxide calculation → 6 floats

CAN message (max 40 bytes):
  {"SiO2":45.2,"Al2O3":34.1,"CaO":12.3,"FeO":4.8,"ice":false,"l1_ms":280}
```

---

## Mass and Cost Impact

| Sensor | Mass | Estimated price | Position |
|---|---|---|---|
| Ximea xiSpec HSI | <30g | €3,000-8,000 | Head |
| Hamamatsu C15713 SWIR | ~20g | €2,000-5,000 | Palm |
| Hamamatsu C12880MA LIBS | ~5g | €200-400 | Palm |
| Wiring and mounting | ~10g | €50 | Distributed |
| **Total extra** | **~65g** | **€5,250-13,450** | |

**Total mass impact: ~65g — negligible for system performance.**

---

*SPECTROSCOPY_UPGRADE.md · CMB8LF Prototype · CC BY-NC 4.0 · 2026*
