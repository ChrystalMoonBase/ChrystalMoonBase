# Changelog — 16 December 2026

## Licence change (founder decision, 16 Dec 2026)

Designs and documents are now published under **CC BY-NC 4.0** (attribution required, non-commercial). Commercial use needs a written agreement with the rights holder; the price is agreed per case (no price list, no fixed percentage). Software remains proprietary: the final software is not published. Previously: hardware CERN-OHL-S-2.0, documents CC0.

- `LICENSE.md` rewritten; `LICENSE-HARDWARE.md` rewritten (CC BY-NC 4.0, no share-alike; earlier CERN-OHL-S-2.0 text removed, earlier-version note added).
- New: `COMMERCIAL-LICENCE.md` (what counts as commercial, how to ask, intended standing terms).
- `LICENSE-SOFTWARE.md`, `LEGAL-STRUCTURE.md`, `README.md`, `SUPPORT.md`, `CONTRIBUTING.md` (contributors grant the right to include contributions in commercial licences), `CREDITS.md`, `SOURCES.md`, `OPEN-DESIGN-INQUIRY-robot-head.md`, `foundation/philosophy/open-source-principles.md` (now "Open Publication Principles"), governance texts and supplier mails updated to match. "Open-source" wording replaced by "openly published" where it described the project's own licence.
- All licence headers in documents, CAD, diagrams and `systems/` files changed from CC0/CERN-OHL-S to CC BY-NC 4.0. The folder `systems/CMB8LF_v1/software/` stays in the repository as early prototype code that can be read for reference only (Proprietary · All rights reserved; new `README.md` in that folder). The final software is not published.
- Patents and prior art: the repository states that the founder files no patents and that publication serves as prior art (intention, not a guarantee).
- Material published before 16 Dec 2026 under CC0 / CERN-OHL-S-2.0 stays usable under those terms for copies already obtained.
- Status: drafted without legal review. A lawyer should check it, especially the commercial licence, the contributor grant and whether copyright alone can restrict manufacturing from drawings.

## Website (`public/index.html`)
- Licence section rewritten (EN and NL fully; other languages fall back to English for licence texts until translated): CC BY-NC 4.0, commercial licence card, footer, GitHub card, metadata, contributor consent text, support texts, "open-source" wording in the hero and support texts.
- Dutch text in the English reference line under the construction diagram translated to English.
- Restored 58-59 translations each in ZH, JA and FIL that had been dropped in an earlier edit.

## Open points
- `systems/CMB8LF_v1/software/` earlier versions were published under other terms; copies already obtained stay as they were. `spectroscopy_v1.py:84` references an undefined `xiapi` (pre-existing).
- `systems/life-support/energy-and-thermal.md` still has a section on why nuclear power is not used (conflicts with the no-nuclear-text rule). Pending decision.
