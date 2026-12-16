# CMB Horizon — speculative / far-future chapters

**Speculative / far-future chapters of Chrystal Moon Base.**
Deliberately separated from the hard CMB pillars (CMB8LF-S/L robots, MAST-POD, MRE
chain, gated-growth). Near-term feasibility is **not** claimed. Where something violates
a physical law, it is stated explicitly.

This folder collects the most exploratory CMB ideas. They are written to be *questioned
and corrected*, not believed. Two chapters so far:

1. **ISRU Cable Network & CMB Auger Tunnel-Mole** — linking the four Peary peaks. (Updated 15 Dec 2026: cable design basis, north-pole resources and Auger design basis added; see contents.)
2. **Hybrid Radiation Shielding (open question)** — could a superconducting magnet +
   passive layered dome ever help protect a habitat? Written as an honest open question;
   the most speculative item in the whole repo.

## Contents

```
horizon/
├── HORIZON_ISRU_cable_network.md          # chapter 1 (English, repo)
├── HORIZON_cable_design_basis.md           # DC power + communication + earth cable, aluminium, designed once
├── HORIZON_north_pole_resources.md         # Peary: light, cold, composition, regolith, sources
├── HORIZON_magnetic_shield_question.md     # chapter 2 — hybrid shield (THEORETICAL ONLY)
├── data_cable_ladder_dc_aluminium.csv      # software ladder behind the cable basis
├── data_cable_voltage_regret.csv           # software voltage sandbox (minimax regret)
└── figures/
    ├── mesh_overview.svg           # Fig.1 — 4 Pods + communication mesh
    ├── worm_cross_section.svg      # Fig.2 — CMB Auger tunnel-mole, 2 zones
    ├── electrical_schematic.svg    # Fig.3 — cable build-up + Pod-to-Pod line
    └── factory_chain.svg           # Fig.4 — regolith→cable factory chain (F1-F4)
```

## Chapter 2 in one paragraph — Hybrid Radiation Shielding

Could an active superconducting magnet (bending charged cosmic-ray particles) paired with
a passive layered dome (catching the secondary neutrons the magnet cannot touch) ever
help shield a CMB habitat? The chapter establishes that this is a real, CERN/ESA/NASA
research line — but an **unsolved** one — and then honestly dismantles an earlier
over-optimistic draft: realistic dose reduction is **factor 2–3, not 99%**; the lunar
surface dose is ~380 mSv/yr (not 165); thick passive mass has **negative** returns past
~45 g/cm² due to secondary particles; YBCO (≈77 K) fits Peary's cold floors but MgB₂ does
not; and the ~20 GJ quench-protection problem is unsolved. The hybrid is the *right shape*
of an answer, but the specific numbers in the enthusiastic version did not survive
checking. Written explicitly as a question, inviting correction.

## Chapter 1 in one paragraph — ISRU Cable Network

The four *peaks of (near-)eternal light* on Peary's rim each carry an **energetically
independent Pod**. They are linked only for **communication/coordination** (not energy),
forming a self-healing mesh. This solves shadow downtime by *spreading locations*, with
no energy transported across the crater — which is physically impossible at the required
scale (130 kW over 100 km is 2–3 orders beyond the DARPA/China/Caltech state of the art;
diffraction is a physical law). Any cabling is made **on site** from regolith: aluminium
conductor (MRE/anorthite), glass/ceramic insulation (same regolith), laid underground by
the **CMB Auger** — a new *Bore/Burrow* class robot that melt-bores a smooth glass duct
and lays the cable during production. One feedstock, three functions.

## Robot class registry

| Class | Meaning | Example | Status |
|---|---|---|---|
| S | Scale prototype | CMB8LF Prototype (1:3.5) | hard pillar |
| L | Lunar surface robot | CMB8LF (identical units; tasks assigned by software) | hard pillar |
| **B** | **Bore / Burrow** | **CMB Auger** (melt-boring tunnel-mole) | **HORIZON (speculative)** |

## Honesty note

This chapter is intentionally split into three feasibility categories:
**(1) impossible by physical law** (e.g. 100 km laser power beam),
**(2) possible but heavy/expensive** (e.g. hauling 100 km of cable from Earth),
**(3) possible and feasible** (e.g. ISRU cable + underground melt-bored duct).
All material/physics claims are sourced; see §10 of the main chapter.
