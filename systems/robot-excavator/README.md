# CMB Excavator ("Bobcat") — sealed, slow, robust

**Chrystal Moon Base · Phase 0.2**
**Status:** Concept proposal, version 2 (13 Dec 2026). No prototype exists. Open questions, not specifications. All numbers below are goals, estimates or software-test results unless a source is linked.
**Licence:** CC0 (documents) · CERN-OHL-S-2.0 (hardware designs)
**Supersedes:** [`ORIGINAL-CONCEPT-2026-07-20.md`](ORIGINAL-CONCEPT-2026-07-20.md). Per the publishing rule, the original choices are **kept** and listed as "original option" next to the new design; nothing is deleted.

> **Software tests only.** The calculations in [`software-test/`](software-test/) are our own simplified models. They are purely software and give **no guarantee** about a real test. They exist to steer design choices and to give experts focused questions.

## Evidence labels used in this folder

| Label | Meaning |
|---|---|
| **[V]** | Source found and linked |
| **[E]** | Own estimate; the calculation is visible |
| **[W]** | Wish, goal or assumption of the project |
| **[?]** | Unknown; a question for experts |

---

## What the Excavator is for

Four things, all close to the ground: **level, dig, loosen, push**. It does **not** haul. Material is moved by the [CMB Ferry](../robot-ferry/README.md). By the fleet ratio (a wish, not a fixed number), one Excavator works with two Ferries; all robots share identical electronics; see [`../robot-fleet/README.md`](../robot-fleet/README.md).

It works step by step directly in front of itself. Sintering robots (CMB8LF) stand on firm ground and harden the plateau once it is level. **[?]** Where the first firm ground comes from, before any plateau is sintered, is an open question.

## Requirements (from the project founder, 13 Dec 2026) **[W]**

1. **Robustness is the single most important property.** Dust must not be able to cause failure.
2. A box on wheels or tracks. Wheels are favoured by our reasoning and software test; not finally chosen.
3. The dig arm, **if one is kept**, fits completely inside the body, protected, and comes out only on site. Whether an arm is needed at all is open (see below).
4. It is in contact with the lunar surface its whole life. Unlike the CMB8LF it has no "free space" (legs lifting the body off the ground), so it must be manoeuvrable and very stable.
5. Tilt margin of 60–70° (like a bus): the machine must not roll over when ground subsides. This is a **tilt margin**, not a slope-driving requirement.
6. 100 % electric. A heavy battery is welcome as ballast.
7. Hibernation and heated key zones, like the CMB8LF.
8. **Only the wheels are replaceable** (as modules). The rest is a sealed black box with no repair tools on the robots. Motors never touch the outside.
9. Speed is irrelevant ("slow but sure": 1 or 100 m/h). It must be able to push about a tonne of lunar soil.
10. Lifetime: **[W]** decades per machine as goal; **[?]** whether any machine can achieve that. Provable target is years. See [`open-questions.md`](open-questions.md).

## Design in one page

| Aspect | Proposal | Label | Details |
|---|---|---|---|
| Body | Sealed, life-limited "black box"; failed body = retire and replace | [W] | [`architecture.md`](architecture.md) |
| Drive | Motors inside the sealed body; torque across the wall by magnetic coupling | [?] coupling feasibility | [`architecture.md`](architecture.md) |
| Wheels | Replaceable modules on a static axle stub | [W] | [`architecture.md`](architecture.md) |
| Suspension | Bearingless compliant (flexure) suspension, about 15 cm compliance | [E] from software test | [`stability-and-mobility.md`](stability-and-mobility.md) |
| Chassis | Wide and low: track 2.2 m, centre of gravity 0.40 m gives 70° flat tilt angle | [E] | [`stability-and-mobility.md`](stability-and-mobility.md) |
| Tool | Blade (original option) or counter-rotating drums (alternative); arm only if deeper digging is needed | [?] | [`excavation-and-traction.md`](excavation-and-traction.md) |
| Thermal | Hibernation, heated key zones, battery sized by heating not by driving | [E] | [`thermal-and-power.md`](thermal-and-power.md) |
| Dust | Fewest possible moving interfaces; passive coatings; no dust dumped on radiators | [V]/[?] | [`dust-and-materials.md`](dust-and-materials.md) |
| Electronics | Dual computers, isolated battery packs, CAN bus | [W] | [`wiring.md`](wiring.md) |
| Parts | Indicative BOM, unpriced unless sourced | [V]/[?] | [`BOM.md`](BOM.md) |

## Is a dig arm needed?

In our software test, a fixed blade on a 1000 kg machine reaches only about 10 cm depth in medium regolith **[E]**. With a Ferry carrying the material away, the blade-and-push job may be enough for levelling. An arm (or drums) is needed only if digging must go deeper. **[?]** Does the Excavator also have to dig trenches or foundation pits, or is that another robot's job? This is the single largest open scope question, because the arm hatch is the largest dust risk (see [`dust-and-materials.md`](dust-and-materials.md)).

## Corrections to the original concept

* The original claimed "~80,000 lbf Exlar / ~100,000 lbf Tolomatic" roller-screw actuators. We could **not** verify this. Exlar's GSX series is listed at about 12,500 lbf continuous thrust ([Thomasnet, 2005](https://news.thomasnet.com/fullstory/actuator-motor-delivers-up-to-12-500-lbf-continuous-thrust-467320)), up to 13,500 lbf for the GSX50 ([Machine Design](https://www.machinedesign.com/mechanical-motion-systems/article/21816167/linear-actuators)) and 103 to 11,528 lbf in the current catalogue ([Curtiss-Wright GSX catalogue](https://it.servotecnica.com/wp-content/uploads/2023/03/exlar-gsx-catalog.pdf)). The Tolomatic claim remains **[unverified]**. The original text is kept in the original file, flagged.
* The CubeMars AK45-36 is rated for **−20 to +50 °C operating** ([RobotShop](https://ca.robotshop.com/products/cubemars-ak45-36-kv80-ak-series-robotic-actuator)), which is far narrower than the lunar range. It can be used only inside a heated zone.

## Folder contents

| File | Content |
|---|---|
| [`architecture.md`](architecture.md) | Sealed body, wheel modules, magnetic coupling concept, redundancy |
| [`stability-and-mobility.md`](stability-and-mobility.md) | Tilt margin, suspension, wheels vs tracks vs legs |
| [`excavation-and-traction.md`](excavation-and-traction.md) | Blade, drums, grip-versus-mass, speed and power |
| [`thermal-and-power.md`](thermal-and-power.md) | Hibernation, heating energy, battery sizing, day-heat gap |
| [`dust-and-materials.md`](dust-and-materials.md) | What dust does, what NASA did, materials per component |
| [`BOM.md`](BOM.md) | Indicative parts list |
| [`wiring.md`](wiring.md) | Block diagram and wiring concept |
| [`open-questions.md`](open-questions.md) | Everything unknown, in one table |
| [`software-test/`](software-test/) | Figures and CSVs of the software test, with its report |
| [`software-test/round2/`](software-test/round2/) | Round 2 (traction, magnet coupling, day/night thermal, sensitivity, dust hazard by design); fleet and Ferry tests are in [`../robot-fleet/software-test/`](../robot-fleet/software-test/) and [`../robot-ferry/software-test/`](../robot-ferry/software-test/) |
| [`ORIGINAL-CONCEPT-2026-07-20.md`](ORIGINAL-CONCEPT-2026-07-20.md) | The earlier concept, unchanged |
