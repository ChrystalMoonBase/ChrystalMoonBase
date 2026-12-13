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
- `OPEN_DENKPUNTEN.md` 4c: arm-modules -> arm-legs.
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
