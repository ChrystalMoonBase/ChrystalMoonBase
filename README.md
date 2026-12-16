# Chrystal Moon Base
## Official Public Repository

**A concept proposal for a permanent Moon base built from local lunar materials by autonomous robots.**
No flags. No patents. For all of humanity.

**Website:** https://chrystalmoonbase.com
**Licence:** Designs and documents: CC BY-NC 4.0 (attribution required; commercial use by licence) · Software: Proprietary (final software not published; early v1 prototype code can be read for reference)
**Status:** Phase 0 — Earth demonstrators (concept and planning stage)
**ESA OSIP:** Qualified — Open for Discussion · 2026

---

## What This Is

Chrystal Moon Base is an openly published concept for building a permanent human settlement on the lunar north pole (Peary Crater rim, 88.63°N) using:

- **Autonomous octopod robots** (CMB8LF) — identical sinter robots powered by laser beamed from a ~35-metre solar mast, working together with an Excavator and Ferries (garage capacity 16 robots; the mix is a wish, see [`systems/robot-fleet/README.md`](systems/robot-fleet/README.md))
- **In-situ laser sintering** — fusing Peary highland regolith (anorthosite) into structural sintered glass-ceramic floors, walls, and dome foundations
- **600 m² roll-out CIGS solar system** — ~104–143 kW continuous power
- **Local material processing** — ~20 processing modules extracting glass, aluminium, oxygen, silicon, and (pending confirmed ice) water from the Moon
- **Multi-layer glass domes** — aluminium-reinforced, self-sealing habitats for permanent human residents
- **Maglev transport** — connecting all base facilities

> **Materials note:** Peary is highland / anorthosite terrain — aluminium-, silicon-, calcium- and oxygen-rich, but iron- and titanium-poor. Aluminium (not titanium) is the local structural metal. See `PEARY-MATERIALS-REFERENCE.md`.

---

## The Founder

**Berechja Kerkdijk**
Hegelsom, Limburg, Netherlands.
No PhD. No laboratory. No investors.
Just a man with a dream — researched and grounded in current science and technology.

---

## CMB8LF Prototype — Scale Prototype

The **CMB8LF Prototype** (Chrystal Moon Base 8 Legged Freaks, version 1) is a 1:3.5 scale prototype of the CMB8LF lunar robot. It is the door that opens all other doors — a fully functional demonstrator that proves the concept physically.

**Update, 6 Dec 2026:** the CMB8LF Prototype is **head-less**: all sensors are integrated into the body, there is no head module and no ninth coupling. The two former variants (`CMB8LF_v1` and `CMB8LF_v1_HL`) have been merged into `systems/CMB8LF_v1/`; the old head module is archived in `systems/CMB8LF_v1/archive-head-variant/`.

**Key specifications (CMB8LF Prototype, head-less — current build target):**
- 24× brushless BLDC motors with moteus r4.11 CAN controllers
- Distributed 22V power (25 independent battery nodes)
- Wave gait locomotion (maximum stability — 7 feet always grounded)
- Dual-laser palm: 808nm sinter + 976nm anneal (real glass powder sintering)
- 4-finger adaptive gripper: box grip / pincer / foot modes
- Bistable electromagnetic coupling (8 identical leg interfaces)
- All sensors integrated into the body — no detachable head module
- Full vacuum compatibility (MoS₂ dry film · Si₃N₄ ceramic bearings · PEEK-CF)
- CAN bus internal · FSO laser communication external

**See:** `systems/CMB8LF_v1/`

---

## Repository Structure

```
foundation/
  governance/         CMB authority, tenant model, Earth relationship
  location/           Why Peary Crater — site selection and data
  philosophy/         Open-publication principles, civilisation blueprint

media/                Pitch, technical, and vision one-pagers

roadmap/
  phase-0-earth/      Five Earth demonstrators (validation programme)
  phase-0.2-the-pod.md
  phase-1-foundation.md
  phase-2-the-city/
  phase-3-spaceport.md
  phase-4-beyond.md
  civilisation-blueprint/

systems/
  CMB8LF_v1/          ← Scale prototype robot (BUILD THIS FIRST)
    cad/              All 3D models (OpenSCAD) — hardware designs
    docs/             BOM, assembly, shopping list
    diagrams/         Wiring, system overview
    (software is proprietary and kept in a separate private repository)
  robot-cmb8lf/       Lunar robot concept specification
  sintering/          Laser sintering physics
  pod/                MAST-POD — mast, solar, laser, anchoring
  processing-modules/ All 13 resource extraction modules
  domes/              Habitat dome architecture
  life-support/       Atmosphere, water, food, radiation, gravity
  ai-and-monitoring/  Base AI, safety systems
  underground-network/Tunnels, maglev, emergency shelters
  surface-access/     Decontamination sequence

public/               Website source (chrystalmoonbase.com)
```

---

## Current Status

| Phase | Status |
|---|---|
| Phase 0 — CMB8LF Prototype prototype | **Active development** |
| Phase 0 — Earth demonstrators | Planning |
| Phase 0.2 — The Pod | Concept proposal |
| Phase 1+ | Long-term concept |

---

## How to Contribute

**Find an error:** Open a GitHub Issue.
**Improve a document:** Fork → edit → pull request.
**Build the prototype:** Follow `systems/CMB8LF_v1/README.md`
**You are an engineer:** Review the specifications. Find the problems. Say so clearly.

**Help us validate an adopted design decision:** We have committed to an **integrated,
head-less robot** over the earlier **detachable-head** design, and we still want
engineering input on whether we made the right call. See **`OPEN-DESIGN-INQUIRY-robot-head.md`**.

All contributors credited in `CREDITS.md`.

---

## Philosophy

The ISS proved that former rivals can build what neither could alone.
CERN proved that 23 nations can discover what one never would.
Chrystal Moon Base aspires to that same principle.

The Moon belongs to all of us.
This repository is our invitation to build it right.

---

## Contact

- **Email:** info@chrystalmoonbase.com
- **Website:** https://chrystalmoonbase.com
- **X:** [@chrystalbase](https://x.com/chrystalbase)

---

*No flags. No patents. No false promises.*
*Just a question worth asking honestly — and a Moon worth building together.*
🌙
