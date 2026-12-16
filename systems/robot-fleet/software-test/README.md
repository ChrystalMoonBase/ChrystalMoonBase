# CMB fleet — Software tests (13 Dec 2026)

> **Purely software, toy models. No guarantee about a real test.** All numbers are wishes or assumptions **[W]**, in line with the rule that fleet numbers are wishes. Labels: [V] source, [E] own estimate, [W] assumption, [?] unknown.

## Test H — can the robots see a hole in time, and do more watchers help?

[`testH1_lidar_hole_detection_range.csv`](testH1_lidar_hole_detection_range.csv), [`testH2_camera_shadow_cue.csv`](testH2_camera_shadow_cue.csv), [`testH3_network_detection.csv`](testH3_network_detection.csv).

**H1 (lidar, toy criterion):** a hole is "seen" when at least two lidar rings fall inside it, so the range is roughly depth ÷ angular step. For a 0.3 m deep hole, a sensor 1.5 m high and 0.25° steps: about 70 m; for a mast of 35 m: 94–238 m **[E]**. At 0.2 m/s the Ferry needs only about 4 m of warning **[E]**, so range is not the problem; **reliability is**.

**H2 (camera shadow cue):** over a lunar day, a shallow hole (0.1 m) casts a recognisable shadow for only a fraction of the time (probability 0.21–0.58 of a usable cue). Shadows vanish at high sun, which makes lidar and a second sensor type necessary **[E]**.

**H3 (network):** one Ferry plus *n* other robots watching, each with a 97 % working sensor and 25 % line-of-sight blocking **[W]**, and a chance ρ that every viewer is blind at once (glare, dust cloud, common software fault).

![Network detection](figH_network_detection.png)

* With ρ = 0, detection reaches about 100 % with 2+ watchers. With ρ = 2 % it saturates near 98 %, with ρ = 10 % near 90 %.
* **The limit is the shared blind spot, not the number of watchers.** That is the case for *diverse* sensor types (lidar + camera + radar/ultrasound + wheel-load sensing) in every robot, even though the electronics are identical across the fleet: identical hardware shares failure modes, so the diversity must sit inside each robot's sensor set. This also follows from the idea that every robot, the mast-pod and the sinters watch each other.
* Caveat: the mast adds little only because the self-lidar success is assumed 0.97.

> **No schedule is promised (founder, 13 Dec 2026).** Sintering and melting speed will vary from place to place with composition and conditions, so the project deliberately plans no time. What is done must be done as well as possible: after 2 months there may be a 2 m strip of good floor, after a year a football field, we will see. The years below are only *what-if scenarios for comparing fleet sizes and speeds*, never a forecast.

## Test J — how long to level 20.0 ha? (fleet size, speed, failures)

[`testJ_fleet_leveling_time.csv`](testJ_fleet_leveling_time.csv), 216 scenarios. Assumptions **[W]**: 20.03 ha (505 m diameter read as a circle), average cut/fill depth 1/3/10 cm, soil density 1600 kg/m³, only half the volume must be hauled (the rest is cut-to-fill nearby), 50 % duty (night and hibernation), Excavator pushes a 1 t heap 20 m, Ferry carries 1 t over 100 m, speeds 1/10/100 m/h for both, weekly failure steps, annual failure rate 0 / 5 / 20 % with or without spares.

Median years without failures (100 m/h / 10 m/h / 1 m/h):

| Fleet (E + F) | depth 1 cm | depth 3 cm | depth 10 cm |
|---|---|---|---|
| 1 + 1 | 0.92 / 7.5 / 73 | 2.75 / 22.5 / — | 9.15 / 75 / — |
| **1 + 2 (the wish)** | **0.46 / 3.75 / 37** | **1.38 / 11.3 / —** | 4.58 / 37.5 / — |
| 1 + 3 | 0.31 / 2.5 / 24 | 0.92 / 7.5 / 73 | 3.06 / 25 / — |
| 2 + 4 | 0.23 / 1.9 / 18 | 0.69 / 5.6 / 55 | 2.29 / 18.8 / — |
| 3 + 6 | 0.15 / 1.25 / 12 | 0.46 / 3.75 / 37 | 1.54 / 12.5 / — |

"—" means more than 80 years in the model.

**With failures** (1 + 2, 3 cm, 10 m/h): 5 %/yr without spares: 60 % of runs never finish within 80 years; 20 %/yr: 100 %. With 1 spare Excavator + 2 spare Ferries at 20 %/yr: still 87 % never finish at 10 m/h, but at 100 m/h only 3 % (and 39 % without spares).

**Reading:**
* The founder's "slow but sure" holds for a single machine's speed, but **the total job time scales almost inversely with speed**: at 10 m/h and 3 cm average depth the job takes about 11 years, at 1 m/h longer than the model horizon. Whether that is acceptable depends on the actual earth-moving requirement, which is an open question.
* Doubling the number of Ferries halves the time while the Excavator is not the bottleneck; 1 Excavator : 2 Ferries is balanced at 100 m/h **[E]** (Excavator 1.94 t/h, Ferry 0.40 t/h with 100 m haul, so 5 Ferries would be needed to match one Excavator at 100 m/h and 100 m haul: the Ferry is the bottleneck in this model).
* Failure rate dominates for slow fleets: slow machines mean a long exposure.
* **Depth is the biggest lever**: reducing the average cut/fill depth from 10 cm to 1 cm cuts the time tenfold. Site selection (the flattest 20 ha) matters more than any robot detail **[E]**.
* Caveat: the model has no travel between work sites, no waiting for the sinters, no rocks, no charging. It gives orders of magnitude only.

## Open questions this raises
1. What average cut/fill depth is acceptable? (1 cm and 10 cm differ tenfold in time.)
2. Is 1 : 2 the right Excavator : Ferry ratio? In this model the Ferry limits the rate at 100 m haul.
3. What is the real failure rate per machine per year, and how many spares does the pod hold? (Compare the dust-hazard model in [`../../robot-excavator/software-test/round2/README.md`](../../robot-excavator/software-test/round2/README.md).)
