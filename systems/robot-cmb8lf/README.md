# CMB8LF — Autonomous Octopod Construction Robot

**Chrystal Moon Base · Phase 0.2**
**Status:** Concept proposal — no prototype exists. Open question, not a specification. Revised 6 Dec 2026 (head-less, two-laser, four-finger hands).
**Kinematic reference:** [Robugtix T8](https://www.robugtix.com) — 8 legs, 3 DOF/leg, verified platform
**Licence:** CC0 (documents) · CERN-OHL-S-2.0 (hardware designs)

---

## Design philosophy: identical sinters, fully capable

There are no specialists. There is no dependency between robots. Every CMB8LF is identical to every other CMB8LF, and every CMB8LF can do everything. (Since 13 Dec 2026 the fleet also includes an Excavator and Ferries with their own bodies; all robots share identical electronics, but only the CMB8LF carries laser receivers. See [`../robot-fleet/README.md`](../robot-fleet/README.md).)

This is not a choice driven by elegance. It is driven by reliability. On the Moon there is no repair crew. With many identical sinter chassis, loss of one robot means loss of one robot's share of capacity — nothing more. The others continue unchanged.

---

## Key specifications

| Parameter | Value | Notes |
|---|---|---|
| Mass | ~250–350 kg | Estimate only — not a design target; robustness first |
| Legs | 8 × 3-DOF | T8 kinematic architecture |
| Head | None (head-less) | Brain in the body; sensing distributed over body and legs |
| Configuration | 6 stance · 2 arm-legs | Front pair — each carries one laser in its palm |
| Hand | 4 precise fingers (N/E/S/W) | Tweezer, scoop and laser-shroud modes (see below) |
| Lasers | 2 per robot | One sinters, one anneals (slow cooling); either palm can take either role |
| Foot type | Snowshoe flat plate | 400 × 150 mm — no sinkage in 1/6 g regolith [unverified, needs test] |
| Frame | Ti-6Al-4V (Earth-supplied) | Highland regolith is poor in Ti and Fe; see `../MATERIALS-POLICY.md` |
| Armour | Mineral fibre (anorthosite) + MgAl2O4 ceramic | Multi-layer thermal and impact protection |
| Power | Laser beaming | GaAs PV receivers distributed over the body; cautious 30–40 % efficiency margin |
| Battery | Solid-state, distributed (25 units) | See `chassis.md` |
| Temperature range | −180 °C to +130 °C | Full Peary crater rim operational envelope [unverified] |
| AI system | Triple Modular Redundancy (TMR) | Fault-tolerant autonomous control |
| Degraded mode | 5-leg gait | On single leg failure — no mission abort |
| Dust sealing | Triple-ring brush NiC fibre | All joints and rotation interfaces [unverified] |

Leg couplings use the electromagnetic (EPM) interface described in `chassis.md`. Work tools are **not** swapped: the lasers are fixed in the palms.

---

## The two-arm system: sinter and anneal

Two arm-legs. Two lasers. One continuous motion. Details in `sintering-task.md`.

- **Sinter laser** (one palm): heats the regolith to sintering or melting temperature. Reference temperatures: ~1,200 °C for mare basalt, ~1,550 °C for highland anorthosite (Peary). The anorthosite coupling to near-infrared light is uncertain and must be tested.
  **Design standard (founder decision, 13 Dec 2026):** the sinter laser works at a target melt temperature of **1,800 °C**, independent of spot size and beam power. Reason: certainty of a full melt and good fusion between layers matters more than speed. This is a deliberate margin of about 250 K above the ~1,550 °C anorthite reference, not a material property. Its effect on energy use, evaporation of volatiles in vacuum, melt-pool flow and cooling stress has not been calculated or tested yet.
- **Anneal laser** (other palm): follows closely behind the sinter spot and cools the material slowly, which reduces thermal-stress cracks and brittleness. The roles can be swapped at any time (either palm, either role).
- A thermal camera watches the spot; the AI adjusts power and speed.
- The robot builds **layer by layer**: a very thin layer is melted, then the next layer on top, up to a total thickness of ~25 cm.

> **Feedstock note:** The ~1,200 °C figure is basalt-referenced. The Peary feedstock is highland anorthosite, which melts hotter (~1,550 °C), raising laser-energy demand. See `systems/sintering/laser-sintering-physics.md`.

### The four-finger hand

Each arm-leg ends in a hand with four fingers (north, east, south, west) around the palm that carries the laser:

- **Precision:** the fingers position accurately; two pointing down can act as tweezers.
- **Scooping:** the fingers can scoop loose regolith.
- **Shroud:** while the laser fires, the four fingers close around the beam and protect the surroundings (and the robot) from stray light and spatter.
- **Contact surfaces:** where fingers touch hot material a high-melting metal is the candidate (tungsten-rhenium class, optional HfC coating, melting point 3,958 °C). Caveats: W-Re is brittle at lunar cold (pre-heat before contact), is non-magnetic, and is Earth-supplied (no Peary source). Whether molten anorthosite sticks to it is untested. Sources and further caveats: `../MATERIALS-POLICY.md`.
- **Thermal isolation:** a ceramic thermal break (aerogel + ZrO2 standoffs) between hot finger/palm parts and the Ti-6Al-4V arm structure [design idea, untested].

Details of motion and stance: `front-limbs-arm-mode.md`.

### If something fails

- **Leg or arm-leg damaged:** decouple it (EPM leg interface), AI re-plans the gait; 5-leg degraded mode.
- **A laser fails:** the other laser takes over the sinter role (either palm can do either role) at reduced quality (no slow cooling) until repair or replacement by another robot or by hand.
- Spare palms/fingers as Earth-supplied wear parts are an open question.

### Two robots working together

One robot works a patch alone. Two robots can also collaborate on the same surface (one sinters, the other anneals), which doubles throughput on critical sections and gives natural redundancy.

---

## All sensors integrated in the chassis

Every CMB8LF carries the full suite permanently, distributed over body and legs:

- Terrain scanner (LiDAR/ranging) — continuous surface mapping
- Thermal camera and temperature sensors — sintered surface temperature in real time
- Beam tracking photodiode — quadrant sensor for laser power alignment at 100 Hz
- Structural load sensors — in each leg segment
- Stereo/work-zone cameras — for situation assessment by a human engineer (not real-time control: ~2.6 s delay)

---

## Stability during arm operation

Six stance legs hold the robot steady while both arm-legs work. Snowshoe feet distribute ground pressure; all six legs splay wide, lower the centre of mass and pre-load before arm contact. The stability margin of a six-leg stance under arm reaction forces has not been analysed yet.

---

## Heavy regolith moving

Moving large volumes of loose regolith and excavating tunnels is the job of the robot types in `systems/robot-excavator/` and the Auger worms (`horizon/`). The CMB8LF scoops only small amounts with its fingers. The earlier EPM-swapped bulldozer blade and digger tool were already moved to the CMB Excavator on 2026-07-20 and are no longer CMB8LF tools.

---

## What this replaces

**Archived concepts:** four specialist robot types (melter, all-rounder, temperature buddy, bulldozer); a detachable-head variant; EPM-swappable laser module and forming tip. Current concept: identical head-less chassis, two lasers in the palms, four-finger hands.

---

## Open questions

| Question | Why it matters |
|---|---|
| Does molten regolith (anorthosite) adhere to HfC-coated W-Re finger surfaces? | Core feasibility of the contact surfaces |
| Cold brittleness of W-Re at lunar temperatures | Pre-heat procedure needed |
| Thermal break performance under -150C to +1200C cycling | Ceramic standoffs must survive repeated thermal shock |
| Laser thermal management in the palm | Heat routing within confined arm structure |
| Molten regolith cooling rate in lunar vacuum | Determines the anneal-laser timing |
| LiPON battery after repeated thermal cycling | Leg segment power reliability |
| Sintering energy nominal 8000 kWh per cubic metre | Deliberate high design margin (founder); real value to be measured |
| Regolith bearing capacity at Peary rim | Determines leg stance force limits |

---

## Directory structure

```
systems/robot-cmb8lf/
├── README.md                         <- this file
├── chassis.md, front-limbs-arm-mode.md, sintering-task.md, ...
├── tools/
│   └── README.md
└── reference/
    └── kinematic-reference-t8.md
```

---

**Repository:** github.com/ChrystalMoonBase/ChrystalMoonBase
**Contact:** info@chrystalmoonbase.com
