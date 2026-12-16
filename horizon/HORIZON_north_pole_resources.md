# North pole (Peary region): what is known, what is not

**Status:** DRAFT, 15 Dec 2026. Literature survey only; no data was processed by us.
**Labels:** **[V]** source linked, **[E]** our own inference or arithmetic (shown), **[W]** wish or assumption, **[?]** unknown / not found.
**Principle:** we work with existing data. Where no measurement for the Peary region was found, that is stated and the general (lunar-highland) value is shown as a *proxy*, never as a Peary value.
**Companion document:** `HORIZON_cable_design_basis.md` (uses the feedstock facts below).

---

## 1. The place

- Peary is the large crater closest to the north pole. Sources give a diameter of 73 km (NASA), 78 km (Chandrayaan-2 DFSAR paper) or 79 km (Wikipedia), centre about 88.5–88.6 °N and 24–33 °E depending on source [V]. Depth about 1.5 km [V, Wikipedia]. The sources disagree on diameter and centre; we do not pick one.
  - https://science.nasa.gov/?p=301489 · https://arxiv.org/pdf/2104.14259 · https://en.wikipedia.org/wiki/Peary_(crater) · https://www.lroc.asu.edu/images/46
- The rim is worn and eroded, a rugged ring that throws long shadows on the floor [V, Wikipedia]. Parts of the floor are permanently shadowed [V, LROC].

## 2. Light (energy for the pods and for any surface plant)

| Finding | Source |
|---|---|
| Clementine images (1994): four small areas on the northwest rim of Peary, between subcraters Peary B and Peary W, were lit during the whole lunar day in summer. The authors state they do not know that these places are permanently lit. | Bussey et al. 2005, Nature 434; LPSC 2004 abstract. https://www.nature.com/articles/434842a · https://www.lpi.usra.edu/meetings/lpsc2004/pdf/1387.pdf |
| LOLA terrain simulated hourly over 18.6 years: the best three regions at each pole, among them the rims of Hinshelwood, Peary and Whipple in the north, average 69.5–82.9 % illumination. | NASA NTRS 20170007365. https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/20170007365.pdf |
| A peak on Peary's rim is reported to be sunlit 89 % of a lunar year (SELENE data; secondary source). | https://en.wikipedia.org/wiki/Peak_of_eternal_light |
| Parts of the Peary floor receive up to 45–60 % illumination in summer; smaller craters inside Peary stay permanently shadowed. | Gruener et al., NASA JSC. https://ntrs.nasa.gov/api/citations/20180007291/downloads/20180007291.pdf |

**[E] Reading:** the best spots are very sunny but not permanently lit; the 1994 "constant light" result was a lower-resolution, summer-only result. Any plan that assumes 100 % light is not supported by the data. Storage or a second site is needed. **[?]** The exact rim locations of the CMB pods are not chosen; a site selection needs the LOLA DEM (section 8).

## 3. Cold and shadow

- Water ice is only stable on the Moon below about 110 K [V]. https://arxiv.org/pdf/2502.06056v1
- Diviner (LRO) maps: the area cold enough to trap water more than quadruples in the north polar winter compared with the permanently shadowed area. https://www.diviner.ucla.edu/single-post/2020/07/20/new-diviner-seasonal-polar-data-products
- Using time-averaged sublimation instead of peak temperature, the cold-trap area poleward of 80 °N is about 32 % larger. https://doaj.org/article/48213cbaa3e4471b8b827f5eb994a667
- "Micro cold traps": small shadows hold about 10–20 % of the permanent cold-trap area. https://web3.arxiv.org/pdf/2005.05369
- The extreme cold in large polar craters can be as low as about 30 K (measured). https://www.slideshare.net/sacani/micro-cold-traps-on-the-moon (secondary host of a Nature Geoscience paper)

**[E] Reading:** equipment that sits between sun and shadow sees very large temperature swings over short distances; this supports the "critical parts stay heated" rule. No temperature data for the *sub-surface at conduit depth* was found **[?]**.

## 4. Rock and mineral composition

**4.1 What is established for the highlands in general**
- The highlands are mostly anorthosite (>90 % plagioclase), and the dominant mineral is anorthite, CaAl₂Si₂O₈; the highlands are rich in Ca, Al, Si and O and poor in Mg and Fe [V]. https://arxiv.org/pdf/1410.6865
- Kaguya found nearly pure anorthite anorthosite widely distributed in crater walls and peaks [V]. https://global.jaxa.jp/press/2009/09/20090910_kaguya_e.html
- Highland regolith is feldspathic with very low ilmenite and is described as dominant across much of the surface and particularly relevant to polar regions [V]. https://arxiv.org/html/2601.14719v1

**4.2 Typical numbers (Apollo-based, NOT measured at Peary)**
| Source | Al₂O₃ | CaO | FeO | MgO | SiO₂ | Na₂O | K₂O |
|---|---|---|---|---|---|---|---|
| Estimated average highland composition (Descartes region study) | 24.9 | 13.8 | 6.3 | 8.5 | 45.2 | 0.4 | 0.11 |
| NASA solar-dynamics report, "highland" regolith | 26.0 | – | 5.77 | – | – | – | – |
| Highland soils in an electrostatics review | 24.47 | 14.65 | – | – | – | – | – |
Values in weight %. The spread (24.5–26 % Al₂O₃) shows these are not constants. Sources: https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........d51d0227f720272a719a140e384a014d · https://ntrs.nasa.gov/api/citations/20060028456/downloads/20060028456.pdf · https://arxiv.org/pdf/2609.06496

**4.3 North-polar specifics found**
- Kaguya has a polar mineral map in which highland material shows as bluish; the instrument's signal-to-noise is clearly lower at polar latitudes than at lower ones [V]. https://lunarvolatiles.nasa.gov/wp-content/uploads/sites/46/2018/12/Regions-of-Interest-Geology_JAXA_Ohtake.pdf
- Kaguya mineral maps (olivine, pyroxenes, plagioclase, FeO) exist at 60 m per pixel [V]. https://arxiv.org/pdf/2609.13277
- **[?] No measured Al₂O₃ / CaO / FeO value for Peary itself was found.** Calling Peary "highland" rests on the proxy above and on the Kaguya polar map, which we could not read numerically.

**4.4 Alkali content [E]**
The average-highland estimate has Na₂O 0.4 % and K₂O 0.11 % (table above), i.e. an alkali-poor composition. Low-alkali glasses are reported to have large breakdown strengths and low dielectric loss (https://par.nsf.gov/servlets/purl/10130927), but that paper is about engineered glass, not lunar melts. **[?]** Whether lunar anorthite glass reaches those values is not shown by any source we found.

## 5. Melting and what the Auger's lining will be

- Pure anorthite melts at 1553 °C [V]. https://wikipedia.com/wiki/Anorthite (a patent gives about 1550 °C: https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6825139)
- **[E]** With the repository's chosen standard of 1800 °C, the margin above that melting point is 1800 − 1553 = 247 K.
- A rheology study of highland simulants (anorthosite, norite) found that they crystallise over a *narrow* temperature interval after cooling below the liquidus, so a melt flow of this composition would quickly stop flowing as it cools [V]. https://ui.adsabs.harvard.edu/abs/2019Icar..317..307M/abstract
- **[E] Consequence for the Auger:** a melt-lined conduit from anorthite-rich regolith may solidify as a partly *crystalline* wall (glass-ceramic) rather than a clear glass. That is not necessarily bad (anorthite glass-ceramic is known as an insulator: https://patents.justia.com/patent/4187115 , dielectric loss 4×10⁻⁴ at 1 MHz in https://ir.lib.nycu.edu.tw/bitstream/11536/28096/1/000180297800008.pdf ), but the electrical strength then depends on the crystal state. **[?]** Test needed.

## 6. Regolith thickness (how deep a conduit can sit in loose material)

| Estimate | Highlands | Mare | Source |
|---|---|---|---|
| Classic (McKay et al. 1991, as quoted) | 10–15 m | 4–5 m | https://ar5iv.labs.arxiv.org/html/2203.02840 |
| Brown University 2026, 346 fresh craters | about 6 m | about 4 m | https://www.earth.com/news/moons-surface-regolith-is-much-thicker-than-previously-known/ |
| Diviner rock-free regolith | 18.5 m | 12.6 m | https://essopenarchive.org/doi/full/10.1002/essoar.10511133.1 |

**[E]** The highland estimates differ by a factor of about three (6 to 18.5 m) depending on method. None is for the Peary region **[?]**. Conduit depth, and whether the Auger meets bedrock, depends on this.

## 7. Aluminium and glass: existing extraction routes

- Molten regolith electrolysis (MRE) heats regolith above 1600 °C and passes current through it [V]. https://carleton.ca/ceser/wp-content/uploads/Walls-et-al._Factors-Affecting-the-Performance.-Electrochemical-reduction-of-a-lunar-simulant-to-aluminum_IAC-24D455x88177.pdf
- A Bremen system analysis of an MRE plant on highland regolith gives 6,776 kg of hardware for 25 t/yr of ferrosilicon alloys with 23.9 t/yr of oxygen [V]. https://www.uni-bremen.de/humans-on-mars-initiative/research/publikationen/publication-highlights-detail/system-analysis-of-an-isru-production-plant-extraction-of-metals-and-oxygen-from-lunar-regolith
- **Lab demonstration to aluminium wire:** Carleton University (Ellery group) reports throughput from highland simulant to aluminium wire feedstock: magnetic concentration of feldspar, two rounds of HCl leaching giving CaCl₂, SiO₂ and Al₂O₃, then molten-salt electrolysis. CaCl₂ is reused as the electrolyte [V, conference abstract]. https://iafastro.directory/iac/paper/id/92358/abstract-pdf/GLEX-2025,7,IP,6,x92358.brief.pdf
- Missouri S&T (LISAP-MSE): acid leaching and thermal decomposition of anorthite worked; the electro-deoxidation step still needed more work to validate [V]. https://scholarsmine.mst.edu/matsci_eng_facwork/3769
- **[E] Dependency:** these routes need hydrochloric acid, i.e. a source of hydrogen and chlorine. The north-polar hydrogen (section 8) is therefore not only a "water" question but a feedstock question for the aluminium route. **[?]** Chlorine source and recycling rate not quantified in the sources we saw.
- **Purity:** none of the sources reports a purity figure comparable to our design goal (highest achievable). **[?]**

## 8. Hydrogen and ice at the north pole

- Above 80° latitude, polar regolith averages about 105 ppm by weight of hydrogen (0.095 wt% water-equivalent hydrogen) in a LEND-based analysis [V]. https://ntrs.nasa.gov/api/citations/20180004020/downloads/20180004020.pdf
- Near the north pole there are few permanently shaded craters large enough to hold ice indefinitely; instead the "inter-crater" plains are a jumble of many small shaded craters under 10 km, and this terrain appears to have the highest hydrogen content [V]. https://www.osti.gov/biblio/975113
- LEND: significant neutron suppression in Rozhdestvenskiy U (north) and, in the south, Shoemaker and Cabeus; other shadowed regions much smaller [V]. https://ntrs.nasa.gov/api/citations/20140005994/downloads/20140005994.pdf
- Three north polar neutron-suppression regions lie in non-shadowed areas, which is counter-intuitive [V]. https://core.ac.uk/download/514598982.pdf
- Mini-SAR radar: more than 40 small craters (2–15 km) with radar signatures interpreted as ice [V]. https://science.nasa.gov/?p=353905 · Two anomalous craters on the Peary floor lie inside permanent shadow [V]. https://arxiv.org/pdf/2104.14259
- LOLA reflectance + Diviner: the south pole shows a reflectance anomaly below 110 K that suggests surface ice; the north polar region does not show this behaviour, though a cluster of pixels near the pole may be limited frost [V]. https://escholarship.org/content/qt5wq6z2wf/qt5wq6z2wf.pdf?t=ruiy0s

**[E] Reading:** at the north pole, hydrogen exists but there is no source that shows large, accessible ice deposits. Any plan that depends on ice mining in Peary has no data behind it **[?]**.

## 9. What we could not obtain, and where the data is

| Data | Where | Status |
|---|---|---|
| Lunar Prospector gamma-ray 2° elemental map (Al₂O₃, CaO, SiO₂, FeO, MgO) | PDS: https://pds-geosciences.wustl.edu/lunar/lp-l-grs-5-elem-abundance-v1/lp_9001/data/lpgrs_high1_elem_abundance_2deg.lbl | host refused from the analysis sandbox; not retrieved. Not a Peary-scale map. |
| Kaguya MI mineral/FeO maps, 60 m/pixel | via https://arxiv.org/pdf/2609.13277 | not retrieved |
| LOLA north polar DEM 20 m/pixel, roughness maps (Barker et al.) | https://pgda.gsfc.nasa.gov/products/98 | not retrieved; needed for site and slope selection |
| Diviner polar temperature products | https://www.diviner.ucla.edu/single-post/2020/07/20/new-diviner-seasonal-polar-data-products | not retrieved |
| Dielectric breakdown strength of anorthite glass / glass-ceramic (DC, vacuum) | no source found | **[?] key unknown for the cable** |
| Silver, copper or other metals at the north pole | not searched in this survey | **[?]** |

## 10. Summary for the cable design

| Need | Evidence for the north pole | Strength |
|---|---|---|
| Aluminium, calcium, silicon (conductor, glass) | highland anorthite is abundant; Apollo-based composition used as a proxy | medium: proxy, not a Peary measurement |
| Alkali-poor glass | proxy composition is alkali-poor | low-medium: dielectric strength unknown |
| Energy | sunlit rims 70–89 % (not 100 %) | medium-high |
| Hydrogen for HCl route | ~105 ppm average above 80°; ice not shown to be widespread | low-medium |
| Conduit depth | regolith 6–18.5 m (highland estimates) | low: method-dependent, not Peary |
| Melt lining | anorthite melts at 1553 °C; likely crystallises quickly | medium: simulant study, not tested here |
