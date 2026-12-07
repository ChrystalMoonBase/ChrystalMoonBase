# Changelog — 6–7 December 2026

- Robots renamed everywhere to **CMB8LF** (full size) and **CMB8LF Prototype** (1:3.5 scale test robot).
- Head-less design: no head, no 9th coupling, no EPM tool swapping; four-finger hands; two lasers (sinter + slow-cooling anneal) in the palms.
- `systems/CMB8LF_v1_HL/` merged into `systems/CMB8LF_v1/`; head module archived in `systems/CMB8LF_v1/archive-head-variant/`.
- New: `systems/MATERIALS-POLICY.md` (with sources), `systems/CMB8LF_v1/CMB8LF_v1_BUDGET.md`, `systems/robot-excavator/`, `systems/robot-ferry/` (replace robot-bobcat / robot-transport).
- BOM v6 module headers corrected; electronics review added (E-stop, laser interlock, BMS, MOSFET).
- Laser wavelength: both options documented (diode ~808–860 nm, fibre ~1064–1070 nm); engineers decide.
- Website: infrared lamps replaced by the annealing laser, tool labels removed, GitHub link to the prototype folder updated, diode alternative mentioned (EN/NL). Merged onto the 26 Sep 2026 website.
- Open: pod mass budget (Falcon Heavy TLI ~15 t vs 20 t on the website; propellant 6.4 t vs 0.6 t), prototype software still has head nodes, remaining languages for the laser-choice note.
