# CMB Robot Fleet — composition and shared principles (draft v0)

**Status:** draft, 13 Dec 2026. The CMB Auger is not yet documented in this folder. Open questions, not specifications.
Labels: **[V]** source linked, **[E]** own estimate, **[W]** wish/assumption, **[?]** unknown.

## Composition idea (a wish, not a fixed number) **[W]**

The counts below are a **wish and a starting ratio**, not a requirement. Engineers decide the real numbers. The ratio is what matters: **one Excavator works with two Ferries, and the rest of the fleet are sinters.**

| Role | Robot | In the example block |
|---|---|---|
| Level, dig, loosen, push | [CMB Excavator](../robot-excavator/README.md) | 1 |
| Haul | [CMB Ferry](../robot-ferry/README.md) | 2 |
| Sinter / melt, build | [CMB8LF](../robot-cmb8lf/README.md) | 5 |

The example block has 8 robots. A fleet can be built from one block, two blocks (16 robots, 6 Excavators/Ferries and 10 sinters), or a smaller 3 + 5 variant, and so on. **The number 16 is no longer a design target** and may be dropped everywhere.

## Identical electronics in every robot **[W]**

* All **sinters (CMB8LF) are identical** to each other.
* **All robots, whatever their role, carry identical electronic hardware:** the same computers, sensors and communication equipment. Only the mechanical body differs (legs, wheels, blade, load bed, laser receiver panels on the sinters). A role is mostly software plus body.
* Consequences **[E]**: one set of spare electronics serves the whole fleet, and every robot can act as a network eye for the others. **[?]** Whether this is cheaper and safer than role-tuned electronics is an engineering question (for example, a tool-heavy Excavator may need more current sensing or different thermal limits).

## Charging: laser only for the sinters **[W, founder's decision 13 Dec 2026]**

* **Only the CMB8LF sinters have laser-receiver capability** (the slowest robots, working in one place for long runs). Pod documents: [`../pod/laser-system.md`](../pod/laser-system.md).
* **Excavator and Ferry carry no laser receiver.** They simply drive back and forth to a charging point (garage or charging dock at the pod) and charge there, like an electric vehicle. This matches the 20 July 2026 finding that beaming 35 kW to the Excavator does not fit the mast budget ([`../robot-excavator/ORIGINAL-CONCEPT-2026-07-20.md`](../robot-excavator/ORIGINAL-CONCEPT-2026-07-20.md)).
* The laser works only while the mast has sunlight or battery reserve. What happens in the long lunar night is an open question **[?]**; the pod documents so far list only a surplus reserve.
* Open **[?]**: charging-contact dust risk versus inductive charging ([`../robot-excavator/wiring.md`](../robot-excavator/wiring.md)); travel time to the charger counts against the fleet leveling time (not in Test J); the small passive GaAs emergency panel of the original Excavator concept is left as an option, not decided.
* Identical electronics still hold for computers, sensors and communication. The laser receiver panel is a body part, not part of the shared electronics.

## No schedule, quality first **[W, founder's decision 13 Dec 2026]**

Because sintering and melting rates will differ between places (composition, conditions), the project deliberately plans no time. What is built is built as well as possible, at whatever pace the ground allows; progress may be a 2 m strip of floor after two months or a football field after a year. Software-test times are scenarios only ([`software-test/README.md`](software-test/README.md)).

## The job gets easier over the years **[W, founder's idea, 13 Dec 2026]**

The more regolith is turned into hard ground, the faster the robots can move and the lower the risk (less sinking, less slipping, fewer rock surprises). So the early years are the slowest and most careful, and later years speed up. **Starting point (founder, 13 Dec 2026; pod documents in [`../pod/pod-bloom-deployment.md`](../pod/pod-bloom-deployment.md)):** after landing, the pod blooms open into 8 identical leaves with cloth between them, which gives a reasonably safe and reasonably dust-free working area of some radius around the pod (the size is not given in the pod documents **[?]**). All robots work outward from there. The Excavators and Ferries work faster than the sinters, so they are the first to reach the unprepared ground beyond the hard area: the front line is the strip between "levelled" and "sintered". Hence the rule of thumb **[W]**: the sinters set the pace and the safe edge, and the Excavator should not run far ahead of them. Not yet modelled: Test J has no waiting for the sinters and one constant speed.

Also not modelled: speed that grows over the years. Open questions: how large a hard area is needed before speeds can really rise, whether traffic on sintered paths makes new dust, and whether edges of sintered areas are new tipping and falling hazards.

## Principles

1. **Network:** every robot, the mast-pod and the sinters carry eyes and sensors and watch each other. The mast-pod adds height and a slow, repeated scan (see [`../robot-ferry/README.md`](../robot-ferry/README.md)).
2. **Standards:** shared wheel module and shared canister interface are **proposals only [?]**.
3. **Dust philosophy:** fewest possible moving interfaces on the outside; sealed bodies; replaceable wheels/legs only.
4. **Honesty:** software tests are purely software; every material claim needs a source.

## Documents that stated "16 identical CMB8LF" (reconciled 13 Dec 2026)

The fleet is no longer fixed at 16, and not every robot is a sinter. These statements were updated in one pass on 13 Dec 2026 (list kept for traceability):

* `README.md:18` ("16 robots") · `media/vision-one-pager.md:27`
* `systems/robot-cmb8lf/README.md` (lines 10, 14, "sixteen identical") · `swarm-logic.md` (24, 145; also the "Road First" sequence) · `spare-parts-storage-in-pod.md` (12, 28, 47–48) · `reference/kinematic-reference-t8.md:39`
* `systems/pod/overview.md` (38, "Why 16 robots?") · `pod-full-starship.md` (7, 31) · `VERIFIED-DATA.md:120` · `power-budget.md:64` · `laser-system.md` (74, 93; charging of 16 units)
* `roadmap/phase-0.2-the-pod.md` (12, 88, 160)
* `systems/robot-excavator/ORIGINAL-CONCEPT-2026-07-20.md:80` (kept as originally written)

Also: `swarm-logic.md` says robots travel only on the hard road and "the Excavator bears the dust burden". The Ferry is now all-terrain (founder, 13 Dec 2026); this needs an update.

## Open fleet-level questions **[?]**

* Where does the first firm ground come from before sinters harden the plateau?
* Charging and heat budget for a mixed fleet (pod documents assume 16 identical units).
* Replacement logistics if bodies are fleet-level consumables.

## Calculations

[`calculations/`](calculations/): `ferry_static_tip_angle.csv`, `hole_viewing_geometry.csv`.
