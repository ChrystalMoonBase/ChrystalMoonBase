# CMB Excavator — Dust and materials

**Standing rule:** every claim has a link or a label. No material number is stated from memory.

## What dust does **[V]**

* Adhesion by electrostatic, van der Waals, chemical and magnetic forces (NASA NTRS 20260001878). Dayside charges positive, nightside negative.
* Apollo experience: seal failures, mechanism clogging, thermal-control problems, fender losses on the rover (Gaier, NASA/TM-2005-213610 lists nine categories). Lunar dust is hard and abrasive, mean grain about 40 µm ([Smithsonian/Air & Space](https://www.smithsonianmag.com/air-space-magazine/the-deadly-dust-of-the-moon-152807519/)).
* Apollo LRV radiators degraded by dust on at least five occasions in Apollo 12–17 (TFAWS 2024 paper).
* Lunokhod 2: closing the lid dumped dust on the radiator and the rover overheated (secondary sources). Lesson: **never dump dust onto sensitive surfaces when closing a hatch.**
* Mars rovers lived long thanks to wind "cleaning events"; there is no wind on the Moon (JPL; Lorenz and Reiss, PMC6350794).

## What NASA does about it **[V]**

| Approach | Status | Source |
|---|---|---|
| Passive low-adhesion coatings (work-function matching) | Research | NASA Glenn NTRS 20240012809, 20210023428 |
| Laser-patterned Kapton/FEP and similar surfaces | Flight payload | NTRS 20210024439, 20250010853 |
| Electrodynamic Dust Shield (active) | Demonstrated on the Moon | NASA KSC; Blue Ghost Mission 1; [National Geographic overview](https://www.nationalgeographic.com/science/article/moon-dust-nasa-clean-room-electronic-dust-shield) |
| Wear-resistant ceramic coatings | Lab tests; alumina beat 8YSZ | NASA Langley NTRS 20230003195; NTRS 20240012146 |
| Magnetic collection | Concept | [SpaceDaily](https://www.spacedaily.com/reports/Magnets_Might_Foil_Moondust.html) |

Longest-lived lunar rover so far is Yutu-2 (71 lunar days by 2024; Science Robotics 2022 via astronomy.com, not re-checked); Lunokhod's record was 321 days. Our Excavator needs decades of ground contact: **[W] far beyond any precedent.** Whether that is possible is an expert question; fleet-level replacement is the fallback.

## Materials per component

| Component | Option | Label | Note |
|---|---|---|---|
| Wheel | NiTi mesh (original) | [?] | Cold embrittlement open (NTRS 20260008869, 20190026976); nickel from Earth |
| Wheel | Woven metal mesh like Apollo LRV | [V: `../MATERIALS-POLICY.md`] | Alloy not chosen |
| Body shell | Ti-6Al-4V (original) | [?] | Dust abrasion not tested by us |
| Blade | Al-Mg-Sc, polished (original) | [?] | Scandium supply; hardness vs abrasive regolith unverified |
| Outer coatings | Ceramic wear layer, low-adhesion layer | [V] research only | See table above |
| Bearings in wheel module | Si₃N₄ with MoS₂ (original) | [?] | Dust-in-bearing behaviour untested |
| Arm-hinge seal | Ferrofluidic (original) | [?] **unverified**; magnetic dust may contaminate it | |
| Wiring insulation | Kapton (original) | [?] | |

We state **no** numbers for hardness, wear rate or mass of these materials until a source is linked.

## Design consequences **[E]**

1. Fewest possible moving interfaces on the outside (Test D, see software-test).
2. Static welded joints instead of seals wherever possible.
3. The arm hatch is the largest single risk: avoid it if the Ferry makes the arm unnecessary.
4. Never close a hatch or lid over loaded dust; keep dust away from radiators.
