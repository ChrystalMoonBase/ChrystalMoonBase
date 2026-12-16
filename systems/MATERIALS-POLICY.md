# Materials policy — Earth-built robots, Moon-made replacement parts

**Status:** Concept rule, 2026-12-06 · **Licence:** CC BY-NC 4.0  
**Standing rule for this document:** every factual claim carries a link, or is marked **[unverified]**.

## The rule

1. **All robots are built on Earth.** Frames, structures and everything that is launched may use
   whatever materials are needed (for example PEEK-CF, Ti-6Al-4V, Vectran).
2. **Every part that is expected to be replaced later, and therefore eventually made on the
   Moon (in-situ resource utilisation, ISRU), must be designed so that it can be made without
   rubber, plastics or other imported organic material.** This applies to wear parts, seals,
   cables, wheels, finger contact surfaces, bearings and similar items.
3. If a replaceable part currently needs a non-ISRU material, the document must say so and name the
   open question, instead of hiding it.

## What the Moon provides (verified)

- 98–99 % of lunar rock and soil mass is seven elements: oxygen (41–45 %), silicon, aluminium,
  calcium, iron, magnesium and titanium.
  Source: https://sites.wustl.edu/meteoritesite/items/the-chemical-composition-of-lunar-soil
- **The highlands (where Peary lies) are rich in aluminium and poor in iron and titanium.**
  Average surface composition (Turkevich, 1973): highlands ("terrae") Al 10.1 %, Fe 1.8 %, Ti 0.15 %;
  maria Al 6.5 %, Fe 4.4 %, Ti 1.1 %.
  Source: https://www.knowledgedoor.com/2/elements_handbook/element_abundances_in_the_moon.html
  **Consequence:** at a highland site, **aluminium and silicon are the main structural ISRU materials**;
  iron and especially titanium are scarce. Ti-6Al-4V parts (used in the CMB8LF arms) are therefore
  **Earth-supplied**, not ISRU. [design note, to be reflected in `robot-cmb8lf/` documents]
- **Carbon is nearly absent:** lunar soils contain 4–280 ppm carbon, average 115 ppm (178 soils).
  Source: https://ntrs.nasa.gov/api/citations/19930009359/downloads/19930009359.pdf
- **Nickel is scarce:** lunar metal grains contain a few percent Ni and are of meteoritic origin
  (Apollo 16: 2–6 wt % Ni): https://www.earth.ox.ac.uk/node/3895076 ; the nickel content of
  typical chondrites is about 100 times that of lunar regolith:
  https://space.nss.org/settlement/nasa/spaceresvol3/asterres1d.htm
- **Rare earths exist but no ore is known.** KREEP rocks have high REE concentrations
  (USGS: https://pubs.usgs.gov/publication/fs20253049), but most lunar rocks have very low REE
  concentrations, and no extraterrestrial REE ore has been identified
  (https://agris.fao.org/search/en/records/65de75de63b8185d9ca8b80e). KREEP-rich terrain lies on the
  near side (Procellarum), not at the north pole.

## Materials by province (four provinces, long-term)

CMB's long-term vision has four provinces (`../roadmap/civilisation-blueprint/overview.md`). No single
province has every material; together they cover almost all of them. This is a **generational**
timeline, not a first-base requirement. The author's plan: from the start, **Auger robots (see
`../horizon/`) go towards the other provinces**; the order and route are open (see note below).

| Province | Materials advantage | Source / status |
|---|---|---|
| Solar Capital — Peary rim (highland) | Aluminium, silicon, calcium, oxygen; poor in iron and titanium | Turkevich table above; `../roadmap/civilisation-blueprint/mare-production-base.md` |
| Water Treasury — south polar cold traps | Water ice (hydrogen, oxygen) | Described in `../roadmap/civilisation-blueprint/south-pole-water-treasury.md` (its own sources) |
| Gateway Plains — equatorial near side (Oceanus Procellarum / Mare Tranquillitatis) | Iron and titanium (maria: Fe 4.4 %, Ti 1.1 % on average; Mare Tranquillitatis has about twice the titanium of other maria); the KREEP-rich Procellarum region is the only known lunar source of rare-earth-bearing rock | Turkevich table; Springer: https://link.springer.com/content/pdf/10.1007/BF00563091.pdf ; KREEP: https://agris.fao.org/search/en/records/65de75de63b8185d9ca8b80e |
| Bridge to Mars — far-side mare (Mare Moscoviense) | Mare basalt, presumably iron and titanium | **[unverified]** composition not checked |

**Carbon** (needed for steel, graphite and organic chemistry) remains the scarcest ingredient everywhere
(soil average 115 ppm). Whether polar volatiles supply it in useful amounts is **[unverified]**.

**Open (not decided):** the Horizon chapter limits the Auger to *communication and cabling*; energy
transport across large distances is judged physically impossible there (see
`../horizon/HORIZON_ISRU_cable_network.md`). Whether Auger robots, surface transport, or both connect
the four provinces — and over what distances (thousands of km between provinces) — has not been worked out.

## Metals that can be made on the Moon (verified routes, laboratory or study level)

- Molten regolith electrolysis (MRE): oxygen and metal alloys directly from regolith at about
  1,600–1,800 °C; molten-salt electrolysis (FFC-Cambridge) at about 950 °C.
  Source: https://arxiv.org/pdf/2408.05823
- A DLR system analysis of three production routes: low-carbon steel (hydrogen reduction of ilmenite plus
  carbonylation), ferrosilicon alloys (MRE), and aluminium–silicon alloys (FFC-Cambridge with vacuum
  distillation); 6,776 kg of plant hardware for 25 t/a of ferrosilicon from highland regolith.
  Source: https://elib.dlr.de/192364/
- Aluminium from a lunar highland simulant has been produced in the laboratory by electrochemical reduction:
  https://carleton.ca/ceser/wp-content/uploads/Walls-et-al._Factors-Affecting-the-Performance.-Electrochemical-reduction-of-a-lunar-simulant-to-aluminum_IAC-24D455x88177.pdf

## Replaceable parts and ISRU-compatible directions

| Part | Typical Earth solution | ISRU-compatible direction (status) |
|---|---|---|
| Wheels / tyres (Excavator) | Rubber tyre | Metal mesh (Apollo LRV used woven wire) — mesh from aluminium or ferrosilicon wire **[unverified]**; NiTi is Earth-supplied (nickel scarce, see above) |
| Seals | Rubber O-ring | Metal bellows, labyrinth seals, ceramic or metal seals, magnetic couplings **[unverified]** |
| Cable insulation | PVC, PTFE | Aluminium conductors with oxide, glass or mineral insulation **[unverified]**; see `../horizon/HORIZON_ISRU_cable_network.md` |
| Bearings and lubrication | Grease, plastic cages | See problem 1 below |
| Finger contact surface (CMB8LF; formerly "forming tip") | W-Re with HfC coating | Earth-supplied wear part (tungsten and rhenium not available); open question: ceramic or aluminium-based surface |
| Excavator blade | Al-Mg-Sc alloy | Scandium is not an ISRU material **[unverified: scandium on the Moon not checked]**; open: aluminium- or ferrosilicon-based blade |
| Mast tubes, fabric | PEEK-CF, Vectran, Dyneema | Launched structure (rule 1); replacement tubes could be metal |

## Long-term target: strict ISRU level

**Goal (decided 2026-12-06):** replacement parts are made **only from materials found on the Moon**.
The only exception is **electronics** (chips, lasers, sensors, and magnets if no alternative exists),
which remain imported at first. Printed-circuit boards should move to ceramic (aluminium oxide)
instead of plastic **[unverified]**.

This is a research programme, not a drawing change. Open problems, most difficult first:

1. **Lubrication and bearings.** ESA states that unlubricated metal surfaces wear rapidly and can cold-weld,
   and that ordinary lubricants evaporate in vacuum:
   https://www.esa.int/Enabling_Support/Space_Engineering_Technology/Science_of_friction_keeping_things_moving_in_space
   ESA's cold-welding assessment: https://www.esa.int/About_Us/ESA_Publications/STM-279_Assessment_of_the_Cold_Welding_between_Separable_Contact_due_to_Impact_and_Fretting_under_Vacuum
   The standard space solutions are dry-film lubricants (PTFE, graphite, MoS2, silver, lead, gold) and
   flexure hinges that move without sliding contact (NASA tribology overview:
   https://ntrs.nasa.gov/api/citations/20210010697/downloads/2021-04-08-Space%20Tribology-TAMU-DellaCorte-Final.pdf).
   **Most of those lubricants are not lunar materials** (plastic, carbon, molybdenum). Flexures and
   ceramic or hard-oxide bearings are the ISRU-compatible directions **[unverified]**.
2. **Steel without carbon.** With about 115 ppm carbon in soil, ordinary steel is not possible from
   regolith carbon alone. The DLR study above lists ferrosilicon and aluminium–silicon alloys as
   ISRU-routes, plus low-carbon steel via carbonylation (which needs a carbon source).
3. **Motors.** Strong permanent magnets need rare earths (see above: no ore identified).
   Direction: reluctance or induction motors from iron and aluminium windings **[unverified]**.
4. **Cables.** See table: aluminium conductors with glass, oxide or mineral insulation **[unverified]**.
5. **Springs and superelastic parts.** Steel or titanium springs instead of NiTi; titanium is scarce in
   highlands (see above).
6. **Precision and fatigue.** Parts that must survive millions of cycles need controlled metal quality and
   machine tools on the Moon **[unverified]**.

Related: `processing-modules/m-mre-electrolysis.md` (molten regolith electrolysis).

## What this means for existing documents

- Documents describing launched hardware stay as they are.
- Documents describing replaceable parts must carry a short "ISRU path" note or an open question,
  following the table above.
