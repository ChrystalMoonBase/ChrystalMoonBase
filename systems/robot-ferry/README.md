# CMB Ferry — Robotic Hauler

> **Status:** concept. Role is concrete; exact dimensions, mass, payload, and power are
> engineering decisions for professionals once real cargo volumes and a prototype are
> known. This document fixes *what it is and why*, not the final numbers.

> **Naming note:** part of the English functional-name family finalised 2026-07-20 —
> **CMB Excavator** (dig/doze, see `../robot-excavator/`), **CMB Ferry** (this document),
> **CMB Auger** (tunnel-boring, see `../../horizon/HORIZON_ISRU_cable_network.md`).
> Formerly "CMB Transport Bot".

---

## Role: move (almost) anything from A to B, and load it itself

The Ferry is a **dedicated hauler**. Once the base starts producing and growing, material
has to be moved: sintered components, excavated regolith, harvested modules from dead
robots, spare parts from the garages, ice-bearing material, ISRU feedstock between
factories. The octopods *can* drag loads in a pinch, but they are work platforms, not
movers — hauling over the base's own (already sintered) flat paths is a different task.

Over prepared, sintered paths, **wheels are the logical choice** — wheels are perfect for
rolling over prepared ground, which is precisely what the Ferry does. It does not work on
loose slopes; it runs on the roads the octopods have already laid.

**The Ferry loads itself.** Per the fleet's "many hands, purpose-built machines"
philosophy, the Excavator only loosens and pushes material — it does not load canisters.
Loading and hauling is the Ferry's dedicated job, so this is resolved: the Excavator
prepares/loosens, the Ferry loads and carries.

---

## The key idea: a standard canister

The Ferry is designed around a **standard canister / container**, not around any single
cargo type. This is the shipping-container principle applied to the Moon:

- Everything that needs moving goes into the **same standard canister format**.
- The Ferry does not need to know *what* it carries — only *how to couple a canister*.
- The same canister can be handled by the **Ferry, the octopods, and the Excavator** — one
  shared interface across the whole fleet.

Just as standard containers transformed logistics on Earth (one size, and suddenly
everything fits every truck, ship, and crane), a single canister standard means any
machine can pick up any load. This is the Ferry's most important design decision —
arguably more important than the bot's own body.

---

## Why a separate machine (not an octopod tool-swap)

Hauling cargo efficiently over flat sintered paths is a different physical job from
standing still to sinter. Wheels + a canister coupling are simpler, lighter, more
energy-efficient, and stable enough for this task — where the octopod's eight legs would
be overkill. Different body for a different physical reality; the "no specialists"
principle holds within the octopod construction fleet, and the Ferry is a separate class.

**Fallback safety:** if every Ferry were to fail, the octopods can still haul loads
themselves (slower, less efficient). So the Ferry class makes the base *more efficient*
but is not a hard single-point dependency — the construction class can fall back on
itself.

---

## Sensors: role-specific, not inherited from the octopod

Every robot class carries its own sensor set matched to its own job — no blanket reuse of
the octopod's sensor suite. Expected minimum set for the Ferry: load/weight sensing,
canister-coupling confirmation, and awareness of other robots/machines sharing the paths.
**Comms protocol and the autonomy/swarm-coordination framework are shared** across all CMB
robot classes so every machine can talk to and be tasked by the same swarm AI — only the
physical sensor hardware is class-specific.

---

## How it fits the fleet

- **Runs on octopod-built roads:** transport follows construction. It needs sintered flat
  paths, which the octopods produce as they work.
- **Connects the chain:** Excavator loosens/pushes → Ferry loads the canister and moves it
  → ISRU module or build site. The canister standard ties it together.
- **Redundancy by number, within its own class.**

---

## When it is needed (timeline)

- **Not day one.** Early on there is little to move and few paths to move it over. The
  swarm foundation (octopods walking and sintering) comes first.
- **Grows in with the base:** as sintered paths and production volume appear, the Ferry
  becomes worthwhile. A growth-stage addition.

---

## Specifications — for the professionals

Deliberately **not fixed** here; they require cargo-volume data, mass-budget analysis, and
prototype testing:

- Size, mass, wheel/drive design, payload capacity
- The exact canister standard (dimensions, coupling mechanism, how it locks)
- Power draw. Working assumption (6 Dec 2026), consistent with the Excavator: fully onboard battery, charged in the garage; beaming does not fit the mast's budget for mobile heavy machines (see `../robot-excavator/README.md`, Power)
- How many Ferries per fleet (depends on cargo workload and path network size)

What is fixed: **role** (haul anything via standard canisters, and load itself), **wheels
over sintered paths**, the **canister standard as the core idea**, **fleet fit**, and
**octopod fallback**.

---

## Open questions

1. Canister dimensions and coupling: what single standard serves regolith, parts,
   modules, and ice equally well?
2. Range: with an onboard battery the haul distance is limited by battery capacity and the return trip to the garage. Are swappable battery packs or path-side charging points worth their complexity?
3. How does the Ferry load itself? The mechanism (scoop, conveyor, arm, or lifting the canister onto itself) is not defined; the Excavator only loosens and pushes.
4. Wheel type and materials: the Excavator's NiTi mesh wheel has an open cold-embrittlement question (see `../robot-excavator/README.md`); the Ferry should not inherit that choice without the same check. Materials rules: `../MATERIALS-POLICY.md` (Earth-built now; replaceable parts later without rubber/plastic).
5. How does an octopod (four-finger hand, tweezers/scoop) grip a canister? The canister coupling must be compatible with that hand (`../robot-cmb8lf-l1/front-limbs-arm-mode.md`).

*Engineers and mission planners are invited to review and improve this document.*

---

**Repository:** [github.com/ChrystalMoonBase/ChrystalMoonBase](https://github.com/ChrystalMoonBase/ChrystalMoonBase)
**Contact:** info@chrystalmoonbase.com
