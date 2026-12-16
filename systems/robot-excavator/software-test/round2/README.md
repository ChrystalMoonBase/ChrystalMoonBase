# CMB Excavator — Software test, round 2 (13 Dec 2026)

> **Purely software, simple self-written models. No guarantee about a real test.** Almost every input below is an assumption **[W]** (soil, emissivity, hazard rates). The tests show how outcomes *depend* on assumptions and give experts focused questions. Nothing was verified experimentally. Round 1 is in [`../README.md`](../README.md).

Labels: **[V]** source, **[E]** own estimate with visible calculation, **[W]** assumption, **[?]** unknown. Fleet and Ferry tests of the same round: [`../../../robot-fleet/software-test/`](../../../robot-fleet/software-test/) and [`../../../robot-ferry/software-test/`](../../../robot-ferry/software-test/).

## Test E — grip of wheels, tracks and snowshoe legs when pushing

Model: Mohr–Coulomb shear thrust `(c·A + W·tanφ)` with a Janosi–Hanamoto displacement factor, minus an assumed motion-resistance coefficient. Soil parameters were drawn from assumed ranges **[W]** (all listed in the CSV: [`testE_traction_wheels_tracks_legs.csv`](testE_traction_wheels_tracks_legs.csv)). Contact areas **[W]**: six wheels 0.48 m², two tracks 2.2 m², six snowshoe feet 0.36 m² (400 × 150 mm, as in the CMB8LF README, itself still **[unverified]**).

Median net pull ÷ weight (5 % / 50 % / 95 % over the assumed ranges): wheels 0.27 / 0.62 / 1.09; snowshoe legs 0.51 / 0.85 / 1.31; tracks 0.44 / 1.17 / 3.01. Ground pressure at 1000 kg: tracks 0.74 kPa, wheels 3.4 kPa, legs 4.5 kPa.

> **Do not read these absolute values.** They are about 3× the ratio of **0.21** that is cited for lunar wheeled vehicles ([arXiv 2205.00839](https://arxiv.org/pdf/2205.00839), quoting Wilkinson and DeGennaro 2007). The model has no sinkage, no bulldozing resistance and no soil failure, so it overestimates in every configuration. Only the **order** (tracks > legs > wheels, driven mostly by contact area and by my assumed resistance coefficients) says anything, and even that order is an artefact of those assumptions. **Result: this model cannot settle wheels vs legs.** A real answer needs terramechanics tests with a foot plate that slides backward under load, in lunar gravity.

## Test F — magnetic coupling through the wall

Model: two rings of 16 rectangular blocks (25 × 25 × 10 mm, remanence 1.2 T assumed), face magnetic charges, energy summed over rotation angle, torque from its slope ([`testF_*.csv`](.), [`figF_magnet_coupling.png`](figF_magnet_coupling.png)). **Not validated against a published coupling; order of magnitude only. No steel back-iron, no temperature effect, no eddy currents.**

![Magnet coupling](figF_magnet_coupling.png)

* About 80 N·m peak torque at a 5 mm gap for 1.5 kg of magnets, about 53 N·m per kg of magnet. Falls to about 20 N·m at 20 mm.
* **Dust:** if a dust layer of 4 mm builds up on both faces (gap 13 mm), torque is 47 % of clean; 1 mm each leaves 81 %.
* Required per-wheel torque for pushing, six wheels of radius 0.4 m: 23 N·m (pull 340 N) to 54 N·m (810 N). With **no gearbox** in the wheel module, magnets of about 0.4–1.0 kg per wheel would be needed; with a **36:1 gearbox in the wheel module** only about 0.6–1.5 N·m must cross the wall (about 10–30 g of magnet).
* So the question is not whether magnets can carry the torque, but whether the **exposed gearbox** in the wheel module survives dust (layout A in [`../../architecture.md`](../../architecture.md)).
* Magnetic dust ([SpaceDaily](https://www.spacedaily.com/reports/Magnets_Might_Foil_Moondust.html)) attracted to the coupling faces is **not modelled** beyond the layer thickness.

## Test I — one full lunar day and night

Lumped body, equator, sun elevation `asin(sin)` over 29.53 days, ground at most the radiative equilibrium and at least 95 K, body thermal mass 6×10⁵ J/K **[W]**, interior heat 60 W by day. [`testI_day_night_cycle.csv`](testI_day_night_cycle.csv), [`testI2_hibernation_strategies.csv`](testI2_hibernation_strategies.csv).

* No radiator: body reaches about 195 °C by day (ε 0.02). With 0.5 m² radiator about 101 °C; **1.5 m² keeps it at about 40 °C** (ε 0.02; higher ε values were run only for the heating energies below).
* Heater energy per lunar day, ε 0.02, radiator 1.5 m²: hold −20 °C 14.4 kWh; hold −40 °C 7.3 kWh; **hibernation: 0 kWh** (body never drops below −75 °C because of its thermal mass).
* ε 0.05: hold −20 °C 48 kWh, −40 °C 31 kWh, hibernate to −80 °C 10 kWh, to −120 °C 0.
* ε 0.10: hold −20 °C 106 kWh, hibernate to −120 °C 6.9 kWh.
* **Take-away:** the battery is set by emissivity and by how cold the batteries may get. Dust raises solar absorptance and emissivity of the shell (Apollo radiator absorptance rose from 0.07 to 0.35–0.45, see [`../../dust-and-materials.md`](../../dust-and-materials.md)), which can move a design from the cheap to the expensive case. Whether Li-ion cells and electronics tolerate −80…−120 °C is **[?]** (research: NASA Glenn, [NTRS 20240004406](https://ntrs.nasa.gov/citations/20240004406)).
* Limits: one thermal node, no conduction through wheels, sun on the sides ignored, louver and radiator crude.

## Test K — which assumption matters most (one-at-a-time)

[`testK_sensitivity_oat.csv`](testK_sensitivity_oat.csv). Swing over base value:

* Night-heating battery (185 kg base): emissivity 4.75, shell area 0.83, battery Wh/kg 0.71, hold temperature 0.46, surroundings 0.10.
* Blade depth (10.3 cm base): machine mass 1.77, soil cohesion 1.21, pull ratio 1.21, blade width 0.73, friction angle 0.46, density 0.07.
* Flat tilt angle (70°): centre-of-gravity height 0.25, track 0.17.
* Mass needed to push a 1 t heap (2381 kg base): heap size 1.5, heap friction 1.0, pull ratio 0.98.

**Priority questions for experts:** (1) shell emissivity/absorptance after dust; (2) soil cohesion and the real pull ratio; (3) how cold the battery may be allowed to get.

## Test L — dust hazard by design (sealed body, 20 years)

![Dust hazard](figL_dust_hazard.png)

Per-interface yearly hazard drawn log-normal (median 1 %/yr, σ 1) **[W — unknown]**; fatal weights: rotating seal 1, connector 1, static weld 0.1, arm hatch 3 **[W]**. Median chance the sealed body is intact after 20 years: wheels + magnetic coupling, no arm 89 %; legs with magnetic-coupled hips 73 %; wheels + magnetic coupling with arm hatch 49 %; tracks 40 %; wheels with rotating seals 8 %; legs with rotating hip seals 4 %. Expected failed limb interfaces (replaceable) in 20 years: 1.2 (6 wheels) to 4.8 (24 leg joints or tracks), median.

* **The decisive number is the count of penetrations through the sealed wall**, not "wheels versus legs". Legs with magnetically coupled hips beat wheels with rotating seals.
* The arm hatch costs more body life than anything else except rotating seals.
* Replaceable limbs turn leg joint failures into a **spares** question (24 interfaces at 1 %/yr gives about 5 failed joints per robot per 20 years, median; p90 17), which needs spare legs and a robot able to swap them.
* [`testL_dust_hazard_by_design.csv`](testL_dust_hazard_by_design.csv), [`testL2_years_to_half_body_loss.csv`](testL2_years_to_half_body_loss.csv). Hazard values are not measured by anyone; this is a ranking tool.

## What round 2 does and does not settle

* Settled by reasoning: nothing physical. The tests rank concepts under stated assumptions.
* Not settled: wheels vs snowshoe legs under load (model too crude, see Test E).
* Supported (weakly): fewer wall penetrations; gearbox outside the wall with a small magnet coupling; a radiator of order 1 m² plus hibernation; blade depth limited by mass and cohesion.
