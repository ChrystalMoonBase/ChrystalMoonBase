# CMB Ferry — Software test (13 Dec 2026)

> **Purely software, simple models. No guarantee about a real test.** Dimensions and masses are assumptions **[W]**: six wheels, wheelbase 2.4 m, track 2.0 or 2.4 m, body 400 kg with centre of gravity 0.45 m high, load bed 2.0 m long hinged at the rear (0.7 m above ground), load 0–1000 kg. Labels: [V] source, [E] estimate, [W] assumption.

## Test G1 — tipping with a raised bed (geometry, rigid body)

[`testG1_ferry_tipping_bed_geometry.csv`](testG1_ferry_tipping_bed_geometry.csv). The load is assumed to stay in the bed (conservative: real material would slide out at some bed angle, **[?]**). Track 2.0 m, rigid frame:

Maximum slope with the **nose uphill** (bed raised backwards, rear tips first):

| Bed angle | empty | 300 kg | 600 kg | 1000 kg |
|---|---|---|---|---|
| 0° | 69.4° | 58.2° | 53.7° | 50.7° |
| 20° | 69.4° | 51.4° | 44.6° | 40.3° |
| 40° | 69.4° | 44.6° | 35.4° | 29.9° |
| 50° | 69.4° | 41.2° | 30.9° | 24.7° |

Maximum cross slope (roll): 65.8° empty; with 1000 kg and the bed at 50° 37.8°.

**Reading:** a full bed raised to 50° on a slope tips backwards at about 25° (1000 kg) **[E]**. Tipping the bed is only safe on level ground or with the nose downhill. Soil friction angles of 30–50° ([arXiv 2511.08503](https://arxiv.org/pdf/2511.08503)) mean the ground itself slides near these values, so the practical rule is: **tip only on level, firm ground.** Dropping standard canisters avoids raising the centre of gravity: a point in favour of the canister option **[E]**.

## Test G2 — rock fields

300 random rock fields per scenario, one side subsiding 0–0.3 m in half of them (same model as the Excavator test; assumptions in [`../../robot-excavator/software-test/README.md`](../../robot-excavator/software-test/README.md)). [`testG2_ferry_rockfields.csv`](testG2_ferry_rockfields.csv).

| Variant | P(margin < 30°), 0.3 rocks/m² | P(margin < 30°), 1.0 rocks/m² | 5th percentile, 1.0 rocks/m² |
|---|---|---|---|
| Rigid, loaded CG 0.8 m | 0.400 | 0.767 | 1.6° |
| Compliant 15 cm, loaded CG 0.8 m | 0.000 | 0.000 | 45.0° |
| Compliant 15 cm, loaded CG 1.0 m | 0.000 | 0.000 | 36.7° |
| Compliant 15 cm, empty CG 0.55 m | 0.000 | 0.000 | 57.6° |

**Reading:** as for the Excavator, a rigid frame on six wheels is unsafe in rock fields; about 15 cm of compliance keeps the margin above 30° even loaded. A high centre of gravity (1.0 m) still costs about 8° at the 5th percentile. Points rather than wheel radii are used, so large wheels would do better.

## Not tested yet

Slope driving with slip, soil failure under the wheels, canister pick-up forces, wheels versus legs with snowshoe feet under load (see the Excavator round-2 report, Test E: model too crude to decide).
