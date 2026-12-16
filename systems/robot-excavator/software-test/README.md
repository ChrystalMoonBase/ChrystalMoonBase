# CMB Excavator — Software test report (13 Dec 2026)

> **This is a purely software test with self-written simple models. It gives no guarantee about a real test.** Lunar dust, magnetic attraction, seals, wear and almost all real material properties are not in the models. The results are meant to steer design choices and to give experts focused questions, not to prove anything. Nothing here was verified experimentally.

Labels: **[V]** source found, **[E]** own estimate with visible calculation, **[W]** wish or assumption, **[?]** unknown.

The original report was written in Dutch; this is the English repo version. The scripts were not saved; the models are described below and the CSVs hold the outputs.

## Variants compared

Five closed-box chassis, wheels or tracks, centre of gravity in the middle: **V0** narrow/tall (track 1.2 m, CG 0.70 m); **V1** wide/low, six wheels, rigid (2.2 m, 0.40 m, tilt angle 70° **[E]**); **V2** as V1 with 5 cm compliance; **V3** as V1 with 15 cm compliance; **V4** tracks as V1, modelled as 12 rigid contact points.

## Test A: tipping

![Tipping](fig_A_tipping.png)

* Flat-ground tilt angle: 40.6° (V0) vs 70.0° (V1).
* One side subsiding 0.3 m (no rocks): V0 keeps 27.4° margin, wide variants about 62°.
* **A rigid frame is the weak point.** One 0.2 m rock under one wheel: V1 and V4 drop to 3.8°, V0 to 7.2°; with compliance 56.1° (5 cm) and 68.2° (15 cm).
* Rock fields (1000 random fields per scenario): only V3 practically always stable (1.0 rock/m²: median 66.5°, 5th percentile 60.2°, worst 53.4°). Table in [`../stability-and-mobility.md`](../stability-and-mobility.md).
* Impact tipping needs an obstacle hit above about 1.6 m/s; formula from the [UMD ENAE 788X sheets](https://spacecraft.ssl.umd.edu/academics/788XF24/788XF24L06.stability.pdf), checked against their example.

Caveats: the rigid model is the extreme case; points not wheel radii; 60–70° is static; sliding and soil failure not modelled; rock density/height and subsidence are assumptions **[W]**. Loose regolith friction angle is 30–50° [arXiv 2511.08503](https://arxiv.org/pdf/2511.08503), so on a static slope steeper than that the machine slides before it tips.

Files: [`testA_exact_critical_drop.csv`](testA_exact_critical_drop.csv), [`testA2_montecarlo_rocks_sink.csv`](testA2_montecarlo_rocks_sink.csv).

## Test B: pushing with a blade in lunar gravity

![Blade](fig_B_blade_traction.png)

Rankine passive earth pressure on a vertical 1.2 m blade, no wall friction **[E]**; pull = ratio × mass × 1.62 m/s², ratio 0.21 (Apollo rover [V], [arXiv 2205.00839](https://arxiv.org/pdf/2205.00839)) or 0.5 (assumed **[W]**). A 1000 kg machine reaches about 10.3 cm in medium soil (loose 25.0 cm, dense 4.7 cm). Mass for 10 cm depth: 234/967/2352 kg (ratio 0.21), 98/406/988 kg (ratio 0.5). A 66 kg RASSOR-mass machine with 0.5 m blade reaches only 0.8–7.6 cm, which is why NASA uses counter-rotating drums ([KSC-TOPS-7](https://technology.nasa.gov/patent/KSC-TOPS-7)). Rankine is a classical upper-bound style estimate with no loose layer or soil creep: order of magnitude only.

Files: [`testB_blade_depth_vs_mass.csv`](testB_blade_depth_vs_mass.csv), [`testB_mass_needed_vs_depth.csv`](testB_mass_needed_vs_depth.csv).

## Test C: heat and cold of the closed body

![Thermal](fig_C_thermal.png)

Radiation only, box 2.4 × 1.6 × 0.7 m (13.3 m²), surroundings 95 K (Diviner, equator [V]). At ε 0.02, holding −20 °C costs about 60 W or 21.4 kWh per night: 151–238 kg of battery (90–142 Wh/kg) for heating alone. At −40 °C: 43 W, 15.3 kWh, 108–170 kg. ε 0.1: 302 W, 755–1191 kg; ε 0.005: 15 W, 38–60 kg. Day: 215 W (ε 0.02) up to 1074 W (ε 0.1) inward leak at 393 K surface with the body at 40 °C. Not modelled: conduction via wheels and ground, solar absorption, electronics heat, cool-down, hibernation.

Files: [`testC_night_energy.csv`](testC_night_energy.csv), [`testC_hold_power_vs_temperature.csv`](testC_hold_power_vs_temperature.csv).

## Test D: dust routes (series survival, illustrative)

![Dust routes](fig_D_dust_routes.png)

Series arithmetic, not dust physics. Assumed **[W]**: X (motor in wheel) 6 rotating seals + 6 connectors + 6 pivot bearings; Y (magnetic coupling, pivot suspension) 6 pivot bearings + 6 static welds; Z (magnetic coupling, flexure suspension) 6 welds only. A weld counts 10× lighter, the arm hatch 3× heavier, same in all. At 1 % failure per interface the body survives with probability 0.81 (X), 0.91 (Y), 0.96 (Z); at 5 %: 0.34, 0.61, 0.83. The arm hatch remains in every variant and is then the biggest risk. The test does **not** say how likely seals fail, whether magnets attract dust, how much torque a coupling transmits, or whether 15 cm of flexure works in the cold.

File: [`testD_series_survival_illustrative.csv`](testD_series_survival_illustrative.csv).

## Honesty notes

* The first tipping model used too small a support polygon (flat-ground check: expected 40.6° and 70.0°, got 23° and 53°); it was fixed and the intermediate results discarded. Invalid files are not included in this repo.
* A first series with a linear approximation at large angles was not used.

## Sources

[Diviner temperature sheet](https://science.nasa.gov/wp-content/uploads/2024/01/lrolitho7temperaturevariation27may2014.pdf) · [AGU Diviner](https://agu.confex.com/agu/fm15/webprogram/Paper59740.html) · [arXiv 2205.00839](https://arxiv.org/pdf/2205.00839) · [LANCE blade NTRS 20130012987](https://ntrs.nasa.gov/api/citations/20130012987/downloads/20130012987.pdf) · [RASSOR KSC-TOPS-7](https://technology.nasa.gov/patent/KSC-TOPS-7) · [UMD stability](https://spacecraft.ssl.umd.edu/academics/788XF24/788XF24L06.stability.pdf) · [arXiv 2209.06927](https://arxiv.org/pdf/2209.06927) · [Springer s11214-025-01164-8](https://link.springer.com/article/10.1007/s11214-025-01164-8) · [EBSCO Lunokhod](https://www.ebsco.com/research-starters/history/soviet-rover-lunokhod-1-lands-moon) · arXiv 2511.08503 · NTRS 20220018853 · ABSL SPW 2024 (battery limits).
