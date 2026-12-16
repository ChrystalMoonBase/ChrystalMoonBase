# Energy Budget Per Square Metre
## Chrystal Moon Base — Sintering Economics

**Status:** Estimate with high uncertainty  
**Licence:** CC BY-NC 4.0

---

## Why This Number Matters

The energy required to sinter one square metre of regolith to structural depth determines:
- How long it takes to build a usable floor area
- How much of the available laser power goes to sintering
- Whether the Phase 0.2 concept is economically viable in terms of time

---

## Published Estimates

Published laboratory sintering data (primarily Fateri et al. 2019 and Meurisse et al. 2018 — full citations and links in `systems/sintering/overview.md`) suggest energy inputs of approximately **5,000 to 15,000 kWh per cubic metre** of sintered material, depending on target density, laser wavelength, and regolith composition.

For a sintered layer 10 cm deep (0.1 m³ per m² of surface):
- **Optimistic:** 5,000 kWh/m³ × 0.1 m³ = **500 kWh/m²**
- **Central estimate:** 8,000 kWh/m³ × 0.1 m³ = **800 kWh/m²**
- **Pessimistic:** 15,000 kWh/m³ × 0.1 m³ = **1,500 kWh/m²**

---

## Time to Sinter the First Platform — Updated

The first milestone target is a circular platform 8 metres in diameter (area ~50 m²), sintered to a depth of 25 cm.

The diode laser system delivers **~10–15 kW optical output**. Assuming most of this is allocated to sintering at any given moment (with some distributed to robots and reserves), the working sintering power is on the order of ~10–15 kW. The timeline below uses ~25 kW as an upper-bound illustrative figure for a multi-laser or future configuration; at the current single-laser ~10–15 kW the timelines scale proportionally longer:

**At 25 kW sintering power and central energy estimate (800 kWh/m²):**

- Energy per m² at 25 cm depth: 800 × 2.5 = **2,000 kWh/m²**
- Total for 50 m² platform: 100,000 kWh
- Time: 100,000 / 25 kW = **4,000 hours ≈ 5.5 months**

**At optimistic energy estimate:**
- ~2.2 months

**At pessimistic estimate:**
- ~11 months

**Realistic honest range: 2–11 months** for the first 8-metre platform at 25 cm depth.

These timelines assume the current ~600 m² CIGS solar system (~104–143 kW continuous), of which the diode laser delivers ~10–15 kW optical output to the sintering process. Earlier iterations assumed different power figures; the range above reflects the genuine uncertainty in sintering energy at scale rather than any single power number.

---

## Critical Caveat

The energy estimates above are derived from laboratory experiments at small scale. They have not been validated at construction-relevant scales. The actual energy requirement at Peary conditions (vacuum, highland regolith, the specific temperature cycling at 88.63°N) is unknown.

**Demonstrator 1** will reduce this uncertainty significantly. Its results — whether positive or negative — will be published openly and will update all estimates in this document.

---

## What Happens While Waiting

The sintering floor grows continuously — every hour of operation produces more sintered area. The "first platform" timeline is a milestone, not the only output. Every square centimetre sintered before that milestone is already permanently useful.

The large power surplus (~108 kW over operational demands) also means sintering power can be increased beyond 25 kW if needed — potentially halving the timeline at the cost of less battery storage.
