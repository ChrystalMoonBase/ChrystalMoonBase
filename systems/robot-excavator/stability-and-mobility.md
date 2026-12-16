# CMB Excavator — Stability and mobility

**Software only, no guarantee.** Models and limits: [`software-test/README.md`](software-test/README.md).

## Requirement **[W]**

The machine should not roll over when ground subsides or it meets rocks. 60–70° tilt margin, "like a bus". This is not slope-driving.

## Geometry **[E]**

On flat ground the static tilt angle is `atan((B/2)/h)`, with track `B` and centre-of-gravity height `h` (formula: [UMD ENAE 788X stability lecture](https://spacecraft.ssl.umd.edu/academics/788XF24/788XF24L06.stability.pdf), same family of formulas).

| Variant | Track B | CG height h | Flat tilt angle |
|---|---|---|---|
| V0 narrow/tall (reference) | 1.2 m | 0.70 m | 40.6° |
| V1 wide/low | 2.2 m | 0.40 m | 70.0° |

Allowed one-sided subsidence before tipping (exact rigid-body formula): 0.78 m (V0) vs 2.07 m (V1) on flat ground. See [`software-test/testA_exact_critical_drop.csv`](software-test/testA_exact_critical_drop.csv).

## Rocks: a stiff frame loses the margin **[E]**

One rock of 0.2 m under one wheel, rigid six-wheel frame: margin falls to 3.8° (V1). A rigid frame on more than three wheels balances on a diagonal as soon as one wheel is higher. With compliance of 15 cm, the margin stays at 56–68°. Monte Carlo (1000 random rock fields per scenario, rocks and subsidence are assumptions **[W]**):

| Variant | P(margin < 30°), 0.3 rocks/m² | P(margin < 30°), 1.0 rocks/m² |
|---|---|---|
| V0 narrow/tall | 0.578 | 0.990 |
| V1 wide/low, rigid | 0.476 | 0.723 |
| V2 compliant 5 cm | 0.002 | 0.096 |
| V3 compliant 15 cm | 0.000 | 0.000 |
| V4 tracks (12 rigid contact points) | 0.528 | 0.699 |

Figure: [`software-test/fig_A_tipping.png`](software-test/fig_A_tipping.png). Caveats: points not wheels (big wheels bridge small rocks), static only, no sliding or soil failure.

## Soil friction limits **[V]**

Loose regolith friction angle is 30–50° ([arXiv 2511.08503, Table VIII](https://arxiv.org/pdf/2511.08503)). On a static slope steeper than that the machine slides before it tips; a 60–70° tilt margin does not mean a 60–70° climbing ability.

## Impact **[V]**

Pitch-over speed limit from the UMD sheets: `V = sqrt(2g(sqrt(x²+h²) − h))`. For our chassis only collisions above about 1.6 m/s with a firm obstacle are dangerous **[E]**. The Excavator is far slower.

## Wheels, tracks or legs? **[?]**

| Option | For | Against | Source |
|---|---|---|---|
| Wheels | Fewest moving parts; single sealed hub per wheel; software test best | Can bog down in loose soil | [Yoshida et al., ICRA 2010](https://ewh.ieee.org/conf/icra/2010/workshops/PlanetaryRovers/05-Yoshida-Traction/Yoshida-Traction.pdf) |
| Tracks | Higher slope-climbing and bump-crossing (if track is longer than the bump wavelength) | Higher mass and energy, more complexity, risk of track jamming | same |
| Legs with snowshoe feet (CMB8LF style; founder's proposal) | Large foot plates (CMB8LF: 400 × 150 mm, "no sinkage in 1/6 g" still **[unverified, needs test]**, see [`../robot-cmb8lf/README.md`](../robot-cmb8lf/README.md)) lower ground pressure; legs can step out of soft soil: a walker reached 40° sand slopes in one test ([Yoshida 2011 abstract](https://ewh.ieee.org/conf/icra/2011/workshops/SpaceRobotics/abstracts/Abstract_Yoshida.pdf)) | Many joints, each a dust route; pushing a tonne means every joint carries peak load; grip while pushing (foot sliding backward without slipping) is unproven | reasoning **[E]**; kept as a serious option **[?]** |

Conclusion for now: **wheels**, legs as an alternative to be tested. This is a question for experts. We have no evidence that legs survive dust better than a single sealed wheel hub; the simple series-survival model suggests more rotating interfaces lower the survival probability.

Yutu-2, the longest-lived lunar rover (71 lunar days, 1,613 m by 2024), had soil clods stick to its wheel mesh ([astronomy.com](https://www.astronomy.com/science/rovers-on-wheels/) for Lunokhod background; Yutu-2 detail from Science Robotics 2022 via astronomy.com, not re-checked in this session **[?]**).
