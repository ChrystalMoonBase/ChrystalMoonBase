# CMB Ferry — all-terrain hauler

**Chrystal Moon Base · Phase 0.2**
**Status:** Concept proposal, version 2 (13 Dec 2026). No prototype exists. Open questions, not specifications.
**Licence:** CC0 (documents) · CERN-OHL-S-2.0 (hardware designs)
**Supersedes:** [`ORIGINAL-CONCEPT-2026-07-20.md`](ORIGINAL-CONCEPT-2026-07-20.md) (kept; original options listed below).

Labels: **[V]** source linked, **[E]** own estimate, **[W]** wish/assumption, **[?]** unknown. Software calculations are purely software and give no guarantee about a real test.

## Correction to the original concept

The original said the Ferry runs only on sintered paths. **That was wrong.** The Ferry is an all-terrain vehicle that drives everywhere; it must simply never drive into a hole **[W: founder, 13 Dec 2026]**. It only has to carry weight and drive.

## Role

The Ferry moves what the Excavator loosens: regolith, sintered parts, modules, spares, ISRU feedstock. By the fleet ratio (a wish, not a fixed number) each Excavator has **two Ferries**, and all robots share identical electronic hardware ([`../robot-fleet/README.md`](../robot-fleet/README.md)).

Charging: no laser receiver; the Ferry drives back and forth to a charging point (see [`../robot-fleet/README.md`](../robot-fleet/README.md)).

## Requirements **[W]**

1. Drives over any terrain; never into a hole. Perception is a **network task** (see below).
2. Carries load; speed is irrelevant.
3. Robust, dust-tolerant: same philosophy as the Excavator (sealed body, replaceable wheel modules). Shared wheel module is a proposal **[?]**.
4. 100 % electric, hibernation, heated key zones.

## Open design questions **[?]**

| # | Question | Original option kept |
|---|---|---|
| 1 | Does it tip its bed (tipper), or deposit standard canisters? | Standard canister: one shared interface for Ferry, octopods and Excavator |
| 2 | How is it loaded: Excavator arm, Excavator pushing onto a lowered bed, or self-loading scoop/conveyor? | "Ferry loads itself" (original) |
| 3 | Tipping stability with a raised centre of gravity during tipping on a slope | — |
| 4 | Wheels vs legs with snowshoe feet | Wheels (original), octopod fallback |
| 5 | Range and swappable packs | open (original) |
| 6 | Octopod hand compatibility with the canister | open (original) |

## Mobility **[E]**

Static flat-ground tilt angle `atan((B/2)/h)` (rigid body; formula family of the [UMD ENAE 788X sheets](https://spacecraft.ssl.umd.edu/academics/788XF24/788XF24L06.stability.pdf)):

| CG height h \ track B | 1.6 m | 2.0 m | 2.4 m | 3.0 m |
|---|---|---|---|---|
| 0.5 m | 58.0° | 63.4° | 67.4° | 71.6° |
| 0.7 m | 48.8° | 55.0° | 59.7° | 65.0° |
| 0.9 m | 41.6° | 48.0° | 53.1° | 59.0° |
| 1.1 m | 36.0° | 42.3° | 47.5° | 53.7° |

Source: [`../robot-fleet/calculations/ferry_static_tip_angle.csv`](../robot-fleet/calculations/ferry_static_tip_angle.csv). A loaded Ferry has a higher centre of gravity, and a tipped bed raises it further; the rock-compliance result from the Excavator software test (compliance of about 15 cm keeps the margin in rock fields, a rigid frame does not) is likely to apply, but was **not** simulated for the Ferry **[?]**. See [`../robot-excavator/stability-and-mobility.md`](../robot-excavator/stability-and-mobility.md).

## Never into a hole: seeing it **[E]**

Holes are hardest to see from low and far away. A hole 0.5 m deep hides a strip of floor behind its edge of `x·d/h`:

| Camera height | at 10 m | at 50 m | at 250 m |
|---|---|---|---|
| 1.5 m | 8.5°, 3.3 m hidden | 1.7°, 16.7 m | 0.3°, 83 m |
| 5 m | 26.6°, 1.0 m | 5.7°, 5.0 m | 1.1°, 25 m |
| 10 m | 45°, 0.5 m | 11.3°, 2.5 m | 2.3°, 12.5 m |

(angle = grazing angle to the floor behind the edge). Source: [`../robot-fleet/calculations/hole_viewing_geometry.csv`](../robot-fleet/calculations/hole_viewing_geometry.csv). Heights are examples; the mast-pod is about 35 m high in the repo. Horizon over a flat Moon: 2.3 km from 1.5 m, 4.2 km from 5 m, 5.9 km from 10 m.

**Consequence:** a Ferry's own low cameras are not enough to find holes at distance; **height and neighbours help**. Hence the network design below.

## Network sensing **[W]**

Every robot, the mast-pod and the sinters carry eyes and sensors and watch each other. The mast-pod adds a view from height and turns slowly with the sun (about 0.51°/h, one full scan per lunar day), rescanning the surroundings and building an ever more detailed, renewed map **[W]**. Caveats **[E]**: detail drops with distance; sun-based imaging works only by day (lidar for night); a rotating mast is a mechanism in dust; repeated scans need fixed reference points; each robot must still be safe on its own; use different sensor types (low-sun blind spots); dust on lenses (NASA's Electrodynamic Dust Shield removed regolith from glass and radiator surfaces on the Moon, Blue Ghost Mission 1 **[V]**). Comparing before/after images detects change: NASA orbital pairs reveal new craters ([LROC](https://lroc.asu.edu/posts/943)); subsidence could be flagged the same way **[?]**.

Lunokhod lesson **[V, secondary]**: poor visibility and low sun made driving into a crater wall possible; Lunokhod 2 ended with a lid-closing dust accident. Perception at a low sun angle remains the weak point.

## Wheels, legs, dust

Same trade-off table as the Excavator: [`../robot-excavator/stability-and-mobility.md`](../robot-excavator/stability-and-mobility.md). No evidence yet that either wins against dust **[?]**.

## Indicative BOM and wiring

Same architecture as the Excavator: sealed body, six wheel modules, magnetic-coupling concept, two computers, isolated batteries, CAN bus. Differences: no tool, a load bed (tipper or canister coupling), a load/tilt sensor set. See [`../robot-excavator/BOM.md`](../robot-excavator/BOM.md) and [`../robot-excavator/wiring.md`](../robot-excavator/wiring.md). No prices stated.

| # | Module | Qty | Label |
|---|---|---|---|
| 1 | Sealed body | 1 | [W] |
| 2 | Wheel module (replaceable) | 6 | [W] |
| 3 | Drive motors + magnetic couplings | 6 | [?] |
| 4 | Load bed with tipping actuator **or** canister coupling | 1 | [?] |
| 5 | Battery packs, isolated | ≥ 2 | [W] |
| 6 | Heaters, radiator | n | [?] |
| 7 | Dual computers, CAN controllers | 2 / 6 | [W] |
| 8 | Sensors (stereo, lidar, tilt, load cells) | n | [W] |

Original concept (standard canister idea, octopod fallback, timeline): [`ORIGINAL-CONCEPT-2026-07-20.md`](ORIGINAL-CONCEPT-2026-07-20.md).
