# Cable design basis — DC power + communication + earth, aluminium, designed once

**Status:** DRAFT, 15 Dec 2026. Concept only. Every number below is either linked to a source **[V]**, calculated by us from visible inputs **[E]**, a wish or assumption **[W]**, or unknown **[?]**.
**Disclaimer:** the ladder in section 5 is a purely software calculation with assumed inputs. It gives no guarantee about a real cable, a real test or a real lunar installation.
**Relation to other documents:** this document supersedes the thin, communication-only cable assumption in `HORIZON_ISRU_cable_network.md` (§1.2, §5.4, Fig. 3 panel C, the 3–5 cm conduit guess in §7). Those passages in the network document have been marked as superseded by this document. Nothing here has been published.

---

## 1. What the cable must do (founder requirements, 15 Dec 2026)

| # | Requirement | Label |
|---|---|---|
| 1 | The cable is **direct current (DC)** | [W] |
| 2 | It carries **communication** as well as power | [W] |
| 3 | It includes an **earth (ground) conductor** | [W] |
| 4 | It must handle **high power** ("krachtstroom"), not just a trickle | [W] |
| 5 | It is **designed once, for the end state**. The base grows over decades and the voltage rises with it, but the cable is not meant to be replaced later. Insulation and earth are sized for the highest voltage from day one | [W] |
| 6 | The conductor is **aluminium from the base's own factories**, purified to the highest practical grade before use | [W] |
| 7 | It is **laid as it is made**. The cable factory feeds the Auger directly | [W] |
| 8 | Small **rollers every ~30 cm on the cable jacket**, made in the cable factory, so the cable rides on the conduit floor with low friction and can be reeled back onto a spool if it breaks (a 100 km cable cannot be repaired halfway) | [W] |

**Recollections that could not be traced.** The founder remembers (a) a four-cable system (plus, minus, earth, communication is our reading, not confirmed), (b) an earlier thickness study, and (c) an Auger of about 70 mm diameter. A search of past conversations and of this repository found no record of them. They are treated here as hints, not as facts **[?]**.

## 2. Power basis: where 20 MW comes from

The repository gives power numbers only for the pod (104–143 kW continuous, `systems/pod/power-budget.md`). For domes, life support, maglev and the processing factories it lists open questions and no figures. The estimate below fills that gap.

**Population.** `systems/domes/dome-count-and-layout.md` targets about 500 residents in total. The founder confirmed 500 as the maximum [W].

| Item | Average power | Basis |
|---|---|---|
| Living and working, 500 × 5 kW | 2.5 MW | ~4.7 kW per person from a 6-person NASA base camp (28.05 kW, [NASA/CR-2020-220368](https://ntrs.nasa.gov/citations/20200001622)); ~5 kW per person from a ~20 kW habitat for a small crew ([NASA NTRS 20220004165](https://ntrs.nasa.gov/api/citations/20220004165/downloads/NETS%20Powering%20the%20Moon%20(002).pdf)) [E] |
| Farm lighting, 15,000–25,000 m² | 1.8–3.0 MW (2.4 used) | LED vertical farm ~15 W/ft² at 6,570 h/yr ([US DOE SSL 2020](https://www.energy.gov/sites/prod/files/2020/07/f76/ssl-agriculture-jun2020.pdf)) → ~121 W/m² average; area from `systems/domes/dome-farm.md` [E] |
| Oxygen production | 0.5 MW | NASA reference for an evolved base ([NASA NTRS 19930018777](https://ntrs.nasa.gov/citations/19930018777)). Very uncertain: 24 kWh/kg O₂ ([KIT/PNAS 2025](https://publikationen.bibliothek.kit.edu/1000180152)) versus ~104–123 kWh/kg from MRE data ([NASA MRE demo](https://ntrs.nasa.gov/api/citations/20250005608/downloads/MRE_SRR_Core_presentation.pdf), [MIT model](https://dspace.mit.edu/entities/publication/be50a699-718a-447f-b6ed-c15ec7f417ba)) [?] |
| Aluminium, 500 t/yr | 0.74 MW | 13 kWh/kg best Hall–Héroult figure ([EPA](https://archive.epa.gov/sectors/web/pdf/ch3-1.pdf)); 500 t/yr is a wish [W] |
| Other factories | 2.5 MW | pure wish [W] |
| Maglev, transport, other (10 %) | 0.9 MW | wish [W] |
| **Total** | **~9.5 MW** | |
| **× 2 (founder's rule)** | **~19 MW** | |

**Design goal: 20 MW for the network [W].**

**Important gap, stated openly.** The pods deliver 104–143 kW, so 20 MW is roughly 130–180 times what a pod provides. The cable network is therefore a *capability target*. How 20 MW is generated is an **open question [?]** and this document does not propose an answer.

## 3. Conductor

- **Material:** purified aluminium. About 62 % of copper's conductivity for conductor-grade 1350 alloy ([arXiv 2011.03090](https://arxiv.org/pdf/2011.03090); IACS = 58.1 MS/m at 20 °C) → resistivity ≈ 2.78 × 10⁻⁸ Ω·m **[E]**. Per unit weight aluminium conducts about twice as well as copper ([arXiv 2011.03090](https://arxiv.org/pdf/2011.03090)). Density 2.70 g/cm³ ([HyperPhysics](https://hyperphysics.gsu.edu/hbase/pertab/al.html)).
- **Purity [W]:** every material used in the base, the cable conductor and the insulation glass included, is purified to the highest grade that is achievable. It is not a question of "good enough". Time is not the constraint: building up the purified stock may take months or years, in line with the project's slow-but-sure principle.
- **Consequence for the repository:** `systems/processing-modules/m-aluminium-refining.md` has a 99.99 % refining step (Hoopes-type cell) and currently calls ultra-pure aluminium a "minority" need, and marks the step as the most Earth-dependent in the base (fluoride electrolyte). With the purity principle the whole cable core comes from that step, so that sentence is outdated. That file has now been updated to match.
- **Open [?]:** which purity is actually *achievable* on the Moon for aluminium, and whether purified glass has a higher dielectric strength than ordinary glass (no source found yet).
- **Feedstock at the north pole:** see `HORIZON_north_pole_resources.md`. Short version: highland anorthite (CaAl₂Si₂O₈) is the expected source of both aluminium and glass; no measured composition for Peary itself was found, so Apollo-based highland values serve only as a proxy. The insulation numbers in section 5 use borosilicate glass, not anorthite glass.
- **Lunar cold** lowers resistance, so the 20 °C value is conservative [E].

## 4. Method (what the ladder calculates)

Per line: bipolar DC, ±V to earth, two metal poles, a return through the poles (earth conductor carries only fault or imbalance current).

- Line length **100 km** [W] (link target in `HORIZON_ISRU_cable_network.md`). Note (15 Dec 2026): the first network is hub-and-spoke from each rim peak to the platform centre, so a first spoke is about 36–40 km (Peary radius, `../systems/robot-auger/README.md` section 7b). At a fixed 5 % loss the conductor area scales with length, so the 100 km ladder is conservative for a first spoke; the 100 km case stays as the later peak-to-peak and growth case **[E]**.
- Allowed resistive loss **5 %** of line power [W].
- Current per pole I = P / (2V). Cross-section per pole A = P · ρ · L / (0.1 · V²) [E].
- Insulation thickness t ≈ V / E, with E the glass dielectric strength. Range used: **5 kV/mm (conservative) to 34 kV/mm** for borosilicate glass ([MakeItFrom](https://www.makeitfrom.com/material-properties/Borosilicate-Glass)). Dielectric strength of *regolith-derived* glass is **unknown [?]**.
- Pole outer diameter = conductor + 2 × insulation. Two poles side by side = 2 × pole diameter (minimum; earth, communication and rollers come on top).

## 5. The voltage ladder (full data: `data_cable_ladder_dc_aluminium.csv`)

Selected rows, one pole's conductor and the two-pole bundle:

| Line power | ±V | Current per pole | Conductor area | Conductor Ø | Al in conductors, 100 km, both poles | Glass at 5 / 34 kV/mm | Two poles, conservative |
|---|---|---|---|---|---|---|---|
| 5 MW | ±10 kV | 250 A | 1388 mm² | 42 mm | 750 t | 2.0 / 0.3 mm | 92 mm |
| 5 MW | ±50 kV | 50 A | 55.5 mm² | 8.4 mm | 30 t | 10 / 1.5 mm | 57 mm |
| 5 MW | ±100 kV | 25 A | 13.9 mm² | 4.2 mm | 7.5 t | 20 / 2.9 mm | 88 mm |
| 5 MW | ±320 kV | 7.8 A | 1.4 mm² | 1.3 mm | 0.7 t | 64 / 9.4 mm | 259 mm |
| 20 MW | ±10 kV | 1000 A | 5552 mm² | 84 mm | 2998 t | 2.0 / 0.3 mm | 176 mm |
| 20 MW | ±50 kV | 200 A | 222 mm² | 16.8 mm | 120 t | 10 / 1.5 mm | 74 mm |
| 20 MW | ±100 kV | 100 A | 55.5 mm² | 8.4 mm | 30 t | 20 / 2.9 mm | 97 mm |
| 20 MW | ±320 kV | 31 A | 5.4 mm² | 2.6 mm | 2.9 t | 64 / 9.4 mm | 261 mm |

**What the ladder shows [E]:**
1. **Low voltage is metal-hungry.** At ±10 kV one 20 MW line needs about 3,000 t of aluminium over 100 km and a conductor 84 mm thick. That is a shipping problem even with local production.
2. **High voltage is insulation-hungry.** At ±320 kV the metal is a thin wire but the glass needs 9–64 mm per side, depending on the glass.
3. **A middle band is sensible.** Around ±50 to ±100 kV the two poles come out at roughly 25–100 mm depending on glass quality (full range in `data_cable_ladder_dc_aluminium.csv`). The founder's recollection of ~70 mm fits this band, which is weak support, not confirmation.
4. **The insulation figure is the weakest number.** The 5–34 kV/mm range is a factor of seven and applies to ordinary borosilicate glass, not lunar regolith glass.

**Why these numbers are lower bounds [E]:**
- t = V/E assumes a flat field. In a round cable with a thin conductor the field is higher at the conductor surface, so the real insulation is thicker.
- The conductor areas are set only by the 5 % loss. Mechanical strength, fault current, handling stress and heating limits may need a thicker conductor.
- Earth conductor, communication line and rollers are not included.
- DC in vacuum brings effects (surface charge, space charge, triple points) that this calculation does not cover [?].

For scale, a terrestrial HVDC land cable with polymer insulation at ±525 kV and a 3,000 mm² copper conductor has an indicative diameter of about 140 mm ([Prysmian datasheet](https://www.prysmian.com/staticres/525-kV-HVDC/7/)); the ±525 kV SuedLink project is rated for 2 GW ([Prysmian](https://www.prysmian.com/sites/default/files/20210826_PG_GermanCorridors_Sheets_Suedlink_ENG.pdf)). A cable for 5–20 MW is a very different size class.

## 5b. Which voltage? Sandbox recommendation (software only)

A software sandbox compared voltages from ±10 to ±320 kV for a 20 MW, 100 km line, with all inputs wishes **[W]** and the result a calculation **[E]**, with no guarantee about a real cable. The unknown glass strength was treated as three scenarios (5, 10 and 20 kV/mm). The decision rule was *minimax regret*: pick the voltage whose worst shortfall against the best choice for each scenario is smallest. (An earlier "win percentage" metric was misleading and was dropped.) Data: `data_cable_voltage_regret.csv`; the ladder: `data_cable_ladder_dc_aluminium.csv` (both in this folder).

| ±V (kV) | Regret at 5 kV/mm | at 10 kV/mm | at 20 kV/mm | Worst regret |
|---|---|---|---|---|
| 50 | 0.042 | 0.245 | 0.236 | 0.245 |
| 75 | 0.000 | 0.013 | 0.152 | 0.152 |
| **100** | 0.018 | 0.000 | 0.003 | **0.018** |
| 150 | 0.097 | 0.067 | 0.000 | 0.097 |
| 200 | 0.211 | 0.181 | 0.074 | 0.211 |
| 320 | 0.623 | 0.595 | 0.370 | 0.623 |

**Result [E]:** ±100 kV has the smallest worst-case regret; the sensible band is **±75 to ±150 kV**. Two-pole cable outer diameter in the band: about 82 mm (±150 kV at 20 kV/mm), 109 mm (±100 kV at 10 kV/mm), 163 mm (±75 kV at 5 kV/mm). Note the earlier advice to "start at low voltage" was wrong for a cable designed once for the end state (requirement 5): the insulation must be sized for the highest voltage from the start.

**Cylindrical-field correction [E].** The ladder in section 5 assumes a flat field (t = V/E). In a round cable the field peaks at the conductor surface, so the real insulation is thicker than the ladder shows. The diameters above are therefore lower bounds.

**Anorthite glass versus glass-ceramic [?].** The north-pole feedstock is anorthite-rich (see `HORIZON_north_pole_resources.md`). Anorthite melts near 1553 °C and may crystallise quickly, so the insulation may be a glass-ceramic rather than clear glass. Its dielectric strength is not known; the 5–34 kV/mm range comes from borosilicate glass only. This is the key unknown of the whole cable.

**Time is free [W].** Because the founder's rule is slow but sure and all materials are purified as far as achievable, the constraint is not time but purified stock and the quality of each material. This favours a lower-current, higher-voltage design only if the glass can take it; the sandbox does not weigh time.

## 6. Consequences for the Auger and the factories

- **Conduit size** follows from the bundle: poles + earth + communication + rollers. The Auger melts the conduit, and in `HORIZON_ISRU_cable_network.md` melt energy grows with diameter squared. Cable size therefore sets the Auger's energy budget **[E, from existing document]**.
- **Rollers every 30 cm** mean about 333,000 rollers per 100 km (100,000 m / 0.3 m). Each is a potential failure point. Bearings in vacuum risk cold welding; dry MoS₂ lubrication and ceramic bearings are the existing answer elsewhere in the design [?]. Alternatives to keep open: rollers placed in the conduit wall by the Auger; a chain of ceramic or glass beads on the cable.
- **Stock rule [W].** A route starts only when the stock of purified aluminium is at least **1.5–2 ×** what the route needs. The cable factory is a separate factory from the purification factories and stays in survival mode until the stock is sufficient; only then does the production process start. Critical parts stay heated at all times because of lunar temperature swings. Example from the ladder: a 5 MW line at ±100 kV needs 7.5 t of aluminium in the conductors for 100 km, so the stock must be about 11–15 t before the route starts. Failures and unforeseen events are outside this rule.
- **Cable made as it is laid** means the cable factory and the Auger run at the same time, after the stock condition is met.

## 7. Open questions (for engineers)

1. How is the 20 MW generated? (Pod output is 104–143 kW.) [?]
2. Dielectric strength and DC behaviour of regolith-derived glass and ceramic; cylindrical field effects [?]
3. Highest achievable aluminium purity on the Moon, and its dependence on the fluoride electrolyte (see section 3) [?]
4. Which voltage band? Converters at the pods for ±50–100 kV DC on the Moon do not exist yet [?]
5. Roller design, bearing lifetime, and who places them [?]
6. Bending radius and spool size of a cable with rollers every 30 cm [?]
7. Energy of the cable factory after a cold standby, versus keeping it warm [?]
8. Mechanical minimum of the conductor (strength, fault current) [?]
9. Is the four-conductor idea (plus, minus, earth, communication) the right set? [?]

## 8. Sources

- NASA/CR-2020-220368, small lunar base camp and ISRU power: https://ntrs.nasa.gov/citations/20200001622
- NASA NTRS 20220004165, Artemis base ~90 kW: https://ntrs.nasa.gov/api/citations/20220004165/downloads/NETS%20Powering%20the%20Moon%20(002).pdf
- NASA NTRS 19930018777, lunar base power levels: https://ntrs.nasa.gov/citations/19930018777
- US DOE SSL, horticultural lighting 2020: https://www.energy.gov/sites/prod/files/2020/07/f76/ssl-agriculture-jun2020.pdf
- EPA, aluminium smelting energy: https://archive.epa.gov/sectors/web/pdf/ch3-1.pdf
- arXiv 2011.03090, advanced electrical conductors: https://arxiv.org/pdf/2011.03090
- HyperPhysics, aluminium: https://hyperphysics.gsu.edu/hbase/pertab/al.html
- MakeItFrom, borosilicate glass: https://www.makeitfrom.com/material-properties/Borosilicate-Glass
- Prysmian 525 kV HVDC datasheet: https://www.prysmian.com/staticres/525-kV-HVDC/7/
- NASA MRE demonstration: https://ntrs.nasa.gov/api/citations/20250005608/downloads/MRE_SRR_Core_presentation.pdf
- MIT, MRE reactor modelling: https://dspace.mit.edu/entities/publication/be50a699-718a-447f-b6ed-c15ec7f417ba
- KIT/PNAS 2025, oxygen energy on the Moon: https://publikationen.bibliothek.kit.edu/1000180152
