# CMB Excavator — Indicative BOM (Earth-built prototype class)

**Status:** indicative list of functions with candidate parts. **No prices are stated unless a source is linked.** Sizes and counts are goals **[W]**. This list is deliberately less detailed than the CMB8LF BOM because the concept is still open.

| # | Module | Candidate (not a selection) | Qty | Function | Label |
|---|---|---|---|---|---|
| 1 | Sealed body | Welded plate box, size ~2.4 × 1.6 × 0.7 m assumed in the thermal model | 1 | Black-box housing | [W] |
| 2 | Wheel module | Mesh wheel + gearbox + driven magnet half | 6 | Locomotion; replaceable | [W] |
| 3 | Drive motor | BLDC, inside the body, one per wheel. Reference class: CubeMars AK45-36 (rated 8 Nm, peak 24 Nm, 24 V, −20…+50 °C) [V: [openelab](https://openelab.io/products/cubemars-ak45-36-v3-actuator)] — **too weak and too cold-limited for direct use** | 6 | Torque source | [?] |
| 4 | Magnetic coupling | Synchronous permanent-magnet coupling across a non-magnetic wall | 6 | Torque through the wall | [?] |
| 5 | Suspension | Compliant (flexure) elements, ~15 cm compliance | 6 | Rock tolerance | [E] |
| 6 | Tool | Blade, 1.2 × 0.4 m (original) or counter-rotating drums | 1 | Level/dig | [?] |
| 7 | Arm (optional) | Retractable arm inside body; roller-screw actuator class (Exlar GSX class about 12,500 lbf continuous [V: [Thomasnet](https://news.thomasnet.com/fullstory/actuator-motor-delivers-up-to-12-500-lbf-continuous-thrust-467320)]) | 0–1 | Deeper digging | [?] |
| 8 | Battery | Li-ion packs, isolated, ballast-sized; 150–250 kg heating-only case at ε 0.02 [E] | ≥ 2 packs | Energy | [E] |
| 9 | Heaters | Resistive heaters, zone controlled | n | Hibernation recovery, key zones | [W] |
| 10 | Computers | Two independent flight computers | 2 | Control, redundancy | [W] |
| 11 | Motor controllers | Per-motor controller on CAN (CMB8LF uses moteus) | 6 | Drive | [W] |
| 12 | Sensors | Stereo cameras, lidar, IMU, tilt sensors, current/thermal sensors; different types for shared-blind-spot reasons | n | Perception, network role | [W] |
| 13 | Radiator | Dust-shielded or dust-cleaned radiator | 1–2 | Day heat rejection | [?] |
| 14 | Emergency panel | Passive GaAs panel (original option) | 1 | Recovery | [?] |
| 15 | Comms | Local network radio to the fleet | 1 | Network | [W] |

Mass and cost are not stated: they depend on open choices (arm, tool, battery strategy). First numbers should come from an engineering study, not from this table.
