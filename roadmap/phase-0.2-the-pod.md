# The Pod — Phase 0.2 Overview
## Chrystal Moon Base — First Lunar Mission Concept

**Status:** Concept proposal — feasibility not yet demonstrated  
**Author:** Berechja Kerkdijk  
**Licence:** CC BY-NC 4.0  
**Last updated:** 2026

> Every number in this document is an estimate based on publicly available data and physics. This is a concept sketch, not an engineering specification. If you find an error, please open an issue or submit a correction. That is the entire point of publishing this openly.


> **Update 7 December 2026 — mass figures under review.** A source check found that the single-Falcon-Heavy mass budget in this document does not hold: landing propellant is far larger than the 600 kg listed, the 16 robots are not included in the 4,200 kg, and the solar film is heavier than 110 kg. The functions described here are unchanged. The corrected figures, sources and material alternatives are in [VERIFIED-DATA.md](../systems/pod/VERIFIED-DATA.md); the pod is now planned as two variants, [Pathfinder (Falcon 9 / small-lander class)](../systems/pod/pod-pathfinder.md) and [Full pod (Starship class)](../systems/pod/pod-full-starship.md). The original text below is kept unchanged for the record.

---

## What the Pod Is

The Pod is the proposed first physical mission of Chrystal Moon Base to the lunar surface. It is a single launch — one Falcon Heavy rocket — carrying everything needed to begin autonomous construction of a sintered regolith floor on the rim of Peary Crater at the lunar north pole.

The Pod does not carry humans. It does not need to return. It is designed to land, deploy, and operate indefinitely — for as long as the sun shines on the Peary rim, which is approximately 89% of the year.

If the Pod concept works, three more pods would follow, each building on what the first established. If it does not work, the failure modes will be documented openly so that the next attempt — by CMB or by anyone else — can avoid them.

---

## Contents

| Item | Quantity | Notes |
|---|---|---|
| Robots (capacity) | up to 16 | 2 per garage; identical CMB8LF sinters plus Excavator and Ferries (mix is a wish, see `systems/robot-fleet/README.md`) |
| Telescoping mast | 1 | Toray M55J CFRP, 5 segments, stowed ~9.7 m, deployed ~35 m |
| Magnetic rotation bearing | 1 | AMB/PMB — frictionless azimuth tracking |
| CIGS roll-out solar film | 1 | ~600 m² (2 arms × 9 m × 30 m), vertical, azimuth-tracking |
| Laser power beaming system | 1 | 10–20 kW class diode laser |
| Beam and Sensor Modules (BSM) | 5 | One per segment, at ~7 / 14 / 21 / 28 / 35 m |
| Ka-band communications antenna | 1 | Mounted on mast top (segment 5) |
| Base computer and power electronics | 1 | In central base plate |
| Garages | 8 | 2.0 m × 2.0 m × 1.5 m each, 2 robots per garage |

---

## Mission Sequence — Proposed

### 1. Transit and Approach
The Pod launches on a Falcon Heavy on a Trans-Lunar Injection trajectory. Transit time approximately 3–5 days depending on trajectory optimisation. No crew. Full autonomous operation from separation.

### 2. Lunar Orbit Insertion and Descent
The lander system performs autonomous powered descent to the Peary Crater rim. Terrain Relative Navigation (TRN) targets a pre-selected flat zone within the high-illumination area, matching the onboard terrain map built from LRO/LOLA altimetry (and, where resolution requires it, from a dedicated pre-mission orbital survey). Landing accuracy is estimated at 5–10 metres CEP based on current TRN technology — this uncertainty is a known risk factor. See `foundation/location/landing-zone-criteria.md` for full analysis.

### 3. Bloom Deployment
On confirmed surface contact, the Pod's 8 structural leaves unfold downward and outward — the "bloom." Each leaf becomes a ramp to the surface. Vectran cloth tensioned between leaves creates a dust-sealed working enclosure around the pod base. Robots remain inside and unpowered during this phase.

### 4. Mast Deployment
The telescoping mast extends from the pod base upward. Full deployment to ~35 metres takes an estimated 2–4 hours. The CIGS solar film unfurls as the mast rises. On first contact with sunlight, the film begins generating power.

### 5. First Power
As soon as the solar film generates sufficient voltage to activate the power bus, the base computer initialises. Robot charging begins. This is the first moment the Pod is operational on the Moon.

### 6. Leaf Sintering — First Task
Before any other construction begins, the robots' first task is to sinter the bloom leaves permanently to the lunar regolith. This anchors the Pod structure, levels the working platform if needed, and creates the first sintered surface on the Moon.

This first job is also the project's first real-world measurement. Until robots actually sinter regolith on the Moon, the true sintering rate — how fast a robot can fuse a given area, how often it must pause to recharge in the laser beam, how the anorthite highland material behaves under the laser — is not known. Every estimate so far comes from Earth simulant work and differs between models. So no fixed duration is claimed here: the leaf-sintering task is where the base first learns its own pace. The time it takes, and every build estimate that follows from it, will be set by how well the system actually performs — not by a number written in advance.

The Pod is a permanent installation. It is never designed to be moved, retracted, or returned to Earth. Once the leaves are sintered to the regolith, the Pod becomes part of the lunar surface — a fixed foundation from which all subsequent construction radiates outward. In later phases, the Pod structure will be enclosed and integrated into the growing base, with the mast remaining as the highest point of the installation.

### 7. Continuous Construction
With the Pod anchored and operational, robots begin sintering the floor outward in concentric rings. Construction is continuous for as long as the system operates. There is no defined end point — the floor grows ring by ring, indefinitely.

---

## Power Budget — Estimated

| Parameter | Value | Notes |
|---|---|---|
| Solar film area | ~600 m² | 2 arms × 9 m × 30 m, vertical, azimuth-tracking |
| Solar cell type | CIGS thin-film (flexible, rollable) | |
| Solar constant at Moon | ~1,361 W/m² (varies ~1,321–1,413/yr) | |
| Sun elevation at Peary | 1.5°–6.5° | Varies over lunar year |
| Incidence on vertical panel | ~1,355–1,361 W/m² | cos(elevation) ≈ 1 |
| CIGS efficiency (conservative) | 15.7% | |
| CIGS efficiency (realistic growth) | 21.5% | |
| Annual availability | ~89% | Based on SELENE illumination data |
| System losses (dust, cable, thermal) | ~10% | Estimate |
| **Continuous output (conservative)** | **~104 kW** | 600 × 1370 × 0.157 × 0.89 × 0.90 |
| **Continuous output (optimistic)** | **~143 kW** | 600 × 1370 × 0.215 × 0.89 × 0.90 |
| Laser optical output | ~10–15 kW | 10–20 kW class diode laser |
| Base computer and comms | ~3 kW | Estimate |
| Robot charging (up to 16 units; only the sinters use the laser; staggered) | ~15 kW | Max 4–6 charging simultaneously |

The power budget is the most important single uncertainty in the Pod concept. It depends on CIGS film performance in the actual Peary illumination geometry, dust accumulation rates on the vertically hanging film, and thermal effects on cell efficiency at lunar temperatures. Ground validation (Phase 0 Demonstrator 2) must address these uncertainties before the Pod concept can progress to hardware. See `systems/pod/power-budget.md` for the full breakdown.

---

## Operational Radius

The laser power beaming system can reach robots within an estimated **2+ km radius** from the mast base in vacuum (no atmospheric losses). This defines the maximum extent of the sintered floor that the first Pod can build. Beyond this radius, a second mast — delivered on a future mission — would be required to extend operations.

The 5 Beam and Sensor Modules at ~7 / 14 / 21 / 28 / 35 m on the mast provide multiple aiming points. The AI selects the optimal BSM for each robot based on current position and terrain. At ~35 metres height on the near-flat Peary rim terrain, line-of-sight to any point within the operational radius is expected to be unobstructed for a well-chosen landing site.

---

## What the Pod Does Not Do

The Pod does not:
- Carry humans or life support
- Process lunar resources (that begins in Phase 1)
- Build domes or enclosed structures
- Require any resupply from Earth
- Need to return to Earth

The Pod's single purpose is to prove that a robot system can land autonomously, deploy a mast, receive laser power, and sinter lunar regolith into a usable surface — and to do so continuously, openly, with all data transmitted to Earth in real time.

---

## Document Index

| Document | Description |
|---|---|
| `systems/pod/overview.md` | Full pod system overview |
| `systems/pod/pod-bloom-deployment.md` | Leaf deployment sequence and dust containment |
| `systems/pod/mast-overview.md` | Mast architecture and deployment |
| `systems/pod/mast-solar-curtain.md` | CIGS film design and power generation |
| `systems/pod/mast-anchor-rooted-hybrid.md` | Anchor system — Rooted Hybrid (selected) |
| `systems/pod/laser-system.md` | Fibre/diode laser and BSM architecture |
| `systems/pod/power-budget.md` | Full power budget analysis |

---

## Key References

- Bussey et al. (2005) — Clementine illumination mapping of Peary rim. https://doi.org/10.1029/2005GL023926
- Noda et al. (2008) — SELENE topographic illumination data, GRL 35, L24203. https://doi.org/10.1029/2008GL035692
- Mazarico et al. (2011) — LRO/LOLA illumination modelling, Icarus 211, 1066–1081. https://doi.org/10.1016/j.icarus.2010.10.030
- Fateri et al. (2019) — Solar Sintering for Lunar Additive Manufacturing, J. Aerospace Eng. 32(6). https://doi.org/10.1061/(ASCE)AS.1943-5525.0001093
- PowerLight Technologies (2022) — Laser power beaming ground demonstration
- SpaceX Falcon Heavy — User's Guide, payload specifications

---

## Beyond Pod 1 — Four Peaks, Four Masts

Pod 1 is the proof of concept. Whether, and how quickly, further Pods follow depends on what Pod 1 demonstrates and on factors outside this project's control — funding, launch availability, and external interest. Resupply and follow-on Pods are treated as **possible, not assumed**. The cadence is unknown; time will decide it.

The Peary crater rim has four candidate illumination peaks — locations where high annual illumination (~89% at the best peak) has been measured. The long-term vision is one Pod and one mast on each of these four peaks, creating a network of four independent power and construction nodes across the Peary rim.

**What four masts provide:**
- ~4× the solar energy collection capacity of a single Pod
- Combined laser operational radius covering a large planned base floor area and beyond
- Full redundancy — if one mast fails, three others continue operating
- Robots can move between mast coverage zones without ever losing laser power
- Construction rate scales with every additional Pod

**Pod 2 is also a resupply mission:**
If and when subsequent Pods fly, each can bring spare legs and components, and potentially new robot chassis. But the fleet is **not designed to depend on this**. Because resupply timing cannot be guaranteed, the fleet must be able to operate independently for the full component-wear lifetime (5–10 years) using only what it already has, with in-field repair via arm-module and leg swap (sensors are permanently integrated into the body, not swappable — see `OPEN-DESIGN-INQUIRY-robot-head.md` — repair relies on `systems/robot-cmb8lf/failure-modes-and-degradation.md`). Any resupply that does arrive is a bonus, not a requirement.

**The sequence (expansion scenario — if it works and the project continues):**

| Stage | Masts | Fleet | Construction capacity |
|---|---|---|---|
| Pod 1 | 1 | up to ~16 robots | Prove the concept; first sintered path and floor area |
| Pod 2 | 2 | ~32 robots | Second peak; network begins; roughly double the rate |
| Pod 3 | 3 | ~48 robots | Third peak; redundant network forming |
| Pod 4 | 4 | ~64 robots | Full Peary rim network; build accelerates with each Pod |

As the fleet grows, construction does not just add up — it speeds up, because more robots, more masts, and more line-of-sight coverage compound. By the four-Pod stage the capacity is sufficient to begin the main base floor in earnest, and the base transitions from Phase 0.2 to Phase 1.

**A deliberate note on tone.** The baseline assumption of this project remains the sober one stated above: one Pod, operating independently, with no follow-on guaranteed (see "Beyond Pod 1" opening and `failure-modes-and-degradation.md`). The 16 → 32 → 48 → 64 expansion is **not** a planned certainty and nothing in the base's survival depends on it. It is presented as the natural scenario *if* Pod 1 succeeds and the work continues — the conclusion any reader can reasonably draw for themselves, that a thing which demonstrably works tends to get continued. CMB states the floor (survive alone) and lets the reader see the ceiling (a growing network); it promises only the floor.
