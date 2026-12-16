# CMB Excavator — Architecture

**Status:** concept, open questions. Labels: [V] sourced, [E] estimate, [W] wish, [?] unknown.

## 1. Sealed black box **[W]**

The body is a closed, welded, life-limited box. There are no repair tools on the robots, so nothing inside is serviceable in place. A failed body is retired; another robot can push the dead unit to the scrapyard. The only replaceable parts are the wheel modules (the CMB8LF's legs are replaceable in the same spirit).

Design rule: **every opening, every rotating seal and every connector in the outer wall is a dust route.** Fewer is better. Our illustrative series-survival arithmetic (software-test D, assumptions in the report) favours designs with the fewest exposed interfaces.

## 2. Wheel module on a static axle stub **[W]**

* The body carries a fixed axle stub per wheel. The wheel module slides over it and rotates on it.
* The wheel module contains the gearbox and bearings (exposed, replaceable) and the driven half of a magnetic coupling.
* The motor and the driving half of the coupling sit inside the sealed wall. **No shaft crosses the wall.**
* Original option **[V: original README]**: NiTi superelastic mesh wheels. Cold behaviour and Earth supply of nickel remain open (see the original file and `../MATERIALS-POLICY.md`).

## 3. Torque through the wall by magnetic coupling **[?]**

Magnetic couplings transmit torque through a sealed non-magnetic wall without contact; they are used in pumps for leak-free drive ([USPTO 9,059,627, background](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9059627); [Misumi](https://uk.misumi-ec.com/en/techblog/product-info/magnetic-couplings)). They also give overload protection: when load exceeds the coupling torque, the halves slip ([Wikipedia: Magnetic coupling](https://Www.Wikipedia.org/wiki/Magnetic_coupling)). Torque depends on temperature, pole pairs and magnetic polarisation ([GlobalSpec](https://www.globalspec.com/learnmore/motion_controls/power_transmission_mechanical/magnetic_couplings)).

Open questions for experts **[?]**:

1. **Lunar dust is magnetic** (nanophase iron): it can be collected with magnets ([SpaceDaily, L. Taylor](https://www.spacedaily.com/reports/Magnets_Might_Foil_Moondust.html); [patent 20020134399](https://patents.justia.com/patent/20020134399)). A permanent-magnet coupling on the outside of the wall will attract dust. Does a thin dust layer matter, or does it jam the wheel-side half?
2. Torque density at wheel scale. A slow, high-force drive needs large torque; see section 4.
3. Behaviour of magnets and the sealed wall at lunar cold and heat.
4. Slip as a **feature**: the coupling cannot over-torque the body if the wheel jams.

NASA has funded a cryogenic magnetic fluid coupler concept for lunar dust-tolerant operation ([NTRS 20220016406](https://ntrs.nasa.gov/api/citations/20220016406/downloads/20220016406FINAL.pdf)); we have read only the abstract.

## 4. Drive train for slow, high force **[E]**

Because the machine is slow (1–100 m/h), power is small and force is large: pushing at 100 m/h with traction limit 340 N (μ 0.21) needs about 9.5 W; at μ 0.5 (assumed) 22.5 W (`../robot-fleet/calculations`). Two layouts to compare:

| Layout | Coupling on | Gearbox | Consequence |
|---|---|---|---|
| A | fast side (small magnets) | in wheel module, exposed | Gearbox must tolerate dust and be replaced with the wheel |
| B | slow side (large magnets) | inside sealed body | Larger, heavier magnets; gearbox protected |

**[?]** Which is better is an engineering question. Actuator reference (not a selection): CubeMars AK45-36, 36:1 planetary, rated 8 Nm, peak 24 Nm, 24 V, 349 g, operating −20…+50 °C ([openelab](https://openelab.io/products/cubemars-ak45-36-v3-actuator)). Its torque is far below what a 1 t machine needs per wheel without further reduction.

## 5. Suspension **[E]**

Software test: about 15 cm compliance under own weight kept at least 53° tilt margin in rock fields; a rigid frame lost the margin on a single 0.2 m rock. Bearingless compliant (flexure) suspension has no pivot bearings to clog with dust, but needs a mechanical engineer to confirm that 15 cm of flexure is possible at lunar cold. See [`stability-and-mobility.md`](stability-and-mobility.md).

## 6. Redundancy **[W]**

* Two independent flight computers, each able to run the robot.
* Battery in isolated packs; one failed pack must not take the bus down.
* Drive: per-wheel motor, so a failed wheel drive is isolated. Lunokhod provided a precedent: each of its eight wheels had its own motor and suspension, a frozen drive could be severed so the wheel freewheeled, and the rover could move with two wheels per side disabled ([EBSCO](https://www.ebsco.com/research-starters/history/soviet-rover-lunokhod-1-lands-moon)).

## 6b. Charging **[W]**

No laser receiver. The Excavator drives back and forth to a charging point and charges there (founder's decision, 13 Dec 2026; see [`../robot-fleet/README.md`](../robot-fleet/README.md)). The passive GaAs emergency panel of the original concept is an open option (BOM item 14).

## 7. Hibernation and heated key zones **[W]**

Same approach as the CMB8LF. See [`thermal-and-power.md`](thermal-and-power.md).

## 8. Network role **[W]**

The Excavator carries eyes and sensors and watches the other robots as they watch it. See [`../robot-fleet/README.md`](../robot-fleet/README.md).
