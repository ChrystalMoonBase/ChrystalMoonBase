# Changelog — 13 Dec 2026 (robot documentation pass)

Goal: one consistent story for all robots (CMB8LF, CMB8LF Prototype, CMB Excavator, CMB Ferry, CMB Auger).
All robots of one type are identical, head-less, with every sensor and both lasers built in; roles are software tasks.

## Renamed
- `systems/robot-cmb8lf-l1/` -> `systems/robot-cmb8lf/` (no "L1" any more). The old folder now holds one notice file so older links still lead somewhere.
- `head-sintering.md` -> `sintering-task.md`
- `head-thermal-buddy.md` -> `thermal-buddy-task.md`
- `head-watcher.md` -> `watcher-task.md`
- `head-storage-in-pod.md` -> `spare-parts-storage-in-pod.md`
- All references in the repository and the website link to the robot folder were updated. Historical changelogs and archived documents keep their old names on purpose.

## Corrected content
- "Bulldozer" robots/role -> **CMB Excavator** (`swarm-logic.md`, `leg-architecture.md`). Note: the Excavator is wheeled, so the old remark about its "leg design" was replaced by a pointer to its wheel question.
- "Infrared (annealing) lamps" -> **annealing laser** (`swarm-logic.md`, `thermal-buddy-task.md`).
- Removed remaining head-swap / interchangeable-head / tool-head / tool-rack statements (`failure-modes-and-degradation.md`, `ai-onboard.md`, `cargo-carrying-protocol.md`, `laser-communication.md`, `swarm-logic.md`, `spare-parts-storage-in-pod.md`, `leg-architecture.md`).
- "Forming tip" -> **finger contact surface** (`MATERIALS-POLICY.md`, `laser-sintering-physics.md`).
- `CMB8LF-L1` -> `CMB8LF` and removed "L1-Sinter/Dozer/Watcher" role variants (media one-pagers, `horizon/`).
- Demonstrator 3: the arm-module/tool swap test was replaced by a **leg swap** test. The >=90 % success figure was carried over from the old head-swap criterion and is marked "target, to be confirmed".
- Licence/legal scope lists: "tool head interfaces" -> "palm-laser and four-finger-hand interfaces" (`LICENSE-HARDWARE.md`, `LEGAL-STRUCTURE.md`).
- `OPEN_POINTS.md` 4c: arm-modules -> arm-legs.
- Website (`public/index.html`): the pod text said **eight** robots in 27 languages; now **sixteen**, matching English and the documents (keys `ms.p.245` and `ms.p.416`).

## Not changed on purpose
- "L1" inside the CMB8LF Prototype BOM and docs means **Laser 1** (808 nm sinter laser), not a robot name.
- `OPEN-DESIGN-INQUIRY-robot-head.md` keeps its name; it is the record of the head-less decision.

## Still open
- Website card "pc01x" (Demonstrator 1) in all languages: still says "Gen-2 robot" and "CO2 laser", and ">100 MPa" while the roadmap says >=50 MPa. Needs one decision and a change in 29 languages.
- Other legacy "Gen-" robot names on the website (Gen-4 EBM robots, Gen-3D Cryo-Miner, Gen-4C engraver).
- `[unverified]` items in `MATERIALS-POLICY.md` still need sources.
- Technical claims in the Auger chapter (`horizon/`) and in the Excavator/Ferry documents were checked for naming and the materials rule only, not re-verified against sources.

## Added later on 13 Dec 2026 (founder decisions)
- **No CO2 laser:** the base is purely electronic; CO2 lasers are excluded (`sintering-task.md`, `m-build-sintering.md`).
- **Design standard melt temperature 1,800 °C**, independent of spot size and power; reliability over speed (`robot-cmb8lf/README.md`, `laser-sintering-physics.md`, `thermal-buddy-task.md`, notes in `crack-prevention.md` and `energy-budget-per-m2.md`). Energy, evaporation in vacuum, melt flow and cooling stress at 1,800 °C are not yet calculated.
- Website Demonstrator 1 card (all languages): "Gen-2 robot" -> CMB8LF, "CO2 laser" removed, 1,100–1,200 °C -> 1,800 °C. The compressive-strength figure on that card (>100 MPa) still conflicts with the roadmap (>=50 MPa) and is unchanged.
- The CMB8LF Prototype's 2 W class diode lasers reaching 1,800 °C is untested (noted in its README).

- Compressive strength is an **open question**, not a claim: the ">100 MPa" sentence was removed from the website Demonstrator 1 card in all languages; the roadmap and one-pager now call the ≥50 MPa figure a target to be measured.

## Website: questions instead of certainty (second round, 13 Dec 2026)

- Rewrote as goals / open questions, in all 29 languages (31 language blocks): `p0.num`, `pc01x`, `pc02x`, `pc03x`, `pc05x`, `pc06x`, `pc07x`, `pc08x`, `pc09x`, `p11.desc`, `p11.sub`. No "proof", "demonstrated" or strength claims remain in these cards; prototype scale is now 1:3.5 (the site said 1:5), sixteen identical robots, 1,800 °C, no CO₂ laser.
- Fixed: English `pc09x` contained Chinese text; Arabic block now contains real Arabic for these keys (it was transliterated Russian); Russian block uses Cyrillic.
- Fixed: duplicate (later-wins) copies of the card keys inside the Chinese and Filipino blocks.
- Fixed: a stray Dutch sentence that had slipped into `ms.p.265` of 28 other languages (replaced by the correct text).
- Removed ~60 misaligned `ms.p.*` entries each from the ZH, JA, RU and FIL blocks (old text sitting under the wrong IDs, incl. old CO₂ laser / 1,100–1,200 °C claims). The site falls back to English for these until proper translations are made.
- Repo: LICENSE.md links fixed (stray space), missing `peary-deployment-map.svg` reference marked "to be added", `gait.py` comment, Filipino "bulldozer" → CMB Excavator.

### Still open after this scan
- ~60 `ms.p.*` texts per language (ZH, JA, RU, FIL) need real translation.
- Legacy robot names in later-phase cards (Gen-3D Cryo-Miner `pc12x`, Gen-4C Laser Engraver `pc17l`, Gen-6A-Hot/Cold `pc27t/x`) and "Gen-2" in a few `ms.p.*` texts: decide whether these still exist.
- `loc.e.p2` / `loc.e.m3`: the words "battery backup" are left in English in most languages.
- Other certainty wording in later cards and Falcon Heavy payload figure (15 t vs 20 t) still to be checked against sources.

## Robots that are not CMB8LF (evening pass, draft)
- **CMB Excavator** (`systems/robot-excavator/`): rewritten as concept v2 (sealed black-box body, replaceable wheel modules, magnetic-coupling concept, hibernation, dust and materials with sources, indicative BOM, wiring concept, open questions). The earlier concept is kept unchanged as `ORIGINAL-CONCEPT-2026-07-20.md`. The unsupported "~80,000 lbf Exlar / ~100,000 lbf Tolomatic" claim is flagged: Exlar GSX is listed at about 12,500 lbf.
- **Software test** (`systems/robot-excavator/software-test/`): four figures and seven CSVs, with the explicit statement that this is purely software and gives no guarantee about a real test.
- **CMB Ferry** (`systems/robot-ferry/`): corrected to an all-terrain vehicle (earlier text said "sintered paths only"); tilt-angle table, hole-viewing geometry, network sensing, indicative BOM. Original kept.
- **Fleet** (`systems/robot-fleet/`): new draft composition 1 Excavator + 2 Ferries + 5 CMB8LF = 8 per block (16 = 2 blocks). Lists documents that still say "16 identical CMB8LF"; they were **not** edited.
- Nothing about the CMB Auger yet.

## "16 identical CMB8LF" reconciled (evening)
Updated in `README.md`, `media/*one-pager.md`, `OPEN_POINTS.md`, `roadmap/phase-0.2-the-pod.md`, `systems/pod/{overview,pod-full-starship,VERIFIED-DATA,power-budget,laser-system}.md`, `systems/robot-cmb8lf/{README,swarm-logic,spare-parts-storage-in-pod}.md`, `reference/kinematic-reference-t8.md`: now "up to 16 robots (garage capacity); sinters identical; Excavator and Ferries added; mix is a wish; only sinters use the laser". "Road First" amended: the Ferry is all-terrain, only the sinters stay on the hard road.

## Software tests, round 2 (evening, draft, nothing uploaded)
- New reports: `systems/robot-excavator/software-test/round2/`, `systems/robot-ferry/software-test/`, `systems/robot-fleet/software-test/` (tests E–L; purely software, assumptions flagged, no guarantee).
- Findings that should feed the robot documents once the package is complete: wheels vs legs cannot be decided by the traction model (E); magnet coupling is feasible torque-wise but dust halves it at 4 mm per face (F); Ferry must not tip its bed on slopes (G); more watchers saturate at the shared blind spot, so sensor diversity matters (H); radiator ~1 m² + hibernation, emissivity dominates battery size (I, K); fleet leveling time scales with 1/speed and with depth (J); fewest wall penetrations gives the longest body life (L).
