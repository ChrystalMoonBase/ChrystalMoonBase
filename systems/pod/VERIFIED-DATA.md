# Pod — Verified Data, Mass Re-Check and Material Alternatives

**Chrystal Moon Base · Phase 0.2**
**Status:** Working document, 7 December 2026 (second pass, every source re-opened). Supersedes the unsourced mass figures in `overview.md`, `roadmap/phase-0.2-the-pod.md` and the website once reviewed. Nothing in the older documents has been deleted; they carry a pointer to this file.
**Licence:** CC BY-NC 4.0

> **Labels.** **[verified]** = the linked source states the number. **[calculated]** = our own arithmetic, inputs shown. **[unverified]** = no source, or only a secondary source. A launcher's or lander's capability to the lunar surface is always the operator's number to confirm, not ours.
> **Credit rule.** Every source is credited by name in section 10. If we used your work and you want the credit changed, open an issue.

---

## 1. Launch vehicle envelopes and capacities

| Item | Value | Status | Source |
|---|---|---|---|
| Falcon 9 payload to LEO / GTO / Mars (expendable) | 22,800 / 8,300 / 4,020 kg | [verified] | [SpaceX Falcon 9 page](https://www.spacex.com/vehicles/falcon-9/) · [AIAA vehicle guide](https://aiaa.org/vehicle-guide/vehicles/falcon) |
| Older SpaceX brochure gives LEO as 22,000 kg | superseded by the 22,800 revision | note | [SpaceX Capabilities & Services](https://spacex.com/media/Capabilities&Services.pdf) · [Space.com on the revision](https://www.space.com/32767-spacex-rockets-falcon-9-capabilities.html) |
| Falcon standard fairing, outer size | 5.2 m diameter, 13.2 m high overall; extended fairing 18.7 m | [verified] | [Falcon User's Guide, 2025-05-09](https://www.spacex.com/media/falcon-users-guide-2025-05-09.pdf) |
| Falcon usable payload envelope | 4.6 m wide, about 11 m high | [verified] **in the April 2020 edition only**; the 2025 edition lists the envelope in a downloadable table we have not read | [Falcon User's Guide, April 2020 (figure 5-1)](https://spacex.relayto.com/e/spacex-falcon-user-s-guide-oc92qkoxzo1jf/oedWDoKP41) |
| Falcon TLI capacity | the 2025 guide gives none; mass-to-orbit figures are "available upon request" | no official figure | [Falcon User's Guide, 2025-05-09](https://www.spacex.com/media/falcon-users-guide-2025-05-09.pdf) |
| Falcon Heavy payload to LEO / GTO / Mars | 63,800 / 26,700 / 16,800 kg | [verified] | [SpaceX Falcon Heavy page](https://spacex.com/vehicles/falcon-heavy) |
| Falcon Heavy to TLI, expendable | "over 15,460 kg"; 7,000–8,000 kg with boosters recovered | secondary source only | [elonx.net Falcon Heavy Compendium](https://elonx.net/?p=417) |
| Falcon Heavy "~20,000 kg to TLI" on our website | no source found | **[unverified] — to be replaced** | — |
| Starship payload envelope | 8 m diameter; extended volume up to 22 m height; standard fairing 9 m outer diameter | [verified] | [Starship Payload User's Guide v1](https://www.spacex.com/media/starship_users_guide_v1.pdf) |
| Starship payload to LEO | 100+ t (reusable baseline) | [verified] | same |
| Starship payload to lunar surface | **not available on a single launch**; 100+ t only with propellant transfer in orbit; figures assume full reuse | [verified] | same |
| Starship cargo to the Moon, timing | cargo flights not before 2028 per press reports | [unverified] | [NASASpaceflight](https://www.nasaspaceflight.com/2025/11/starship-block-3-path-moon/) |

## 2. Landers (who actually brings it to the surface)

| Lander | Surface payload | Status | Source |
|---|---|---|---|
| Intuitive Machines Nova-C | 100–130 kg; launch mass 1,908 kg; dry mass 675 kg; 845 kg LOX + 422 kg methane + 17 kg helium; VR900 engine, 3,100 N | [verified] | [Nova-C, Wikipedia](https://en.wikipedia.org/wiki/Intuitive_Machines_Nova-C) · [Intuitive Machines](https://intuitivemachines.com/nova-c) |
| Blue Origin Blue Moon MK1 | about 3,000 kg to the surface; 21,350 kg; 8 m tall; launches on New Glenn | [verified] (manufacturer claim; not yet flown) | [Blue Origin](https://www.blueorigin.com/lunar-transport) · [NASASpaceflight](https://www.nasaspaceflight.com/2025/12/blue-origin-update/) · [DARPA LunA-10 submission](https://www.darpa.mil/sites/default/files/attachment/2024-12/blue-origin-luna-10.pdf) |
| SpaceX Starship HLS | 100+ t with propellant transfer | see section 1 | [Starship guide](https://www.spacex.com/media/starship_users_guide_v1.pdf) |

**[calculated]** Nova-C delivers 5–7 % of its launch mass to the surface. A surface payload is always a small fraction of what leaves Earth.

## 3. Materials and components (kept as baseline; alternatives in section 6)

| Item | Value | Status | Source |
|---|---|---|---|
| Toray M55J fibre | density 1.91 g/cm³; modulus 540 GPa; strength 4,020 MPa; strain at failure 0.8 % | [verified] (fibre, not laminate) | [Toray M55J datasheet](https://www.toraycma.com/wp-content/uploads/M55J-Technical-Data-Sheet-1.pdf) |
| Al-Li 2099 | density 2.63–2.81 g/cm³ depending on product form | [verified] | [Alcoa 2099-T86 sheet](https://dtsheet.com/doc/1533572/specifications) |
| CIGS thin film, developer claim | above 2,000 W/kg bare blanket; 150–500 W/kg at array level | [verified] (claim) | [NASA NTRS 20090022290, Woods, Kalla, Ribelin](https://ntrs.nasa.gov/citations/20090022290) |
| Flexible CIGS array prototype | area density projected below 1 kg/m² | [verified] (project report) | [Kaufmann et al., PIPV2](https://core.ac.uk/download/54061703.pdf) |
| MMH/NTO thruster R-4D | Isp 312 s (vacuum), 490 N, flight heritage | [verified] | [R-4D](https://en.wikipedia.org/wiki/R-4D) |
| NTO/MMH high-performance engine (AMBR) | 330 s target | [verified] (target) | [NASA NTRS 20070031975](https://ntrs.nasa.gov/api/citations/20070031975/downloads/20070031975.pdf) |
| Delta-v from Earth escape to the lunar surface | 2.80 km/s; from low lunar orbit 1.87 km/s; from LEO 5.93 km/s | [verified] | [Delta-v budget](https://en.wikipedia.org/wiki/Delta-v_budget) (the page notes some of its own LEO/GTO figures are approximate) |

## 4. Rocket equation for a Falcon-class pod with its own lander [calculated]

Inputs: Isp 312 s, delta-v 2.8 km/s (from escape to surface), no gravity-loss or reserve margin. Mass ratio = exp(2800 / (312 × 9.80665)) = **2.50**, so **60 %** of the mass after TLI is propellant. With 3.0 km/s the ratio is 2.67.

| Launch case | Mass after TLI | Mass that can arrive (incl. empty tanks and engines) |
|---|---|---|
| Falcon Heavy expendable, 15,460 kg (secondary source) | 15,460 kg | about **6,190 kg** |
| Falcon Heavy, boosters recovered, 8,000 kg | 8,000 kg | about 3,200 kg |
| Falcon 9, lower bound from the Mars figure (TLI needs less energy than a Mars transfer, so TLI capacity should be at least 4,020 kg; our reasoning, not SpaceX's) | 4,020 kg | at least about **1,600 kg** |

## 5. What the current pod documents imply [calculated]

- Structure in `overview.md`: 4,200 kg including 600 kg landing fuel, so 3,600 kg without fuel.
- Robots: 16 × 250–350 kg = 4,000–5,600 kg (robot mass is the owner's estimate in `chassis.md`, [unverified]).
- Must arrive on the surface: **7,600–9,200 kg**. Needed after TLI at ratio 2.50: **19,000–23,000 kg**, of which **11,400–13,800 kg is propellant**.
- That exceeds Falcon Heavy expendable (about 15.5 t) and is about 20 times the 600 kg of fuel in `overview.md`. The website's 10,878 kg wet mass would put only about 4,350 kg on the surface.
- **Conclusion:** the functions in the documents are consistent; the mass budget is not. With its own lander, one Falcon Heavy carries roughly the structure plus 8–10 robots, not 16. A third-party lander or Starship removes the propellant problem from our side of the budget.

**Solar film.** `overview.md` has 110 kg for 600 m² (stated as 1,900 W/kg). Array-level 150–500 W/kg at the claimed ~104 kW gives **about 210–690 kg** [calculated]; at 0.2–1 kg/m² gives 120–600 kg [calculated]. The 110 kg figure also contradicts its own power claim (104 kW / 110 kg ≈ 945 W/kg).

**Still without any source:** mast 200 kg for 35 m; base plate 1,200 kg (a solid Ø4.6 m × 1.0 m Al-Li plate would be about 43,700 kg [calculated], so the plate is about 3 % solid); robot mass 250–350 kg; propellant tank volume.

## 6. Materials: what we keep, what else exists, and why

Nothing below replaces a baseline choice. Each alternative sits next to it with the reason, so engineers can decide.

### 6.1 Mast laminate

| | Choice | Why | Source |
|---|---|---|---|
| **Baseline (kept)** | M55J fibre in cyanate ester resin | In a NASA thermal-cycling study a cyanate ester system showed the greatest resistance to microcracking among the matrices tested; a NASA Goddard study of a carbon/cyanate ester composite for the James Webb telescope showed degree of cure controls cryogenic microcracking down to −253 °C; McGill work calls these composites resistant to microcracking | [NASA NTRS 19990009608](https://ntrs.nasa.gov/citations/19990009608) · [NASA NTRS 20060020067](https://ntrs.nasa.gov/citations/20060020067) · [Ajaja & Barthelat 2016](https://www.colorado.edu/lab/barthelat/media/90) |
| Alternative | M60J fibre | Fibre modulus 588 GPa vs 540 GPa (+9 %), density 1.93 g/cm³; but strain at failure 0.7 % vs 0.8 %, so less tolerant. Telescoping tubes are stiffness-driven, so this could allow thinner walls | [Toray M60J datasheet](https://www.toraycma.com/wp-content/uploads/M60J-Data-Sheet.pdf) |
| Alternative | M40J fibre | Strain at failure 1.2 %, strength 4,400 MPa, density 1.77 g/cm³, but modulus only 377 GPa. More forgiving on thermal strain, needs thicker walls | [Toray M40J datasheet](https://www.toraycma.com/wp-content/uploads/M40J-Data-Sheet.pdf) |
| Open question | thermal cycling at Peary | The studies above cover specific ranges; the real Peary rim cycle is not established, so laminate tests at that cycle are needed | — |

### 6.2 Mast architecture

NASA's Vertical Solar Array Technology project is developing vertical arrays on extendable masts "of up to 20 m" and has funded Astrobotic, Honeybee Robotics and others for masts deploying to about 10 m (32 ft); the original concept came from Martin Mikulas. Their masts are designed to retract for relocation; ours is deliberately fixed (collet locks). Our 35 m mast is well beyond anything in these programmes, so VSAT results are a lower-height benchmark, not proof. [NASA VSAT project overview](https://ntrs.nasa.gov/api/citations/20230012849/downloads/GCD%20Annual%20Review%20VSAT%20September%202023%20Final.pdf) · [NASA selects companies](https://www.nasa.gov/technology/nasa-industry-to-mature-vertical-solar-array-technologies-for-lunar-surface/) · [NASA LaRC reference design](https://ntrs.nasa.gov/api/citations/20240004914/downloads/VSAT%20Mechanisms%20Abstract%2020240418.pdf)

### 6.3 Solar generator

| | Choice | Numbers | Source |
|---|---|---|---|
| **Baseline (kept)** | CIGS thin film on roll-out arms | 600 m² at 15.7–21.5 %; array mass 210–690 kg [calculated]. Cell behaviour at low temperature and low light is only slightly reduced in published tests; thermal cycling tested only −55 to +125 °C, not lunar polar night | [Afshari et al. 2020](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2440490567) · [NASA LISA-T, NTRS 20170005334](https://ntrs.nasa.gov/api/citations/20170005334/downloads/20170005334.pdf) |
| Alternative | Triple-junction GaInP/GaAs/Ge cells | 30.7 % (XTJ Prime), cell mass 84–130 mg/cm²; the same ~104 kW needs about **311 m²** instead of 608 m² [calculated]; cells alone 261–404 kg [calculated] before substrate. Half the area, more cost | [Spectrolab XTJ Prime datasheet](https://www.spectrolab.com/photovoltaics/XTJ-Prime_Data_Sheet.pdf) |
| Alternative | Redwire ROSA roll-out array | 100–120 W/kg and 40 kW/m³ stowed, motorless boom deployment, flown on ISS, DART; 60 kW wings for Gateway. At 104 kW about **870–1,040 kg** [calculated]: heavier but flight-proven | [Redwire ROSA](https://rdw.com/product-archive/power/rosa/) · [pv magazine](https://www.pv-magazine.com/2025/07/07/redwire-deploys-60-kw-roll-out-solar-array-for-first-lunar-orbit-space-station/) · [NASA impact story](https://www.nasa.gov/missions/station/impact-story-roll-out-solar-arrays/) |

Why this matters: a smaller area (triple-junction) means less film to hang on the mast and less mast load; CIGS means less mass. Both options should stay open until a supplier quotes a datasheet.

### 6.4 Pod base structure

Baseline Al-Li 2099 (2.63–2.81 g/cm³). A carbon-fibre sandwich would be lighter (fibre density 1.91 g/cm³, laminate density [unverified]) but adds a carbon/metal thermal mismatch at the thruster and lander interface. We keep Al-Li for the metallic interface and leave CFRP panels as an option for the petals. Source: sections 3 and 6.1.

### 6.5 Propellant (only if the pod carries its own lander)

| | Isp | Effect on the 15,460 kg Falcon Heavy case | Source |
|---|---|---|---|
| **Baseline (kept)** MMH/NTO, R-4D class | 312 s | 6,190 kg arrive [calculated] | [R-4D](https://en.wikipedia.org/wiki/R-4D) |
| Higher-performance NTO/MMH (AMBR target) | 330 s | ratio 2.38, about 6,500 kg arrive [calculated] | [NASA NTRS 20070031975](https://ntrs.nasa.gov/api/citations/20070031975/downloads/20070031975.pdf) |
| Green monopropellant AF-M315E | 250 s in NASA's study; about 50 % denser, much lower toxicity, no freeze heater | ratio 3.13, about 4,930 kg arrive [calculated]: worse mass, easier handling | [NASA NTRS 20140008870](https://ntrs.nasa.gov/api/citations/20140008870/downloads/20140008870.pdf) · [NASA GPIM](https://www.nasa.gov/missions/tech-demonstration/green-propellant-infusion-mission-gpim-overview/) |
| Methane/oxygen (Nova-C, Starship) | flown to the Moon by Nova-C | cryogenic; long-soak boil-off not assessed here [unverified] | [Intuitive Machines](https://intuitivemachines.com/nova-c) |

## 7. The two pod variants

| | **Pathfinder pod** (Falcon 9 class) | **Full pod** (Starship class) |
|---|---|---|
| Launcher envelope | fairing 5.2 × 13.2 m outside; usable envelope about 4.6 × 11 m (2020 guide) | 8 m wide, up to 22 m high |
| Surface mass available | with own lander: at least ~1.6 t including lander hardware [our lower bound]; with a third-party lander: that lander's payload (Nova-C ~130 kg is too small; Blue Moon MK1 ~3 t) | up to 100+ t claimed, needs orbital refuelling; the design uses a small fraction |
| Indicative pod mass | **about 900–1,400 kg** [calculated; see `pod-pathfinder.md`] | **about 7,700–9,800 kg, 10,000–12,700 kg with 30 % margin** [calculated; see `pod-full-starship.md`] |
| Purpose | prove sintering, annealing, vertical solar and laser link with 2 robots | the full system: up to 16 robots, 35 m mast |

## 8. Corrections made in this second pass

1. The 4.6 × 11 m envelope is from the 2020 guide; the 2025 guide gives only the outer fairing size here. Both are listed.
2. Starship: our earlier summary implied 100 t to the surface; the guide says the lunar surface figure needs propellant transfer and is not available on a single launch.
3. Falcon 9 figures re-opened on the SpaceX page; an older brochure's 22,000 kg is noted as superseded.
4. Blue Moon MK1 (3 t) added as a realistic Pathfinder carrier.
5. Solar film mass corrected from 110 kg to 210–690 kg.

## 9. To do before the website changes

1. Download Table 4-1 of the 2025 Falcon guide and confirm the usable envelope.
2. Remove the Falcon Heavy 20,000 kg claim from the website (about 18 languages) or replace with a sourced figure.
3. Ask lander operators for their payload user's guide limits; those become the final numbers.
4. Get supplier datasheets for solar film and mast tubes; replace the [unverified] masses.

## 10. Credits

We credit the people and organisations whose published work this file relies on:
SpaceX (Falcon and Starship payload guides) · Blue Origin (Blue Moon MK1) · Intuitive Machines (Nova-C) · NASA and its authors: L. M. Woods, A. Kalla, R. Ribelin (ITN Energy Systems, CIGS study); the Vertical Solar Array Technology team at Langley and Glenn, including S. Belbin, C. Mills, R. Chan, and Martin Mikulas, originator of the concept; D. L. Polis, M. F. Sovinski, B. Harris, D. Puckett (cyanate ester cryogenic durability); J. A. Carr, D. R. Boyd, M. M. Finckenor (LISA-T) · C. A. Kaufmann and the PIPV2 consortium · H. Afshari, B. K. Durant, C. R. Brown, K. Hossain, D. Poplavskyy, B. Rout, I. R. Sellers (CIGS at low temperature) · J. Ajaja and F. Barthelat (McGill) · Toray (fibre datasheets) · Alcoa (2099 alloy) · Marquardt and Aerojet Rocketdyne (R-4D, AMBR) · Redwire and Deployable Space Systems, ROSA patent holders Brian R. Spence and Stephen F. White · Spectrolab · the Wikipedia contributors of the pages linked above · elonx.net.
