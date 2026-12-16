# Full Pod — Starship Class

**Chrystal Moon Base · Phase 0.2 · Variant B**
**Status:** Concept. Every number is an estimate; sources and labels are in [VERIFIED-DATA.md](./VERIFIED-DATA.md).
**Licence:** CC BY-NC 4.0

> This is the pod described in [overview.md](./overview.md): up to 16 robots, a 35 m mast, 600 m² of solar film. What changes here is the delivery assumption and the mass budget. The functions are unchanged.

---

## 1. Why Starship

The earlier documents assumed a single Falcon Heavy. The re-check in [VERIFIED-DATA.md](./VERIFIED-DATA.md) (section 5) shows that with its own lander one Falcon Heavy carries roughly the structure plus 8–10 robots, not 16. A Starship-class vehicle changes the problem: the lander and propellant are the vehicle's, and our pod only needs to fit its payload volume and stay under its mass limit.

## 2. Envelope and delivery

- **Payload envelope:** 8 m diameter dynamic envelope, extended volume up to 22 m height; standard fairing 9 m outer diameter ([Starship Payload User's Guide v1](https://www.spacex.com/media/starship_users_guide_v1.pdf)).
- **Mass to the lunar surface:** the guide lists the lunar surface as not available on a single launch and as 100+ t with propellant transfer in orbit, assuming full reuse (same guide). Cargo flights to the Moon are reported not before 2028 ([NASASpaceflight](https://www.nasaspaceflight.com/2025/11/starship-block-3-path-moon/)) — [unverified].
- **Delivery is not our scope.** We design to the volume and to a mass far below the claimed limit; the operator confirms.

## 3. Why mass is not the constraint

The pod is light compared with 100 t. The constraint is volume and folding: 35 m of mast and solar film must stow inside 8 m × 22 m, and the bloom must unfold on an uneven surface. The extra mass margin is spent on robustness (thicker mast walls, redundant actuators, a spare solar film roll), not on extra equipment.

## 4. Indicative mass budget [calculated; many inputs unverified]

| Component | Mass (kg) | Basis |
|---|---|---|
| Structure and systems from `overview.md`, without landing fuel and without solar film | 3,490 | 4,200 − 600 fuel − 110 film |
| Solar film and arms, 600 m² | 210–690 | array-level 150–500 W/kg at ~104 kW (see VERIFIED-DATA.md, section 5); the old 110 kg is replaced |
| up to 16 robots | 4,000–5,600 | 250–350 kg each, owner estimate |
| **Subtotal** | **7,700–9,800** | |
| With 30 % margin | **10,000–12,700** | |
| Share of the claimed 100 t capacity | about 10–13 % | |

Remaining weak points: the base plate (1,200 kg, no derivation), the mast (200 kg, no derivation) and the robot mass. All three are marked in VERIFIED-DATA.md.

## 5. What changes compared with the Falcon Heavy plan

| Item | Falcon Heavy plan | Starship plan |
|---|---|---|
| Landing propellant on the pod | 600 kg written; real need 11–14 t | none; vehicle's own |
| Base plate tanks and thrusters | included in 1,200 kg | not needed; plate becomes pure structure and levelling frame (size to be redone) |
| Number of robots | 16 stated, 8–10 realistic | 16, with room for more garages |
| Mast stowage | 9.7 m stowed in an 11 m envelope | up to 22 m stowed height possible, so a 6th segment becomes an option |

Nothing in the old plan is deleted; this table shows how the new delivery assumption changes it.

## 6. Open questions

- Whether Starship HLS refuelling and lunar cargo delivery work as claimed, and when.
- How a 600 m² film, or the smaller triple-junction alternative (about 311 m²), is stowed and deployed; see VERIFIED-DATA.md, section 6.3.
- Landing precision on the narrow rim ridge from a vehicle of Starship size; see `foundation/location/landing-and-precision-targeting.md`.
- Plume and dust effects of a large lander on a pod landed nearby.
