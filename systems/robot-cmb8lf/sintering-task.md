# CMB8LF — Sintering (Integrated Function)
## Chrystal Moon Base — Robot System Concept

**Status:** Concept proposal — nothing here is tested or validated  
**Licence:** CC BY-NC 4.0  
**Revised:** 2026-12-05

> **Terminology.** Sintering is **not** a swappable head. The lasers are integrated
> permanently into the robot's arm-legs (see `README.md`, `overview.md`). "Sintering" is a
> **task** the swarm AI assigns to a robot (see `swarm-logic.md`). Robots coordinate flexibly,
> not in fixed team sizes.

---

## Role

A robot assigned the sintering task converts loose lunar regolith into solid sintered regolith
with focused laser energy, **layer by layer**: a thin layer is fused, the next thin layer of
regolith is fused to it, and so on until the required total thickness (target: up to ~25 cm)
is reached. The 25 cm is the **total thickness of many thin layers**, not the depth of a single
pass. For scale: a published laser-melting experiment on a robot arm produced specimens about
4 mm thick (see Sources: MOONRISE), so tens to hundreds of layers can be needed.

---

## Two lasers per robot

Each robot carries **two lasers, one in each palm**:

| Laser | Task | Notes |
|---|---|---|
| **Sintering laser** | Does the heavy work: fuses the regolith | Higher power, small focused spot |
| **Annealing laser** | Slow, controlled cooling directly behind the sintering spot | Lower power, wider spot (initial guess: ~10–30 % of sintering power — to be tested) |

**Why two:** regolith has very low thermal conductivity and there is no air in vacuum, so
freshly fused material cools by radiation only, with steep temperature gradients against the
cold ground below. Fast cooling causes thermal stress, cracks and brittleness. A second,
wider and weaker beam placed close behind the sintering spot keeps the material hot longer and
lets it cool slowly. Using a trailing second beam to reduce cracking is a known idea in laser
processing of glass and ceramics; **no regolith-specific source has been checked yet** (open
item).

**Either palm can take either role.** If one laser fails, the other can perform both tasks,
slower. This follows the design principle: no single failure stops the mission.

**Placement:** the annealing beam must stay close behind the sintering spot. Hot material absorbs
laser light much better than cold material, so a beam placed too far behind may couple poorly.

**Control:** the robot's thermal camera measures the cooling rate, and the AI adjusts annealing
power and distance (closed loop).

---

## Laser type — open question (all-electric requirement)

The base must be all-electric: no fuels, no rubbers, no consumable gas bottles. This limits the
laser choice. Options and what the literature says (none tested by CMB):

| Option | Electric? | Status |
|---|---|---|
| **Fibre / diode laser around 1 µm** (e.g. 808, 976, 1064 nm) | Yes, compact | Coupling to light-coloured highland regolith (anorthosite) is uncertain: anorthosite contains little iron and absorbs near-infrared weakly. Absorption rises when the material heats up or forms glass. Needs a test on LHS-1. |
| **Blue diode laser (~450 nm)** | Yes | Shorter wavelengths are often absorbed better by rock; kW-class sources exist. **Not yet verified for regolith.** |
| **Microwave heating** | Yes (solid-state or magnetron) | Experiments in vacuum on a mare simulant (JSC-1A) and a highland simulant (OPRH3N); one study reports about 23 % of the energy of laser sintering. Coupling depends on iron and glass content, hotspots (thermal runaway) occur, and almost all tests use a closed cavity, not an open beam from a moving robot. ESA's MICROLITH project built a layer-by-layer microwave system. |
| **CO2 laser (10.6 µm)** | Pumped electrically but needs gas | **Excluded (decision 13 Dec 2026):** the base must be purely electronic, and the founder's reasoning is that a gas laser degrades over time. Used by ESA PAVER (12 kW, large spots), but gas-filled and too large for a palm at those powers. |
| **Concentrated sunlight (mirror/lens)** | No electricity needed | Works in principle; at Peary the sun stands only a few degrees above the horizon, so use is limited. |

**Decision status:** CO2 is excluded; diode versus fibre (and the wavelength) stays open. A bench test with LHS-1 and a diode laser is the cheapest next step.

---

## Optical chain (power from the mast)

Power reaches the robot as laser light from the mast, is converted by GaAs receiver panels
(~30 % efficiency assumed) to electricity, and drives the diode lasers (~45 % wall-plug
efficiency assumed). Combined: roughly 13–14 % of the received light ends up as light on the
regolith, before optics losses. **So 1–3 kW of laser power on the regolith requires roughly
7–22 kW of light on the receiver panels.** Direct fibre delivery would be more efficient but
needs a trailing cable (tangle risk, single point of failure).

A sapphire window (or similar) protects the optics; dust and micrometeorite abrasion of that
window is an open question.

**Scanning:** a fast-steering mirror rasters the beam while the robot moves forward.

---

## Operational parameters (estimates, not measured)

| Parameter | Estimate | Notes |
|---|---|---|
| Spot diameter (sintering) | 2–5 cm | Depends on optics |
| Layer thickness per pass | ~1–5 mm (assumed) | Many layers make up ~25 cm total |
| Scan speed | 1–10 cm/s | Calibrated for energy density |
| Robot forward speed | 0.05–0.2 m/s | Matched to scan area |
| Laser power on regolith | 1–3 kW | Highest consumer in the system |

**Energy and time (design margin).** The base design uses 8,000 kWh per m³ of sintered
regolith. This figure was **chosen deliberately high** as a design margin, so that any real-world
improvement is a gain and not a disappointment. A rough thermodynamic minimum for heating
regolith to sintering or melting temperature (~1,100 °C for mare simulant up to ~1,550 °C for anorthite, see `../sintering/laser-sintering-physics.md`) is roughly ten times lower (the design working temperature is 1,800 °C, see `README.md`); reality lies
between and must be measured. Build time scales roughly with the number of robots, limited by the
available laser power.

---

## Open questions

1. Which electric laser (or microwave) couples best to LHS-1 and real highland regolith? (bench test)
2. What power and distance does the annealing beam need to prevent cracking, and is a regolith-specific source available?
3. How is layer thickness and bonding between layers verified in real time?
4. What is the minimum total thickness that gives adequate bearing capacity for dome foundations?
5. How do composition variations along the work area change the required energy density?
6. How do dust and abrasion affect the optical window?

---

## Sources (checked 2026-12-05; summaries only)

- ESA PAVER project, CO2 laser 12 kW, 50/100 mm spots: https://nebula.esa.int/node/2515 and Scientific Reports 13:15593 (2023), https://pmc.ncbi.nlm.nih.gov/articles/PMC10570301
- MOONRISE payload, laser melting on a mobile manipulator, ~20 × 20 × 4 mm specimens: https://www.pubmed.gov/36660021/
- Microwave heating of simulants in vacuum (JSC-1A and OPRH3N), Scientific Reports (2023): https://www.nature.com/articles/s41598-023-29030-z
- ESA MICROLITH, layer-by-layer microwave sintering: https://nebula.esa.int/content/microwaves-heating-sintering-regolith-microlith
- Microwave coupling and hotspot behaviour: patent US 11598581 / 12215926 (microwave sintering of regolith)
- Ilmenite content and microwave coupling: Acta Astronautica 2024 (S0094576524000961)
