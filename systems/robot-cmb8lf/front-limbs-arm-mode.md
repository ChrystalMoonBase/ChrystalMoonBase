# CMB8LF Front Limbs — Dual Function (Leg and Arm)
## Chrystal Moon Base — Robot System Concept

**Status:** Concept proposal (revised 6 Dec 2026: head-less robot, four-finger laser hand)  
**Licence:** CC BY-NC 4.0

---

## Overview

The two front legs of every CMB8LF are designed to work as either legs or arms. As arms they carry the two lasers (sinter and anneal), pick up and place material, assist other robots and carry cargo — without separate manipulator hardware. The robot is head-less: all work tools sit in the palms of these two arm-legs.

---

## Switching Between Modes

**Leg mode (default):** The front limbs behave like the six other legs. The robot walks on all eight legs.

**Arm mode:** The robot lowers its body onto the six remaining legs, spreading them for stability. The front limbs lift clear of the ground and the hand opens.

Transition sequence:
1. Robot identifies an arm-mode task and approaches the target
2. Body lowers to low-ride configuration
3. Weight transfers to the six remaining legs
4. Front limbs lift and the hands switch to work configuration
5. Task performed (sintering, annealing, scooping, placing, cargo handling)
6. Front limbs return to leg position, body raises, normal locomotion resumes

Note: with a six-leg stance the load on each supporting leg rises; stability margins for the heaviest tasks must be checked in engineering (open question, not yet analysed).

---

## The Hand — Four Fingers (N / E / S / W)

Design by the founder. Each front limb ends in a hand with **four fingers placed north, east, south and west** around a central palm.

| Feature | Description |
|---|---|
| Palm | Carries one laser (sintering or annealing; either palm can take either role) |
| Fingers | 4, arranged N/E/S/W, **precise** (fine positioning, not only gripping) |
| Tweezer mode | Two fingers point down and work as tweezers for small objects |
| Scoop mode | The fingers can scoop loose regolith |
| Shroud mode | While the laser fires, the four fingers close around the beam as a protective shroud (shields surroundings and gives safety against stray laser light and spatter) |
| Foot mode | Fingers fold flat; the palm/base provides the ground contact surface |

Open engineering questions (not yet analysed):
- Finger and palm material near the melt: the founder's earlier choice of a very high-melting metal (tungsten-rhenium class) is a candidate for contact surfaces. It is **brittle at lunar cold** and must be pre-heated before contact with melt; it is Earth-supplied (no Peary source). See `../MATERIALS-POLICY.md`.
- How the shroud handles heat load and spatter, and whether it needs a replaceable liner (Earth-supplied wear part at first).
- Whether a laser fixed in the palm can be serviced or replaced; the current assumption is fixed (no swappable laser module).
- Dust protection of finger joints (flexure hinges or dry-film coatings; unlubricated metals can cold-weld in vacuum).

---

## Multi-Robot Cargo Transport

Multiple robots can cooperate to carry a single heavy object using their front limbs:

- Each robot positions itself at an assigned contact point on the cargo
- Front limbs grip assigned contact points
- Swarm coordinator issues synchronised locomotion commands
- All robots move at the same speed and direction, maintaining grip throughout

This is mechanically complex and has not been demonstrated. It is a design goal, not a proven capability. See `swarm-logic.md`.
