# Spare-Parts & Tool Storage in Pod — Strategic Depot

## Chrystal Moon Base — Logistics Concept

**Status:** Concept proposal  
**Author:** Berechja Kerkdijk  
**Licence:** CC BY-NC 4.0

> **Supersedes an earlier "head depot" model.** An older version of this document
> described the Pod storing **32 interchangeable role-heads** (sintering / thermal-buddy
> / bulldozer / watcher), 8 per robot, where a robot changed role by swapping its head.
> That model is **superseded**. In the current design the sinter robots are **identical with
> everything integrated** (all sensors + sintering laser + annealing laser), and role
> is set by **software task assignment**, not by swapping heads (see `swarm-logic.md` and
> `overview.md`). The Pod is therefore **not** a head depot. It is a **spare-parts and
> depot** — which is what this document now describes.

---

## Overview

The Pod's storage chambers serve double duty: protecting hardware during launch and
transit, and functioning as the permanent strategic **spare-parts and tool depot** on
the lunar surface for the entire operational life of the Pod.

Because every robot already carries its full sensing/sintering/annealing capability
built in, there are no role-heads to store. What the depot holds instead is what the
fleet genuinely needs to keep its robots (up to 16) working for years with no resupply:

**What the depot stores:**
- **Spare legs** — complete 3-segment leg assemblies, so a robot that loses a leg can be
  restored to 8 legs by a Watcher-tasked robot rather than running indefinitely degraded.
- **Spare integrated modules** — replaceable sub-assemblies of the body-integrated sensing and laser palms
  (optics, sensor packs, laser/palm units) for in-field repair of an otherwise healthy robot.
- **Consumable/wear parts** — EPM leg-coupling parts, dust seals, finger contact surfaces, and similar items expected to
  wear over a multi-year mission.

The exact quantity of each is an open logistics question, bounded by the Pod's mass and
volume margin (the Pod has a large margin — see `../pod/overview.md`). The principle is
*carry enough spares to survive expected attrition without resupply;* the numbers are an
engineering decision for a later phase, once real failure rates are known.

---

## Why a Spare Depot at All

On the Moon there is no repair crew and no parts shop. With many identical sinter robots, the
fleet can absorb the loss of a robot (it is one robot's share of capacity), but it is far
cheaper to **repair** a robot than to lose it. A stocked depot means:

- A lost leg is replaced, not permanently lost — the robot returns to full capability.
- A degraded integrated module (a failed optic, a weak laser) can be swapped for a spare
  rather than retiring the whole robot.
- A dead robot beyond repair becomes a **parts donor** (see `failure-modes-and-degradation.md`),
  and its harvested legs/modules re-enter the depot.

This is not over-provisioning. It is the minimum required for a fully autonomous fleet
operating years from the nearest spare-parts facility.

---

## Pod Storage Chambers

Each spare item is stowed in a dedicated chamber within the Pod structure. Chambers are:

- **Structurally protective** during launch (loads up to ~6g axial during Falcon Heavy ascent)
- **Thermally protective** during transit through deep space
- **Dust-sealed** after deployment — chamber doors close when not in use
- **Robot-accessible** — a robot approaching the Pod wall can extend its front arm-legs into the chamber, grip the part or tool, and withdraw it autonomously

**Chamber orientation:** Each chamber opens outward from the Pod wall, at a height and angle accessible to a robot standing on the deployed bloom leaves. No human assistance required for any retrieval or storage operation.

**Chamber door:** Protected by the same electromagnetic cover principle as the chassis coupling points — a sintered-regolith composite cover that moves aside only during access and closes again automatically. The sensitive interfaces inside are never exposed to the lunar environment unnecessarily.

> (Earlier text about an external rack for blades and diggers was removed: digging and dozing belong to the CMB Excavator.)

---

## AI Depot Management

The swarm coordinator maintains a complete real-time inventory of the depot:

- Which spare part or tool is in which chamber
- Which spares have been used, and how much working stock remains
- Which returned parts have been flagged as degraded or retired
- Which spares are available for immediate use

When a repair or part swap is needed — whether AI-initiated or commanded from Earth — the swarm coordinator:
1. Identifies the optimal robot to perform the repair or part fit (often a Watcher-tasked robot)
2. Routes that robot to the Pod or the external spare-parts rack
3. Guides retrieval of the correct part from the correct chamber
4. Confirms successful installation before resuming the robot's task assignment

The depot inventory is transmitted to Earth during every communication window. Mission controllers on Earth always have a current picture of the fleet's spare-parts status.

---

## Return and Inspection

Parts and tools returned to storage are inspected (by a Watcher-tasked robot) before being classified as:

- **Operational** — returned to available inventory
- **Degraded** — flagged for monitoring, used only if no operational alternative exists
- **Retired** — stored, not redeployed

A retired part is not discarded — it remains stored. Its components may have diagnostic
or donor value, and an occupied chamber is more useful than an empty one (an empty
chamber is an unprotected opening).

---

## Long-Term Depot Evolution

As the base grows in later phases, the Pod depot will eventually be supplemented or
replaced by purpose-built storage facilities produced from local materials. But for
Phase 0.2, the Pod is the only depot — and it is designed to be sufficient for the
entire Phase 0.2 operational lifetime.
