# CMB Excavator — Robotic Excavator / Dozer

> **Status:** concept. Role, mechanism, and materials are settled as of 2026-07-20; exact
> dimensions, mass, and power are engineering decisions for professionals once real
> excavation volumes and a prototype are known.

> **Naming note:** part of the English functional-name family finalised 2026-07-20 —
> **CMB Excavator** (dig/doze), **CMB Ferry** (transport, see `../robot-ferry/`), **CMB
> Auger** (tunnel-boring, see `../../horizon/HORIZON_ISRU_cable_network.md`). This
> document also **supersedes** the earlier `robot-cmb8lf-l1/head-bulldozer.md`,
> `robot-cmb8lf-l1/tools/bulldozer-blade.md`, and `robot-cmb8lf-l1/tools/digger-tool.md`,
> which described the blade and digger as tools swapped onto the CMB8LF octopod itself.
> That model is retired: the octopod is strong and stable but too slow for ground-moving
> work, so digging and dozing became a dedicated machine instead of an octopod attachment.

---

## Role: the digger and ground-mover

The Excavator is a **dedicated earth-moving machine**. It does the two heavy ground tasks
that are fundamentally different from the octopod's "stand still and sinter" work:

- **Excavating** — digging trenches, foundations, the underground network, and
  (contingent on confirmed ice) ice-bearing regolith.
- **Dozing / grading** — pushing and levelling loose regolith, preparing flat ground for
  the octopods to sinter on.

Digging and pushing require **traction, brute force, and speed over distance in one
direction** — the opposite of an eight-point stance built to hold still for precision
welding. That physical difference, not specialisation for its own sake, is why the
Excavator is its own class, on its own body.

---

## Why a separate machine (not an octopod tool-swap)

The octopod (CMB8LF) is a work platform: it must stand rock-still on uneven ground while a
laser arm does precision work. Excavation is the opposite — it needs to drive force into
the ground, move material in volume, and cover long distances quickly. The octopod is
strong and extremely stable, but slow; trying to make it dig or bulldoze as well would
compromise both jobs. The Excavator is therefore a different *body for a different
physical reality* — the same logic that gives the Ferry and the Auger their own forms.

---

## Locomotion: NiTi superelastic mesh wheels

Wheels, not tracks, not a screw drive. Tracks pack full of fine, sticky lunar dust over
time. A screw drive is excellent for combined digging+traction but poorly suited to the
flat, stable platform the dozing blade needs.

The chosen design is a **non-pneumatic superelastic mesh wheel** in nickel-titanium
(NiTi/Nitinol) — several hundred woven wires that can deform up to 10-30× more than an
ordinary metal before returning to shape. NASA Glenn Research Center has developed exactly
this as the successor to the Apollo LRV's woven-steel mesh wheels, tested in NASA's
Simulated Lunar Operations Laboratory. No air, no rubber to degrade, and — unlike an open
track mesh — a closed woven structure that traps far less dust.

**Open questions for the wheel (added 2026-12-06):**

1. **Cold.** NASA's NiTi tyre work targets Martian temperatures (around −130 °C), and NASA
   notes that cold can lead to embrittlement of the alloy. Peary is colder. Standard NiTi is
   not automatically superelastic at lunar cold; the alloy composition must be chosen for the
   service temperature. Sources: NASA NTRS 20260008869 (shape memory alloy spring tyre for
   Martian temperatures) and NASA NTRS 20190026976.
2. **ISRU.** The wheel is built on Earth (see `../MATERIALS-POLICY.md`), but it is a wear
   part, and nickel is not available on the Moon in useful quantities. A replacement mesh
   made from lunar iron or aluminium alloys (woven wire, as on the Apollo LRV) is the
   ISRU-compatible fall-back; its dust and deformation behaviour is not yet analysed.

---

## Power: fully onboard, garage-charged, with a passive emergency backup

**Update, 2026-07-20 — supersedes the earlier "hybrid: onboard + beaming" plan.** Beaming
for heavy work turned out not to pencil out: round-trip laser power efficiency (laser
generation at ~45% wall-plug efficiency, then GaAs photovoltaic reception at ~50-60%)
comes to roughly **25% overall**. Delivering 35 kW of usable power to the Excavator during
peak digging would need on the order of **140 kW of electrical input at the mast** — most
of the mast's entire ~129-177 kW budget, which is meant to serve the whole 16-robot CMB8LF
fleet simultaneously. That doesn't fit.

> **Note on the efficiency figures (2026-12-06).** The ~25 % round trip uses published
> GaAs receiver efficiencies of 50–60 % (published values reach 68.9 %:
> https://www.ise.fraunhofer.de/en/press-media/press-releases/2021/record-efficiency-68-9-percent-for-gaas-thin-film-photovoltaic-cell.html ).
> The mast design document (`../pod/laser-system.md`) uses a more cautious 30–40 % as a design margin.
> With the cautious figure the round trip is ~14–18 % and 35 kW usable would need roughly
> **190–260 kW** at the mast — so the conclusion (beaming does not fit) gets stronger, not weaker.
> Calculation: 35 kW ÷ (0.45 laser × receiver efficiency).

The fix follows directly from the octopods' and the Excavator's opposite work profiles:
the octopods stand still for long, continuous sintering runs, so a fixed laser beam is an
efficient match for them. The Excavator moves, and is periodically back at base for
storage/maintenance — the same garage infrastructure the CMB8LF already uses — so it charges
there like an electric vehicle, fully onboard, no beaming at all. This keeps the mast's
laser budget entirely free for the octopods, which is what it was sized for.

**Consequence for battery sizing:** the onboard battery must now cover a full working
period (transit + dozing + digging) between two garage charges, not just serve as
emergency reserve. Placed low and toward the rear of the chassis, that battery mass also
doubles as the counterweight the blade needs against its reaction force (see Tool 1) —
lowering the centre of gravity and extending the lever arm against tipping moment, the
same logic already used for the CMB8LF's stability design. Extra range/capacity above the
bare minimum is never dead weight on the Moon — it's usable energy that happens to also
sit exactly where a counterweight is needed.

**Passive GaAs emergency panel, for stranded/degraded scenarios only.** Batteries degrade
over years of charge cycles, and a charger fault or a machine stranded too far from the
garage when the battery runs low would otherwise mean a dead, unrecoverable machine. A
small fixed GaAs panel (same material already used for the CMB8LF's laser receiver panels,
here catching ambient/incidental light rather than a targeted beam) provides no active-
work power — only enough, trickled over time, for the Excavator to crawl back to the
garage on its own. No moving parts, no new dust risk, purely a last-resort recovery path.

---

## Loading: the Excavator does not self-load

Per the fleet's "many hands" philosophy, the Excavator only **loosens and pushes**
material. Loading into canisters and hauling is the dedicated job of the **CMB Ferry**
(see `../robot-ferry/`) — splitting excavation, loading, and transport across purpose-
built machines rather than making one robot do all three.

---

## Sensors: role-specific, not inherited from the octopod

Every robot class carries its own sensor set matched to its own job — no blanket reuse of
the octopod's sensor suite (the Excavator has no need for a thermal camera tuned to
sintering, for example). Expected minimum set: load/weight sensing, proximity/awareness of
other robots and machines in the work area, and whatever navigation sensors the drive
system needs. **Comms protocol and the autonomy/swarm-coordination framework are shared**
across all CMB robot classes so every machine can talk to and be tasked by the same swarm
AI — only the physical sensor hardware is class-specific.

---

## Tool 1: dozing blade — fixed, external, permanent

A single sheet of metal, mirror-polished on both sides to reduce dust adhesion, with no
moving parts, hinges, or actuators — a fully passive component with nothing on it for dust
to jam, so it stays mounted outside the chassis at all times. This replaced the earlier
idea of swapping the blade on and off via an EPM interface.

| Parameter | Estimate | Why |
|---|---|---|
| Width | 1.2 m | Matches a working front profile, pushes regolith evenly |
| Height | 0.4 m | Moves material without excess mass |
| Thickness | 8 mm | Light but resists bending |
| Material | Aluminium-magnesium-scandium (Al-Mg-Sc) | Non-magnetic (lunar dust can be electrostatically charged and won't cling to it), high strength-to-weight, no coatings needed (bare polished metal is stable in vacuum), reasonable wear resistance for dry granular material |

Open: is 8 mm the right thickness for compacted regolith; does the polished finish
meaningfully reduce dust adhesion in practice; how the alloy wears under abrasive lunar
dust; whether a brazed tungsten-alloy cutting edge (W-Ni-Cu or W-Re, non-magnetic, highly
wear-resistant) is worth the added mass. Reaction-force handling (the blade pushes
regolith, regolith pushes back) is a function of wheel traction, weight distribution, and
possibly ballast on this wheeled platform — for the professionals once locomotion is
finalised.

---

## Tool 2: digging arm — retractable, stowed under a hatch

The digging arm folds flat into a recess on top of the chassis, sealed by a hatch that
only opens when the arm is deployed — the same logic as a landing-gear bay door, applied
to dust protection instead of aerodynamics. A single-hinge boom-arm design (like a
terrestrial excavator arm, not a multi-jointed limb), ending in a **fixed bucket** — not a
swappable tool. Since the blade no longer shares the arm's mounting, there is no reason to
keep an EPM tool-swap mechanism on this machine at all: one arm, one job, always the same
tool, fully protected when not in use.

Both tools are available without downtime — the Excavator can grade with the blade while
driving and dig with the arm in the same outing, with no swap time and no swap mechanism
to fail mid-task.

---

## Three drive modes (the "slow but sure" answer to the force/speed trade-off)

Direct-drive electric motors trade force against speed: high torque needs heavy gearing or
a bigger, slower motor. Rather than compromise on one setting, the Excavator runs in three
distinct modes:

| Mode | Speed | Force | What's active |
|---|---|---|---|
| Transit | Fast | Low | Wheels only, blade and arm idle |
| Dozing | Slow | Maximum traction | Blade engaged, chassis acts as counterweight against reaction force |
| Digging | Slow | High precision | Arm deployed, working at a fixed point, not for speed |

The modes are mostly a software matter: the same BLDC motors and controllers (same family as
the CMB8LF Prototype's moteus r4.11) can be commanded for fast/low-torque or slow/high-torque
operation. **Caveat (physics):** a motor's torque is set by its current, and continuous torque at
very low speed is limited by heating (stall). Large force at low speed therefore normally needs
a gear reduction (the CubeMars and MyActuator units named below are geared actuators, not
direct drive). "No gearbox" is not a safe assumption; the gear ratio is an engineering choice
[unverified for this machine].

---

## Materials — maximum robustness, no Peary-material constraint

All CMB robots are built and tested on Earth before flying to the Moon, so material choice
here is **not** constrained to what Peary can eventually produce locally (unlike some
longer-term ISRU-linked components elsewhere in the project). The brief is simply the most
robust, reliable material per part, with no hydraulics, oils, or grease anywhere in the
system.

| Component | Material | Why |
|---|---|---|
| Wheels | NiTi (Nitinol) superelastic mesh | Non-pneumatic, no rubber, extreme reversible deformation, NASA Glenn heritage (see Locomotion above) |
| Chassis + arm | Titanium alloy (Ti-6Al-4V) | High strength-to-weight, proven aerospace fatigue performance across extreme thermal cycling; one alloy for chassis and arm avoids galvanic corrosion at dissimilar-metal joints and needs only one welding/QA process |
| Blade | Aluminium-magnesium-scandium (Al-Mg-Sc) | Chosen on its own merits regardless of origin — see Tool 1 above. Scandium is Earth-supplied (a lunar source is [unverified]) |
| Motor bearings | Si₃N₄ ceramic bearings + MoS₂ dry-film lubricant | Same solution already validated for CMB8LF Prototype / CMB8LF — no oil or grease to outgas or freeze |
| Arm hinge seal | Ferrofluidic seal | One concentrated rotating joint (not eight leg joints like the octopod) is exactly where a ferrofluidic seal earns its complexity. **Open:** a ferrofluid is a liquid with a carrier fluid; behaviour at the lunar cold (Peary ~−180 °C in shadow) and its magnetic field near charged dust are not verified [unverified]; a labyrinth or bellows seal is the fall-back |
| Wiring insulation | Polyimide (Kapton-type) | Standard spaceflight wire insulation — stable across extreme thermal cycling, radiation-tolerant. A polymer, so it is Earth-supplied; acceptable because the machine is built on Earth, but not ISRU-compatible (see `../MATERIALS-POLICY.md`) |

No ISRU trade-off applies to any of these choices since the Excavator is Earth-built and
Earth-tested before flight.

---

## Motor candidates — real products, two different force classes

**Main arm joint (heavy — needs hydraulics-replacement-class force):** electromechanical
roller-screw actuators from **Exlar** (Curtiss-Wright) or **Tolomatic**, both real
commercial product lines built specifically to replace hydraulic cylinders — forces up to
~80,000 lbf (Exlar) / ~100,000 lbf (Tolomatic RSX-class). This is the correct product
category for the boom's main pivot; it is a different class of hardware from the small
CAN-bus robotics actuators below, not a scaled-up version of them.

**Wheel hubs / lighter joints:** the same CAN-bus BLDC family as the CMB8LF Prototype's moteus
r4.11, scaled up — e.g. **CubeMars AK45-36** (24 Nm, >70 Nm/kg torque density, integrated
motor+gearbox+driver) or **MyActuator RMD-X10 V3** (50 Nm, CAN bus, pancake form factor,
already common in quadruped robots). Good for wheel drive and any lighter motion, too
light for the arm's main joint.

*Not yet selected: exact model, count, and force/torque budget per motor — depends on
final arm geometry and digging-force targets, a professionals' calculation.*

---

## Power draw — first-order estimate (not a specification)

**Gravity caveat:** on the Moon the traction a wheeled machine can develop is limited by its own weight times the friction coefficient, and weight is 1/6 of the Earth value. A machine that digs or pushes with the force of a terrestrial 1-4 t excavator therefore needs ballast, anchoring or a reaction-cancelling design (for example counter-rotating drums, as NASA's RASSOR). The power figures below are not reduced for this; they are only a power-class reference.

Based on comparable terrestrial compact excavators (1-4 ton class engines commonly run
14-25 kW, e.g. Kubota D1105 at 14.2-18.2 kW):

| Mode | Estimated power | Why |
|---|---|---|
| Transit | ~1-3 kW | Wheels only, no working load |
| Dozing | ~10-20 kW | Comparable to terrestrial reference class — soil shear resistance doesn't scale down with lunar gravity |
| Digging | ~15-30 kW peak | Short peak during active cut, lower average over a full dig-lift-swing-dump cycle |

Electric drivetrains are typically far more efficient than the diesel engines in the
terrestrial reference machines (~85-95% vs ~25-35%), so the *electrical input* needed may
be lower than the reference horsepower figures suggest for the same mechanical work — but
this is not a guarantee, since the arm/blade still have to do the same physical work
either way. Rough whole-machine peak estimate: **20-35 kW**, average well below that given
the three-mode separation. First-order estimate only, not based on real Peary regolith
shear-strength data (which doesn't exist yet).

**Battery energy (illustration, not a design):** a working period of 4 h at an average of 10 kW needs 40 kWh. At an assumed 150-250 Wh/kg pack-level energy density [unverified] that is roughly 160-270 kg of battery, which fits the ballast role described above.

---

## Fleet integration

- **Works ahead of the octopods:** the Excavator prepares and levels ground; the octopods
  sinter it. Natural task ordering.
- **Feeds the ISRU chain:** excavated regolith is raw feedstock for the processing
  modules, moved by the Ferry.
- **Shares the canister standard** with the Ferry so excavated material moves through the
  chain without repackaging.
- **Redundancy by number, within its own class:** like the octopods, the answer to "what
  if one fails" is more than one machine — not in-field electronics repair.

---

## When it is needed (timeline)

- **Not strictly day one.** The first task is the octopods proving they can walk and
  sinter (the swarm foundation). Heavy excavation comes once surface work is underway and
  the base goes underground.
- **Early, though:** ground levelling helps the octopods sinter sooner, so an Excavator is
  an early-growth addition rather than a far-future one.

---

## Open questions

1. Battery capacity and charge time per working period (power is fully onboard, garage-charged; see Power).
2. Reaction-force / stability engineering for the blade on this wheeled platform (see
   Tool 1) — wheel traction, weight distribution, possible ballast.
3. Arm reach, bucket size, and digging force — dependent on real excavation-volume data
   and a prototype.
4. How many Excavators per fleet — depends on total excavation workload, not yet modelled.
5. Could the blade double as a light molten-regolith shaping tool if the cutting edge were
   tungsten-alloy (melting point >3400°C vs. sintered regolith ~1,550°C for anorthosite; design standard melt temperature 1,800 °C)?
   Would hot material stick? Open materials-science question.
6. Exact motor model, count, and torque budget per joint — candidates identified (Exlar/
   Tolomatic for the arm, CubeMars/MyActuator for wheels), final selection pending arm
   geometry and digging-force targets.

*Engineers and mission planners are invited to review and improve this document.*

---

**Repository:** [github.com/ChrystalMoonBase/ChrystalMoonBase](https://github.com/ChrystalMoonBase/ChrystalMoonBase)
**Contact:** info@chrystalmoonbase.com
