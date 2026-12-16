# Pathfinder Pod — Falcon 9 / Small-Lander Class

**Chrystal Moon Base · Phase 0.2 · Variant A**
**Status:** Concept. Every number is an estimate; sources and labels are in [VERIFIED-DATA.md](./VERIFIED-DATA.md).
**Licence:** CC BY-NC 4.0

> The Pathfinder is **not** a small version of the full pod. It is the smallest mission that still proves the things nobody has shown on the Moon: robots that sinter and anneal regolith, a vertical solar mast at the pole, and the laser power link to the robots.

---

## 1. Why it exists

The full pod needs a Starship-class delivery. That capability is not yet confirmed for the lunar surface: SpaceX's own guide lists the lunar-surface figure only with propellant transfer in orbit, not for a single launch ([Starship Payload User's Guide v1](https://www.spacex.com/media/starship_users_guide_v1.pdf)). A smaller pod that can fly sooner gives evidence for the full design and does not depend on that capability.

## 2. Envelope and delivery

- **Launch envelope (Falcon):** fairing 5.2 m outer diameter × 13.2 m high ([Falcon User's Guide 2025](https://www.spacex.com/media/falcon-users-guide-2025-05-09.pdf)); usable envelope about 4.6 m × 11 m in the 2020 edition ([Falcon User's Guide, April 2020](https://spacex.relayto.com/e/spacex-falcon-user-s-guide-oc92qkoxzo1jf/oedWDoKP41)). Confirm in the current guide before design freeze.
- **Delivery to the surface is not ours.** Falcon 9 has no official TLI figure and no lunar lander. Three routes exist:
  1. a third-party lander with enough capacity, for example Blue Moon MK1 (about 3 t to the surface, launched on New Glenn, not on Falcon) ([Blue Origin](https://www.blueorigin.com/lunar-transport));
  2. a lander launched on Falcon with its own propellant. Our lower bound for what arrives is about 1.6 t including the lander hardware ([VERIFIED-DATA.md](./VERIFIED-DATA.md), section 4, own reasoning, unverified);
  3. a future commercial lander. Today's CLPS-class Nova-C carries only 100–130 kg ([Intuitive Machines](https://intuitivemachines.com/nova-c)), too little.
- The pod is therefore designed as a **payload with a mass budget and an interface**, not as a spacecraft. The lander operator's payload guide gives the final limits.

## 3. Design target

| Parameter | Target | Basis |
|---|---|---|
| Surface mass | **at most 1,500 kg**, including margin | below our 1.6 t lower bound for a Falcon-launched lander; far below MK1's 3 t |
| Robots | 2 (one sinters, one anneals, either palm either role) | proves the two-laser process |
| Mast | 10–15 m, same 5-segment principle | NASA's lunar vertical-array mast work is at about 10 m; a first test below the 35 m target is the honest step ([NASA VSAT](https://www.nasa.gov/technology/nasa-industry-to-mature-vertical-solar-array-technologies-for-lunar-surface/)) |
| Solar film | about 100 m² | roughly 17–23 kW at 15.7–21.5 % cell efficiency, 89 % availability, 10 % losses [calculated] |
| Laser link | scaled down; 1–2 BSM | proves pointing and power transfer |
| Bloom petals | shortened, 8 petals kept | dust containment still needs proving |

## 4. Indicative mass budget [calculated; many inputs unverified]

| Component | Mass (kg) | Basis |
|---|---|---|
| 2 robots | 500–700 | 250–350 kg each, owner estimate |
| Solar film and arms, 100 m² | 35–115 | array-level 150–500 W/kg ([NASA NTRS 20090022290](https://ntrs.nasa.gov/citations/20090022290)) applied to about 17 kW |
| Mast, 10–15 m | 57–86 | linear scaling of the repo's own 200 kg for 35 m (5.7 kg/m); real scaling is not linear — unverified |
| Base, petals, garages, bearing, avionics, battery | 300–500 | estimate, unverified |
| **Total** | **about 890–1,400** | within the 1,500 kg target |

The budget leaves little margin. If the real mass of the robots or the mast is higher, the answer is fewer robots or a shorter mast, not a higher mass target.

## 5. What the Pathfinder must prove

1. A lander can place the pod within the landing zone and the bloom deploys on regolith.
2. The solar mast survives the first lunar night and the thermal cycle at the rim.
3. Two robots can sinter and anneal a measured area; the real sintering rate is measured.
4. The laser link delivers power to a robot at several distances.
5. Communications and autonomy work without human intervention.

## 6. Open questions

- Which lander, and what its payload interface looks like (volume, mounting, thermal).
- The thermal cycle at Peary and whether the laminate and film survive it (see [VERIFIED-DATA.md](./VERIFIED-DATA.md), section 6).
- Whether a pod this small is worth a dedicated lander flight, or should ride as a secondary payload.
