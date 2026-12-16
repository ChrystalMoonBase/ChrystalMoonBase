# Session 2026-07-20 — Robot family renamed, headless propagation, website sync

## Robot family renamed (English, functional, no CMB letter code)

- `systems/robot-bobcat/` → `systems/robot-excavator/` — **CMB Excavator** (dig/doze).
  Document rewritten and merged with `head-bulldozer.md`, `tools/bulldozer-blade.md` and
  `tools/digger-tool.md`, which were previously placed on the L1.
- `systems/robot-transport/` → `systems/robot-ferry/` — **CMB Ferry** (hauler, loads itself).
- `CMB8LF-B1` (tunnel mole) → **CMB Auger** in `horizon/HORIZON_ISRU_cable_network.md`
  and `horizon/README.md`.
- Decisions recorded: Excavator probably on wheels (dust concern with tracks), hybrid
  power (onboard + beaming), Excavator does not load itself (the Ferry does that — "many
  hands"), sensors specific per robot class (no reuse of octopod sensors), comms/
  autonomy framework shared across the whole fleet.
- CMB8LF remains the name for the octopod family (S1/L1); the Chrystal Moon Base brand
  name remains unchanged.

## Headless design fully propagated (CMB8LF-L1)

- `head-attachment-mechanism.md` archived to `archive/` with a supersession note
  (the bayonet coupling mechanism for the old swappable-head model no longer exists).
- `head-bulldozer.md`, `tools/bulldozer-blade.md`, `tools/digger-tool.md` removed —
  content merged into `robot-excavator/README.md`.
- `tools/README.md`: the EPM rack table now contains only the sintering laser and the
  W-Re tip (bulldozer/digger are no longer L1 tools).
- `overview.md`: bulldozer question marked as resolved (dedicated robot); only the heavy
  sintering nozzle remains an open engineering question.
- `OPEN-DESIGN-INQUIRY-robot-head.md`: status changed from "weighing" to "adopted,
  propagated, validation remains welcome".
- Stray outdated head-swap references updated in: top-level `README.md`,
  `OPEN_POINTS.md`, `roadmap/phase-0.2-the-pod.md`,
  `systems/ai-and-monitoring/cybersecurity.md`,
  `roadmap/phase-0-earth/demonstrator-3-robot-locomotion.md`.
- Top-level README build target adjusted: **CMB8LF-S1-HL** (headless) is now the primary
  build target; the original CMB8LF-S1 (detachable head) remains documented as an
  earlier parallel variant.

## Synchronizing the website (`public/index.html`)

- 3 dead links to `systems/robot-cmb-r1/` repaired → they now point to
  `systems/robot-cmb8lf-l1/`, `systems/CMB8LF_v1_HL/` and `systems/robot-excavator/`.
- Robot-count inconsistency (8 vs. 16) corrected: all English instances now consistently
  say "sixteen" (2 per garage × 8 garages; a higher number is possible after packaging
  engineering).
- Outdated description of fixed teams of 4 specialists ("one melter... one
  stabiliser... one bulldozer...") rewritten to the task-allocation model + a separate
  Excavator, in all English duplicates of the i18n dictionary (62 lines).

## Known open items (not covered in this session)

- The non-English language versions (28 languages) of the "eight robots" / fixed-teams
  text were **not** covered in this pass — only the English source text was updated. This
  requires a separate translation pass.
- The unused i18n keys `pc.r1.blade` / `pc.r1.digger` (in all language versions) became
  orphaned now that the buttons link directly to the Excavator document, but have not
  been cleaned up.
- The four robot documents with material choices/cabling (L1 material upgrade, Excavator,
  Ferry, Auger) were deliberately **not** written in this pass — they will be worked out
  together in a separate session.

## Continuation — CMB Excavator fully worked out (evening session)

- Locomotion final: NiTi (Nitinol) superelastic mesh wheels (NASA Glenn heritage), no
  tracks, no screw drive.
- Mechanism final: blade fixed/external/passive (no moving parts, so no dust risk), dig
  arm foldable under a hatch with a fixed bucket (no EPM tool swap needed on this
  machine any more).
- Three operating modes (transit/dozing/digging) recorded as the solution to the
  speed-versus-force compromise of direct-drive electric motors.
- Materials: NiTi wheels, Ti-6Al-4V chassis + arm, Al-Mg-Sc blade, Si3N4/MoS2 bearings,
  ferrofluidic seal on the single arm hinge, polyimide cabling — all without a
  Peary-ISRU restriction (robots are built and tested on Earth).
- Motor candidates: Exlar/Tolomatic (roller-screw actuators replacing hydraulics) for the
  main arm hinge; CubeMars AK45-36 / MyActuator RMD-X10 V3 (same CAN-bus BLDC family as
  the S1's moteus) for wheel hubs and lighter joints.
- Power: first-order estimate 20-35 kW peak, based on comparable terrestrial 1-4 tonne
  excavators (14-25 kW motors).
- **Important change of course:** laser beaming for heavy work **dropped** — round-trip
  efficiency (~45% laser generation x ~50-60% GaAs reception ≈ 25%) would require ~140 kW
  of mast input power for 35 kW usable on the robot, which would claim almost the entire
  mast budget (129-177 kW, intended for the whole 16-robot L1 fleet). The Excavator is now
  **fully onboard battery, garage-charged** (just as the octopods keep the mast laser
  exclusive because they work stationary). The battery also serves as a counterweight
  against the blade reaction force.
- Small passive GaAs emergency panel added: no active-work power, only intended to let it
  crawl back to the garage under its own power in case of battery degradation or getting
  stuck.

## Still open for a next session

- Ferry and Auger documents not yet worked out with the same depth (materials/motors/
  cabling) — only the Excavator was completed today.
- Exact motor count and torque budget per joint (depending on arm geometry and digging
  force targets).
