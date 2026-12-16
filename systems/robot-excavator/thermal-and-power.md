# CMB Excavator — Thermal and power

**Software only, no guarantee.** Radiation-only model of a closed box; see [`software-test/README.md`](software-test/README.md). Not in the model: conduction through wheels and ground, solar absorption, electronics self-heating, cool-down transient.

## Environment **[V]**

Equatorial surface about 387–397 K at noon and about 95 K before sunrise; permanently shadowed polar craters below 40 K (LRO Diviner: [AGU abstract](https://agu.confex.com/agu/fm15/webprogram/Paper59740.html), [NASA LRO sheet](https://science.nasa.gov/wp-content/uploads/2024/01/lrolitho7temperaturevariation27may2014.pdf)). Non-polar night lasts about 354 h (NASA Glenn, [NTRS 20260006503](https://ntrs.nasa.gov/api/citations/20260006503/downloads/260730_IEEE_PEASA_Holler.pdf)).

## Hibernation **[V]**

NASA Glenn and others are studying passive lunar-night survival of lithium-ion cells: isolate the battery from the bus and let cells freeze down to about 50 K, then heat them back at dawn ([NTRS 20240004406](https://ntrs.nasa.gov/citations/20240004406); [NTRS 20210026571](https://ntrs.nasa.gov/citations/20210026571)). Common 18650 cells are reported to tolerate it, but "success depends on safely restoring the power system at lunar dawn" ([NASA slides](https://ntrs.nasa.gov/api/citations/20210011101/downloads/Battery%20Hibernation%203-8-21.pdf)). This is research, not a qualified practice **[?]**.

Our earlier numbers assumed the cells must be held warm. If hibernation works, the night heating energy below shrinks dramatically. Both cases are kept.

Conventional limits **[V]**: cells not recommended below −20 °C (ABSL, SPW 2024); JPL targets 175–225 Wh/kg at −40 °C ([JPL poster](https://www.jpl.nasa.gov/site/research/media/posters/2021/R21219p.pdf): best JPL low-temperature Li-ion operates down to about −60 °C; RHUs are the mass-efficient heat source on Mars rovers).

## Holding the box warm over one night (no hibernation) **[E]**

Assumed box 2.4 × 1.6 × 0.7 m (13.3 m²), surroundings 95 K. Effective emissivity ε of the outer shell is an assumption **[W]**.

| ε | Hold −20 °C | Energy per night | Battery for heating only (90–142 Wh/kg) |
|---|---|---|---|
| 0.005 | about 15 W | — | 38–60 kg |
| 0.02 | about 60 W | 21.4 kWh | 151–238 kg |
| 0.1 | 302 W | — | 755–1191 kg |

Hold at −40 °C instead: 43 W, 15.3 kWh, 108–170 kg (ε 0.02). **The battery is driven by heating, not driving** (driving needs 10–25 W). Figures: [`software-test/fig_C_thermal.png`](software-test/fig_C_thermal.png).

## Day **[E]**

Radiation inward at 393 K surface with the box at 40 °C: 215 W (ε 0.02) up to 1074 W (ε 0.1). Cooling by day is a requirement.

## Gap: heat rejection and dust **[?]**

A box that insulates well against cold also traps electronics heat by day, so it needs a radiator. Apollo rovers lost radiator performance through dust: radiator solar absorptance rose from 0.07 to 0.35–0.45 (TFAWS 2024 paper), and Lunokhod 2 overheated after closing its lid dumped dust on the radiator ([EBSCO-level background; secondary sources, not re-verified here]). A dust-shielded, dust-wiped or electrodynamically cleaned radiator is an open design item. NASA's Electrodynamic Dust Shield removed regolith from glass and radiator surfaces on the Moon (Blue Ghost Mission 1) **[V, details in the dust file]**.

## Power concept **[W]**

Fully onboard battery, charged at the garage/pod (the original concept rejected power beaming at about 25 % round trip; kept). Passive emergency GaAs panel is an original option.
