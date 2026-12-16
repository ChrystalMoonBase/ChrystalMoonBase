# Dome Printing Method
## Chrystal Moon Base — Construction Concept

**Status:** Concept proposal — significant engineering development required  
**Licence:** CC BY-NC 4.0

---

## Overview

Domes are not assembled from pre-manufactured components. They are printed in place by CMB8LF robots from local materials, in a sequence that builds each layer outward from the center, starting with the innermost glass layer and ending with the outer sintered regolith shell.

The "inside-out" printing approach — starting from the inner glass surface and working outward — was chosen because the optical quality of the inner glass surface (which residents will see and which must be smooth and clear) is highest when it is printed first, before the mechanical disturbance of outer layer construction.

---

## Pre-Construction Requirements

Before any dome is printed, the following must be complete:

1. **Sintered regolith foundation ring** — a ring of sintered floor at the dome perimeter, to the exact diameter of the dome. This is the base on which the dome walls will be printed.

2. **Underground connections installed** — all power, data, water, gas, and access connections are routed through the floor and terminated at their connection points inside the dome footprint. All floor penetrations are sealed.

3. **Floor surface prepared** — the floor inside the dome footprint is sintered, levelled, and verified by the Watcher robot.

4. **Printing robots positioned** — sintering robots on the inside of the dome footprint and on the outside simultaneously.

---

## Printing Sequence

### Step 1 — Inner Glass Layer (Layer 5)
Robots on the inside of the foundation ring begin printing the inner glass layer. The M-Glass module supplies molten glass through a delivery system. Robots lay the glass in molten form, building the dome shell layer by layer from bottom to top.

As the glass is applied, high-temperature reinforcing fibre (material TBD — alumina or mineral fibre, not titanium or aluminium metal; see dome-layer-architecture.md) is laid continuously into the molten glass by a second robot arm, creating the reinforced composite as it cools.

The anti-decay coating is applied as a final step on the interior surface before the glass fully cools.

### Step 2 — Water Cavity Structure (Layer 3 outer surface + Layer 4 boundary)
The second glass layer (Layer 3) is printed outside and around Layer 5, with a defined gap between them for the water cavity. A sealing system at the base connects the two glass shells to form a sealed annular cavity.

The gold coating is applied to the exterior surface of Layer 3 before the next layer is applied. Applying it now ensures the gold layer is protected by the subsequent outer layers.

### Step 3 — Self-Sealing Gel Layer (Layer 2)
The self-sealing gel is applied to the exterior of Layer 3. The specific application method depends on the gel formulation selected — spray, extrusion, or injection into a pre-formed cavity are all possible.

### Step 4 — Outer Sintered-Regolith Shell (Layer 1)
Robots on the outside of the dome begin sintering the outer regolith shell. They work upward from the foundation ring, sintering layer by layer, using local regolith. The dome is built from the outside while the glass is already complete inside.

The outer shell is sintered thick enough for the required radiation shielding. Thickness varies with position — thicker at the top (maximum radiation exposure), potentially thinner on the sides where the underground tunnel connections are made.

### Step 5 — Water Fill
Once the dome is complete and structurally verified, the water cavity (Layer 4) is filled from the underground cistern supply through the floor connection. The fill is gradual — over days or weeks — to allow monitoring for leaks.

### Step 6 — Pressure Test
The dome is pressurised to the design habitat pressure using an automated system. Pressure is held for a defined period and monitored for any drop. Only after successful pressure testing is human access permitted.

---

## Key Engineering Questions

1. **Glass delivery system** — how is molten glass delivered from the M-Glass module to the printing robot at the dome construction site? What thermal management is required to keep glass molten during transport?
2. **Reinforcing-fibre placement precision** — how does the robot ensure continuous, uniform fibre distribution throughout the glass wall thickness during printing?
3. **Dome height without support** — as the dome grows taller, the unsintered upper sections must support their own weight until complete. What temporary support structure, if any, is required?
4. **Inner and outer coordination** — robots working on the inside and outside of the dome simultaneously must not interfere. What coordination protocol prevents collisions through the growing dome wall?
5. **Quality verification during printing** — how does the Watcher robot verify layer quality at intermediate steps, before subsequent layers are added and make inspection impossible?

---

## Sources & verification

The dome *printing sequence* (inside-out layer order, simultaneous inner/outer robots, fill-and-test) is this project's construction concept. The underlying feasibility — that lunar regolith can be sintered / 3D-printed in place into structural building elements — is established by space-agency research:

- **ESA regolith 3D-printing demonstrator.** ESA and Foster + Partners produced a **1.5-tonne building block** from lunar-soil simulant to demonstrate 3D-printed lunar construction; later work showed printing can work in vacuum (droplets held by capillary forces). ESA, *Building a lunar base with 3D printing* — https://www.esa.int/Enabling_Support/Space_Engineering_Technology/Building_a_lunar_base_with_3D_printing ; ESA ESTEC 3D-printed block — https://99estec-objects.esa.int/object-items/4
- **Solar sintering of regolith — binder-free.** ESA baked moondust in **0.1 mm layers at ~1000 °C** into bricks using only concentrated sunlight, no Earth binder — directly supporting CMB's laser/solar-sinter approach. ESA, *3D printing of a model building block for a lunar base outer shell* — https://www.esa.int/Enabling_Support/Space_Engineering_Technology/Shaping_the_Future/3D_printing_of_a_model_building_block_for_a_lunar_base_outer_shell
- **Sintering as an active research field.** Peer-reviewed reviews catalogue multiple regolith-sintering techniques (solar, microwave, laser, powder-bed fusion) and their processing parameters for ISRU construction. *Progress in Additive Manufacturing* (2023), *Regolith sintering and 3D printing for lunar construction: a review* — https://link.springer.com/content/pdf/10.1007/s40964-023-00537-1.pdf ; crater-covering dome concept, *Scientific Reports* (2025) — https://www.nature.com/articles/s41598-025-07901-x

> Note: ESA's demonstrators are **brick/block scale** with simulant; printing a full pressurised multi-layer dome with an optical-quality inner glass surface is far beyond current demonstration. The five Key Engineering Questions above are the real gaps and remain open.
