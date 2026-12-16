# Changelog — 15 December 2026

**Repository language rule:** the repository is English only. Only the website (`public/index.html`) is multilingual.

## Added
- `horizon/HORIZON_cable_design_basis.md` — DC power + communication + earth cable, aluminium, designed once for the end state; voltage ladder, sandbox recommendation (minimax regret, band ±75 to ±150 kV), open questions. Software calculation only, no guarantee about a real cable.
- `horizon/HORIZON_north_pole_resources.md` — sourced compilation for the lunar north pole (Peary): light, cold, composition, regolith, aluminium and glass feedstock, gaps.
- `systems/robot-auger/README.md` — CMB Auger design basis (draft) with founder decisions, prior art (Los Alamos Subterrene and others), regolith sources, open questions.
- `systems/robot-auger/data_cable_pull_force.csv` and `horizon/data_cable_*.csv` — software data behind the documents.
- Evidence labels used in new documents: [V] source linked, [E] own estimate, [W] wish/assumption/founder decision, [?] unknown.

## Changed
- All Dutch content translated to English and replaced in place: changelogs, open points, BOMs, dimensions, print settings, supplier mails, Python comments and messages, OpenSCAD comments, diagram text.
- Dutch identifiers renamed in code (`been` to `leg`, `vinger_kleur` to `finger_color`, and similar).
- Files renamed: `OPEN_DENKPUNTEN.md` to `OPEN_POINTS.md`; `CHANGELOG_SESSIE_*` to `CHANGELOG_SESSION_*`; `CHANGELOG_FASE_A_EN_B.txt` to `CHANGELOG_PHASE_A_AND_B.txt`.
- `horizon/HORIZON_ISRU_cable_network.md`: revision note added; communication-only passages (§1.2, §5.4, Fig. 3 panel C, §7.3) marked superseded.
- `systems/processing-modules/m-aluminium-refining.md`: ultra-pure aluminium is no longer a minority need.
- `horizon/README.md`: new documents listed.

## Removed
- `systems/CMB8LF_v1/BOM_v5.md`, `SUPPLIER_MAILS_v5.md`, `CMB8LF-v1-PRINT_SETTINGS.md` (superseded; already declared removed earlier).
- `horizon/_werkversie_NL/` (Dutch working copy; the repository is English only).

## Standing rules (unchanged)
- Every material or engineering claim needs a cited source. No nuclear option is used in any design. 500 residents is the maximum.

## Later on 15 Dec 2026

- Added `SOURCES.md` (principles and usage rules for third-party information, NASA material, the closed game) and `SOURCES_REGISTER.csv` (280 cited web sources: 30 `yes`, 211 `numbers_only`, 31 `check`, 7 `no`, 1 not a source; the 37 NASA NTRS records were read one by one, 4 could not be read and stay `check`).
- Added to `systems/robot-auger/README.md`: arrival-error comparison (10 m against 1 m), section 7c on laser marking and known positions on the Moon.

## Final English pass (15 Dec 2026, evening)
- Correction: an earlier statement that the English conversion was complete was wrong. A full re-scan found more Dutch text; it is now converted: the whole `systems/CMB8LF_v1/` tree (documents, OpenSCAD comments and identifiers, Python comments/messages/web UI text, SVG diagram labels), the CSV labels in `systems/robot-excavator/software-test/`, and several smaller documents.
- The four excavator software-test figures were regenerated with English labels and renamed: `fig_A_tipping.png`, `fig_B_blade_traction.png`, `fig_C_thermal.png`, `fig_D_dust_routes.png` (old Dutch-named files removed).
- Money amounts in the v1 documents now use English number format (6,815 instead of 6.815).
- `systems/underground-network/overview.md`: walking time across 505 m corrected from 5 to about 6 minutes (505 m / 1.4 m/s = 360 s) [E].
- Website (`public/index.html`): removed Dutch text that had ended up in the English, German, French, Spanish, Portuguese, Italian, Swedish and other language blocks (two pod sentences, an unused Dutch Tribunal block inside the German block, "Craterrand"); those languages fall back to the English text for those sentences until proper translations are added. English nav label "Tribunaal" corrected to "Tribunal".
- Open points flagged for the founder: (1) v1 files carry "CC0" headers while the repository policy is hardware CERN-OHL-S-2.0, documents CC0, software proprietary; (2) some v1 legacy numbers (spectrometer wavelengths, prices) have no source yet; (3) `systems/life-support/energy-and-thermal.md` still contains a section explaining why nuclear power is not used, which conflicts with the rule that no nuclear option is written in any document.
