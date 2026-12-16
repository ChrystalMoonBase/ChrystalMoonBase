# CMB8LF Tool Interface — Fixed Palm Lasers (replaces EPM tool rack)

**Chrystal Moon Base · Phase 0.2**
**Status:** Revised 6 Dec 2026
**Licence:** CC BY-NC 4.0

---

## What changed

The CMB8LF no longer swaps tool modules. Earlier versions described an EPM (electropermanent magnet) tool rack with a swappable sintering-laser module and a W-Re forming tip. That design is replaced by:

- **Two lasers fixed in the two palms** (one sinters, one anneals; either palm can take either role), see `../sintering-task.md`
- **Four-finger hands** (N/E/S/W): precise positioning, tweezers, scooping and a protective shroud around the laser, see `../front-limbs-arm-mode.md`
- The robot is **head-less**; there are no detachable heads.

Digging and dozing are done by the CMB Excavator (see `../../robot-excavator/`), not by the CMB8LF (decision 2026-07-20).

---

## Where the EPM is still used

The EPM principle (a permanent magnet holds without power; a short pulse of under 5 W for under 1 s switches it) remains the **leg coupling** described in `../chassis.md`. Fail mode: locked, so a power loss does not drop a leg.

| Parameter | Value |
|---|---|
| Activation / release energy | under 5 W for under 1 s [design target, unverified] |
| Hold power | 0 W (permanent magnet) |
| Fail mode | Locked |

---

## Sensors

All sensors (terrain scanner, thermal camera, photodiodes, load cells, cameras) are permanently integrated in body and legs. They never swap.

---

## Open question: wear parts

Finger contact surfaces near the melt (tungsten-rhenium class candidate, see `../../MATERIALS-POLICY.md`) and the shroud liner wear out. How a worn finger or palm is replaced (by another robot, by hand, from Earth-supplied spares) is not yet decided.

---

**Parent:** [../README.md](../README.md)
