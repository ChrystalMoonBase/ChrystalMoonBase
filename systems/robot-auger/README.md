# CMB Auger

**Status:** DRAFT, 15 Dec 2026. First design basis, built from the founder's decisions and existing literature. Nothing here is tested.
**Evidence labels:** **[V]** source linked, **[E]** our own estimate with visible calculation, **[W]** wish / assumption / founder decision, **[?]** unknown.
**Disclaimer:** every number computed by us comes from pure software or simple arithmetic. No guarantee about a real test.
**Companion documents:** `../../horizon/HORIZON_cable_design_basis.md` (the cable the Auger lays), `../../horizon/HORIZON_north_pole_resources.md` (what is known about the place), `../../horizon/HORIZON_ISRU_cable_network.md` (network concept; sections on the Auger front/rear zones are being revised to match this document).

---

## 1. What the Auger is

The Auger is the robot that makes the underground conduit and lays the network cable in it in one pass. **[W]** It is not a separate cable-laying step: the cable is produced by the cable factory and fed into the conduit as the Auger advances.

Concept, as stated by the founder **[W]**:
- A drill head at the front; behind it a melt zone that forms a smooth glass conduit; the whole worm acts as the cooling element that consolidates the melt; the motor sits at the rear.
- The Auger is supplied through the same cable it lays (energy and communication), so it needs nothing else from the surface.
- The route only starts when the purified stock is at least 1.5 to 2 times the need of the route. The cable factory and the purification factories are separate; the cable factory idles until stock suffices. Critical parts stay heated (survival heating).
- Time is not a constraint: slow but sure.

## 2. Decisions taken (15 Dec 2026)

| # | Question | Founder's answer [W] | Consequence |
|---|---|---|---|
| 1 | Worm diameter | Design around the cable; no fixed 70 mm | Conduit must hold cable + rollers + clearance (section 4) |
| 2 | Rock or boulder in the way | Melt straight through | Needs a power reserve and a slow-advance mode (section 5) |
| 3 | End of route | For now: the worm stays at the end as a network node. Founder's note: a network is a loop, and ideally the route is planned so the Auger finally returns to the factory; that is for the specialists to decide | Open question, section 8 |
| 4 | Wear of the heated tip | Run as cold as possible for long life | Lowest tip temperature that still melts; slow advance (section 5) |
| 6 | Scope of the first network | The first network runs only between the mast-pods and the 505 m diameter circle (the base platform), not 100 km between peaks. Precision is very important. The cable feeds the Auger from the start and must carry data from the start | Hub-and-spoke: one spoke from each landing peak to the centre of the 505 m platform; both ends of every first route are fixed, surveyed surface points (section 7b) |
| 5 | Positioning | Like all other equipment and robots, the Auger carries all sensors; several systems together can triangulate its precise position | Sensor fusion plus network triangulation (section 7b) |

## 3. What already exists (prior art)

All of this is terrestrial and mostly from the 1960s–1970s. None was done on the Moon or in vacuum **[?]**.

- **Rock-melting drills exist.** The Los Alamos "Subterrene" was invented in 1960; electrically heated laboratory-scale drills penetrated igneous rock at useful rates with moderate power [V]. https://www.osti.gov/servlets/purl/5696488
- **Melting leaves a glass lining.** The penetrator melts the hole instead of chipping it; the cooled stem consolidates the melt into a dense glass lining [V]. https://space.nss.org/settlement/nasa/spaceresvol3/mnrinrt1c.htm . This matches the founder's "whole worm is the cooling element".
- **"Melting-consolidating" type pushes the melt into the surrounding ground,** and is described as designed for porous rock or soft ground [V]. https://www.osti.gov/servlets/purl/10185682 . Loose regolith is porous, which fits; whether the melt can be pushed aside in lunar regolith has not been shown **[?]**.
- **Proven sizes:** 50 mm glass-lined holes, one run to 26 m (82 ft) in volcanic tuff [V]. https://www.osti.gov/servlets/purl/4389629
- **Larger paper design:** a coring system for a 300 mm glass-lined hole was designed for 150 kW electric power [V]. https://www.osti.gov/servlets/purl/4329019 . Design only; not shown to be built.
- **Insensitive to rock hardness:** the Los Alamos review says the method is relatively insensitive to composition, hardness, structure and temperature of the rock [V]. https://www.osti.gov/servlets/purl/5696488 . It does not say how much power massive rock costs compared with porous soil **[?]**.
- **Advance rate depends on power supplied to the hot tip** [V]. https://core.ac.uk/download/216352785.pdf
- **Tip materials:** electrically heated graphite, tungsten or molybdenum penetrators [V] (https://www.osti.gov/servlets/purl/10185682); temperatures of 1700–2000 K; molybdenum and tungsten react with carbon to form carbides, and a 30 µm CVD tantalum-carbide film was proposed against this [V] (https://www.osti.gov/servlets/purl/4326421). A later design heated a tungsten tip to 2300 °C with pyrographite elements and thermally isolated the tip from the following stem with a pyrographite insulator [V]. https://apps.dtic.mil/sti/pdfs/ADA067565.pdf
- **A lunar tunneller concept exists:** NASA studied a cone-shaped melting head with an actively cooled mid-section that solidifies the walls into a lining [V]. https://ntrs.nasa.gov/citations/19890007687 . Its energy supply differs from CMB's and is not used here; only the mechanical layout is relevant.
- **Tether handling on the Moon:** JPL's Axel rover carries a spool for a 300–350 m, 4 mm tether [V] (https://www.jpl.nasa.gov/site/research/media/posters/2022/R21102p.pdf); a tether rover unspooled a superconducting tether below 5 N tension in regolith-simulant tests [V] (https://digitalcommons.mtu.edu/michigantech-p/16810); JPL tested tether abrasion in a lunar thermal environment [V] (https://spw.aerospace.org/files/2026/05/4_PSA_A.-Kourchians_Presentation.pdf). These are metres to hundreds of metres, not 100 km, and not buried **[?]**.

## 4. Diameter

- The cable's outer diameter comes from the cable software sandbox in `HORIZON_cable_design_basis.md`: about 82 to 163 mm for two poles, depending on assumed glass strength and voltage (82 mm at ±150 kV with 20 kV/mm, 109 mm at ±100 kV with 10 kV/mm, 163 mm at ±75 kV with 5 kV/mm). Software only; all inputs are wishes **[E]**. The 70 mm figure in the founder's memory therefore does not hold a cable of this class **[E]**.
- **[W] assumption for sizing:** roller height 15 mm and clearance 5 mm on each side. Result: conduit inner diameter ≈ cable OD + 2 × (15 + 5) mm = **about 120 to 200 mm** **[E]**. Roller height is not designed yet **[?]**.
- Proven prior art is 50 mm, paper design 300 mm **[V]**. A 120–200 mm worm sits between them; it is an extrapolation **[?]**.

## 5. Power (rough scaling only)

The 300 mm design needs 150 kW **[V]**. If the heat needed per metre of advance scales with the bore cross-section, at equal advance rate:

| Bore (mm) | Power at the same advance rate [E] |
|---|---|
| 120 | 150 × (120/300)² = 24 kW |
| 150 | 150 × (150/300)² = 37.5 kW |
| 200 | 150 × (200/300)² = 66.7 kW |

Caveats **[?]**: the advance rate behind the 150 kW figure was not in the text we read; lunar anorthite melts at about 1553 °C (see the north-pole document) and may need more heat than the terrestrial rocks tested; heat losses into cold regolith and the vacuum are not modelled. The founder's "slow but sure" means the advance rate may be set far lower, which lowers the power but lengthens the route time. The cable's own transmission losses between factory and Auger are in the cable document.

## 6. Melt and lining

- **[E]** Anorthite-rich highland melt may crystallise quickly over a narrow temperature interval (see `HORIZON_north_pole_resources.md`, section 5), so the lining may be a glass-ceramic rather than clear glass. A regolith-simulant glass-ceramic is reported with thermal expansion of 6.4–9.8 × 10⁻⁶ per °C and a softening point near 919 °C [V], but that is a mare simulant, not highland anorthosite. https://scholar.hit.edu.cn/en/publications/microstructure-thermophysical-and-mechanical-properties-of-bulk-g/
- Melting starts at 1125–1175 °C for a mare simulant (JSC-1A) [V]; highland anorthite is higher **[?]**. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11785779/
- **Wall strength is an assumption [W], to be checked by specialists.** The founder's reasoning: the worm advances slowly, so vibration is low, and the tube is assumed strong enough. The overburden load is small according to the sources below, which supports this but does not prove it.
- **Regolith load and compactness [V].** Bulk density rises from about 1.30 g/cm³ at the surface to about 1.92 g/cm³ below 100 cm (https://ntrs.nasa.gov/citations/20220018853); another set gives 1.52 at 10 cm and 1.83 at 100 cm (https://ntrs.nasa.gov/citations/20220014634). Cohesion is 0.1–1 kPa at the surface and rises to above 3 kPa by 0.5–1 m depth; friction angle rises from about 30–50° to about 55° with depth (https://arxiv.org/abs/2511.08503). Porosity falls to about 42% deeper (https://arxiv.org/abs/1306.1622). So the founder's recollection is consistent with the sources: compact below the first metre, loose only at the surface.
- **Vertical stress [E]:** about 9.6 kPa at 3 m depth for 1.96 g/cm³ (cited calculation: https://alshibli.utk.edu); our own scaling gives roughly 32 kPa at 10 m (1.9 g/cm³ × 1.62 m/s² × 10 m). Small compared with ordinary engineering materials; the real question is the lining's strength after cooling **[?]**.
- **Open consequence of compact regolith [?]:** the "melting-consolidating" type needs porosity to push the melt into. Deeper regolith is less porous (about 42%), so the melt may have to be pushed less far, or the worm may need to remove material. Not shown anywhere for lunar regolith.
- **Priority [W]:** only the domes need to be clear in the design; the visual look of the conduit wall is not important.
- Other unknowns **[?]**: lining thickness, whether trapped gas in vacuum makes bubbles that weaken the wall, and whether a conduit wall can serve as the cable's insulation (the glass conduit and the cable's glass insulation are different things; the cable insulation question is in the cable document).

## 7. Tip life

- **[W]** Run the tip as cold as still melts. Wear and carbide formation rise with temperature [V, see section 3]. We found no wear rate per kilometre **[?]**.
- Tip material is not chosen: graphite, tungsten and molybdenum all have prior art **[V]**. Where the material comes from on the Moon, given the founder's rule that all materials are purified to the highest achievable grade, is an open question **[?]**; none of these is an aluminium-from-anorthite product.

## 7b. Positioning underground (founder decision 15 Dec 2026, then analysis)

**[W] Founder's decision:** the Auger carries the same full sensor set as every other CMB machine, and diverse systems together provide a triangulation for its precise location.

**What the sources show [V]:**
- GNSS cannot be used underground; tunnel-boring machines on Earth use an inertial gyro-compass with dead reckoning, reported with millimetre accuracy relative to the planned axis, with manual drift correction at known points. https://www.vmt-gmbh.de/en/?p=3449 and https://www.exail.com/resources/customer-stories/providing-tunneling-boring-machines-unmatched-navigation-accuracy-through-fog-technology (the same article notes surface-reference methods lose accuracy once the machine is more than a few metres underground).
- Fibre-optic-gyro inertial navigation is established for trenchless pipelaying in shallow ground. https://pmc.ncbi.nlm.nih.gov/articles/PMC10303591
- A tether can act as a drift-free sensor: tether length and angle gave 0.05 to 0.07 m RMSE over 4.5 m tethers on a drone testbed (small scale, not underground). https://repository.tudelft.nl/person/Person_0ee62c95-40bf-4f02-8c1e-decb121f5512 ; tethered SLAM using deployed length plus bearing to anchor points is also published. https://api.crossref.org/works/10.1177%2F0278364917732639
- Relay-style localization (each robot measures range and bearing to the previous one, positions chained) is published for lava-tube exploration. https://arxiv.org/pdf/1803.02818

**Added by the founder (15 Dec 2026, later message) [W]:**
- The first network only joins the mast-pods and the 505 m diameter circle. The founder's reasoning: all peaks where a mast-pod could land are known, and the platform centre is placed so that the routes from all peaks to it are about equally long. This matches the repository, which already places the platform at the least-squares circumcenter of the four peaks (`foundation/location/peary-deployment.md`). Peak-to-peak links come later.
- **Precision is very important.** No tolerance has been chosen yet **[?]**.
- The Auger is powered through the cable from the first metre, and must be able to send data through the cable from the first metre. So sensor data can reach the surface in real time, and the fusion of all sensors can run on the surface rather than only on board.

**Consequence [E]:** both ends of a first route are fixed surface points whose positions are known (a mast-pod and the platform), so the Auger starts at a known point and must end at a known point. This allows a start reference, an end check, and course corrections steered towards the target, which is a stronger situation than a free-running bore.

**Length of a spoke [E] (correction to an earlier remark):** the platform sits near the centre of the four rim peaks, so each spoke is roughly the crater radius. Peary's diameter is given as 73 to 79 km (see `HORIZON_north_pole_resources.md`), so a spoke is about 36 to 40 km horizontally, and about 150 km of cable for four spokes. The crater is about 1.5 km deep and the rim stands 2 to 3 km above the floor **[V, repository and sources there]**, so the route also climbs or descends; the true path is somewhat longer and the route must follow a slope **[?]**. The error budget therefore concerns about 40 km per spoke, not hundreds of metres. The two ends are not equal in kind: the platform end is a fixed 505 m target, the peak end is a narrow ridge (see `foundation/location/landing-and-precision-targeting.md`).

**What follows [E], to be checked:**
1. Radio and laser signals do not travel through metres of regolith, so triangulation to surface machines is not possible by those links once the Auger is deep. The triangulation must therefore use what does pass underground: the cable itself (length paid out, timing of signals along it), inertial sensors, and any in-ground sensing (for example vibration or acoustic ranging to surface stations **[?]**, not shown for the Moon).
2. The cable gives a distance along the route (about how much has been laid), which is a drift-free measure of path length but not of direction. Inertial sensors give direction but drift. Fusing both is the standard approach.
3. Gyro-compass north-finding depends on the planet's rotation rate. The Moon turns once in about 27.3 days, about 0.55°/h against 15°/h on Earth, roughly 27 times slower **[E: 360°/27.32 d]**. Accuracy of inertial heading on the Moon is therefore an open question **[?]**; a Moon-specific reference (known start point, surveyed waypoints, the rotation axis near the pole) is needed.
4. Position resets are possible wherever the route reaches a surface-connected point (domes, nodes, the factory); the planned loop back to the factory would give a closing check on the whole route.
5. Position error accumulates with length. The allowed error on arrival is a design requirement nobody has set yet **[?]**; with precision very important, this number comes first, before the sensor choice. The founder does not know the consequence of 10 m against 1 m (15 Dec 2026), so both are written out here for the specialists:

   | | 10 m | 1 m |
   |---|---|---|
   | Relative to a ~40 km spoke [E] | 0.025 % of the length | 0.0025 % of the length, ten times stricter |
   | Relative to the 505 m platform [E] | 2 % of the diameter, arrives well inside | 0.2 % of the diameter |
   | Needs a precise target position? | The best global lunar positions are about 10 m (LOLA, see 7c), so 10 m is within what is already known **[V, see 7c]** | Only with a local survey of the end point to better than 1 m (for example beacons or reflectors placed after landing) **[?]** |
   | Navigation burden | Course corrections steered towards the known end point may be enough **[?]** | Probably needs the cable itself as a length reference plus frequent fixes **[?]**; cost unknown **[?]** |

   A laser mark on the surface (a designation spot) does not decide this: its spot is metres wide at tens of km and it cannot pass through regolith. See 7c.

## 7c. Laser marking and what is already known about positions on the Moon

- A laser spot is as wide as beam divergence times distance. Example: 0.3 mrad gives a 1.5 m spot at 5 km **[V: US patent 8049869]**; beam jitter of a small designator is specified below 50 to 100 µrad **[V: DSIAC, dsiac.dtic.mil technical inquiry on low-SWaP laser designators]**. At 40 km the same divergence gives about 12 m **[E: 0.3 mrad x 40 km]**.
- The Moon has no atmosphere, so there is no scattering loss **[E: physical reasoning]**; the spot is still metres wide.
- LRO's laser altimeter LOLA: 5 beams of 100 µrad, 5 m spots, 10 cm range precision **[V: NASA NTRS 20220014571]**; global geolocation better than 10 m **[V: Smith et al. 2016/2017, NTRS 20160008718]**; for four south-pole landing sites improved to about 10 to 20 cm horizontal within 16 x 16 km **[V: Barker et al., NTRS 20205009660]**. Whether the same was done at Peary is not known **[?]**.
- Consequence: the knowledge of where the platform centre is (about 10 m globally) is the limit, not the laser spot.

## 8. Open questions (to ask the founder one section at a time)

1. **End of route** (founder said: for the specialists): does the Auger ever return to the factory, and is the route planned as a loop? **[?]**
2. **Steering and positioning** (founder: all sensors on board, several systems triangulate; see section 7b): which sensors work underground, how much position error is allowed on arrival at the end of a spoke (about 40 km; 10 m or 1 m, see 7b item 5 and 7c; specialists to decide), and where are the reset points? **[?]**
3. **Propulsion:** how does the worm advance? Pushed from the rear by a motor against the finished lining, or pulled by the cable? The founder said the motor is at the rear. **[?]**
4. **Debris and gas:** what happens to material that cannot be pushed into the regolith (rock, trapped gas)? **[?]**
5. **Rollers:** shape, material, cold-welding risk of metal on metal in vacuum **[?]**; see the cable document.
6. **Survival heating:** which parts, how much power while the Auger waits, and where from **[?]**.
7. **Communication on the cable:** the founder requires data over the cable from the first metre; which conductor carries it, and whether the Auger needs its own data link at the front **[?]**.
8. **Safety stop:** what happens on a cable break while the Auger is melting (the melt zone must not freeze the worm in place) **[?]**.

## 9. Next steps

- Software test: pull force on the cable versus length, with and without rollers, as a pure software test with the disclaimer above.
- Update `HORIZON_ISRU_cable_network.md` sections on the Auger front and rear zones (the 3–5 cm diameter guess no longer holds).
- Ask the founder the open questions in section 8, one section at a time, combined with new searches.
