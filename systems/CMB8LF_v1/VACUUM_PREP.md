# CMB8LF Prototype — Vacuum Preparation v6
**Protocols for vacuum chamber testing**
**CC BY-NC 4.0 · Chrystal Moon Base · 2026**

---

## Vacuum Test Objective

Goal: 10⁻⁵ mbar (comparable to a low lunar environment)
Cost: ~€5,000 external lab (DLR, TNO, or a university)
Certification level: TRL 4-5

---

## Material Readiness Matrix

| Component | Phase 1 (air) | Phase 2 (vacuum) | Action required |
|---|---|---|---|
| PEEK-CF structure | ✅ | ✅ TML <0.1% | None |
| PA12-CF | ✅ | ✅ | None |
| Si₃N₄ bearings | ✅ | ✅ | None |
| MoS₂ dry film | ✅ | ✅ | None |
| moteus r4.11 PCB | ✅ | ⚠️ | Aeroglaze Z306 coating |
| 16340 cells | ✅ | ⚠️ | Seal in PEEK housing |
| Silicone cable | ✅ | ✅ | None |
| NdFeB magnets | ✅ | ✅ | None |
| Bergquist thermal | ✅ | ✅ TML 0.05% | None |
| MasterSil 323AO-LO | ✅ | ✅ | None |
| Aeroglaze Z306 | ✅ | ✅ | — (this IS the coating) |
| MG90S servo (fingers) | ✅ | ⚠️ | Replace for flight version |

---

## Preparation Steps

### Step 1 — Exterior cleaning (48 h before test)
- Wash all parts with IPA 99% (no water)
- Dry 24 h in a clean environment (dust-free)
- No fingerprints — use powder-free gloves

### Step 2 — PCB coating
- Spray moteus PCBs with Aeroglaze Z306
- 2 thin layers, 4 h between layers
- Cure 24 h at room temperature

### Step 3 — Battery sealing
- Seal 16340 packs completely in PEEK housing
- MasterSil 323AO-LO on all seams
- Cure 24 h before installation

### Step 4 — Power-up sequence (in vacuum chamber)
1. Power via external connectors
2. Wait for pressure to stabilize (10⁻³ mbar minimum)
3. Switch on Pico W #2 (safety) first
4. Wait 30 seconds — thermal monitoring active
5. Switch on Pico W #1
6. Pi5 last
7. Wait 60 seconds — run through the self-test

### Step 5 — Movement test in vacuum
- Small movements first (10% range)
- Observe MoS₂ bearings — no seizing
- Temperature monitoring critical — no convection!
- Maximum motor load lower than in air

---

## Thermal Management in Vacuum

**CRITICAL:** In vacuum, heat leaves only by radiation.
Motors get significantly hotter than in air.

- Maximum duty cycle: 50% in vacuum (vs 80% in air)
- Rest period mandatory after every movement
- Thermal shutdown limits become stricter:
  - Warning: 45°C (vs 55°C in air)
  - Stop: 60°C (vs 70°C in air)

---

## Forbidden Materials in Vacuum

❌ Oil / grease / lubricant (evaporates, contaminates sensor)
❌ Loctite 243 (borderline — replace with EP21TDCHT)
❌ PLA, ABS, PETG (high outgassing)
❌ TPU 95A (outgassing — replace with PEBA)
❌ Ordinary isopropanol (100% pure required)
❌ Rubber O-rings (specific vacuum grade required)
